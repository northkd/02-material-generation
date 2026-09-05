"""Small, dependency-free P0 witnesses for TQPC representation stress tests.

This module deliberately implements finite witnesses, not a complete or
characteristic metric on the crystal quotient space.  Its job is to make the
first falsification tests executable on a 2-core/4-GB machine.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from itertools import combinations, product
import math
import random
from typing import Dict, Iterable, Mapping, Sequence, Tuple


Vector3 = Tuple[float, float, float]
Matrix3 = Tuple[Vector3, Vector3, Vector3]


class RepresentationError(ValueError):
    """The input violates the exploratory scheme-A representation contract."""


@dataclass(frozen=True)
class Site:
    species: str
    frac: Vector3
    occupancy: float = 1.0


@dataclass(frozen=True)
class Crystal:
    lattice: Matrix3
    sites: Tuple[Site, ...]


FOUR_STATE_FIELDS = {
    "x_AT": ("A", "T"),
    "x_BO": ("B", "O"),
    "x_AO": ("A", "O"),
    "x_BT": ("B", "T"),
}


def four_state_case():
    direct = {"x_AT": 0.5, "x_BO": 0.5}
    staged = {"x_AO": 0.5, "x_BT": 0.5}
    validity = {"direct": 1.0, "staged": 0.0}
    return direct, staged, validity


def _normalized_distribution(values: Mapping) -> Dict:
    total = float(sum(values.values()))
    if not math.isfinite(total) or total <= 0.0:
        raise ValueError("distribution mass must be positive and finite")
    out = {}
    for key, value in values.items():
        value = float(value)
        if not math.isfinite(value) or value < 0.0:
            raise ValueError("distribution weights must be finite and non-negative")
        if value:
            out[key] = value / total
    return out


def total_variation(left: Mapping, right: Mapping) -> float:
    left_n = _normalized_distribution(left)
    right_n = _normalized_distribution(right)
    keys = set(left_n) | set(right_n)
    return 0.5 * sum(abs(left_n.get(k, 0.0) - right_n.get(k, 0.0)) for k in keys)


def jensen_shannon_divergence(left: Mapping, right: Mapping) -> float:
    left_n = _normalized_distribution(left)
    right_n = _normalized_distribution(right)
    keys = set(left_n) | set(right_n)
    midpoint = {k: 0.5 * (left_n.get(k, 0.0) + right_n.get(k, 0.0)) for k in keys}

    def kl(part):
        return sum(
            value * math.log(value / midpoint[key])
            for key, value in part.items()
            if value > 0.0
        )

    return 0.5 * kl(left_n) + 0.5 * kl(right_n)


def marginal_distribution(distribution: Mapping[str, float], field: str) -> Dict[str, float]:
    if field not in {"prototype", "environment"}:
        raise ValueError("field must be 'prototype' or 'environment'")
    index = 0 if field == "prototype" else 1
    result = Counter()
    for state, probability in _normalized_distribution(distribution).items():
        result[FOUR_STATE_FIELDS[state][index]] += probability
    return dict(result)


def joint_distribution(distribution: Mapping[str, float]) -> Dict[Tuple[str, str], float]:
    result = Counter()
    for state, probability in _normalized_distribution(distribution).items():
        result[FOUR_STATE_FIELDS[state]] += probability
    return dict(result)


def determinant(matrix: Sequence[Sequence[float]]) -> float:
    a, b, c = matrix
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def _inverse3(matrix: Sequence[Sequence[float]]) -> Matrix3:
    det = determinant(matrix)
    if abs(det) <= 1e-14:
        raise ValueError("basis transform is singular")
    a, b, c = matrix
    cofactors = (
        (b[1] * c[2] - b[2] * c[1], -(b[0] * c[2] - b[2] * c[0]), b[0] * c[1] - b[1] * c[0]),
        (-(a[1] * c[2] - a[2] * c[1]), a[0] * c[2] - a[2] * c[0], -(a[0] * c[1] - a[1] * c[0])),
        (a[1] * b[2] - a[2] * b[1], -(a[0] * b[2] - a[2] * b[0]), a[0] * b[1] - a[1] * b[0]),
    )
    return tuple(
        tuple(cofactors[j][i] / det for j in range(3)) for i in range(3)
    )  # type: ignore[return-value]


def _matmul(left: Sequence[Sequence[float]], right: Sequence[Sequence[float]]) -> Matrix3:
    return tuple(
        tuple(sum(left[i][k] * right[k][j] for k in range(3)) for j in range(3))
        for i in range(3)
    )  # type: ignore[return-value]


def _row_times_matrix(vector: Sequence[float], matrix: Sequence[Sequence[float]]) -> Vector3:
    return tuple(sum(vector[k] * matrix[k][j] for k in range(3)) for j in range(3))  # type: ignore[return-value]


def _frac_to_cart(frac: Sequence[float], lattice: Sequence[Sequence[float]]) -> Vector3:
    return tuple(sum(frac[k] * lattice[k][j] for k in range(3)) for j in range(3))  # type: ignore[return-value]


def _rotate_vector(vector: Sequence[float], rotation: Sequence[Sequence[float]]) -> Vector3:
    return tuple(sum(rotation[i][j] * vector[j] for j in range(3)) for i in range(3))  # type: ignore[return-value]


def _wrap(value: float) -> float:
    wrapped = value % 1.0
    return 0.0 if abs(wrapped - 1.0) <= 1e-12 else wrapped


def _periodic_same(left: Sequence[float], right: Sequence[float], tolerance: float) -> bool:
    for a, b in zip(left, right):
        delta = a - b
        delta -= round(delta)
        if abs(delta) > tolerance:
            return False
    return True


def validate_crystal(
    crystal: Crystal,
    *,
    determinant_floor: float = 1e-10,
    coordinate_tolerance: float = 1e-10,
) -> None:
    if len(crystal.lattice) != 3 or any(len(row) != 3 for row in crystal.lattice):
        raise RepresentationError("lattice must be a finite 3x3 matrix")
    if any(not math.isfinite(value) for row in crystal.lattice for value in row):
        raise RepresentationError("lattice entries must be finite")
    if determinant(crystal.lattice) <= determinant_floor:
        raise RepresentationError("lattice must lie in GL+(3,R) above the determinant floor")
    if not crystal.sites:
        raise RepresentationError("at least one occupied site is required")

    forbidden_vacancy_labels = {"vac", "vacancy", "□", "empty"}
    for site in crystal.sites:
        if not site.species or site.species.strip().lower() in forbidden_vacancy_labels:
            raise RepresentationError("vacancy/empty labels are not physical species in scheme A")
        if len(site.frac) != 3 or any(not math.isfinite(value) for value in site.frac):
            raise RepresentationError("fractional coordinates must contain three finite values")
        if not math.isfinite(site.occupancy) or abs(site.occupancy - 1.0) > coordinate_tolerance:
            raise RepresentationError("scheme A requires one-hot occupancy exactly equal to one")

    for i, left in enumerate(crystal.sites):
        for right in crystal.sites[i + 1 :]:
            if _periodic_same(left.frac, right.frac, coordinate_tolerance):
                raise RepresentationError("duplicate/coincident site records are forbidden")


def origin_shift(crystal: Crystal, shift: Sequence[float]) -> Crystal:
    return Crystal(
        lattice=crystal.lattice,
        sites=tuple(
            Site(site.species, tuple(_wrap(site.frac[i] + shift[i]) for i in range(3)), site.occupancy)
            for site in crystal.sites
        ),
    )


def permute_sites(crystal: Crystal, order: Sequence[int]) -> Crystal:
    if sorted(order) != list(range(len(crystal.sites))):
        raise ValueError("order must be a permutation of every site index")
    return Crystal(crystal.lattice, tuple(crystal.sites[index] for index in order))


def proper_rotation(crystal: Crystal, rotation: Sequence[Sequence[float]]) -> Crystal:
    if len(rotation) != 3 or any(len(row) != 3 for row in rotation):
        raise ValueError("rotation must be a finite orthogonal 3x3 matrix")
    if any(not math.isfinite(value) for row in rotation for value in row):
        raise ValueError("rotation must be a finite orthogonal 3x3 matrix")
    if abs(determinant(rotation) - 1.0) > 1e-8:
        raise ValueError("rotation must have determinant +1")
    orthogonality_error = max(
        abs(
            sum(rotation[k][i] * rotation[k][j] for k in range(3))
            - (1.0 if i == j else 0.0)
        )
        for i in range(3)
        for j in range(3)
    )
    if orthogonality_error > 1e-8:
        raise ValueError("rotation must be orthogonal (R^T R = I)")
    lattice = tuple(_rotate_vector(row, rotation) for row in crystal.lattice)
    return Crystal(lattice, crystal.sites)  # type: ignore[arg-type]


def transform_basis(crystal: Crystal, transform: Sequence[Sequence[float]]) -> Crystal:
    det = determinant(transform)
    if abs(det - 1.0) > 1e-10:
        raise ValueError("primitive oriented basis transform must be in SL(3,Z)")
    if any(abs(value - round(value)) > 1e-12 for row in transform for value in row):
        raise ValueError("basis transform entries must be integers")
    inverse = _inverse3(transform)
    lattice = _matmul(transform, crystal.lattice)
    sites = tuple(
        Site(
            site.species,
            tuple(_wrap(value) for value in _row_times_matrix(site.frac, inverse)),
            site.occupancy,
        )
        for site in crystal.sites
    )
    return Crystal(lattice, sites)


def supercell_diagonal(crystal: Crystal, repeats: Sequence[int]) -> Crystal:
    if len(repeats) != 3 or any(not isinstance(value, int) or value <= 0 for value in repeats):
        raise ValueError("supercell repeats must be three positive integers")
    transform = tuple(
        tuple(float(repeats[i]) if i == j else 0.0 for j in range(3))
        for i in range(3)
    )
    return supercell_general(crystal, transform)


def supercell_general(crystal: Crystal, transform: Sequence[Sequence[float]]) -> Crystal:
    """Return the representation induced by a positive integer supercell matrix."""
    if len(transform) != 3 or any(len(row) != 3 for row in transform):
        raise ValueError("supercell transform must be a finite integer 3x3 matrix")
    if any(not math.isfinite(value) for row in transform for value in row):
        raise ValueError("supercell transform must be a finite integer 3x3 matrix")
    if any(abs(value - round(value)) > 1e-12 for row in transform for value in row):
        raise ValueError("supercell transform entries must be integers")
    det = determinant(transform)
    multiplicity = round(det)
    if multiplicity <= 0 or abs(det - multiplicity) > 1e-10:
        raise ValueError("supercell transform must have a positive integer determinant")

    inverse = _inverse3(transform)
    offsets = {}
    shell = 0
    while len(offsets) < multiplicity:
        for image in product(range(-shell, shell + 1), repeat=3):
            offset = tuple(_wrap(value) for value in _row_times_matrix(image, inverse))
            key = tuple(round(value, 12) for value in offset)
            offsets[key] = offset
        shell += 1
        if shell > multiplicity + 1:
            raise RepresentationError("failed to enumerate supercell coset representatives")

    selected_offsets = tuple(offsets[key] for key in sorted(offsets)[:multiplicity])
    lattice = _matmul(transform, crystal.lattice)
    sites = []
    for site in crystal.sites:
        base = _row_times_matrix(site.frac, inverse)
        for offset in selected_offsets:
            sites.append(
                Site(
                    site.species,
                    tuple(_wrap(base[i] + offset[i]) for i in range(3)),
                    site.occupancy,
                )
            )
    result = Crystal(lattice, tuple(sites))
    validate_crystal(result)
    return result


def mirror_x_positive_cell(crystal: Crystal) -> Crystal:
    """Reflect physical Cartesian x while returning a right-handed cell basis."""
    reflected = tuple((-row[0], row[1], row[2]) for row in crystal.lattice)
    lattice = ((-reflected[0][0], -reflected[0][1], -reflected[0][2]), reflected[1], reflected[2])
    sites = tuple(
        Site(site.species, (_wrap(-site.frac[0]), _wrap(site.frac[1]), _wrap(site.frac[2])), site.occupancy)
        for site in crystal.sites
    )
    mirrored = Crystal(lattice, sites)
    validate_crystal(mirrored)
    return mirrored


def raw_vector_distance(left: Crystal, right: Crystal) -> float:
    validate_crystal(left)
    validate_crystal(right)
    squared = sum(
        (a - b) ** 2
        for row_left, row_right in zip(left.lattice, right.lattice)
        for a, b in zip(row_left, row_right)
    )
    squared += 4.0 * abs(len(left.sites) - len(right.sites))
    for site_left, site_right in zip(left.sites, right.sites):
        if site_left.species != site_right.species:
            squared += 1.0
        squared += sum((a - b) ** 2 for a, b in zip(site_left.frac, site_right.frac))
    return math.sqrt(squared)


def _finite_neighbor_records(
    crystal: Crystal,
    center: Site,
    *,
    initial_shell: int,
    round_digits: int,
    max_neighbors: int,
    max_enumerated_images: int,
    tie_tolerance: float = 1e-9,
) -> Tuple[Tuple[str, float, Vector3], ...]:
    """Return the exact finite k-nearest periodic-neighbour sample.

    Same-species periodic neighbours are deliberately retained.  Duplicate
    vectors introduced by a supercell representation are removed before the
    nearest ``max_neighbors`` records (plus all boundary ties) are selected.
    A small bootstrap cube supplies an upper bound on the kth distance.  The
    inverse lattice then gives a complete finite integer box containing every
    periodic image inside that radius; the final selection is therefore not
    truncated at an arbitrary fixed image range.
    """
    if initial_shell < 1:
        raise ValueError("initial_shell must be at least one")
    if max_neighbors < 3:
        raise ValueError("max_neighbors must be at least three")
    if max_enumerated_images < max_neighbors:
        raise ValueError("max_enumerated_images must be at least max_neighbors")

    def collect(bounds_by_target, radius=None):
        grouped = {}
        examined = 0
        for target, bounds in bounds_by_target:
            raw_delta = tuple(target.frac[i] - center.frac[i] for i in range(3))
            for translation in product(*(range(low, high + 1) for low, high in bounds)):
                examined += 1
                if examined > max_enumerated_images:
                    raise RepresentationError(
                        "periodic neighbour enumeration exceeds the configured image budget"
                    )
                delta = tuple(raw_delta[i] + translation[i] for i in range(3))
                vector = _frac_to_cart(delta, crystal.lattice)
                norm_squared = sum(value * value for value in vector)
                if norm_squared <= 1e-20:
                    continue
                norm = math.sqrt(norm_squared)
                if radius is not None and norm > radius + tie_tolerance:
                    continue
                vector_key = tuple(round(value, round_digits) for value in vector)
                grouped.setdefault((target.species, vector_key), []).append(vector)

        records = []
        for (species, _), vectors in grouped.items():
            vector = tuple(
                sum(candidate[i] for candidate in vectors) / len(vectors) for i in range(3)
            )
            norm = math.sqrt(sum(value * value for value in vector))
            records.append((species, norm, vector))
        records.sort(
            key=lambda row: (
                row[1],
                row[0],
                tuple(round(value, round_digits) for value in row[2]),
            )
        )
        return records

    shell = initial_shell
    while True:
        bootstrap_bounds = []
        for target in crystal.sites:
            raw_delta = tuple(target.frac[i] - center.frac[i] for i in range(3))
            base_image = tuple(-round(value) for value in raw_delta)
            bounds = tuple(
                (base_image[i] - shell, base_image[i] + shell) for i in range(3)
            )
            bootstrap_bounds.append((target, bounds))
        bootstrap = collect(bootstrap_bounds)
        if len(bootstrap) >= max_neighbors:
            radius_upper = bootstrap[max_neighbors - 1][1]
            break
        shell *= 2

    inverse = _inverse3(crystal.lattice)
    inverse_column_norms = tuple(
        math.sqrt(sum(inverse[row][column] ** 2 for row in range(3)))
        for column in range(3)
    )
    complete_bounds = []
    for target in crystal.sites:
        raw_delta = tuple(target.frac[i] - center.frac[i] for i in range(3))
        bounds = []
        for i in range(3):
            fractional_radius = radius_upper * inverse_column_norms[i]
            padding = 1e-10 * (1.0 + fractional_radius)
            low = math.ceil(-raw_delta[i] - fractional_radius - padding)
            high = math.floor(-raw_delta[i] + fractional_radius + padding)
            bounds.append((low, high))
        complete_bounds.append((target, tuple(bounds)))

    records = collect(complete_bounds, radius=radius_upper)
    if len(records) < max_neighbors:
        raise RepresentationError("complete periodic enumeration returned too few neighbours")
    boundary_norm = records[max_neighbors - 1][1]
    return tuple(row for row in records if row[1] <= boundary_norm + tie_tolerance)


def _local_signature(
    crystal: Crystal,
    center: Site,
    *,
    mode: str,
    initial_shell: int,
    round_digits: int,
    max_neighbors: int,
    max_enumerated_images: int,
):
    neighbours = _finite_neighbor_records(
        crystal,
        center,
        initial_shell=initial_shell,
        round_digits=round_digits,
        max_neighbors=max_neighbors,
        max_enumerated_images=max_enumerated_images,
    )
    radial = tuple(sorted((species, round(norm, round_digits)) for species, norm, _ in neighbours))
    if mode == "radial":
        return center.species, radial
    if mode not in {"unsigned", "signed"}:
        raise ValueError("signature mode must be radial, unsigned, or signed")

    triple_features = []
    for triple in combinations(neighbours, 3):
        keyed = [((species, round(norm, round_digits)), vector) for species, norm, vector in triple]
        order_keys = [key for key, _ in keyed]
        if len(set(order_keys)) < 3:
            # Both multibody variants use the same canonically orderable
            # triples.  This keeps the strong baseline and signed witness
            # identical except for abs(volume) versus signed volume.
            continue
        ordered = sorted(keyed, key=lambda row: row[0])
        volume = determinant(tuple(vector for _, vector in ordered))
        if mode == "unsigned":
            volume = abs(volume)
        triple_features.append(
            (
                tuple(key for key, _ in ordered),
                round(volume, round_digits),
            )
        )
    return center.species, radial, tuple(sorted(triple_features))


def periodic_signature_distribution(
    crystal: Crystal,
    *,
    mode: str,
    initial_shell: int = 1,
    round_digits: int = 8,
    max_neighbors: int = 12,
    max_enumerated_images: int = 1_000_000,
    determinant_floor: float = 1e-10,
) -> Dict[Tuple, float]:
    validate_crystal(crystal, determinant_floor=determinant_floor)
    counts = Counter(
        _local_signature(
            crystal,
            site,
            mode=mode,
            initial_shell=initial_shell,
            round_digits=round_digits,
            max_neighbors=max_neighbors,
            max_enumerated_images=max_enumerated_images,
        )
        for site in crystal.sites
    )
    total = float(len(crystal.sites))
    return {signature: count / total for signature, count in counts.items()}


def generic_invariant_distance(
    left: Crystal,
    right: Crystal,
    *,
    initial_shell: int = 1,
    round_digits: int = 8,
    max_neighbors: int = 12,
    max_enumerated_images: int = 1_000_000,
    determinant_floor: float = 1e-10,
) -> float:
    return total_variation(
        periodic_signature_distribution(
            left,
            mode="radial",
            initial_shell=initial_shell,
            round_digits=round_digits,
            max_neighbors=max_neighbors,
            max_enumerated_images=max_enumerated_images,
            determinant_floor=determinant_floor,
        ),
        periodic_signature_distribution(
            right,
            mode="radial",
            initial_shell=initial_shell,
            round_digits=round_digits,
            max_neighbors=max_neighbors,
            max_enumerated_images=max_enumerated_images,
            determinant_floor=determinant_floor,
        ),
    )


def generic_multibody_distance(
    left: Crystal,
    right: Crystal,
    *,
    initial_shell: int = 1,
    round_digits: int = 8,
    max_neighbors: int = 12,
    max_enumerated_images: int = 1_000_000,
    determinant_floor: float = 1e-10,
) -> float:
    """Reflection-invariant baseline with radial and unsigned 3-body features."""
    kwargs = {
        "mode": "unsigned",
        "initial_shell": initial_shell,
        "round_digits": round_digits,
        "max_neighbors": max_neighbors,
        "max_enumerated_images": max_enumerated_images,
        "determinant_floor": determinant_floor,
    }
    return total_variation(
        periodic_signature_distribution(left, **kwargs),
        periodic_signature_distribution(right, **kwargs),
    )


def quotient_aware_distance(
    left: Crystal,
    right: Crystal,
    *,
    initial_shell: int = 1,
    round_digits: int = 8,
    max_neighbors: int = 12,
    max_enumerated_images: int = 1_000_000,
    determinant_floor: float = 1e-10,
) -> float:
    """TV between finite proper-isometry-aware periodic signatures.

    The name records the intended invariances.  This remains a pseudometric
    built from finite local witnesses and is not claimed to be characteristic.
    """
    return total_variation(
        periodic_signature_distribution(
            left,
            mode="signed",
            initial_shell=initial_shell,
            round_digits=round_digits,
            max_neighbors=max_neighbors,
            max_enumerated_images=max_enumerated_images,
            determinant_floor=determinant_floor,
        ),
        periodic_signature_distribution(
            right,
            mode="signed",
            initial_shell=initial_shell,
            round_digits=round_digits,
            max_neighbors=max_neighbors,
            max_enumerated_images=max_enumerated_images,
            determinant_floor=determinant_floor,
        ),
    )


def random_chiral_crystal(
    rng: random.Random,
    *,
    boundary_case: bool = False,
    species_pattern: Sequence[str] = ("Li", "Na", "O", "F"),
) -> Crystal:
    if len(species_pattern) != 4 or any(not species for species in species_pattern):
        raise ValueError("species_pattern must contain four non-empty labels")
    a, b, c = (rng.uniform(3.7, 5.2), rng.uniform(4.1, 5.7), rng.uniform(4.8, 6.4))
    lattice = (
        (a, rng.uniform(0.05, 0.25), rng.uniform(0.02, 0.16)),
        (rng.uniform(0.08, 0.28), b, rng.uniform(0.04, 0.20)),
        (rng.uniform(0.05, 0.24), rng.uniform(0.12, 0.32), c),
    )
    center = (0.985, 0.015, 0.975) if boundary_case else tuple(rng.uniform(0.15, 0.55) for _ in range(3))
    base_offsets = ((0.17, 0.07, 0.11), (0.06, 0.24, 0.13), (0.12, 0.09, 0.29))
    coords = [center]
    for offset in base_offsets:
        coords.append(
            tuple(_wrap(center[i] + offset[i] + rng.uniform(-0.015, 0.015)) for i in range(3))
        )
    crystal = Crystal(
        lattice=lattice,
        sites=tuple(
            Site(species, frac)
            for species, frac in zip(species_pattern, coords)
        ),
    )
    validate_crystal(crystal)
    return crystal
