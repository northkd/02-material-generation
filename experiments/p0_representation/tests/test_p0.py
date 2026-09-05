import json
import math
import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from p0metrics import (
    Crystal,
    RepresentationError,
    Site,
    four_state_case,
    generic_invariant_distance,
    generic_multibody_distance,
    joint_distribution,
    jensen_shannon_divergence,
    marginal_distribution,
    mirror_x_positive_cell,
    origin_shift,
    periodic_signature_distribution,
    permute_sites,
    proper_rotation,
    quotient_aware_distance,
    random_chiral_crystal,
    raw_vector_distance,
    supercell_diagonal,
    supercell_general,
    total_variation,
    transform_basis,
    validate_crystal,
)


CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
TOL = CONFIG["distance_tolerance"]


def base_chiral_crystal():
    return Crystal(
        lattice=(
            (4.1, 0.2, 0.1),
            (0.3, 5.0, 0.2),
            (0.4, 0.6, 6.2),
        ),
        sites=(
            Site("Li", (0.08, 0.12, 0.15)),
            Site("Na", (0.31, 0.24, 0.29)),
            Site("O", (0.18, 0.48, 0.37)),
            Site("F", (0.42, 0.33, 0.61)),
        ),
    )


class FourStateCounterexampleTests(unittest.TestCase):
    def test_single_field_marginals_miss_disjoint_joint_support(self):
        direct, staged, validity = four_state_case()
        self.assertEqual(
            marginal_distribution(direct, field="prototype"),
            marginal_distribution(staged, field="prototype"),
        )
        self.assertEqual(
            marginal_distribution(direct, field="environment"),
            marginal_distribution(staged, field="environment"),
        )
        self.assertEqual(total_variation(direct, staged), 1.0)
        self.assertAlmostEqual(
            jensen_shannon_divergence(direct, staged), math.log(2.0), places=14
        )
        self.assertEqual(validity["direct"], 1.0)
        self.assertEqual(validity["staged"], 0.0)

    def test_joint_feature_detects_what_marginals_hide(self):
        direct, staged, _ = four_state_case()
        self.assertEqual(
            total_variation(
                marginal_distribution(direct, "prototype"),
                marginal_distribution(staged, "prototype"),
            ),
            0.0,
        )
        self.assertEqual(
            total_variation(joint_distribution(direct), joint_distribution(staged)),
            1.0,
        )


class RepresentationValidationTests(unittest.TestCase):
    def test_scheme_a_accepts_ordered_one_hot_crystal(self):
        validate_crystal(base_chiral_crystal())

    def test_rejects_split_occupancy(self):
        crystal = Crystal(
            lattice=base_chiral_crystal().lattice,
            sites=(Site("Li", (0.1, 0.2, 0.3), occupancy=0.5),),
        )
        with self.assertRaisesRegex(RepresentationError, "one-hot"):
            validate_crystal(crystal)

    def test_rejects_entirely_empty_site(self):
        crystal = Crystal(
            lattice=base_chiral_crystal().lattice,
            sites=(Site("Li", (0.1, 0.2, 0.3), occupancy=0.0),),
        )
        with self.assertRaisesRegex(RepresentationError, "one-hot"):
            validate_crystal(crystal)

    def test_rejects_vacancy_label(self):
        crystal = Crystal(
            lattice=base_chiral_crystal().lattice,
            sites=(Site("vacancy", (0.1, 0.2, 0.3)),),
        )
        with self.assertRaisesRegex(RepresentationError, "vacancy"):
            validate_crystal(crystal)

    def test_rejects_duplicate_coincident_records(self):
        crystal = Crystal(
            lattice=base_chiral_crystal().lattice,
            sites=(Site("Li", (0.1, 0.2, 0.3)), Site("Na", (1.1, 0.2, 0.3))),
        )
        with self.assertRaisesRegex(RepresentationError, "duplicate"):
            validate_crystal(crystal)

    def test_rejects_singular_and_left_handed_lattice(self):
        singular = Crystal(
            lattice=((1.0, 0.0, 0.0), (2.0, 0.0, 0.0), (0.0, 0.0, 1.0)),
            sites=(Site("Li", (0.1, 0.2, 0.3)),),
        )
        left_handed = Crystal(
            lattice=((-1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)),
            sites=(Site("Li", (0.1, 0.2, 0.3)),),
        )
        with self.assertRaisesRegex(RepresentationError, "GL\+"):
            validate_crystal(singular)
        with self.assertRaisesRegex(RepresentationError, "GL\+"):
            validate_crystal(left_handed)

    def test_rejects_det_one_shear_as_a_rotation(self):
        shear = ((1.0, 1.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
        with self.assertRaisesRegex(ValueError, "orthogonal"):
            proper_rotation(base_chiral_crystal(), shear)


class FixedMetricFixtureTests(unittest.TestCase):
    def test_multibody_baseline_differs_from_signed_witness_only_by_volume_sign(self):
        base = base_chiral_crystal()
        unsigned = periodic_signature_distribution(base, mode="unsigned")
        signed = periodic_signature_distribution(base, mode="signed")

        def remove_volume_sign(distribution):
            normalized = {}
            for (center, radial, triples), weight in distribution.items():
                key = (
                    center,
                    radial,
                    tuple(sorted((labels, abs(volume)) for labels, volume in triples)),
                )
                normalized[key] = normalized.get(key, 0.0) + weight
            return normalized

        self.assertEqual(remove_volume_sign(unsigned), remove_volume_sign(signed))

    def test_legal_equivalences_are_zero_for_invariant_metrics(self):
        base = base_chiral_crystal()
        rotation = (
            (0.8660254037844386, -0.5, 0.0),
            (0.5, 0.8660254037844386, 0.0),
            (0.0, 0.0, 1.0),
        )
        legal = {
            "origin": origin_shift(base, (0.93, -0.21, 0.47)),
            "permutation": permute_sites(base, (2, 0, 3, 1)),
            "proper_rotation": proper_rotation(base, rotation),
            "primitive_basis": transform_basis(
                base, ((0, 1, 0), (-1, 0, 0), (0, 0, 1))
            ),
            "conventional": supercell_diagonal(base, (2, 1, 1)),
            "supercell": supercell_diagonal(base, (2, 2, 1)),
        }
        for name, transformed in legal.items():
            with self.subTest(name=name, metric="generic"):
                self.assertLessEqual(generic_invariant_distance(base, transformed), TOL)
            with self.subTest(name=name, metric="quotient"):
                self.assertLessEqual(quotient_aware_distance(base, transformed), TOL)

    def test_strong_unimodular_basis_changes_are_zero(self):
        base = base_chiral_crystal()
        transforms = (
            ((1, 2, 0), (0, 1, 0), (0, 0, 1)),
            ((1, 20, -5), (0, 1, 0), (0, 0, 1)),
            ((2, 1, 0), (1, 1, 0), (0, 0, 1)),
            ((1, 2, -1), (0, 1, 3), (0, 0, 1)),
        )
        for transform in transforms:
            changed = transform_basis(base, transform)
            with self.subTest(transform=transform, metric="generic_radial"):
                self.assertLessEqual(generic_invariant_distance(base, changed), TOL)
            with self.subTest(transform=transform, metric="generic_multibody"):
                self.assertLessEqual(generic_multibody_distance(base, changed), TOL)
            with self.subTest(transform=transform, metric="quotient"):
                self.assertLessEqual(quotient_aware_distance(base, changed), TOL)

    def test_nondiagonal_general_supercells_are_zero(self):
        base = base_chiral_crystal()
        transforms = (
            ((2, 1, 0), (0, 1, 0), (0, 0, 1)),
            ((1, 1, 0), (0, 2, 1), (0, 0, 1)),
            ((1, 1, 0), (0, 1, 0), (0, 0, 3)),
        )
        for transform in transforms:
            changed = supercell_general(base, transform)
            with self.subTest(transform=transform, metric="generic_radial"):
                self.assertLessEqual(generic_invariant_distance(base, changed), TOL)
            with self.subTest(transform=transform, metric="generic_multibody"):
                self.assertLessEqual(generic_multibody_distance(base, changed), TOL)
            with self.subTest(transform=transform, metric="quotient"):
                self.assertLessEqual(quotient_aware_distance(base, changed), TOL)

    def test_raw_vector_is_not_a_physical_equivalence_metric(self):
        base = base_chiral_crystal()
        self.assertGreater(raw_vector_distance(base, origin_shift(base, (0.2, 0.3, 0.4))), TOL)
        self.assertGreater(raw_vector_distance(base, permute_sites(base, (3, 2, 1, 0))), TOL)

    def test_raw_vector_distance_is_finite_for_different_cell_sizes(self):
        base = base_chiral_crystal()
        distance = raw_vector_distance(base, supercell_diagonal(base, (2, 1, 1)))
        self.assertTrue(math.isfinite(distance))
        self.assertGreater(distance, TOL)

    def test_generic_radial_witness_is_mirror_blind_but_oriented_witness_is_not(self):
        base = base_chiral_crystal()
        mirrored = mirror_x_positive_cell(base)
        self.assertLessEqual(generic_invariant_distance(base, mirrored), TOL)
        self.assertLessEqual(generic_multibody_distance(base, mirrored), TOL)
        self.assertGreater(quotient_aware_distance(base, mirrored), 0.5)

    def test_nearest_neighbor_ties_do_not_depend_on_site_order(self):
        tied = Crystal(
            lattice=((4.0, 0.0, 0.0), (0.0, 4.0, 0.0), (0.0, 0.0, 4.0)),
            sites=(
                Site("Li", (0.0, 0.0, 0.0)),
                Site("Na", (0.5, 0.0, 0.0)),
                Site("O", (0.0, 0.5, 0.0)),
                Site("F", (0.0, 0.0, 0.5)),
            ),
        )
        permuted = permute_sites(tied, (3, 1, 0, 2))
        self.assertLessEqual(generic_invariant_distance(tied, permuted), TOL)
        self.assertLessEqual(quotient_aware_distance(tied, permuted), TOL)

    def test_enumeration_budget_fails_loudly_instead_of_returning_a_distance(self):
        with self.assertRaisesRegex(RepresentationError, "image budget"):
            generic_invariant_distance(
                base_chiral_crystal(),
                base_chiral_crystal(),
                max_enumerated_images=12,
            )

    def test_monoatomic_lattice_scale_is_not_collapsed(self):
        small = Crystal(
            lattice=((3.0, 0.0, 0.0), (0.0, 3.0, 0.0), (0.0, 0.0, 3.0)),
            sites=(Site("Li", (0.0, 0.0, 0.0)),),
        )
        large = Crystal(
            lattice=((4.0, 0.0, 0.0), (0.0, 4.0, 0.0), (0.0, 0.0, 4.0)),
            sites=(Site("Li", (0.0, 0.0, 0.0)),),
        )
        self.assertGreater(generic_invariant_distance(small, large), 0.5)
        self.assertGreater(quotient_aware_distance(small, large), 0.5)

    def test_repeated_species_chiral_fixture_keeps_orientation_signal(self):
        base = Crystal(
            lattice=base_chiral_crystal().lattice,
            sites=(
                Site("Li", (0.08, 0.12, 0.15)),
                Site("Co", (0.31, 0.24, 0.29)),
                Site("O", (0.18, 0.48, 0.37)),
                Site("O", (0.42, 0.33, 0.61)),
            ),
        )
        mirrored = mirror_x_positive_cell(base)
        self.assertLessEqual(generic_invariant_distance(base, mirrored), TOL)
        self.assertGreater(quotient_aware_distance(base, mirrored), 0.5)


class SmallRandomPropertyTests(unittest.TestCase):
    def test_seeded_random_legal_transforms(self):
        rng = random.Random(CONFIG["random_seed"])
        rotation = ((0.0, -1.0, 0.0), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0))
        for case_id in range(12):
            base = random_chiral_crystal(rng, boundary_case=(case_id % 4 == 0))
            transforms = (
                origin_shift(base, tuple(rng.uniform(-2.0, 2.0) for _ in range(3))),
                permute_sites(base, tuple(rng.sample(range(4), 4))),
                proper_rotation(base, rotation),
                transform_basis(base, ((0, 1, 0), (-1, 0, 0), (0, 0, 1))),
                supercell_diagonal(base, (2, 1, 1)),
            )
            transformed = transforms[case_id % len(transforms)]
            self.assertLessEqual(generic_invariant_distance(base, transformed), TOL)
            self.assertLessEqual(quotient_aware_distance(base, transformed), TOL)

    def test_random_generator_can_exercise_repeated_species(self):
        rng = random.Random(CONFIG["random_seed"])
        patterns = (
            ("Li", "Na", "O", "F"),
            ("Li", "Co", "O", "O"),
            ("Li", "Li", "O", "O"),
            ("Li", "Li", "Li", "Li"),
        )
        for pattern in patterns:
            crystal = random_chiral_crystal(rng, species_pattern=pattern)
            self.assertEqual(tuple(site.species for site in crystal.sites), pattern)


if __name__ == "__main__":
    unittest.main()
