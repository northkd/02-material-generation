# Divergent idea-generation bundle

## Task

Generate research-algorithm candidates for conditional generation of disordered inorganic materials. This is a divergent generation pass only: do not rank candidates and do not declare any idea novel, publishable, or best.

Return one JSON object only:

```json
{
  "shard_id": "external_brainstorm",
  "candidates": [
    {
      "summary": "algorithm and representation",
      "hypothesis": "falsifiable claim",
      "mve": "minimum viable experiment",
      "contribution_type": "what changes technically",
      "closest_prior": "closest paper(s) and exact distinction to test",
      "risk": "main scientific or engineering failure mode",
      "effort": "low|medium|medium-high|high",
      "dedup_key": "lower_snake_case"
    }
  ]
}
```

Produce 6–10 candidates across genuinely different mechanism families. Avoid minor variations of the same architecture.

## Research boundary

- Domain: inorganic structures containing at least one of Li, Na, or K. Do not restrict the material class to solid electrolytes.
- Primary interest: disordered materials, but the pipeline is not yet fixed. Candidate scopes may include substitutional disorder, vacancies, positional disorder, amorphous structures, interfaces, or a principled subset.
- Goal: a conditional material generator. Users may provide any subset of structural/chemical conditions such as allowed elements, composition or ratios, bond-length distributions, bond-angle distributions, coordination environments, local motifs, site occupancy, vacancies, radial-distribution functions, short-range order, or symmetry.
- Do not optimize or condition on ionic conductivity. Conductivity labels are sparse and not assumed available.
- No property-label fine-tuning is available. Structural conditions may be deterministically extracted from structures and used for self-supervised conditional training.
- Do not rely on a universal interatomic potential as the training target or final authority. Potentials may be optional downstream checks only.
- The intended scientific object is a distribution of structures compatible with supplied conditions, not a single post-processed structure. Condition satisfaction, validity, and diversity must all be auditable.

## Evidence from the local paper set and verified primary records

1. CDVAE, DiffCSP, FlowMM, and MatterGen model ordered crystals mainly through atom types, periodic coordinates, and lattices. MatterGen adds property adapters through labeled fine-tuning, which is unavailable here. MatterGen: arXiv:2312.03687.
2. Dismai-Bench evaluates 256–264 atom alloys, interfaces, and amorphous silicon and reports that graph models are more expressive than coordinate U-Nets for these complex systems. It also exposes the gap between small-cell generation and explicit large disordered structures. arXiv:2404.06734; DOI:10.1039/D4DD00100A.
3. Dis-GEN represents substitutional disorder and vacancies in symmetry-consistent average crystallographic structures with partial occupancies. It does not by itself identify a thermodynamic or microstructural ensemble of explicit supercell configurations. arXiv:2507.18275.
4. DMFlow jointly represents ordered, substitutionally disordered, and positionally disordered average structures using simplex-valued species and disorder weights, then uses a two-stage discretization into multi-hot assignments. It does not directly generate an explicit correlated supercell ensemble. arXiv:2602.04734.
5. ICSD analyses report that disorder is common in experimental inorganic crystal records and distinguish substitutional, positional, and vacancy disorder. “Classification and statistical analysis of structural disorder in crystalline materials,” J. Appl. Cryst. (2025), and “Learning Crystallographic Disorder,” DOI:10.1002/adma.202514226.
6. WyFormer/CrystalFormer compress ordered crystals with space group and Wyckoff tokens. DynaCrys allows the space group to co-evolve with Wyckoff occupations/elements using group–subgroup transitions, but still generates ordered protostructures followed by geometry. DynaCrys: arXiv:2608.07401.
7. Special quasirandom structures approximate selected correlation functions of random alloys, but finite periodic cells can have systematic long-range correlation errors, especially in heterovalent ionic systems. Seko and Tanaka, “Special quasirandom structure in heterovalent ionic systems.”
8. Bayesian Flow Networks and Dirichlet Flow Matching provide continuous probability/simplex processes for discrete variables. DMFlow already uses a Riemannian simplex construction, so merely replacing its flow family is not a sufficient contribution.
9. Current conditional crystal work mostly conditions on composition, pressure, symmetry, or labeled properties. A search found no verified paper that implements one unified, arbitrary-subset interface for structure-derived distributional conditions such as bond lengths, angles, coordination, RDF, and SRO in disordered inorganic generation.

## Open technical gaps to target

- Average partial occupancy is a marginal description; many non-isomorphic explicit configurations share it. A model must avoid silently treating the average CIF as the unique microstate.
- Structural conditions are heterogeneous: exact discrete constraints, bounded scalars, histograms, and correlation functions. Their joint feasibility is not guaranteed.
- Post-hoc thresholding, deletion, or projection can change the generated probability distribution and destroy condition diversity.
- Large disordered supercells require scaling beyond the small-cell regime, while heterovalent ionic systems can retain long-range correlations.
- Low-order conditions are underdetermined. Evaluation must test coverage inside the condition-equivalence class, not only condition error.
- Neighbor-based quantities depend on the chosen neighbor definition and tolerance.
- Experimental average structures rarely provide paired ground-truth microstate ensembles.

## Candidate quality requirements

For every candidate, specify the generated random object, its state space, how arbitrary condition subsets enter training and sampling, which constraints are exact versus soft, how diversity is retained, and the smallest experiment that could falsify the core claim. Explicitly separate a new scientific mechanism from an engineering combination of existing modules.
