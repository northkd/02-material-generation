import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

import numpy as np
import torch
from scipy.spatial.distance import cdist

from tqpc_p1.data import load_dataset, make_fixture, validate_record
from tqpc_p1.metrics import features, mmd_u_from_kernel
from tqpc_p1.model import SharedFlow, cell_decode, cell_encode, metadata_from_train, sample_path
from tqpc_p1.p0metrics import Crystal, Site, origin_shift, permute_sites, proper_rotation, supercell_general, transform_basis
from tqpc_p1.runner import draw, train

torch.set_num_threads(1)


def record(crystal):
    return {'id': 'test', 'atomic_numbers': [int(s.species) for s in crystal.sites],
            'frac_coords': [s.frac for s in crystal.sites], 'lattice': crystal.lattice}


class PipelineTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(71)
        self.model = SharedFlow(3, width=16, layers=1, heads=2).eval()

    def test_exact_lock_every_forward_and_final(self):
        condition = torch.tensor([[0, 1, 1, 2], [2, 1, 0, 2]])
        seen = []
        def hook(module, arguments):
            seen.append(arguments[0].clone())
            self.assertTrue(torch.equal(arguments[3], torch.ones(2)))
        handle = self.model.register_forward_pre_hook(hook)
        result = sample_path(self.model, 2, 4, 7, torch.Generator().manual_seed(9), condition)
        handle.remove()
        self.assertEqual(len(seen), 7)
        self.assertTrue(all(torch.equal(v, condition) for v in seen))
        self.assertTrue(torch.equal(result[0], condition))

    def test_seed_reproduces_sampler(self):
        a = sample_path(self.model, 2, 4, 5, torch.Generator().manual_seed(7))
        b = sample_path(self.model, 2, 4, 5, torch.Generator().manual_seed(7))
        self.assertTrue(all(torch.equal(x, y) for x, y in zip(a, b)))

    def test_all_masks_resolve_and_coords_wrap(self):
        a, f, c = sample_path(self.model, 2, 4, 1, torch.Generator().manual_seed(7))
        self.assertTrue(((a >= 0) & (a < 3)).all())
        self.assertTrue(((f >= 0) & (f < 1)).all())
        self.assertTrue(torch.isfinite(c).all())

    def test_staged_cost_includes_marginal_stage(self):
        metadata = {'vocabulary': [3, 8, 14], 'cell_mean': [1,1,1,0,0,0], 'cell_std': [.1]*6}
        _, direct = draw(self.model, metadata, 5, 4, 3, 2, 9, 'direct')
        rows, staged = draw(self.model, metadata, 5, 4, 3, 2, 9, 'staged')
        self.assertEqual(direct['total_batched_forward_calls'], 9)
        self.assertEqual(staged['total_batched_forward_calls'], 18)
        self.assertEqual(staged['total_sample_forward_evaluations'], 30)
        self.assertTrue(all(r['atomic_numbers'] == r['condition_atomic_numbers'] for r in rows))

    def test_invalid_atom_condition_rejected(self):
        with self.assertRaises(ValueError):
            sample_path(self.model, 2, 4, 3, torch.Generator(), torch.ones(1,4,dtype=torch.long))

    def test_conditional_stage_uses_fresh_noise_stream(self):
        metadata = {'vocabulary': [3, 8, 14], 'cell_mean': [1,1,1,0,0,0], 'cell_std': [.1]*6}
        observed = []
        def hook(module, arguments):
            if float(arguments[3][0]) == 1.0 and float(arguments[4][0]) == 0.0:
                observed.append(arguments[1].clone())
        handle = self.model.register_forward_pre_hook(hook)
        draw(self.model, metadata, 1, 4, 3, 1, 9, 'staged')
        handle.remove()
        expected = torch.rand(1, 4, 3, generator=torch.Generator().manual_seed(10))
        self.assertEqual(len(observed), 1)
        self.assertTrue(torch.equal(observed[0], expected))

    def test_cell_encoding_preserves_metric(self):
        cell = np.array([[4.,0,0],[.5,5,0],[-.2,.3,6]])
        rotation = np.array([[0,-1.,0],[1.,0,0],[0,0,1.]])
        decoded = cell_decode(cell_encode(cell @ rotation))
        np.testing.assert_allclose(decoded @ decoded.T, cell @ cell.T, atol=2e-5)

    def test_features_legal_equivalences(self):
        c = Crystal(((4.2,0.,0.),(.3,5.1,0.),(.1,.2,4.8)), (
            Site('3', (.1,.15,.12)), Site('8', (.6,.21,.38)),
            Site('8', (.2,.68,.75)), Site('14', (.72,.76,.81))))
        baseline, info = features(record(c), 6)
        self.assertTrue(info['feature_available'])
        variants = [origin_shift(c, (.13,.37,.11)), permute_sites(c, [3,1,0,2]),
                    proper_rotation(c, ((0.,-1.,0.),(1.,0.,0.),(0.,0.,1.))),
                    transform_basis(c, ((1,2,0),(0,1,0),(0,0,1))),
                    supercell_general(c, ((2,1,0),(0,1,0),(0,0,1)))]
        for transformed in variants:
            value, check = features(record(transformed), 6)
            self.assertTrue(check['feature_available'], check)
            np.testing.assert_allclose(baseline, value, atol=2e-6, rtol=2e-6)

    def test_unbiased_mmd_keeps_negative_estimates(self):
        x = np.array([[0.], [1.], [0.], [1.]])
        kernel = np.exp(-cdist(x, x, 'sqeuclidean') / 2)
        actual = mmd_u_from_kernel(kernel, np.array([0,1]), np.array([2,3]))
        self.assertAlmostEqual(actual, np.exp(-.5) - 1)
        self.assertLess(actual, 0)

    def test_unbiased_mmd_separated_constant_groups(self):
        kernel = np.block([[np.ones((3,3)), np.zeros((3,4))], [np.zeros((4,3)), np.ones((4,4))]])
        self.assertAlmostEqual(mmd_u_from_kernel(kernel, np.arange(3), np.arange(3,7)), 2)

    def test_fractional_occupancy_rejected(self):
        row = {'atomic_numbers': [3], 'frac_coords': [[0,0,0]], 'lattice': np.eye(3).tolist(), 'occupancies': [.5]}
        with self.assertRaises(ValueError):
            validate_record(row)

    def test_frozen_data_detects_changes(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / 'data'
            make_fixture(path)
            load_dataset(path)
            with (path / 'test.jsonl').open('a') as f:
                f.write('\n')
            with self.assertRaises(ValueError):
                load_dataset(path)

    def test_normalizer_uses_only_training(self):
        rows = [{'atomic_numbers': [3], 'lattice': np.eye(3).tolist()}]
        metadata = metadata_from_train(rows)
        np.testing.assert_allclose(metadata['cell_mean'], np.zeros(6))
        self.assertEqual(metadata['vocabulary'], list(range(1,119)))
        self.assertEqual(metadata['observed_train_elements'], [3])

    def test_checkpoint_resume_reproduces_remaining_steps(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary)
            data = path / 'data'
            make_fixture(data)
            first, second = path / 'first', path / 'second'
            first.mkdir()
            second.mkdir()
            config = {'seed': 19, 'model': {'width': 16, 'layers': 1, 'heads': 2},
                      'train': {'steps': 4, 'batch_size': 4, 'lr': .001, 'log_every': 2, 'checkpoint_every': 2}}
            full = train(first, data, config)
            resumed = train(second, data, config, first / 'checkpoint-step-00000002.pt')
            a = torch.load(full, weights_only=True)['state_dict']
            b = torch.load(resumed, weights_only=True)['state_dict']
            self.assertTrue(all(torch.equal(a[key], b[key]) for key in a))


if __name__ == '__main__':
    unittest.main()
