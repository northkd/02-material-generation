"""Small independently implemented multimodal flow for engineering tests.

This is NOT MCFlow's architecture, weights, or a reported baseline reproduction.
Independent atom/structure times make the conditional edge part of training.
"""
from __future__ import annotations
import math
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


def cell_encode(cell):
    cell = np.linalg.cholesky(np.asarray(cell) @ np.asarray(cell).T)
    d = np.diag(cell)
    return np.array([*np.log(d), cell[1, 0] / d[0], cell[2, 0] / d[0], cell[2, 1] / d[1]], dtype=np.float32)


def cell_decode(value):
    value = np.asarray(value, dtype=np.float64)
    with np.errstate(over="ignore", invalid="ignore"):
        d = np.exp(value[:3])
        return np.array([[d[0], 0, 0], [value[3] * d[0], d[1], 0],
                         [value[4] * d[0], value[5] * d[1], d[2]]])


def metadata_from_train(rows):
    lattice = np.stack([cell_encode(r["lattice"]) for r in rows])
    return {"vocabulary": list(range(1, 119)),
            "vocabulary_rule": "fixed periodic table Z=1..118; not selected from validation/test",
            "observed_train_elements": sorted({z for r in rows for z in r["atomic_numbers"]}),
            "cell_mean": lattice.mean(0).tolist(), "cell_std": np.maximum(lattice.std(0), .1).tolist(),
            "normalizer_source": "train only"}


def tensorize(rows, metadata, max_atoms=20):
    n = len(rows)
    k = len(metadata["vocabulary"])
    lookup = {z: i for i, z in enumerate(metadata["vocabulary"])}
    a = torch.full((n, max_atoms), k + 1, dtype=torch.long)
    frac = torch.zeros(n, max_atoms, 3)
    mask = torch.zeros(n, max_atoms, dtype=torch.bool)
    cells = []
    for i, row in enumerate(rows):
        count = len(row["atomic_numbers"])
        a[i, :count] = torch.tensor([lookup[z] for z in row["atomic_numbers"]])
        frac[i, :count] = torch.tensor(row["frac_coords"])
        mask[i, :count] = True
        cells.append(cell_encode(row["lattice"]))
    cell = torch.from_numpy(np.stack(cells))
    cell = (cell - torch.tensor(metadata["cell_mean"])) / torch.tensor(metadata["cell_std"])
    return a, frac, cell, mask


class SharedFlow(nn.Module):
    def __init__(self, vocabulary_size, width=64, layers=2, heads=4):
        super().__init__()
        if width % heads:
            raise ValueError("width must be divisible by heads")
        self.k = vocabulary_size
        self.atom = nn.Embedding(vocabulary_size + 2, width)
        self.context = nn.Sequential(nn.Linear(6 + 2 + 1, width), nn.SiLU(), nn.Linear(width, width))
        self.position = nn.Linear(6, width)
        layer = nn.TransformerEncoderLayer(width, heads, dim_feedforward=width * 2,
                                           dropout=0.0, batch_first=True, norm_first=True)
        self.blocks = nn.TransformerEncoder(layer, layers, enable_nested_tensor=False)
        self.atom_head = nn.Linear(width, vocabulary_size)
        self.frac_head = nn.Linear(width, 3)
        self.cell_head = nn.Sequential(nn.Linear(width, width), nn.SiLU(), nn.Linear(width, 6))

    def forward(self, atom, frac, cell, t_atom, t_structure, mask):
        position = torch.cat([torch.sin(2 * math.pi * frac), torch.cos(2 * math.pi * frac)], -1)
        size = mask.sum(1, keepdim=True).to(cell.dtype) / 20.0
        context = self.context(torch.cat([cell, t_atom[:, None], t_structure[:, None], size], -1))
        x = self.atom(atom) + self.position(position) + context[:, None]
        x = self.blocks(x, src_key_padding_mask=~mask)
        pooled = (x * mask[:, :, None]).sum(1) / mask.sum(1, keepdim=True)
        return self.atom_head(x), self.frac_head(x), self.cell_head(pooled)


def flow_loss(model, batch, generator, augment=True):
    atom, frac, cell, mask = (x.clone() for x in batch)
    b, n = atom.shape
    if augment:
        # Random translations and site order remove a fixed-origin/order shortcut.
        frac = (frac + torch.rand(b, 1, 3, generator=generator)) % 1
        for i in range(b):
            count = int(mask[i].sum())
            order = torch.randperm(count, generator=generator)
            atom[i, :count] = atom[i, :count][order]
            frac[i, :count] = frac[i, :count][order]
    ta = torch.rand(b, generator=generator)
    tx = torch.rand(b, generator=generator)
    edge = torch.rand(b, generator=generator) < .2
    ta[edge] = 1.0  # exact A -> X is explicitly trained with 20% probability
    a_t = atom.clone()
    masked = (torch.rand(b, n, generator=generator) > ta[:, None]) & mask
    a_t[masked] = model.k
    f0 = torch.rand(frac.shape, generator=generator)
    displacement = (frac - f0 + .5) % 1 - .5
    ft = (f0 + tx[:, None, None] * displacement) % 1
    c0 = torch.randn(cell.shape, generator=generator)
    ct = (1 - tx[:, None]) * c0 + tx[:, None] * cell
    logits, vf, vc = model(a_t, ft, ct, ta, tx, mask)
    atom_loss = F.cross_entropy(logits[masked], atom[masked]) if masked.any() else logits.sum() * 0
    frac_loss = ((vf - displacement).square().sum(-1) * mask).sum() / (3 * mask.sum())
    cell_loss = F.mse_loss(vc, cell - c0)
    loss = atom_loss + frac_loss + cell_loss
    return loss, {"atom_ce": float(atom_loss.detach()), "frac_mse": float(frac_loss.detach()),
                  "cell_mse": float(cell_loss.detach())}


@torch.inference_mode()
def sample_path(model, count, n_atoms, steps, generator, fixed_atoms=None):
    """Euler continuous flow + absorbing-mask discrete reveal, no ranking/rejection.

    Conditional calls always draw FRESH structure noise; fixed_atoms stay exact.
    One NFE is one forward per integration step (batched over `count` samples).
    """
    if steps < 1 or count < 1 or not 1 <= n_atoms <= 20:
        raise ValueError("Invalid sample dimensions or NFE")
    model.eval()
    mask = torch.ones(count, n_atoms, dtype=torch.bool)
    atom = torch.full((count, n_atoms), model.k, dtype=torch.long)
    if fixed_atoms is not None:
        if fixed_atoms.shape != atom.shape or not ((fixed_atoms >= 0) & (fixed_atoms < model.k)).all():
            raise ValueError("Exact atom condition must have shape [count, n_atoms] and valid vocabulary IDs")
        atom = fixed_atoms.clone()
    frac = torch.rand(count, n_atoms, 3, generator=generator)
    cell = torch.randn(count, 6, generator=generator)
    dt = 1 / steps
    for i in range(steps):
        t = i / steps
        ta = torch.full((count,), t if fixed_atoms is None else 1.0)
        tx = torch.full((count,), t)
        logits, vf, vc = model(atom, frac, cell, ta, tx, mask)
        frac = (frac + dt * vf) % 1
        cell = cell + dt * vc
        if fixed_atoms is None:
            probability = 1 / (steps - i)
            reveal = (torch.rand(atom.shape, generator=generator) < probability) & (atom == model.k)
            proposals = torch.multinomial(logits.softmax(-1).reshape(-1, model.k), 1,
                                          generator=generator).reshape(count, n_atoms)
            atom[reveal] = proposals[reveal]
        elif not torch.equal(atom, fixed_atoms):
            raise AssertionError("Atom condition changed during sampling")
    if not ((atom >= 0) & (atom < model.k)).all():
        raise RuntimeError("Sampler did not resolve every masked atom")
    if not torch.isfinite(frac).all() or not torch.isfinite(cell).all():
        raise FloatingPointError("Non-finite sample; run is failed, not silently filtered")
    return atom, frac, cell


def decode_samples(samples, metadata, route):
    atom, frac, cell = (x.detach().cpu().numpy() for x in samples)
    values = cell * np.asarray(metadata["cell_std"]) + np.asarray(metadata["cell_mean"])
    rows = []
    for i in range(len(atom)):
        lattice = cell_decode(values[i])
        if not np.isfinite(lattice).all():
            raise FloatingPointError("Decoded cell is non-finite; retain failed-run diagnostics")
        rows.append({"id": f"{route}-{i}", "source_kind": "generated_engineering_model", "route": route,
            "atomic_numbers": [metadata["vocabulary"][int(z)] for z in atom[i]],
            "frac_coords": frac[i].tolist(), "lattice": lattice.tolist()})
    return rows
