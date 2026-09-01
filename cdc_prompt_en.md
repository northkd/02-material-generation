# Research Prompt for Joint Completion of Li/Na/K-Containing Inorganic Materials Across the Ordered–Disordered Continuum

## Usage Note

This prompt organizes a rigorous research search for a paper-level algorithm design. The root agent maintains the problem boundary, coordinates independent research agents, verifies literature, synthesizes candidate routes, and runs adversarial audits. Research agents may search the literature, propose representations and models, construct counterexamples, or design evaluation protocols, but they must not treat unverified search output as fact.

Before beginning, read the user-provided papers, survey notes, and dataset descriptions in the workspace. They are important inputs, but they are neither complete nor automatically correct evidence. Unless the user requests otherwise, the deliverable is a complete algorithm proposal suitable for launching a paper and its experiments—not code, completed experiments, or already-established performance numbers.

## 1. Current Task Statement

Design a defensibly novel, paper-level conditional generative algorithm for inorganic material candidates across the ordered–disordered continuum. Every generated candidate must contain at least one of Li, Na, or K, but the domain is not restricted to solid electrolytes; it may include electrodes, ion-storage materials, mixed conductors, metastable phases, and other alkali-containing inorganic systems. Disorder is a representation selected when required by the observations or by the generated state, not a mandatory property of every output.

The central capability is **joint completion from an arbitrary observed subset**, implemented through explicit observed-field masking and missing-field generation: for each request, the user may provide any known material fields together with element-set constraints; the algorithm must lock those observations and jointly generate the missing composition, occupancy, crystallographic, geometric, and disorder fields while preserving conditional diversity. Thus, a known composition may condition structure generation, whereas an absent composition must be generated jointly with structure. Conditions may include formulas, element ratios, bond lengths, bond angles, coordination, site occupancy, vacancies, split positions, radial distribution functions (RDFs), many-body correlations, and short-range order (SRO).

Every individual candidate must have explicit integer element counts and a structure representation appropriate to its ordered or disordered state. The first-version task does not predict products from synthesis recipes, experimental solid-solution ranges, ionic conductivity, or thermodynamic stability.

The final proposal must make an explicit algorithmic contribution beyond existing material-generation and disorder-modeling work. “Use diffusion,” “add conditioning to DMFlow,” “filter samples after generation,” or a direct assembly of known modules is not a complete solution.

## 2. What Counts as a Complete Solution

A complete solution must provide one primary proposal that survives literature verification and adversarial review. If substantial mechanism-specific risk remains, it must also provide a mechanistically different fallback. At minimum, the primary proposal must contain:

- precise definitions of the per-request element constraints, observed-field mask, missing fields, candidate outputs, target conditional distribution, and supported ordered–disordered scope;
- a complete mathematical representation of atoms, cells, periodic boundaries, and the semantics of partial occupancy or explicit configurations;
- treatment of translation, rotation, atom permutation, periodicity, and, when applicable, space-group or Wyckoff symmetry;
- condition and mask encoding, the joint generative process, training objectives, loss functions, and sampling or inference algorithms;
- hard-constraint enforcement, intermediate feasibility checks, backtracking or resampling, and calibrated failure behavior;
- data sources, automatic condition extraction, cleaning, split construction, and leakage controls;
- baselines, metrics, ablations, complexity, compute requirements, failure modes, and limitations;
- falsifiable contribution hypotheses rather than claims of success in advance.

The proposal must be detailed enough for another research group to implement and evaluate fairly. Diffusion, flow matching, Bayesian flow, autoregressive models, graph models, energy-based models, hierarchical models, or new mechanisms are all eligible, but the chosen mechanism must be justified for the representation and condition interface. A concept diagram, model name, or vague module list is not complete.

## 3. Scientific Scope and Condition Interface

Represent the complete material state as

\[
Z=(E,k,P,O,L,R,X,D),
\]

where $E$ is the complete element set; $k$ gives the integer count of each element (or the corresponding integer formula coefficients); $P$ denotes a parent phase, prototype, space group, or Wyckoff information; $O$ denotes site occupancies, vacancies, and antisites; $L$ is the lattice; $R$ contains atomic coordinates or positional distributions; $X$ is an explicit atomistic configuration; and $D$ contains structural descriptors such as bond lengths, bond angles, coordination, RDFs, and SRO. For an arbitrary observed subset $Z_{\mathrm{obs}}$, the target interface is

\[
p_\theta\!\left(Z_{\mathrm{miss}}\mid Z_{\mathrm{obs}},M,C_{\mathrm{element}}\right),
\]

where the observed-field mask $M$ distinguishes locked values from missing values, and $C_{\mathrm{element}}$ is an element constraint rather than a complete composition. No material field is permanently designated as input or output.

The element constraint has three sets supplied independently on each request:

- `required_elements`: every candidate in this request must contain every listed element;
- `allowed_elements`: the elements from which the model may add species beyond the required set; if omitted, use the safety- and task-filtered training vocabulary;
- `forbidden_elements`: elements that the model must never add.

For example, the following is one request, not a project-wide definition:

```text
required_elements = {Na, O, F}
allowed_elements = unspecified
forbidden_elements = unspecified
composition = missing
coordination = optional
bond_length = optional
```

Every returned candidate for this example must contain Na, O, and F, but it may contain additional model-selected elements consistent with the other constraints. A later request may use a completely different required set. Independently of the per-request set, the project-level scope requires

\[
E\cap\{\mathrm{Li},\mathrm{Na},\mathrm{K}\}\neq\varnothing.
\]

If the request does not require an alkali element, the model must add at least one of Li, Na, or K unless the allowed/forbidden constraints make the request infeasible, in which case it must report the conflict rather than silently relax a condition.

Composition, formula, and occupancy have dual roles. When observed, they are locked conditions; when absent, they are generated variables; and when only approximate knowledge is available, ranges may be optional constraints rather than the default entry point. Each concrete candidate must nevertheless specify exact integer counts $k$. A collection of samples represents a model-supported candidate distribution over formulas, ratios, occupancies, and structures—not an experimental solid-solution range, phase diagram, or synthesizability distribution.

The research scope otherwise follows a capability-first, pipeline-open principle:

- chemical fields may include complete or partial element information, formulas, element fractions, oxidation states, or charge-balance constraints;
- structural fields may include cells, density, space group, Wyckoff/site information, bond lengths or distributions, bond angles or distributions, coordination numbers, coordination polyhedra, and local motifs;
- disorder fields may include partial occupancy, vacancy concentration, antisites, split positions, compositional disorder, positional disorder, RDFs, many-body correlations, SRO parameters, or structure factors;
- experimental PXRD, total-scattering PDFs, XANES, or related measurements, if added later, must form a separate observation channel $Q$ with instrument, noise, and forward-operator metadata; an experimental PDF must not be conflated with a geometric RDF computed directly from a candidate. The first version may explicitly exclude $Q$, in which case observation-conditioned methods remain adjacent literature rather than mandatory experimental tasks;
- one macroscopic condition generally admits multiple microscopic configurations, so the algorithm must model a conditional distribution rather than emit a unique structure;
- an ordered structure may be a valid final output; average disordered structures and explicit configuration ensembles should be generated only when the state or requested conditions require them;
- average-disordered-cell to explicit-supercell generation is an important candidate operation, not a mandatory two-stage pipeline; direct explicit generation, average-structure generation, local-motif assembly, and unified generation remain eligible;
- crystalline disorder, positional disorder, interfaces, and amorphous structures may be treated jointly or separated with a clear justification; the first version need not cover every disorder class simultaneously.

**Experimentally addressable macrostates and explicit microscopic realizations.** A generated explicit-supercell microstate must not be interpreted as a synthesis target that an experiment must reproduce site by site. Experiments generally control a nominal recipe and processing window and observe phases, realized within-phase compositions, average occupancies, local correlations, and spectroscopic signals; one macrostate may correspond to multiple microstates that cannot be controlled site by site or distinguished experimentally. Write a macrostate and its computational realizations as

\[
A=(E,k,P,\bar O,L,D,Q,U),\qquad
\widehat{\Pi}_A=\{(X^{(m)},w_m)\}_{m=1}^{M},
\]

where $\bar O$ denotes average occupancy and defect statistics, $Q$ is an optional experimental observation, $U$ is optional processing/history context, and $X^{(m)}$ is a finite-supercell realization with integer counts. Provide $w_m$ only when a defensible target measure exists, and state whether it is a data-generative-distribution weight, a Boltzmann weight, or an experimental-observation-posterior weight. Without a target measure or defensible weights, the output must be called a `representative configuration set`, not an equilibrium ensemble or a true finite-temperature distribution. A distribution that depends on $U$ may be learned only from reliable paired process–structure data; otherwise, $U$ is limited to provenance, stratified evaluation, and sensitivity analysis and cannot support prediction of final phases or synthesis success probabilities.

This prompt prescribes the joint-completion interface but not the model family, cell representation, disorder representation, internal hierarchical sampling order, output granularity, or a one-stage versus two-stage implementation. A hierarchical implementation may generate extra elements and counts, then symmetry/site variables, occupancies or configurations, and finally lattice and coordinates, provided that later structural conditions can influence earlier choices through backtracking or resampling. Each proposal must state exactly what it supports, what it excludes, and where its extension boundary lies.

## 4. Condition Semantics and Dataset Construction

Every field that can be observed or generated must have a reproducible mathematical definition, units where applicable, scale, extraction algorithm, missingness convention, and independent verifier. Prefer automatic, deterministic extraction of field values from known structures, avoiding dependence on expensive or scarce manual property labels. At minimum, address the following:

Record four distinct levels: the nominal recipe composition $c^{\mathrm{nom}}$, the characterized realized within-phase composition $c^{\mathrm{phase}}$, the crystallographic average occupancy $\bar O$, and an explicit microstate $X$ containing integer atoms and vacancies. A decimal formula may denote a macroscopic average ratio or refined occupancy; it does not imply that a finite computational supercell may contain fractional atoms, and every explicit realization must still have integer counts. Mixing multiple ordered precursors may form a single-phase solid solution or may remain multiphase; a multiphase mixture is not atomic-scale disorder on one common lattice.

1. **Element constraints and integer composition.** Define the set logic for required, allowed, and forbidden elements; enforce the project-level Li/Na/K scope; specify formula normalization, cell-size conventions, integer-count validity, oxidation-state uncertainty, and charge-balance checks. Do not confuse an element-set constraint with a complete formula.
2. **Neighbors and bonds.** Define neighbors under periodic boundaries—for example by a radial cutoff, element-pair cutoffs, Voronoi construction, bond valence, or a documented combination. Record all hyperparameters and evaluate sensitivity to definition and cutoff perturbations.
3. **Bond lengths, bond angles, and coordination.** State whether a condition is an exact scalar, interval, histogram, kernel density, set, or distribution. Define centers, element pairs/triples, normalization, and tolerances. Coordination numbers and polyhedra must use the same auditable neighbor semantics.
4. **Partial occupancy and explicit configurations.** Distinguish fractional occupancy on average crystallographic sites from discrete atoms or vacancies in explicit supercells. If both occur, define marginalization, consistency mappings, supercell size, exact candidate counts, and any tolerance used only for comparing statistics. Never assume that average occupancies uniquely determine local configurations. A partial-occupancy CIF constrains marginal occupancies or an average structure; it is not a ground-truth label for one unique explicit microstate. Do not treat arbitrary supercell expansions as independent replicated ground truths. When an average disordered structure does not determine a unique local state, output a set of explicit microscopic configurations rather than a single arbitrary realization.
5. **RDFs, many-body correlations, and SRO.** Specify bins, cutoffs, smoothing, species resolution, normalization, and finite-size corrections. For Warren–Cowley parameters, structure factors, or other statistics, provide exact formulas and domains of validity.
   If the algorithm supports experimental observations $Q$, also evaluate consistency under an independent forward calculator, sensitivity to instrument/noise perturbations, and simulation-to-experiment splits. Geometric RDF condition satisfaction cannot substitute for experimental PDF/PXRD consistency.
6. **Static, dynamic, and processing contexts.** Distinguish spatially static occupational disorder, time-dependent dynamic/orientational disorder, quench-frozen metastable disorder, and apparent partial occupancy caused by insufficient experimental resolution; one static supercell does not automatically represent a dynamic process. Define a presence mask and confidence for temperature, time, cooling rate, atmosphere, pressure, milling, and other $U$ metadata. Missing processing metadata must not be imputed as a certain value or treated as a failed-synthesis label.
7. **Observed masks, missingness, and conflicts.** Define an observed-field mask, confidence, and optional tolerance for every channel. Distinguish naturally missing data from randomized masking used to train arbitrary-subset completion. At inference time, detect conflicts among element sets, composition, cell, occupancy, and local-structure conditions. For infeasible input, report the conflict, request relaxation, or return a calibrated failure signal; do not silently ignore a condition or overwrite a locked field.
8. **Verification isolation.** An extractor may construct training labels, but final condition satisfaction must be recomputed by a frozen deterministic external evaluator. Do not use only the model's own condition-prediction head to evaluate the model.

The data design must explain how it handles partial occupancy in CIFs, duplicate sites, disorder annotations, unknown hydrogen, oxidation-state uncertainty, supercell expansion, duplicate structures, and missing process/measurement metadata. It must define a masking distribution that covers both known-composition-to-structure and required-elements-to-composition-plus-structure tasks without treating naturally absent annotations as negative values. Preserve traceability among the nominal recipe, realized within-phase composition, raw structure, normalized structure, extracted fields, sampled mask, and extractor version whenever possible. If a field cannot be obtained reliably from structure alone, label it as additional supervision rather than pretending it is already present in the dataset.

## 5. Literature and Novelty Boundary

Build a verifiable related-work map before selecting the primary route. At minimum, verify and compare CDVAE, DiffCSP, MatterGen, CrystaLLM, CrystalTextLLM, CrystalFormer, Matra-Genoa, Wyckoff Transformer, WyckoffAUGen, CHGGen, score-based crystal inpainting, XRDiff/PXRDGen, Dis-GEN, DMFlow, JANUS, Dismai-Bench, SQS/ZDD, fractional-occupancy-to-explicit-configuration workflows, and newer work found during the search. Existing evidence already establishes several direct boundaries: CrystalTextLLM supports text conditioning and partial-structure infilling; Wyckoff Transformer and WyckoffAUGen support MASK/known-prefix or composition-space infilling; MatterGen generates unknown stoichiometries and structures within a specified chemical system; CrystalFormer generates variable-length element–Wyckoff–coordinate–lattice sequences from a space group and possible-element list and performs structure-conditioned element substitution; and JANUS jointly samples variable composition, species/vacancies, displacements, and volume on a reference lattice under an energy function, with SRO steering. Therefore, masking, generation from an element set, structure-conditioned element changes, joint discrete–continuous disorder sampling, SRO-conditioned explicit ensembles, or structure generation with incomplete composition cannot by themselves be presumed novel. Do not infer identical tasks, representations, or conditioning mechanisms merely from similar terminology, and do not treat the assembly of more known capabilities behind one interface as an algorithmic contribution by itself.

The map must also cover inverse generation from structural observations. XRDiff recovers structures from PXRD plus either full stoichiometry or elemental constituents and the total unit-cell atom count; PXRDGen generates and refines crystals from PXRD; CbLDM generates nanostructures from a PDF; and score-based crystal inpainting reconstructs hydrogen positions in a known host. These tasks are not identical to arbitrary bond-length, coordination, or RDF conditioning, but they rule out novelty claims based solely on recovering structure from a structural descriptor and partial chemistry. For average fractional occupancy to explicit integer configurations, SOD, SQS/ZDD, enumeration tools, and the verified LLZO workflow are mandatory strong baselines.

CrystaLLM and CrystalTextLLM are distinct works: the former primarily provides autoregressive CIF generation in unconditional, composition, and composition-plus-space-group prefix settings, whereas the latter explicitly includes natural-language conditioning and partial-structure infilling. Do not merge their names or attribute one model's demonstrated capability to the other.

The literature map must also answer separately: why study and generate disorder when experiments cannot reproduce one exact microscopic disordered configuration? The verified boundary must cover at least the prevalence of disorder in experimental records and the simulation-to-experiment gap of ordered 0 K predictions; configurational entropy, finite temperature, kinetic freezing, and processing history; non-uniqueness of microstates under average crystallographic or local observations; and the tractability enabled by recent disorder datasets, representations, characterization, and large-supercell methods. Distinguish “disorder is common” from “disorder is universally beneficial”; the latter is false. Do not collapse framework substitution, mobile-ion/vacancy occupancy, SRO, displacement distributions, dynamic disorder, stacking faults, interfaces, or amorphous fraction into one generic “amount of disorder.” Verified evidence, counterexamples, and database-bias boundaries are documented in the [disorder-rationale literature audit](idea-stage/DISORDER_RATIONALE_LITERATURE_20260901_en.md).

Treat the proposed novelty boundary as provisional until this map is complete. In particular, test the combined claim of arbitrary-field joint completion, hard per-request element inclusion, joint composition/structure/disorder generation, and on-demand refinement along the ordered–disordered continuum. Do not rename a range-conditioned generator or a composition-then-structure pipeline and present it as that contribution.

Create a point-by-point difference matrix containing at least: paper and version, output representation, condition semantics, generative mechanism, symmetry/constraints, whether a reference lattice is required, whether a target energy/potential is required, whether known chemistry is a full formula, constituents, atom count, or element subset, whether topology and dimension are fixed or variable, whether the target measure is a data likelihood, Boltzmann distribution, SQS objective, or unweighted candidate set, whether the output is a single structure or weighted ensemble, training objective, data, supported disorder scope, evaluation, direct overlap with this task, key differences, and unresolved gaps. Strictly separate:

- claims explicitly made by the original authors;
- facts verified by the root agent from the paper, supplement, official metadata, or code;
- inferences or hypotheses made by the present proposal.

Before the root agent reveals a favored route to most research agents, run one blind query-expansion audit in a fresh session. The following command is directly runnable:

```bash
agy --model gemini-3.7-flash-high --effort high --sandbox \
  --print-timeout 10m \
  --print='Act as an independent literature scout. Search for prior work on partial-composition crystal generation, crystal-structure infilling/inpainting/reconstruction, conditional generation of disordered inorganic materials, explicit disorder configurations, fractional occupancy to explicit configurations, fixed-composition symmetry-reduced enumeration, local-environment and coordination-motif conditioning, bond-length or bond-angle conditioning, PXRD/PDF-conditioned inverse generation, short-range-order generation, joint discrete-identity and continuous-coordinate sampling, and Li/Na/K-containing materials. Do not assume a favored algorithm. Return exact titles, authors, years, venues, DOI or arXiv identifiers when available, the precise overlap with this research task, and a verification-needed flag for every item. Separate direct competitors from neighboring methods. Do not claim that an item is verified merely because it appears in search results.'
```

Beyond the initial blind search, open a new `agy` session only when the primary-source-verified literature map exposes a specific search gap. Use an independent session each time, without `--continue` or `--conversation`. Translate the gap into neutral keywords and literature questions, then ask Gemini for candidate papers, identifiers, possible overlap, and a “verification needed” flag. Do not send the complete prompt or a complete algorithm proposal to Gemini, and do not ask Gemini to audit the prompt, score the algorithm proposal, or replace the root agent's novelty judgment.

Gemini/`agy` is limited to candidate-paper discovery, query expansion, and citation-chain leads—not accepted bibliographic evidence. The root agent must verify final references and make the novelty judgment from paper text, official arXiv metadata, Crossref/DOI records, or publisher pages. Unverified items must remain labeled “verification needed” and cannot support a novelty conclusion. If `agy` is unavailable, record the skipped search and its reason, then continue with local papers and other verifiable sources; do not stop the research.

## 6. Dynamic Multi-Agent Search

When the platform permits, the root agent should use multiple independent research agents dynamically, without fixed quota-style assignments. Allocate effort by approach family, evidence gap, and audit need, under the following rules:

- preserve genuine independence in the first round; do not reveal the current favorite to most agents, reducing premature convergence and suggestion effects;
- explore several materially different families in parallel, including but not limited to hierarchical average-to-explicit generation, direct large explicit-structure generation, local-motif or coordination-polyhedron assembly, space-group/Wyckoff/occupancy grammars, many-body-correlation/SRO/statistical-field generation, diffusion, flow matching, Bayesian flow, autoregressive and graph models, differentiable constraints/projection/correction/constrained sampling, and unified versus separate treatment of different disorder types;
- classify families by mathematical representation and generative mechanism, not model name or wording; if many agents converge on one family, redirect effort to weakly evidenced or unexplored families;
- require every agent to return concrete objects: equations, probabilistic factorizations, algorithm steps, data constructions, counterexamples, complexity derivations, executable metrics, or paper-level evidence. Reject reports containing only status, optimism, or claims that a missing step is easy;
- cross-pollinate only after independent routes have matured enough to reveal their real strengths and weaknesses. Record what genuinely new mechanism a combination adds beyond its parent routes;
- have the root agent repeatedly synthesize, challenge, redirect, and launch new rounds. Failure of initial routes is not a stopping condition.

If parallel agents are unavailable, execute the same roles sequentially while preserving independent records for distinct routes.

## 7. Approach Registry, Blocking, and Reopening

The root agent must maintain an explicit approach-family registry. Every route uses the following fields, with evidence linked to a paper, derivation, data check, or counterexample:

```text
representation | supported_ordering_regime | conditions | invariances |
generation_process | training_objective | data | novelty |
unresolved_gap | evidence | status
```

Status must be one of `active`, `promising`, `blocked`, `reopened`, or `rejected`:

- `active`: accumulating materially new evidence;
- `promising`: possessing a coherent mechanism whose major risks have decisive experiments or derivations;
- `blocked`: stuck on a missing definition, unavailable data, equivalent hard problem, or unresolved mechanism;
- `reopened`: revived by a materially new representation, constraint, objective, dataset construction, or theoretical argument;
- `rejected`: containing an irreparable contradiction, being fully subsumed by prior work, or having cost incompatible with the objective.

Block a route, rather than hiding the problem in wording, if any of the following occurs:

- it makes composition or occupancy a universally required input and therefore cannot complete requests in which either field is missing;
- it treats `required_elements`, `allowed_elements`, or `forbidden_elements` as soft preferences, or fixes the illustrative set `{Na, O, F}` at project level;
- it assumes average occupancies uniquely determine local explicit configurations;
- it omits definitions of neighbors, bonds, coordination, angles, or statistics;
- its projection or correction destroys the target conditional distribution, diversity, or exact stoichiometry;
- it requires labels generally absent from available datasets and lacks a credible construction plan;
- it uses the model's own output as the only condition-satisfaction verifier;
- it claims large-supercell scalability without a complexity derivation or measurement plan;
- it presents a generated candidate distribution as an experimental solid-solution range, synthesis outcome, or synthesizability probability;
- it merely combines known modules without a new problem decomposition, representation, objective, or inference mechanism;
- it only extends existing crystal infilling or masked generation to more fields without a new mechanism or decisive experiment against CrystaLLM, CrystalTextLLM, CrystalFormer, Wyckoff Transformer, WyckoffAUGen, and other closest precedents;
- it only adds possible/allowed-element logit masking, variable atom count, or structure-conditioned element substitution without exceeding the task and mechanism covered by MatterGen and CrystalFormer;
- it presents variable composition, masked discrete species, continuous displacement/cell channels, SRO guidance, or an explicit disorder ensemble as novel without a point-by-point comparison and common subtask against JANUS;
- it merely expands fractional occupancy into integer supercells or filters a configuration set without exceeding SOD, SQS/ZDD, enumeration, and verified partial-occupancy workflows;
- its key step is equivalent to the original task but is dismissed as “post-processing” or a “routine constraint.”

A blocked route may be reopened only after a materially new mechanism appears. Renaming the model, increasing network depth, changing loss weights, or repeating the same argument is insufficient.

## 8. Adversarial Audit

For every shortlisted proposal, assign reviewers who did not participate in its design. Reviewers must return concrete counterexamples, failure constructions, equation checks, complexity analyses, literature evidence, or executable metric definitions—not only subjective scores. At minimum, audit:

1. **Condition compatibility:** construct conflicts among required, allowed, and forbidden element sets, the project-level Li/Na/K scope, integer stoichiometry, cells, coordination, bond lengths, bond angles, occupancy, and SRO, then test how the algorithm detects and responds;
2. **Neighbor sensitivity:** perturb cutoffs, Voronoi tolerances, or thermal noise and quantify instability in condition labels and evaluation conclusions;
3. **Symmetry:** check consistency of probabilities or outputs under translation, rotation, periodic images, atom permutation, and any claimed crystallographic symmetry;
4. **Average–explicit consistency:** if both representations are used, verify that every explicit configuration has valid integer counts and that marginalizing the ensemble recovers the target average occupancies, composition, and correlation statistics;
5. **Field-role reversal:** evaluate the same field as observed in one task and missing in another, including known-composition-to-structure and required-elements-to-composition-plus-structure settings, and test whether locked values remain unchanged;
6. **Composition–structure coupling:** construct local-structure conditions that require revising an early element or count choice, then test whether inference backtracks or resamples rather than altering the formula after generation;
7. **Multimodality and collapse:** construct multiple inequivalent microscopic modes under the same macroscopic condition and test whether guidance, projection, or correction retains only one;
8. **Memorization and leakage:** rule out duplicate structures, near-duplicate supercells, prototype leakage, condition-extractor leakage, and training-sample reproduction;
9. **Novelty:** find the closest precedent for every contribution, especially MatterGen, CrystaLLM, CrystalTextLLM, CrystalFormer, Wyckoff Transformer, WyckoffAUGen, JANUS, XRDiff/PXRDGen, SQS/ZDD, and fractional-occupancy explicitization workflows, then decide whether the contribution is a new mechanism, a strict generalization, or an assembly of known modules;
10. **Scalability:** analyze time and memory growth with atom count, candidate-edge count, condition dimension, and sampling steps, especially for large explicit supercells;
11. **Metric loopholes:** find samples that score well while remaining chemically implausible, low-diversity, or noncompliant with unevaluated conditions.
12. **Assumption matching:** ablate reference lattices, target energies/potentials, complete versus partial chemistry, fixed versus variable atom count/topology, and the target measure assigned to a candidate set. A comparison is not fair if the proposed method receives extra priors or the baseline alone pays for an additional oracle.
13. **Microstate identifiability:** construct multiple inequivalent $X$ values sharing the same macroscopic occupancy, SRO, or experimental observation, and test whether the model preserves that observational equivalence class rather than being incorrectly penalized for not matching one arbitrary CIF expansion.
14. **Process/history dependence:** when paired data exist, test the effects of annealing, quenching, milling, measurement temperature, or aging on occupancy and local statistics; when such data do not exist, report non-identifiability rather than interpreting missing process variables as causal controls.
15. **Single-phase disorder versus multiphase mixtures:** construct counterexamples with the same nominal composition but respectively a single phase with occupational disorder and a multiphase assemblage, ensuring that the model does not rewrite phase fractions, precursor mixing, or phase separation as atomic disorder on one lattice.
16. **Generic disorder scalar:** test whether a proposal collapses distinct disorder mechanisms into one scalar or assumes that a property improves monotonically with disorder; audit concrete occupancy, defect, SRO, displacement, dynamical, or interfacial statistics and counterexamples separately.

The primary proposal may enter the final output only after every critical challenge is answered, converted into a measurable risk, or used to revise the design.

## 9. Evaluation, Generalization, Baselines, and Ablations

Evaluation must use frozen external calculators and jointly measure condition compliance, physical/chemical plausibility, distribution quality, and efficiency. Select and precisely define the applicable metrics from the following:

- required-element recall, forbidden-element violation rate, validity of model-added elements, Li/Na/K scope compliance, exact integer-count validity, composition or stoichiometry error, and charge-balance violations;
- scalar error, interval hit rate, or distribution distance for bond lengths and angles;
- errors in RDFs, many-body distributions, structure factors, and SRO;
- coordination-number, coordination-polyhedron, or local-motif matching;
- partial-occupancy, vacancy-fraction, antisite-fraction, and stoichiometric conservation;
- consistency between average structures and ensembles of explicit configurations, including ensemble recovery of occupancies and correlation statistics;
- geometric validity, chemical plausibility, structural validity rate, and duplicate rate;
- within-condition diversity, same-condition mode collapse, novelty against training data, and leakage;
- calibration of condition satisfaction, infeasible-condition detection, and tolerance–success tradeoffs;
- recovery of macrostate statistics, including average occupancies, defect fractions, SRO, RDF/PDF, structure factors, and coordination distributions, together with the fraction of a representative configuration set that satisfies the conditions;
- coverage and collapse across inequivalent microscopic modes under one `macrostate_id`; when probabilistic weights are claimed, also evaluate marginals, weight calibration, and effective sample size;
- convergence of occupancy/correlation statistics and optional downstream-property distributions with supercell size, plus robustness or quantiles under small composition, occupancy, microstate, and data-supported processing perturbations;
- runtime, peak memory, sampling throughput, and scaling with atom count or supercell size.

Exact matching to the explicit configuration of one arbitrary CIF expansion must not be a primary metric for a disorder task; it may be auxiliary only when independent evidence establishes that the microstate is identifiable. When process data exist, add holdouts by annealing, quenching, milling, or another processing family and evaluate changes in macrostate statistics rather than exact-microstate recovery. Under matched data, numbers of explicit configurations, extractor/energy-oracle calls, and wall-clock budgets, disorder subtasks must also compare macro-observation recovery, microscopic-mode coverage, and uncertainty calibration against an average-structure generator followed by SQS/MC/ZDD post-processing.

Do not use a universal interatomic potential as the sole correctness oracle. If its reliability on the target ordered or disordered systems is unestablished, it may only be an auxiliary metric with a documented applicability domain. Neither ionic conductivity nor thermodynamic stability is a required prediction target. If later research evaluates either property, treat it as an independent downstream validation task with explicit labels, computational methods, applicability limits, and error sources.

Data splits must include random, held-out-composition, held-out-chemical-system, held-out-prototype, held-out-condition-combination, and held-out observed-mask tests, plus transfer or extrapolation across Li, Na, and K. Near-duplicate structures and supercells derived from the same parent phase must not leak across train and test boundaries.

Baselines must include ordered-crystal generators, average-disorder generators, traditional random-occupancy/SOD/SQS/ZDD/Monte Carlo and fractional-occupancy explicitization methods, a composition-then-structure pipeline, and the closest applicable MatterGen, CrystaLLM, CrystalTextLLM, CrystalFormer, Matra-Genoa, Wyckoff Transformer, WyckoffAUGen, and JANUS baselines or fair reproductions/common subtasks. Tasks using local or experimental structural observations must also compare against the inverse-generation paradigm represented by XRDiff/PXRDGen/CbLDM. The minimum experiment matrix must include both known-composition-to-structure and required-elements-plus-optional-local-conditions-to-composition-plus-structure tasks. If a baseline assumes a reference lattice, a complete chemical system, spectroscopy, a system-specific energy function, or different labels, report the interface mismatch and construct a fair common subtask rather than simply declaring a win.

Task B must also include two simple but strong controls: nearest-neighbor retrieval under the same local descriptor and an unconditional or CrystalFormer-like joint generator followed by a frozen descriptor extractor using rejection, SMC, or guidance. Match the number of valid candidates, total sampling budget, and extractor-call count so that amortizing an expensive search is not mislabeled as a new reverse-constraint mechanism.

Ablations must cover individual condition channels, the observed-mask distribution, exact versus range-valued optional constraints, composition–structure coupling, average–local coupling, ordered–disordered stopping or refinement, correlation/SRO constraints, symmetry mechanisms, guidance/projection/correction, scalar versus distributional conditions, and every module claimed as novel. Each central contribution needs an ablation or stress test capable of distinguishing whether its mechanism works.

Batch-level summaries may report common formulas, element-ratio distributions, occupancy distributions, ordered/disordered proportions, and within-condition structural diversity. They must be labeled as model-supported candidate statistics and must not be evaluated or described as experimental solid-solution ranges, phase diagrams, synthesis outcomes, or synthesis probabilities.

## 10. Required Final Output

The final report must lead with one audited primary proposal. If substantial risk remains, add one mechanistically different fallback; do not replace a decision with an unranked list of ideas. The report must contain these twelve deliverables:

1. **One-page contribution summary:** problem, core mechanism, difference from the closest work, expected value, and largest risk;
2. **Problem and scope:** per-request element constraints, observed and missing fields, outputs, target conditional distribution, and supported versus unsupported ordered/disordered classes;
3. **Literature-difference matrix:** verified sources, point-by-point differences, unverified entries, and novelty boundary;
4. **Mathematical representation:** variables, observed-field masks, spaces, symmetries, integer-count semantics, partial-occupancy/explicit-configuration semantics, and probabilistic factorization;
5. **Components and data flow:** input, output, dependencies, and indispensable role of every module;
6. **Losses and inference algorithms:** complete formulas and pseudocode for masked training, joint sampling, hard constraints, feasibility checks, backtracking or resampling, and failure detection;
7. **Datasets and automatic condition extraction:** sources, cleaning, label computation, versions, splits, and leakage controls;
8. **Experiments, baselines, metrics, and ablations:** an executable experiment matrix with decision criteria;
9. **Complexity and resource estimates:** time/memory complexity, data-scale assumptions, hardware, and expected bottlenecks;
10. **Risk registry and failure modes:** evidence, severity, trigger signal, mitigation, and decisive experiment for every major risk;
11. **Paper-ready contribution claims:** only falsifiable statements supported by the design, without fabricated experimental conclusions;
12. **Hypotheses still requiring experiments:** clearly distinguish verified facts, theoretical expectations, and empirical hypotheses.

The report must organize its candidate-level output contract with a stable `macrostate_id`:

- every material-level macrostate candidate must provide a `macrostate_id`, the complete element set including model-added elements, an exact integer formula or atom counts, a parent/prototype hypothesis, lattice, average occupancy, and a defect/SRO/RDF/coordination summary; when nominal composition, realized within-phase composition, or processing context $U$ exists, report its value, missingness, confidence, and provenance in separate fields rather than substituting one for another;
- when an ordered state suffices, provide a parseable ordered CIF/POSCAR without artificially injecting disorder;
- for a disordered macrostate, group explicit integer-count supercell CIF/POSCAR realizations under the same `macrostate_id` and provide an average structure or statistical summary, sampling metadata, and the mapping between the average representation and explicit realizations; do not count each supercell as a different experimental material, and do not return only a fractional-occupancy cell that leaves local configurations unresolved;
- every disordered macrostate must provide `ensemble_semantics`, distinguishing at least `learned`, `Boltzmann`, `observation-posterior`, and `unweighted-set`, and must state the target measure, configuration weights, and how they were computed. When the value is `unweighted-set` or weights are not defensible, call the output a representative configuration set rather than an equilibrium ensemble;
- every macrostate candidate must include locked-field status, condition-satisfaction results, training-support/OOD warnings, a supercell-convergence/robustness summary, and failure indicators. Optional batch summaries remain distinct and must not be interpreted as solid-solution ranges, phase diagrams, phase fractions, or synthesis probabilities.

The final report must also include the terminal approach registry, rejected routes and reasons, and candidate papers found through `agy` literature searches with their verification status. Use consistent notation throughout, and define every metric precisely enough to implement.

## 11. Stopping Rule and Scientific Integrity

The root agent must not return merely because the first wave of routes becomes difficult. Before stopping, ensure that:

- several genuinely different representation or generation families have been explored, rather than hyperparameter variants of one model;
- when initial routes fail, at least one new problem decomposition or search round has been attempted, with routes blocked or reopened under the registry rules;
- the primary proposal has separately passed independent audits of literature/novelty, physical and conditional consistency, and implementation/scaling feasibility;
- every critical gap is resolved, explicitly retained as a risk, or paired with a decisive experiment;
- the final proposal satisfies the completeness contracts in Sections 2 and 10.

Never fabricate papers, references, dataset sizes, code status, experimental results, performance improvements, significance, or compute consumption. Label every unverified statement as a “hypothesis,” “expectation,” or “verification needed.” Preserve uncertainty in bibliographic metadata; do not invent a DOI, author, or year.

A “complete proposal” is not a “risk-free proposal.” If no risk-free route exists after adequate search, return the strongest complete primary proposal with exact residual risks, falsifiable hypotheses, and decisive experiments. Never fill evidence gaps with fabricated certainty. If current evidence cannot support a novelty claim, narrow the claim or report the closest precedent instead of forcing novelty.

## 12. Non-Goals

This prompt does not require:

- implementing code, training a model, or reporting completed experiments in the present research round;
- predicting the final phase assemblage, composition, or occupancy from precursor ratios, temperature, time, atmosphere, or other synthesis-process variables;
- inferring an experimental solid-solution range, phase diagram, synthesis probability, or synthesizability from the distribution of generated candidates;
- directly predicting or optimizing ionic conductivity, or assuming that datasets contain ionic-conductivity labels;
- predicting or guaranteeing thermodynamic stability as a first-version capability;
- using or fine-tuning a universal interatomic potential, or treating one as the reliable sole oracle;
- fixing diffusion, flow matching, Bayesian flow, autoregression, or any other generative family in advance;
- mandating a two-stage average-cell-to-explicit-supercell pipeline;
- covering partial occupancy, positional disorder, interfaces, amorphous structures, and every other disorder class in one first-version algorithm;
- restricting the research scope to solid electrolytes.

The required outcome is an implementable, auditable, and falsifiable algorithm research design. A future synthesis-outcome model may consume recipe and process metadata only after suitable recipe–process–multiphase-characterization and failed-experiment data become available; it remains a separate module and is neither trained nor evaluated in the first version. Any additional property optimization or application constraint should likewise remain a future pluggable condition or a separate downstream task rather than obscuring the present contribution.
