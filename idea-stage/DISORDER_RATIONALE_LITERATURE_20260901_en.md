# Why Study and Generate Disorder When Experiments Cannot Reproduce One Exact Disordered Microstate?

**Date:** 2026-09-01
**Scope:** Li/Na/K-containing inorganic materials, with solid ion conductors used as major examples. Ionic conductivity is not assumed to be a required generative-model label.
**Evidence boundary:** Gemini 3.7 Flash High was used only for high-recall discovery. Every material claim retained below was checked against a publisher page, DOI record, arXiv source, or locally available primary text.

## Bottom line

There is no real contradiction. Experiments generally cannot prescribe which atom occupies each individual site in one unique disordered microstate. They can, however, tune and reproduce composition, phase, average occupancy, defect concentration, short-range order (SRO), distributions of local environments, and a processing window.

The proper generative target is therefore not a supposedly atom-by-atom synthesizable “true disordered supercell.” It is:

1. an experimentally addressable candidate macrostate;
2. its average-occupancy, SRO, PDF/RDF, coordination, and defect statistics;
3. a set of explicit integer-count supercells that serve as computational realizations; and
4. configuration weights only when a defensible target measure exists.

Disorder generation should remain in the project, but as an on-demand output alongside ordered candidates—not as a global requirement.

## 1. What experiments actually control

| Level | Experimental or computational object | Correct interpretation |
|---|---|---|
| Recipe/process | Precursor molar ratios, atmosphere, pressure, temperature, time, cooling rate, and milling protocol | Influences but does not uniquely determine the final phases and local arrangements |
| Material macrostate | Phase/parent framework, realized within-phase composition, average occupancy, defect statistics, SRO/PDF, and phase fraction | The experimentally addressable material-design candidate |
| Microscopic realization | Integer atoms and vacancies in a finite supercell | A computational representative, not an atom-by-atom synthesis instruction |

A decimal formula does not imply that the sample is impossible to synthesize. It represents an average ratio or refined occupancy across a macroscopic number of formula units; every finite computational supercell still contains integer atoms. The difficult quantities are often the realized within-phase composition, single-phase window, volatilization or segregation, site preferences, and process history—not weighing a nominal non-integer ratio.

Likewise, mixing several ordered precursors may yield a single-phase solid solution or a multiphase product. A multiphase mixture is not the same object as atomic-scale disorder on a common lattice.

## 2. Why disorder has become a concentrated recent research theme

### 2.1 The recent shift is toward disorder-aware materials discovery

Disorder itself is not new. What changed is that high-throughput computation and generative modeling, historically dominated by ideal ordered 0 K crystals, are beginning to model partial occupancy, defects, local correlations, dynamic disorder, and processing history explicitly.

[Learning Crystallographic Disorder](https://advanced.onlinelibrary.wiley.com/doi/10.1002/adma.202514226) analyzed 219,719 experimental ICSD records and found crystallographic disorder in 47% of the entries; the stricter ambient-condition subset restricted to substitutional disorder contains 35% disordered records. This supports “disorder is common in experimental records,” not “47% of all materials” or “most fast-ion conductors.” A separate [2025 *Journal of Applied Crystallography* classification](https://doi.org/10.1107/S1600576725003000) similarly found partial-occupancy disorder in roughly half of its curated ICSD records, with the same database-selection and annotation caveats.

### 2.2 Disorder can be a functional degree of freedom

- [Zeng et al., *Science* 2022](https://doi.org/10.1126/science.abq1346) showed in Li-NASICON, Na-NASICON, and Li-garnet frameworks that high-entropy framework-cation mixtures create local distortions and overlapping alkali-site energy distributions, improving percolation at fixed alkali content.
- [Gautam et al., *Chemistry of Materials* 2023](https://doi.org/10.1021/acs.chemmater.3c01525) tuned site disorder and the Li sublattice of Li₆₋ₓPS₅₋ₓBr₁₊ₓ through Br content and cooling protocol. The most disordered sample reached 8.55 mS cm⁻¹, 11 times the compared least-disordered sample. Because both composition and processing changed across those endpoints, the entire gain must not be attributed to a single scalar “degree of disorder.”
- [Landgraf et al., *JACS* 2025](https://doi.org/10.1021/jacs.5c02784) compared ordered and mechanochemically accessible disordered Li₉S₃N at the same composition. The disordered polymorph had approximately 30-fold higher room-temperature conductivity because local N/S environments changed the distribution and connectivity of hopping barriers.
- [Payne et al., *Energy & Environmental Science* 2025](https://doi.org/10.1039/D5EE01612F) altered 4a/4d occupancy and SRO in compositionally unchanged Li₆PS₅Cl through spark-plasma treatment; PDF analysis revealed SRO missed by the average refinement and linked it to long-range Li pathway connectivity.

These papers support “specific types and degrees of disorder can alter function,” not “disorder is inherently superior to order.”

### 2.3 Disorder can stabilize or enlarge a synthesizable single-phase region

Configurational entropy can stabilize multicomponent solid solutions when the enthalpy and temperature are favorable, but neither many elements nor high ideal mixing entropy guarantees a single phase. A [2026 *Energy & Environmental Science* NASICON study](https://doi.org/10.1039/D5EE06594A) demonstrated a multication entropy-stabilization case that suppressed Na₃PO₄/ZrO₂ impurities. Thus, inability to prescribe every atomic site does not imply that a statistically disordered single phase is necessarily harder to synthesize.

### 2.4 Modern measurements resolve information beyond the average structure

- Bragg diffraction/Rietveld refinement provides long-range average phases, lattices, and occupancies.
- Total scattering/PDF uses Bragg and diffuse intensity to probe local pair distances and intermediate-range correlations.
- Single-crystal diffuse scattering or 3D-ΔPDF constrains directional occupancy and displacement correlations.
- Solid-state NMR distinguishes isotope-specific local environments, their fractions, and exchange or hopping timescales.
- XAS/EXAFS, Raman/IR, variable-temperature measurements, and STEM-EDS provide complementary evidence on element-specific coordination, local bonding, transitions, and spatial homogeneity.

[Szymanski et al., *Chemistry of Materials* 2023](https://doi.org/10.1021/acs.chemmater.2c03827) showed that an average structure without SRO could not reproduce the experimental PDF of disordered-rocksalt Li oxyfluorides; the decisive effect was the coupling between configurational SRO and local bond-length relaxation. PDF and NMR remain statistical inverse observations and usually do not uniquely recover one “true supercell,” which is precisely why configuration sets and uncertainty are needed.

### 2.5 New methods make large and systematic disorder modeling tractable

[Dismai-Bench](https://arxiv.org/abs/2404.06734) brought 256–264-atom disordered alloys, a solid-battery interface, and amorphous structures into generative benchmarking. [Dis-GEN](https://arxiv.org/abs/2507.18275) directly learned partial occupancies from experimental CIFs. [JANUS](https://arxiv.org/abs/2608.19116) jointly samples identities, vacancies, displacements, volume, and variable composition under a reference lattice and an energy function. These developments explain the rapid growth of disorder-aware ML, while also ruling out novelty claims based merely on “being able to generate disorder.”

## 3. Disorder classes that must not be conflated

| Disorder class | Reproducible experimental object | Critical boundary |
|---|---|---|
| Equilibrium occupational/solid-solution disorder | Occupancy and SRO distributions at fixed (T, p) and composition | Average occupancy does not uniquely determine local configurations |
| Equilibrium dynamic/orientational disorder | Time distributions and exchange rates at specified temperature and pressure | A single static supercell is incomplete |
| Quench-frozen high-temperature disorder | A metastable statistical state under a specified annealing/cooling protocol | It may relax during aging or re-annealing |
| Milling/deposition-induced nonequilibrium disorder | Defect, amorphous, or stacking-fault distributions under a specified apparatus and energy input | Strong apparatus, batch, aging, and scale dependence |
| Interfacial or amorphous disorder | Local structure, density, and correlation lengths at a statistical scale | It should not share one ambiguous label with crystalline fractional occupancy |
| Multiphase mixture | Phase set, phase-specific structures/compositions, and phase fractions | It is not single-phase lattice disorder and belongs to a separate synthesis-outcome task |

[Fallon et al., *JACS* 2025](https://doi.org/10.1021/jacs.4c14466) showed that anion disorder in Li₆₊ₓP₁₋ₓSiₓS₅Br depends jointly on composition and quench temperature, challenging the assumption of a static known anion sublattice. In contrast, [Zhong et al., *ACS Energy Letters* 2024](https://doi.org/10.1021/acsenergylett.4c00799) predicted that the Zr disorder required for fast Li₂ZrCl₆ transport is inaccessible under ordinary equilibrium synthesis temperatures and therefore relies on nonequilibrium routes such as ball milling, creating scale-up and long-term-stability risks.

## 4. More disorder is not always better

Disorder may add vacancies, open pathways, overlap site energies, or enable dynamic flexibility. It may also create deep traps, break low-dimensional percolation, promote phase separation, or destroy long-range coherence.

- [Schweiger et al., *JACS* 2022](https://doi.org/10.1021/jacs.1c13477) found that milling-induced nanocrystallinity, amorphous regions, and local defects reduce macroscopic Li transport in Li₁₀GeP₂S₁₂, whose existing crystalline pathways are already fast.
- [Decoding Structural Disorder...](https://doi.org/10.1021/acs.chemmater.4c02010) showed that faster short-range motion in quenched Li₆₋ₓPS₅₋ₓBr₁₊ₓ does not automatically translate into faster long-range conduction; one occupancy-disorder scalar cannot summarize lattice softness and phonon–ion coupling.
- The 2026 [Path entropy-driven design](https://doi.org/10.1038/s41467-026-71316-z) paper explicitly states that high-entropy design does not guarantee better performance and separates host configurational disorder from diversity in the mobile-ion diffusion paths.

The algorithm should therefore not optimize one generic “disorder amount.” It must distinguish framework substitution, mobile-ion/vacancy occupancy, SRO, displacement distributions, dynamic disorder, stacking faults or grain boundaries, and amorphous fraction.

## 5. Correct algorithmic reframing

Let the experimentally addressable macrostate be

\[
A=(E,k,P,\bar O,D,Q,U),
\]

where \(\bar O\) denotes average occupancy and defect statistics, \(D\) includes SRO, coordination, and bond-length distributions, \(Q\) is an optional experimental observation, and \(U\) is optional processing/history context. Let \(X\) denote an explicit microstate. The output may be written as

\[
\widehat{\Pi}_A=\{(X^{(m)},w_m)\}_{m=1}^{M}.
\]

The meaning of \(w_m\) must be explicit:

- finite-temperature energy models may define Boltzmann/equilibrium weights;
- inverse inference from an observation \(Q\) may define observation-posterior weights;
- a data-driven generator provides only model-distribution weights;
- SQS scores, enumeration ranks, and unweighted samples are not probabilities. Without a target measure or defensible weights, the output must be called a **representative configuration set**, not an equilibrium ensemble.

The first version should generate \(A\) and representative realizations \(X\), but not learn recipe/process-to-final-phase prediction. The model may learn \(p(A\mid U)\) only when reliable paired process–structure data exist. Otherwise, \(U\) is limited to provenance, stratified evaluation, and sensitivity analysis.

## 6. Revised output contract and evaluation

Organize every disordered candidate under a `macrostate_id`:

```text
macrostate_id
macrostate:
  complete composition and exact candidate counts
  parent/prototype/phase hypothesis
  average occupancy, defects, SRO/PDF/coordination constraints
  optional processing context U with missingness and uncertainty
realizations:
  explicit integer-count CIF/POSCAR supercells
  representative-microstate label
  optional weight and explicit weight semantics
ensemble_semantics:
  learned | Boltzmann | observation-posterior | unweighted-set
robustness:
  condition-satisfaction probability
  descriptor/property quantiles
  supercell-size convergence
experimental_claim:
  none | observation-consistent
```

Evaluation should not use exact equality to one arbitrary CIF expansion as the primary target. It should measure:

- recovery of average occupancy, defects, SRO, RDF/PDF, structure factors, and coordination distributions;
- coverage and collapse across inequivalent configuration families under the same macrostate;
- weights, marginals, effective sample size, and calibration when probabilistic claims are made;
- convergence of structural statistics and optional downstream property distributions with supercell size;
- condition satisfaction and robustness under small composition, occupancy, and microstate perturbations rather than selecting one lucky configuration;
- processing-family holdouts, when process data exist, rather than exact-microstate recovery.

The decisive comparison is whether the proposed method, under matched data, numbers of explicit configurations, and computational/oracle budgets, recovers macroscopic observations, microscopic mode coverage, and calibrated uncertainty better than an average-structure generator followed by SQS/MC/ZDD. If it does not, the reframing remains scientifically correct but is not a new algorithmic contribution.

## 7. Decisions for the current project

1. **Retain disorder generation**, but make it an on-demand output rather than a global requirement.
2. **Retain ordered candidates** as valid endpoints, end members, parents, and baselines.
3. **Generate macrostates plus representative configuration sets** instead of treating every supercell as a new experimental material.
4. **Do not optimize generic disorder.** Condition on concrete occupancy, defect, SRO, local-structure, and path statistics.
5. **Do not predict precise synthesis recipes or success probabilities in version one.** Preserve processing provenance and stratified-evaluation hooks.
6. **Do not market this semantic correction as novelty.** Only a genuine observational-equivalence/quotient representation, consistent latent-microstate marginalization, or cross-supercell calibration mechanism could become a method contribution.

## 8. Lessons from this Gemini search

The fifth public-topic `agy` search used `gemini-3.7-flash-high`. It successfully surfaced high entropy, argyrodites, PDF/NMR, kinetic freezing, and ensemble modeling, but it also produced concrete errors:

- It reported the 2023 Szymanski PDF paper as DOI `10.1021/acs.chemmater.3c00492`, pages 5133–5142. The correct record is [`10.1021/acs.chemmater.2c03827`](https://doi.org/10.1021/acs.chemmater.2c03827), 35, 4922–4934.
- It reported the 2025 Fallon JACS paper as pages 4821–4831. The correct record is 147, 10151–10159.
- It rewrote the central experimental system of the 2023 trigonal-halide paper as a Zr-substitution system. The verified abstract concerns partial M occupancy in Li₃MCl₆ with M = Y or Er and its competing effects on in-plane percolation and interlayer distance.
- It reported the 2024 cryogenic-NMR paper as pages 3740–3750. The correct record is *Chem. Mater.* 36, 6527–6534.

Gemini therefore remains a discovery source, not an evidence database or a novelty reviewer.
