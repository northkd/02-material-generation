# Multimodal Crystal Flow: Any-to-Any Modality Generation for Unified Crystal Modeling

Kiyoung Seong <sup>1</sup> <sup>2</sup> Sungsoo Ahn <sup>1</sup> Sehui Han <sup>2</sup> Changyoung Park <sup>2</sup>

## Abstract

Crystal modeling spans a family of conditional and unconditional generation tasks, including crystal structure prediction (CSP) and de novo generation (DNG). While recent deep generative models have shown promising performance, they remain largely task-specific, lacking a unified framework that shares crystal representations across tasks. To address this limitation, we propose Multimodal Crystal Flow (MCFlow), a unified multimodal flow model that realizes multiple crystal generation tasks as distinct inference trajectories via independent time variables for atom types and crystal structures. To enable multimodal flow in a standard transformer model, we introduce a composition- and symmetry-aware atom ordering with hierarchical permutation augmentation, injecting compositional and crystallographic priors without explicit structural templates. Experiments on the MP-20 and MPTS-52 benchmarks show that a single MCFlow model is competitive with task-specific baselines across CSP, DNG, and structure-conditioned atom type generation.

## 1. Introduction

Crystal discovery based on atomic structures is vital for developing next-generation functional materials such as battery electrolytes and catalysts (Butler et al., 2018). However, traditional approaches are computationally prohibitive due to expensive density functional theory (DFT) calculations (Glass et al., 2006; Wang et al., 2010; Pickard & Needs, 2011; Wang et al., 2012). To address this issue, prior work has introduced generative models that learn distributions of stable crystals from data under various conditional or unconditional generation schemes (Nouira et al., 2018; Noh et al., 2019; Xie et al., 2022; Jiao et al., 2023; Miller et al., 2024). Recent methods have further incorporated crystallographic symmetry through structural templates such as Wyckoff positions (Zhu et al., 2024; Jiao et al., 2024).

At a high level, crystal modeling spans a family of generation problems across different modalities such as atom types and crystal structures. Depending on which modalities are observed, this formulation naturally covers crystal structure prediction (CSP), de novo generation (DNG), and structureconditioned atom type generation. This perspective aligns with a broader trend in generative modeling toward unified frameworks where a single model supports multiple conditional generation tasks across modalities (Campbell et al., 2024; Rojas et al., 2025). However, existing crystal generative models adopt task-specific formulations, necessitating separate training for different generation settings and hindering a unified formulation that reuses the same underlying crystal representations across tasks.

In this work, we introduce Multimodal Crystal Flow (MCFlow), a unified generative model that enables anyto-any modality generation across atom types and crystal structures (Figure 1). The key insight is that by decoupling flow time axes for different modalities, a single model can flexibly condition on any subset of modalities while generating the rest, without retraining or task-specific architectures. This design allows a single MCFlow model to support CSP, DNG, and atom type generation.

We instantiate MCFlow using a diffusion transformer (DiT) architecture (Peebles & Xie, 2023), following recent successes in all-atom molecular and crystalline modeling (Joshi et al., 2025; Frank et al., 2025; Yi et al., 2025; Kim et al., 2026a;b;c; Morehead et al., 2026). However, the DiT lacks inductive biases for crystallographic symmetry and permutation invariance. To address this, we introduce a compositionand symmetry-aware atom ordering and hierarchical permutation augmentation. By lexicographically sorting atoms based on electronegativity and Wyckoff positions, we enable the DiT to internalize chemical and crystallographic structure from data without relying on explicit structural templates. The hierarchical permutation augmentation then enforces invariance across and within symmetry-equivalent orbits, providing a structured inductive bias over compositionally and crystallographically equivalent atoms.

![](images/80705a1b3148230bbaf8248cc087a1d9f854b0d23467d834c4aadd0e1767190e.jpg)  
Figure 1. Overview of multimodal crystal flow with any-to-any modality generation. MCFlow trains a flow model with two independent time variables corresponding to atom types (t) and structures (s). By selecting task-specific inference trajectories in the (t, s) space, a single model performs crystal structure prediction, atom type generation, and de novo generation.

Our main contributions are as follows:

• We introduce MCFlow, a unified multimodal flow framework for crystal generation that enables any-toany modality generation across atom types and crystal structures within a single model.

• We propose a composition- and symmetry-aware atom ordering with hierarchical inter- and intra-orbit permutation augmentation, enabling DiT architectures to exploit compositional and crystallographic priors from data without explicit symmetry templates.

• We demonstrate that a single MCFlow model achieves competitive performance across crystal structure prediction, de novo generation, and structure-conditioned atom type generation.

• Building on structure-conditioned atom type generation, we further enable atom type substitution by fixing atom types at known sites and sampling target sites from the same trained model.

Conflict of Interest Disclosure. Authors S. Han and C. Park are employed by LG AI Research, and K. Seong conducted this research during an internship at LG AI Research. MCFlow, the model proposed and evaluated in this paper, was developed at LG AI Research.

## 2. Related Work

Crystal generative models. Recent advances in diffusionand flow-based generative models have significantly improved the fidelity and stability of generated crystal structures. Diffusion models (Xie et al., 2022; Jiao et al., 2023; Yang et al., 2024; Zeni et al., 2025) model crystal generation as iterative denoising of atomic coordinates in a primitive unit cell. More recent work has explored flow-based models (Miller et al., 2024; Sriram et al., 2024; Luo et al., 2025), stochastic interpolants (Hoellmer et al., 2025), periodic Bayesian flows (Wu et al., 2025), and generative flow networks (Hernandez-Garcia et al., 2023). ADiT (Joshi et al., 2025) and Zatom-1 (Morehead et al., 2026) use transformer architectures for unified all-atom modeling of molecules and crystals. Large language models have also been adapted for crystal generation by fine-tuning on CIFformatted data (Gruver et al., 2024; Mishra et al., 2026) or incorporating text guidance and hybrid LLM-diffusion pipelines (Ding et al., 2024; Park et al., 2025; Das et al., 2025; Khastagir et al., 2025). However, these models generally lack explicit inductive biases for space-group symmetry and Wyckoff structure.

Alternative approaches enforce symmetry by generating structural templates via autoregressive Wyckoff position prediction (Zhu et al., 2024; Cao et al., 2025; Kazeev et al., 2025; Kelvinius et al., 2025; Xu et al., 2025) or restricting generation to the asymmetric unit (ASU) (Jiao et al., 2024; Levy et al., 2025; Chang et al., 2025; Puny et al., 2025) conditioned on structural templates. While these methods satisfy crystallographic constraints, they are tailored to specific conditional generation settings and often rely on task-dependent structural template generation or retrieval modules. In contrast, MCFlow handles CSP, DNG, and atom type generation in a single end-to-end model by incorporating crystallographic symmetry as a soft inductive bias without structural template modules.

Any-to-any multimodal generative models. Recent diffusion- and flow-based generative frameworks increasingly adopt unified multimodal formulations to jointly model heterogeneous modalities. By decoupling modalitywise time axes, these frameworks enable flexible conditional generation, including any-to-any settings. Multiflow (Campbell et al., 2024) applies this paradigm to jointly model amino acid sequences and structures for protein co-design, while Rojas et al. (2025) generalize multimodal diffusion models to arbitrary state spaces with applications to text– image domains. Despite their success, extending such frameworks to crystalline materials remains nontrivial due to periodic boundary conditions and crystallographic symmetry. MCFlow extends this multimodal generative paradigm to periodic crystal systems by decoupling atom types and crystal structures with modality-wise time axes, enabling a unified framework that supports CSP, DNG, and atom type generation without task-specific architectures or retraining.

## 3. Method

In this section, we present a multimodal flow framework for unified crystal generation that supports flexible conditional generation across atom types and crystal structures within a single model. The core idea is to decouple the generative processes of different modalities through modality-specific time parameterization, allowing diverse crystal generation tasks to be realized within a shared model. Building on this formulation, we introduce a composition- and symmetryaware atom ordering together with permutation augmentation as a soft inductive bias for transformer-based architectures. Background on crystal representations and flow models is provided in Appendix A.

## 3.1. Multimodal Flow Model for Crystals

Our goal is to generate arbitrary subsets of modalities while conditioning on the others. Standard diffusion or flow models rely on a single shared time variable, which couples all modalities to the same noise level and restricts conditional generation. We address this limitation by decoupling flow time variables to atom types and crystal structures and learning a joint generative process over a two-dimensional time space. Intuitively, this decoupling allows the model to hold one modality fixed while sampling the other, providing controllable conditional generation. Different crystal generation tasks then correspond to different inference trajectories in the (t, s) plane (Figure 1): CSP fixes t = 1 and integrates s from 0 to 1, atom type generation fixes $s = 1$ and integrates t, and DNG integrates (t, s) jointly along the diagonal.

Multimodal flow model. We adopt a multimodal flow model with decoupled flow time variables $t , s ~ \in ~ [ 0 , 1 ]$ corresponding to atom types $A \in \mathbb { Z } _ { + } ^ { N }$ and crystal structures $X = ( F , L ^ { l } , L ^ { a } )$ in the primitive unit cell, which consists of fractional coordinates $F \in [ 0 , 1 ] ^ { 3 \times N }$ , Nigglireduced lattice lengths $L ^ { l } = ( a , b , c ) \in \mathbf { \bar { \mathbb { R } } } ^ { 1 \times 3 }$ , and angles $L ^ { a } = ( \alpha , \beta , \gamma ) \in [ 6 0 ^ { \circ } , 1 2 0 ^ { \circ } ] ^ { 1 \times 3 }$ (Grosse-Kunstleve et al., 2004). After training the flow model, we select an inference trajectory in a (t, s) time plane to realize different crystal discovery tasks with observed modalities fixed at 1.

To describe the multimodal flow model, we first design the joint probability path $p _ { t , s } ( A _ { t } , X _ { s } )$ defined by marginalizing modality-wise conditional paths:

$$
\begin{array}{c} p _ {t, s} (A _ {t}, X _ {s}) = \int p _ {t} (A _ {t} \mid A _ {0}, A _ {1}) \\ p _ {s} (X _ {s} \mid X _ {0}, X _ {1})   d \pi , \end{array}\tag{1}
$$

where $\pi ( A _ { 0 } , X _ { 0 } , A _ { 1 } , X _ { 1 } ) = p _ { 0 } ( A _ { 0 } , X _ { 0 } ) p _ { 1 } ( A _ { 1 } , X _ { 1 } )$ is the independent coupling between joint base $p _ { 0 }$ and data $p _ { 1 }$ distributions over atom types and structures. By construction, this path recovers the joint base $p _ { 0 }$ at $( t , s ) = ( 0 , 0 )$ and the joint data $p _ { 1 }$ at $( t , s ) = ( 1 , 1 )$ , interpolating between them through independent time evolution along each modality.

This joint path evolves through a continuous-time Markov chain (CTMC) over atom types along the t-axis and an ordinary differential equation (ODE) over crystal structures along the s-axis, expressed as:

$$
\begin{array}{c} p _ {t + h | t, s} (\cdot \mid A _ {t}, X _ {s}) = \delta_ {A _ {t}} + h   u ^ {\mathrm{A}} (A _ {t}, X _ {s}, t, s) \\ + o (h), \end{array}\tag{2}
$$

$$
\frac {d X _ {s}}{d s} = u ^ {\mathrm{X}} (A _ {t}, X _ {s}, t, s),\tag{3}
$$

where $\delta _ { A _ { t } }$ denotes the probability vector supported on the current state $A _ { t } , u ^ { \mathrm { A } } ( A _ { t } , X _ { s } , t , s )$ denotes the rate vector of the CTMC over atom types in a discrete state space, $u ^ { \mathrm { X } } ( A _ { t } , X _ { s } , t , s )$ denotes the velocity field of the ODE over crystal structures in a continuous state space, and $o ( h )$ denotes residual terms that vanish as $h  0$ . The t-axis governs atom type updates conditioned on crystal structures, whereas the s-axis handles crystal structure updates conditioned on atom types.

Multimodal flow matching. We adopt a flow matching objective that minimizes a weighted sum of divergences between the model prediction and the modality-specific target velocity field or rate vector:

$$
\mathcal {L} (\theta) = \mathbb {E} _ {t, s, A _ {t}, X _ {s}} \left[ \sum_ {m \in \{\mathrm{A}, X \}} w _ {m} D _ {m} (u _ {\theta} ^ {m}, u ^ {m}) \right],\tag{4}
$$

where $u _ { \theta } ^ { m } : = u _ { \theta } ^ { m } ( A _ { t } , X _ { s } , t , s )$ and $u ^ { m } : = u ^ { m } ( A _ { t } , X _ { s } , t , s )$ $D _ { \mathrm { { A } } }$ is generalized KL divergence for atom types and $D _ { \mathrm { { X } } }$ is squared Euclidean distance for crystal structures.

For tractable supervision, we match to modality-wise conditional targets $u ^ { \mathrm { A } } ( A _ { t } \vert A _ { 0 } , A _ { 1 } )$ and $u ^ { \mathrm { X } } ( X _ { s } \vert X _ { 0 } , X _ { 1 } )$ rather than directly to the marginal targets $u ^ { \mathrm { A } } ( A _ { t } , X _ { s } , t , s )$ and $u ^ { \mathrm { X } } ( A _ { t } , X _ { s } , t , s )$ , since the marginal targets are the posterior expectation of the modality-wise conditional targets under endpoint coupling

$$
u ^ {\mathrm{A}} = \mathbb {E} _ {A _ {0}, A _ {1}} \left[ u ^ {\mathrm{A}} (A _ {t} | A _ {0}, A _ {1}) | A _ {t}, X _ {s} \right],\tag{5}
$$

$$
u ^ {X} = \mathbb {E} _ {X _ {0}, X _ {1}} \left[ u ^ {X} (X _ {s} | X _ {0}, X _ {1}) | A _ {t}, X _ {s} \right].\tag{6}
$$

<table><tr><td></td><td>Index</td><td>Element</td><td>Wyckoff_position</td><td>Orbit_index</td><td>X</td><td>Y</td><td>Z</td></tr><tr><td></td><td>0</td><td>Th</td><td>a</td><td>0</td><td>0.0000</td><td>0.0000</td><td>0.0000</td></tr><tr><td rowspan="5">Inter-orbit permutation</td><td>1</td><td>Th</td><td>c</td><td>1</td><td>0.6018</td><td>0.6018</td><td>0.1945</td></tr><tr><td>2</td><td>Th</td><td>c</td><td>1</td><td>0.3982</td><td>0.3982</td><td>0.8055</td></tr><tr><td>3</td><td>Th</td><td>c</td><td>2</td><td>0.2003</td><td>0.2003</td><td>0.3992</td></tr><tr><td>4</td><td>Th</td><td>c</td><td>2</td><td>0.7997</td><td>0.7997</td><td>0.6008</td></tr><tr><td>5</td><td>C</td><td>b</td><td>3</td><td>0.5000</td><td>0.5000</td><td>0.5000</td></tr></table>

Figure 2. Composition- and symmetry-aware atom ordering with hierarchical permutation augmentation. Atoms in the primitive unit cell are lexicographically ordered by Pauling electronegativity and Wyckoff position (denoted by letter $a , b , c , \ldots )$ to expose compositional and crystallographic structure. The ordering and augmentation are illustrated on a $\mathrm { \Omega _ { \mathrm { i } } T h _ { \mathrm { 5 } } C }$ crystal in the R<sup>¯</sup>3m space group. Inter-orbit permutation reorders orbits sharing the same elements and Wyckoff position, while intra-orbit permutation permutes atoms within each orbit. This ordering and hierarchical permutation augmentation provides compositional and crystallographic symmetry information to sequence-based Transformers without explicitly conditioning space group or Wyckoff positions.

Under these divergences, the conditional flow matching objective induces the same gradient with respect to the mode parameters as matching the marginal target implied by this posterior expectation (Lipman et al., 2024). We construct conditional target velocity fields or rate vector as follows: straight line flows between prior and target samples for lattice parameter, geodesic flows between prior and target samples on the torus manifold $\mathbb { T } ^ { 3 \times N }$ for fractional coordinates (Miller et al., 2024) to enforce periodicity, and mixture paths between two point masses of prior and target samples for atom types; full expressions are provided in Appendix B.

Parameterization and base distributions. We adopt clean data prediction across all modalities instead of predicting noise or velocity targets, motivated by the manifold structure of data distribution (Li & He, 2025). For fractional coordinates, we predict fractional coordinates $F _ { \theta }$ and project them onto the torus $\mathbb { T } ^ { 3 \times N }$ via proj $( F ) = F$ (mod 1). We use a uniform base distribution on $\mathrm { ~ \ i T ^ { 3 \times N } }$ for fractional coordinates. For lattice length and angles, we predict directly $L _ { \theta } ^ { l }$ and $L _ { \theta } ^ { a } { \mathrm { . } }$ , using LogNormal priors for lengths to ensure positivity (Miller et al., 2024) and uniform priors for angles. For atom types, we predict atom type logits $A _ { \theta }$ with a mask-token point mass $\delta _ { M }$ as base distribution.

Diffusion transformer. For all-atom modeling of crystals, we adopt a Diffusion Transformer (DiT) backbone (Peebles & Xie, 2023) with modality-specific time conditioning and prediction heads tailored to the proposed multimodal flow. This choice follows recent successes of transformer architectures in all-atom molecular and crystalline modeling (Joshi et al., 2025; Frank et al., 2025; Morehead et al., 2026), providing a scalable backbone that uniformly handles heterogeneous modalities through attention. We embed all modalities and add a fixed sinusoidal positional embedding PosEmb (Vaswani et al., 2017) indexed by the atom position in the proposed atom ordering (Section 3.2) to obtain a

token embedding:

$$
\begin{array}{l} z = \operatorname{Emb} (A) + \operatorname{Lin} (F) + \operatorname{Lin} (L ^ {l}) + \operatorname{Lin} (L ^ {a}) \\ \quad + \operatorname{PosEmb}, \end{array}\tag{7}
$$

where $\operatorname { L i n } ( \cdot )$ denotes modality-specific linear layer and lattice embeddings are broadcasted to all atom tokens. The joint conditioning vector for learnable layer normalization is a sum of modality-wise time embeddings

$$
c = \operatorname{TimeEmb} (t) + \operatorname{TimeEmb} (s),\tag{8}
$$

where TimeEmb(·) denotes modality-specific time embedding layer. We feed the multimodal embedding vector $z$ and the conditioning vector c into the DiT backbone, $h = \operatorname { D i T } ( z , c )$ . From the token-wise representations, we linearly predict atom type logits and fractional coordinates,

$$
A _ {\theta} = \operatorname{Lin} (h), \quad F _ {\theta} = \operatorname{Lin} (h).\tag{9}
$$

Global lattice parameters are predicted via mean pooling.

$$
L _ {\theta} ^ {l} = \mathrm{Lin} (\bar {h}), L _ {\theta} ^ {a} = \mathrm{Lin} (\bar {h}), \bar {h} = \frac {1}{N} \sum_ {i = 1} ^ {N} h _ {i}.\tag{10}
$$

The final velocity field and rate vector are constructed from these outputs as provided in Appendix B. Training and inference algorithms are listed in Appendix C. Since crystals have variable numbers of atoms, we pad sequences within a batch and use attention masks; the pooling for lattice heads is computed over non-padded atom tokens only.

Inference-time guidance. To improve sample fidelity in our multimodal flow framework, we adopt noisy guidance (NG; Rojas et al., 2025), originally introduced for diffusion score models, and apply it to the velocity field of multimodal flow as an inference-time technique for conditional generation. This follows from the probability flow ODE (Song et al., 2020), where the score function and the velocity field are deterministically related. For crystal structure prediction, the guided velocity field is given by

$$
\begin{array}{r} u _ {\mathrm{ng}} ^ {\mathrm{X}} (A _ {1}, X _ {s}, 1, s) = (1 - \omega) u ^ {\mathrm{X}} (A _ {\sigma}, X _ {s}, \sigma , s) \\ + \omega u ^ {\mathrm{X}} (A _ {1}, X _ {s}, 1, s). \end{array}\tag{11}
$$

where σ controls the corruption level of the conditioning modality and $\omega$ denotes the guidance scale, biasing inference trajectories toward the regions favored by the conditional velocity field. The noisy guidance procedure is summarized in Algorithm 3, with additional ablation and sensitivity analyses provided in Appendix E.

## 3.2. Composition- and Symmetry-Aware Atom Ordering and Hierarchical Augmentation

This subsection introduces an atom ordering and augmentation strategy for the DiT architecture, designed to support multimodal flow models by incorporating compositional and crystallographic symmetry information.

Prior work has proposed ordering atoms in crystal structures according to their Wyckoff positions for an autoregressive transformer model, leveraging crystallographic symmetry (Cao et al., 2025). While effective, directly applying Wyckoff-based ordering to a DiT-based multimodal flow model suffers from two limitations. First, in crystal structure prediction (CSP), where only the composition is given, the absence of structural symmetry information at inference time leads to ambiguity in defining the initial atom ordering for the DiT. Second, this ordering does not explicitly encode chemical information, which can limit the model’s ability to learn compositionally valid crystals.

Composition- and symmetry-aware atom ordering. To address these limitations, we propose a lexicographical atom ordering that jointly incorporates compositional and crystallographic information. As illustrated in Figure 2, we first partition atoms into groups $O = \{ g \cdot f \mid g \in G \}$ under the action of the space group G, referred to as orbits. Each orbit represents compositionally and symmetry-equivalent atomic sites sharing the same atom type and Wyckoff position.

We then impose a lexicographical ordering over these orbits, sorting them first by the Pauling electronegativity of their atom type and then by Wyckoff position, as defined in the International Tables for Crystallography (Prince, 2004). Electronegativity provides a chemical signal that correlates with bonding preferences and charge-transfer tendencies, while Wyckoff positions capture crystallographic symmetry with earlier letters indicating higher site symmetry. This ordering injects a soft inductive bias by arranging atoms in a symmetry-aligned and contiguous sequence, enabling the DiT to learn symmetry without explicit conditioning on space group or Wyckoff positions.

Augmentation via inter- and intra-orbit permutation. While the proposed ordering captures compositional and symmetry information, permutation ambiguity remains among tied orbits and atoms within the same orbit. We address this by introducing a hierarchical permutation augmentation scheme that preserves compositional and crystallographic equivalence. For each group of orbits $\mathcal { W } ^ { i } =$ $( O _ { 1 } ^ { i } , \dots , O _ { m } ^ { i } )$ sharing the same atom type and Wyckoff position in a primitive unit cell, we apply inter-orbit permutation across orbits followed by intra-orbit permutation within each orbit. This reduces the permutation space from N! to $\begin{array} { r } { \prod _ { i } | \mathcal { W } ^ { i } | ! \prod _ { j } | O _ { j } ^ { i } | ! } \end{array}$ , with a quantitative analysis provided in Appendix D. We additionally apply a global modulo translation to account for translational invariance.

Table 1. Crystal structure prediction on MP-20 and MPTS-52. MCFlow achieves the best results on MPTS-52 across all metrics and is competitive on MP-20, while achieving consistently lower RMSE. We report match rate (MR) and RMSE for single-sample (1) and multi-sample (20) generation. S/B/L denote small/base/large model sizes. Noisy guidance is applied only for single-sample generation. Bold indicates the best value within each column across all models and sampling budgets; underline indicates the best value within the single-sample group.

<table><tr><td rowspan="2">Model</td><td colspan="2">MP-20</td><td colspan="2">MPTS-52</td></tr><tr><td>MR (%) ↑</td><td>RMSE ↓</td><td>MR (%) ↑</td><td>RMSE ↓</td></tr><tr><td>CDVAE (1)</td><td>33.90</td><td>0.1045</td><td>5.34</td><td>0.2106</td></tr><tr><td>DiffCSP (1)</td><td>51.49</td><td>0.0631</td><td>12.19</td><td>0.1786</td></tr><tr><td>FlowMM (1)</td><td>61.39</td><td>0.0566</td><td>17.54</td><td>0.1726</td></tr><tr><td>CrystalFlow (1)</td><td>62.02</td><td>0.0710</td><td>21.00</td><td>0.1613</td></tr><tr><td>OMatG (1)</td><td>63.75</td><td>0.0720</td><td>25.15</td><td>0.1931</td></tr><tr><td>DiffCSP (20)</td><td>77.93</td><td>0.0492</td><td>34.02</td><td>0.1749</td></tr><tr><td>CrystalFlow (20)</td><td>78.34</td><td>0.0577</td><td>37.81</td><td>0.1584</td></tr><tr><td>MCFlow-S (1)</td><td>56.10</td><td>0.1269</td><td>22.88</td><td>0.1845</td></tr><tr><td>MCFlow-B (1)</td><td>63.14</td><td>0.0611</td><td>26.46</td><td>0.1572</td></tr><tr><td>MCFlow-L (1)</td><td>64.08</td><td>0.0561</td><td>27.16</td><td>0.1401</td></tr><tr><td>MCFlow-S (20)</td><td>77.84</td><td>0.0939</td><td>38.91</td><td>0.1717</td></tr><tr><td>MCFlow-B (20)</td><td>77.12</td><td>0.0439</td><td>41.40</td><td>0.1465</td></tr><tr><td>MCFlow-L (20)</td><td>76.08</td><td>0.0383</td><td>41.45</td><td>0.1296</td></tr></table>

## 4. Experiments

We aim to answer two research questions:

• Can a single MCFlow model achieve competitive performance across crystal structure prediction (CSP), de novo generation (DNG), and structure-conditioned atom type generation?

• Do the proposed composition- and symmetry-aware atom ordering and symmetry-preserving hierarchical permutation augmentations enable a transformer-based model to capture crystallographic constraints without relying on explicit symmetry templates?

To this end, we evaluate MCFlow on all three tasks using the same trained model and conduct ablation studies to assess the contribution of each component. Detailed experimenta configurations and metrics are in Appendices F and G.

Table 2. De novo generation evaluated on LeMat-GenBench (Betala et al., 2025) with MP-20 training. MCFlow achieves competitive or superior performance across most metrics both with and without MLIP pre-relaxation. Reported values are averaged over an ensemble of three MLIPs (MACE-MP, UMA, Orb-v3) with LeMat-Bulk as the reference set, with all percentages computed over the 2,500 submitted structures following the LeMat-GenBench convention. Standard deviations are computed across the 2,500 generated structures, averaged over the three MLIPs. SUN and MSUN values are reported as percentage (count). Results are organized into two groups: models with and without MLIP pre-relaxation; MCFlow uses Orb-v3 for pre-relaxation. Bold and underline indicate the best and second-best results within each group.

<table><tr><td rowspan="2">Model</td><td rowspan="2"># Params</td><td rowspan="2">Valid (%) ↑</td><td rowspan="2">Unique (%) ↑</td><td rowspan="2">Novel (%) ↑</td><td colspan="3">Energy-based</td><td colspan="2">Stability</td><td colspan="2">Metastability</td></tr><tr><td> $E_{f}$ (eV) ↓</td><td> $E_{\text{hull}}$  (eV) ↓</td><td>RMSD (Å) ↓</td><td>Stable (%) ↑</td><td>SUN (%) ↑</td><td>Meta (%) ↑</td><td>MSUN (%) ↑</td></tr><tr><td colspan="12">With pre-relaxation</td></tr><tr><td>MatterGen</td><td>47M</td><td>95.7</td><td>95.1</td><td>70.5</td><td>-0.70 ± 0.79</td><td>0.18 ± 0.18</td><td>0.39 ± 0.50</td><td>2.0</td><td>0.2 (6)</td><td>33.4</td><td>15.0</td></tr><tr><td>PLaID++</td><td>7B</td><td>96.0</td><td>77.8</td><td>24.2</td><td>-0.50 ± 0.44</td><td>0.09 ± 0.16</td><td>0.13 ± 0.29</td><td>12.4</td><td>1.0 (26)</td><td>60.7</td><td>7.6</td></tr><tr><td>WyFormer</td><td>8B</td><td>93.4</td><td>93.0</td><td>66.4</td><td>-0.43 ± 0.95</td><td>0.50 ± 0.51</td><td>0.81 ± 0.98</td><td>0.5</td><td>0.1 (3)</td><td>15.7</td><td>1.9</td></tr><tr><td>WyFormer-DFT</td><td>8B</td><td>95.2</td><td>95.0</td><td>66.4</td><td>-0.67 ± 0.91</td><td>0.27 ± 0.36</td><td>0.42 ± 0.60</td><td>3.7</td><td>0.4 (9)</td><td>24.8</td><td>7.8</td></tr><tr><td>MCFlow-S</td><td>34M</td><td>97.2</td><td>96.3</td><td>52.2</td><td>-0.85 ± 0.84</td><td>0.10 ± 0.12</td><td>0.16 ± 0.27</td><td>11.7</td><td>0.7 (17)</td><td>49.5</td><td>18.9</td></tr><tr><td>MCFlow-B</td><td>134M</td><td>97.7</td><td>95.5</td><td>25.4</td><td>-0.91 ± 0.85</td><td>0.05 ± 0.10</td><td>0.08 ± 0.18</td><td>17.6</td><td>0.7 (17)</td><td>64.3</td><td>11.9</td></tr><tr><td>MCFlow-L</td><td>464M</td><td>98.6</td><td>95.2</td><td>18.6</td><td>-0.93 ± 0.87</td><td>0.04 ± 0.08</td><td>0.06 ± 0.15</td><td>18.8</td><td>0.5 (13)</td><td>68.3</td><td>9.3</td></tr><tr><td colspan="12">Without pre-relaxation</td></tr><tr><td>ADiT</td><td>180M</td><td>90.6</td><td>87.8</td><td>26.0</td><td>-0.73 ± 0.93</td><td>0.33 ± 0.45</td><td>0.38 ± 0.40</td><td>0.4</td><td>0.0 (0)</td><td>36.5</td><td>1.0</td></tr><tr><td>Crystal-GFN</td><td>1M</td><td>51.7</td><td>51.7</td><td>51.7</td><td>-1.30 ± 2.63</td><td>2.09 ± 2.38</td><td>1.87 ± 0.97</td><td>0.0</td><td>0.0 (0)</td><td>0.0</td><td>0.0</td></tr><tr><td>CrystalFormer</td><td>5M</td><td>69.9</td><td>69.4</td><td>31.8</td><td>-0.17 ± 1.48</td><td>0.70 ± 1.33</td><td>0.66 ± 1.05</td><td>1.4</td><td>0.0 (0)</td><td>28.8</td><td>3.1</td></tr><tr><td>DiffCSP</td><td>12M</td><td>95.7</td><td>94.8</td><td>66.2</td><td>-0.64 ± 0.96</td><td>0.28 ± 0.56</td><td>0.59 ± 0.63</td><td>2.3</td><td>0.1 (3)</td><td>29.8</td><td>8.5</td></tr><tr><td>DiffCSP++</td><td>12M</td><td>95.3</td><td>95.1</td><td>62.0</td><td>-0.52 ± 0.87</td><td>0.41 ± 0.44</td><td>0.69 ± 0.82</td><td>1.0</td><td>0.2 (4)</td><td>26.4</td><td>5.0</td></tr><tr><td>LLaMat2-CIF</td><td>7B</td><td>84.4</td><td>81.4</td><td>30.0</td><td>-0.47 ± 1.01</td><td>0.44 ± 0.71</td><td>0.54 ± 0.71</td><td>0.7</td><td>0.1 (3)</td><td>34.7</td><td>2.1</td></tr><tr><td>LLaMat3-CIF</td><td>8B</td><td>15.4</td><td>15.2</td><td>10.5</td><td>0.74 ± 2.69</td><td>1.71 ± 2.48</td><td>1.01 ± 1.10</td><td>0.1</td><td>0.0 (0)</td><td>2.1</td><td>0.2</td></tr><tr><td>SymmCD</td><td>12M</td><td>73.4</td><td>73.0</td><td>47.0</td><td>-0.02 ± 1.22</td><td>0.88 ± 1.07</td><td>0.87 ± 1.09</td><td>1.4</td><td>0.1 (2)</td><td>18.6</td><td>2.4</td></tr><tr><td>MCFlow-S</td><td>34M</td><td>86.5</td><td>85.8</td><td>48.2</td><td>-0.42 ± 0.95</td><td>0.49 ± 0.59</td><td>0.64 ± 0.61</td><td>1.2</td><td>0.1 (2)</td><td>30.7</td><td>2.5</td></tr><tr><td>MCFlow-B</td><td>134M</td><td>93.3</td><td>91.2</td><td>25.1</td><td>-0.76 ± 0.88</td><td>0.18 ± 0.35</td><td>0.29 ± 0.44</td><td>4.6</td><td>0.2 (4)</td><td>60.4</td><td>3.2</td></tr><tr><td>MCFlow-L</td><td>464M</td><td>96.0</td><td>92.9</td><td>19.4</td><td>-0.84 ± 0.88</td><td>0.13 ± 0.27</td><td>0.23 ± 0.37</td><td>4.9</td><td>0.1 (2)</td><td>69.7</td><td>3.7</td></tr></table>

Dataset. Our main evaluation uses two inorganic crystal benchmarks that support all three tasks (CSP, DNG, ATG): MP-20 (Xie et al., 2022) and MPTS-52 (Baird et al., 2024). MP-20 comprises all materials from the Materials Project database (Jain et al., 2013) as of July 2021 that contain no more than 20 atoms per unit cell and reside within 0.08 eV/atom of the convex hull energy. We also test on MPTS-52, a dataset consisting of structures with up to 52 atoms per unit cell. For both datasets, we follow a consistent 60/20/20 ratio for training, validation, and test sets. MPTS-52 dataset is partitioned into time slices based on their initial publication year to reflect a chronological discovery.

Setup. MCFlow is based on a Diffusion Transformer (DiT) backbone (Peebles & Xie, 2023) for all-atom crystal modeling. We evaluate three model scales: small (34M parameters, hidden dimension 384, 6 attention heads, 12 layers), base (134M parameters, 768 dimension, 12 heads, 12 layers), and large (464M parameters, 1024 dimension, 16 heads, 24 layers), denoted as MCFlow-S, -B, and -L, respectively. Throughout this paper, MCFlow refers to the base model unless its scale is explicitly stated. Detailed model, training, and inference configurations are provided in Appendix F. Computational cost analysis is provided in Table H.1.

## 4.1. Crystal Structure Prediction

CSP predicts stable crystal structures given a chemical composition: the number of atoms and their types.

Metrics. Following the metric calculation of Jiao et al. (2023); Miller et al. (2024), we evaluate the accuracy of the generated samples against the ground truth structures of the test set using the StructureMatcher (Ong et al., 2013). We report the Match Rate (MR), defined as the fraction of valid candidates that match their ground truth counterparts. For matched pairs, we also calculate the Root Mean Square Error (RMSE) to assess the precision of the predicted atomic locations within the unit cell. We additionally report METRe (Martirossyan et al., 2025) on a polymorph-aware MP-20 split, which accounts for compositions admitting multiple stable structures (Table H.2).

Baselines. We compare MCFlow against baselines: CD-VAE (Xie et al., 2022), DiffCSP (Jiao et al., 2023), FlowMM (Miller et al., 2024), CrystalFlow (Luo et al., 2025), and OMatG (Hoellmer et al., 2025), for which we report the best-performing LinearODE variant. We exclude FlowLLM (Sriram et al., 2024), SymmCD (Levy et al., 2025), and ADiT (Joshi et al., 2025), as they do not support CSP. We also exclude DiffCSP++ (Jiao et al., 2024), SGEquiDiff (Chang et al., 2025), and SGFM (Puny et al., 2025), which rely on structural templates extracted from the target structure or retrieved via CSPML (Kusaba et al., 2022). For a given composition, multiple templates often exist, while one template leads to a nearly unique stable structure (Kazeev et al., 2025), making template-conditioned generation a different problem setting from full CSP. We further compare our method under target-template filtering against these target template-conditioned methods (Table H.3).

![](images/451f3e2a54cca2886381f81d6d6c7db24de09d4e6ea2aafaf7dd05ffbecb704e.jpg)  
Figure 3. Effect of the number of integration steps on performance. MCFlow reaches competitive crystal structure prediction (CSP) match rate and de novo generation (DNG) validity with far fewer integration steps than FlowMM and DiffCSP.

Results. MCFlow achieves competitive performance on MP-20 and improved performance on MPTS-52, which contains larger unit cells (Table 1). The proposed ordering and augmentation drive these gains (Tables 5 and H.4); the larger margin on MPTS-52 reflects the DiT’s scaling advantage on longer sequences. MCFlow saturates significantly earlier than FlowMM and DiffCSP in CSP match rate (Figure 3). We also observe consistent scaling behavior across model sizes, as detailed in Figure H.1; on MP-20, multi-sample match rate saturates around the base model while RMSE continues to improve with scale, whereas MPTS-52 benefits from scale across both metrics. Noisy guidance (NG) further improves single-sample generation accuracy, as demonstrated by the ablation study in Appendix E. Further qualitative samples illustrating structural diversity are provided in Appendix I. MCFlow also attains the highest polymorphaware match rate (Table H.2) and leads under both filtered and unfiltered match rate evaluations (Table H.5).

## 4.2. De Novo Generation

In the DNG task, the model generates atom types, lattice parameters, and fractional coordinates at once.

Metrics. We evaluate DNG using the standardized LeMat-GenBench (Betala et al., 2025) protocol, which provides a unified evaluation pipeline across models. All metrics are computed for 2,500 sampled crystals using an ensemble of three MLIPs—MACE-MP (Batatia et al., 2025),

UMA (Wood et al., 2025), Orb-v3 (Rhodes et al., 2025)— with LeMat-Bulk (Siron et al., 2025) as the reference set. We report validity, uniqueness, novelty, formation energy $( E _ { f } ) _ { : }$ , energy above hull $( E _ { \mathrm { { h u l l } } } )$ , relaxation RMSD, stability $( E _ { \mathrm { h u l l } } ~ \leq ~ 0 ~ \mathrm { e V / a t o m } )$ , metastability $( 0 < E _ { \mathrm { h u l l } } \le 0 . 1 $ eV/atom, disjoint from stability), S.U.N., and MS.U.N. rates (definitions in Appendix G).

Baselines. We compare MCFlow against representative crystal generative models on LeMat-GenBench, including MatterGen (Zeni et al., 2025), PlaID++ (Xu et al., 2025), WyFormer (Kazeev et al., 2025), DiffCSP (Jiao et al., 2023), DiffCSP++ (Jiao et al., 2024), ADiT (Joshi et al., 2025), LLaMat-2/3 (Mishra et al., 2026), SymmCD (Levy et al., 2025), CrystalFormer (Cao et al., 2025), and Crystal-GFN (Hernandez-Garcia et al., 2023).

Results. MCFlow achieves strong performance on LeMat-GenBench across both evaluation groups (Table 2). MCFlow leads on most metrics with and without MLIP pre-relaxation, particularly on stability-related ones (stability, metastability, $E _ { \mathrm { h u l l } } )$ , which we attribute to the proposed ordering combined with the DiT backbone. Under pre-relaxation, we further observe a stability–novelty trade-off across model scales: larger variants produce more stable but less novel samples, and MCFlow-S consequently leads MS.U.N. by retaining sample diversity. Notably, MCFlow better captures crystallographic symmetry distributions over space groups and Wyckoff properties, whereas FlowMM and ADiT exhibit mode collapse toward lower-symmetry groups such as P1 (Figure 4). These results indicate that MCFlow internalizes crystallographic symmetry from data without explicit symmetry constraints.

MCFlow also produces geometrically stable samples. The distribution profiles in Figure 5 demonstrate that MCFlow samples are closer to local energy minima as a population, exhibiting shorter relaxation trajectories and lower $E _ { \mathrm { h u l l } }$ values than the baselines. MCFlow achieves competitive performance with a relatively small number of integration steps (Figure 3). MCFlow maintains high structural and compositional validity on the larger MPTS-52 dataset (Table H.6). While different DNG metrics exhibit varying trends across model sizes, validity shows consistent improvement, as detailed in Figure H.1. Additional qualitative samples are provided in Appendix I.

## 4.3. Atom Type Generation

We consider the atom type generation task, abbreviated ATG, where we generate atom types conditioned on a crystal structure to demonstrate that the proposed multimodal flow model naturally supports structure-to-composition generation using the same model. This setting reflects a common case in materials datasets, where nearly identical crystal structures can support multiple chemically valid compositions. As a result, it is particularly relevant for exploring atomic substitution patterns within a fixed structure. To our knowledge, structure-conditioned ATG has not been studied as a stand-alone generative task in prior crystal generative modeling work; we therefore adapt the deterministic property-prediction model CGCNN (Xie & Grossman, 2018) and the generative model FlowMM (Miller et al., 2024) to the ATG task as reference points for compositional validity and accuracy.

![](images/0016246363392ace8f83e1a52d6da0a549e01cbffa8b773f48e1c24373f6785b.jpg)

Wyckoff multiplicity  
![](images/fb0dd09e2b92421019a471a27fc85814d0a61910414f56decfd38efb6c3a34ca.jpg)  
Wyckoff dimensionality  
Figure 4. Distributions of crystallographic symmetry properties. MCFlow better captures crystallographic symmetry distributions than FlowMM and ADiT. From left to right, panels show the distributions of space groups (P1, Fm<sup>¯</sup>3m, C2/m, P6 /mmc, I4/mmm, Pnma, R<sup>¯</sup>3m, Cmcm, Pm<sup>¯</sup>3m, P4/mmm, $\mathrm { P } \bar { 1 } , \ldots . ) ,$ , Wyckoff multiplicity (1, 2, 3, 4, 6), and Wyckoff dimensionality (0, 1, 2, 3). Space groups and Wyckoff positions are determined using the SpaceGroupAnalyzer module in pymatgen with distance of 0.1 A.<sup>˚</sup>

![](images/4235f88bf7890e614a723582c829853d07d5b661c7dc7c434b768d9cd0532054.jpg)

![](images/5691bb43f06f84dcc04331e7400576f8f7a852b5f510da3c2851dd0234b80bbf.jpg)

![](images/914a96fbf349006eb5aac1207818e157b68d44392d4695da0c8a8e71ce4008d5.jpg)  
Figure 5. Distributions of relaxed structures. MCFlow samples are closer to local energy minima than FlowMM and ADiT, with smaller relaxation RMSE, fewer convergence steps, and lower $E _ { \mathrm { h u l l } }$ . From left to right, plots show distributions of convergence steps, RMSE between initial and relaxed structures, and $E _ { \mathrm { h u l l } }$ along CHGNet (Deng et al., 2023) geometry optimization trajectories. The convergence rates are 99.73/60.79/87.65/99.54% for MCFlow/FlowMM/ADiT/ADiT Joint.

Table 3. Atom type generation on MP-20 and MPTS-52. MCFlow shows higher compositional validity (Comp) and MR than the baselines when sampling multiple candidates per structure. Comp follows Xie et al. (2022); details in Appendix G.

<table><tr><td rowspan="2">Model</td><td colspan="2">MP-20</td><td colspan="2">MPTS-52</td></tr><tr><td>Comp (%) ↑</td><td>MR (%) ↑</td><td>Comp (%) ↑</td><td>MR (%) ↑</td></tr><tr><td>CGCNN</td><td>87.06</td><td>4.71</td><td>82.08</td><td>3.50</td></tr><tr><td>FlowMM (1)</td><td>83.39</td><td>2.40</td><td>76.12</td><td>0.88</td></tr><tr><td>MCFlow-S (1)</td><td>88.97</td><td>1.57</td><td>83.14</td><td>1.01</td></tr><tr><td>MCFlow-B (1)</td><td>90.17</td><td>3.12</td><td>83.56</td><td>1.20</td></tr><tr><td>MCFlow-L (1)</td><td>90.07</td><td>3.32</td><td>83.67</td><td>1.24</td></tr><tr><td>MCFlow-S (20)</td><td>88.71</td><td>15.34</td><td>83.22</td><td>7.22</td></tr><tr><td>MCFlow-B (20)</td><td>90.22</td><td>14.73</td><td>84.17</td><td>5.72</td></tr><tr><td>MCFlow-L (20)</td><td>90.23</td><td>15.30</td><td>84.25</td><td>7.20</td></tr></table>

Results. MCFlow generates compositionally valid and diverse atom types when conditioned on a fixed crystal structure. Compared to the baselines, MCFlow exhibits greater diversity across multiple samples per structure while maintaining higher compositional validity (Table 3). Further qualitative samples illustrating compositional diversity in atom type generation are provided in Appendix I. These results illustrate that a single fixed crystal structure can be compatible with multiple valid compositions.

Atom type substitution. Building on atom type generation, MCFlow can perform atom type substitution: at each ATG step, we sample atom types from the CTMC posterior and overwrite the atom types at the known sites with given types, so only the masked sites are sampled. Across four structurally and functionally diverse MP-20 test-set materials—a cubic Pm<sup>¯</sup>3m perovskite oxide $\left( \mathrm { { A c G a O } _ { 3 } } \right)$ , an orthorhombic Pnma silicide intermetallic for hydrogen storage $( \mathrm { Z r _ { 4 } F e _ { 4 } S i _ { 4 } } )$ , a cubic Fm<sup>¯</sup>3m full Heusler spintronic halfmetal $\left( \mathbf { M } \mathbf { n } _ { 2 } \mathbf { V } \mathbf { G } \mathbf { a } \right)$ , and a cubic Fd<sup>¯</sup>3m spinel photocatalyst $\mathrm { ( C a _ { 2 } I n _ { 4 } O _ { 8 } ) }$ masking one element and drawing 100 samples yields chemically meaningful top substitutions (Table 4): the top-3 predicted elements mostly correspond to known Materials Project entries that share the same space group as the original structure. This indicates that MCFlow has learned physically meaningful atom substitution patterns from data, without substitution rules.

## 4.4. Ablation Studies

We investigate the impact of composition- and symmetryaware atom ordering and inter- and intra-orbit permutation augmentation to quantify component contributions. We evaluate these strategies using Match Rate and RMSE for CSP, and structural and compositional validity for DNG.

Table 4. Atom type substitutions across four MP-20 test-set materials. MCFlow recovers chemically meaningful substitutions in different applications: the top-3 predicted elements mostly correspond to known materials sharing the same space group as the original structure. For each case, we mask one element type and draw 100 samples using inference-time guidance built on atom type generation. The four parent structures, all drawn from the MP-20 test set, are $\mathrm { \ A c \bar { G } a O _ { 3 } }$ (mp-1183053, cubic Pm<sup>¯</sup>3m perovskite oxide), $\mathrm { \bar { Z } r _ { 4 } F e _ { 4 } S i _ { 4 } }$ (mp-1102452, orthorhombic Pnma silicide intermetallic for hydrogen storage), Mn VGa (mp-21235, cubic Fm<sup>¯</sup>3m full Heusler spintronic half-metal), and $\mathrm { C a _ { 2 } I n _ { 4 } O _ { 8 } }$ (mp-22766, cubic Fd<sup>¯</sup>3m spinel photocatalyst). A blank in the MP ID column means no matching Materials Project entry exists; $\mathrm { ~ a ~ } ^ { 6 6 } - \ '$ in the Split column means the entry is not in MP-20.

<table><tr><td rowspan="2">Rank</td><td colspan="4"> $AcGaO_3$  (mask Ac)</td><td colspan="4"> $Zr_4Fe_4Si_4$  (mask Fe)</td><td colspan="4"> $Mn_2VGa$  (mask V)</td><td colspan="4"> $Ca_2In_4O_8$  (mask Ca)</td></tr><tr><td>Element</td><td>Freq (%)</td><td>MP ID</td><td>Split</td><td>Element</td><td>Freq (%)</td><td>MP ID</td><td>Split</td><td>Element</td><td>Freq (%)</td><td>MP ID</td><td>Split</td><td>Element</td><td>Freq (%)</td><td>MP ID</td><td>Split</td></tr><tr><td>1</td><td>Ac</td><td>23</td><td>1183053</td><td>Test</td><td>Co</td><td>40</td><td>1102565</td><td>Test</td><td>Mn</td><td>23</td><td>999550</td><td>—</td><td>Mn</td><td>32</td><td>35162</td><td>Train</td></tr><tr><td>2</td><td>Yb</td><td>22</td><td>1187561</td><td>—</td><td>Cu</td><td>32</td><td>22522</td><td>Train</td><td>V</td><td>16</td><td>21235</td><td>Test</td><td>Ca</td><td>19</td><td>22766</td><td>Test</td></tr><tr><td>3</td><td>Sr</td><td>10</td><td></td><td>—</td><td>Ni</td><td>19</td><td>1103272</td><td>Val</td><td>Nb</td><td>15</td><td>1185972</td><td>Train</td><td>Cd</td><td>12</td><td>19803</td><td>Val</td></tr></table>

Table 5. Ablation results on MP-20 and MPTS-52. Removing the proposed hierarchical permutation augmentation and atom ordering leads to consistent performance degradation across tasks. Rows denote cumulative ablations from the full MCFlow model by removing inter-orbit permutation (− Inter), intra-orbit permutation (− Intra), and positional embedding (− PosEmb). MR and RMSE are reported for CSP, while Struct and Comp denote structural and compositional validity for DNG; details in Appendix G.

<table><tr><td rowspan="2">Model</td><td colspan="4">MP-20</td><td colspan="4">MPTS-52</td></tr><tr><td>MR</td><td>RMSE</td><td>Struct</td><td>Comp</td><td>MR</td><td>RMSE</td><td>Struct</td><td>Comp</td></tr><tr><td>MCFlow</td><td>63.14</td><td>0.0611</td><td>99.44</td><td>89.85</td><td>26.46</td><td>0.1572</td><td>98.34</td><td>85.57</td></tr><tr><td>- Inter</td><td>60.41</td><td>0.0772</td><td>99.48</td><td>89.64</td><td>22.80</td><td>0.1927</td><td>98.12</td><td>85.20</td></tr><tr><td>- Intra</td><td>58.54</td><td>0.1023</td><td>99.35</td><td>89.30</td><td>18.80</td><td>0.2231</td><td>97.70</td><td>84.83</td></tr><tr><td>- PosEmb</td><td>54.83</td><td>0.0979</td><td>99.48</td><td>85.30</td><td>16.44</td><td>0.2105</td><td>98.20</td><td>75.20</td></tr></table>

Results. Lexicographical ordering based on electronegativity and Wyckoff position provides compositional and crystallographic priors that are exploited by the DiT model, as shown in Table 5. The PosEmb ablation removes explicit positional information from the sequence representation to assess the contribution of the proposed atom ordering. The resulting performance degradation indicates that the ordering encodes compositional and symmetry information (Table 5). Inter- and intra-orbit permutation augmentation further improves performance by promoting robustness to symmetry-preserving permutations within this ordering. Furthermore, electronegativity-based ordering consistently outperforms atomic numbers, and the proposed hierarchical augmentation significantly outperforms full N! random permutation (Table H.4). We also show that unified training matches CSP-only training (Table H.7), and that decoupled time axes are critical for CSP: coupling t=s substantially degrades CSP performance, and DiffCSP/FlowMM adapted to CSP fail to effectively condition on fixed compositions due to their coupled noise schedules (Table H.8).

## 5. Conclusion

We introduced MCFlow, a unified multimodal flow framework that formulates crystal generation tasks as different inference trajectories through a single joint generative model. By decoupling flow time axes for atom types and crystal structures, MCFlow enables flexible conditional generation, allowing crystal structure prediction, de novo generation, and atom type generation to be realized within a single model without task-specific architectures or retraining.

To instantiate this unified framework in an all-atom transformer architecture, we proposed a composition- and symmetry-aware atom ordering together with hierarchical permutation augmentation, providing a soft inductive bias that allows composition and crystallographic symmetry to be learned directly from data without explicit templates. Experiments demonstrate that a single MCFlow model achieves competitive performance across multiple crystal generation tasks, while reducing collapse toward low-symmetry space groups compared to existing baselines.

Limitations. The composition- and symmetry-aware ordering exploits crystallographic symmetry and is therefore inapplicable to amorphous or disordered systems, which would require alternative inductive biases not relying on well-defined space groups. We further observe a stability– novelty trade-off across model scales (Table 2): larger variants yield more stable but less novel samples, biasing generation toward known regions of materials space.

A natural next step is extending the any-to-any formulation to material property modalities, enabling propertyconditioned generation within the same framework. A complementary direction is integrating MCFlow into agentbased, closed-loop materials discovery (Takahara et al., 2025), where its flexible generation modes can propose candidates under different conditioning settings.

## Impact Statement

MCFlow offers a computational tool for discovering nextgeneration materials, with applications including solid-state electrolytes, green-hydrogen catalysts, and advanced semiconductors. By enabling any-to-any modality generation in a single model, it supports diverse materials generation tasks without task-specific architectures.

## References

Baird, S. G., Sayeed, H. M., and Riebesell, J. sparksbaird/matbench-genmetrics. https://github.com/ sparks-baird/matbench-genmetrics, 2024. [Accessed 03-05-2024].

Batatia, I., Benner, P., Chiang, Y., Elena, A. M., Kovacs,´ D. P., Riebesell, J., et al. A foundation model for atomistic materials chemistry. The Journal of Chemical Physics, 163(18):184110, 2025.

Betala, S., Gleason, S. P., Ramlaoui, A., Xu, A., Channing, G., Levy, D., Fourrier, C., Kazeev, N., Joshi, C. K., Kaba, S.-O., Therrien, F., Hernandez-Garcia, A., Mercado, R., Krishnan, N. M. A., and Duval, A. LeMat-GenBench: A unified evaluation framework for crystal generative models. In NeurIPS Workshop on AI for Accelerated Materials Design (AI4Mat), 2025.

Butler, K. T., Davies, D. W., Cartwright, H., Isayev, O., and Walsh, A. Machine learning for molecular and materials science. Nature, 559(7715):547–555, 2018.

Campbell, A., Yim, J., Barzilay, R., Rainforth, T., and Jaakkola, T. Generative flows on discrete state-spaces: Enabling multimodal flows with applications to protein codesign. In International Conference on Machine Learning, pp. 5453–5512. PMLR, 2024.

Cao, Z., Luo, X., Lv, J., and Wang, L. Space group informed transformer for crystalline materials generation. Science Bulletin, 2025.

Chang, R., Pak, A., Guerra, A., Zhan, N., Richardson, N., Ertekin, E., and Adams, R. P. Space group equivariant crystal diffusion. In Advances in Neural Information Processing Systems, 2025.

Chen, R. T. and Lipman, Y. Riemannian flow matching on general geometries. In The Twelfth International Conference on Learning Representations, 2024. URL https: //openreview.net/forum?id=g7ohDlTITL.

Chen, R. T., Rubanova, Y., Bettencourt, J., and Duvenaud, D. K. Neural ordinary differential equations. Advances in neural information processing systems, 31, 2018.

Das, K., Khastagir, S., Goyal, P., Lee, S.-C., Bhattacharjee, S., and Ganguly, N. Periodic materials generation using text-guided joint diffusion model. In International Conference on Learning Representations, 2025.

Deng, B., Zhong, P., Jun, K., Riebesell, J., Han, K., Bartel, C. J., and Ceder, G. CHGNet as a pretrained universal neural network potential for charge-informed atomistic modelling. Nature Machine Intelligence, 5(9):1031–1041, 2023.

Ding, Q., Miret, S., and Liu, B. MatExpert: Decomposing materials discovery by mimicking human experts. arXiv preprint arXiv:2410.21317, 2024.

Frank, J. T., Ripken, W., Lied, G., MA<sup>˜</sup> zller, K.-R., Unke,ˇ O. T., and Chmiela, S. Sampling 3d molecular conformers with diffusion transformers. arXiv preprint arXiv:2506.15378, 2025.

Glass, C. W., Oganov, A. R., and Hansen, N. USPEX— evolutionary crystal structure prediction. Computer physics communications, 175(11-12):713–720, 2006.

Grosse-Kunstleve, R. W., Sauter, N. K., and Adams, P. D. Numerically stable algorithms for the computation of reduced unit cells. Acta Crystallographica Section A: Foundations of Crystallography, 60(1):1–6, 2004.

Gruver, N., Sriram, A., Madotto, A., Wilson, A. G., Zitnick, C. L., and Ulissi, Z. Fine-tuned language models generate stable inorganic materials as text. In International Conference on Learning Representations, 2024.

Hernandez-Garcia, A., Duval, A., Volokhova, A., Bengio, Y., Sharma, D., Carrier, P. L., Benabed, Y., Koziarski, M., Schmidt, V., Rignanese, G.-M., De Breuck, P.-P., and Clancy, P. Crystal-GFN: Sampling crystals with desirable properties and constraints. arXiv preprint arXiv:2310.04925, 2023.

Hiller, H. Crystallography and cohomology of groups. The American Mathematical Monthly, 93(10):765–779, 1986.

Hoellmer, P., Egg, T., Martirossyan, M. M., Fuemmeler, E., Shui, Z., Gupta, A., Prakash, P., Roitberg, A., Liu, M., Karypis, G., Transtrum, M., Hennig, R. G., Tadmor, E. B., and Martiniani, S. Open materials generation with stochastic interpolants. In International Conference on Machine Learning, 2025. URL https://arxiv. org/abs/2502.02582.

Holderrieth, P., Havasi, M., Yim, J., Shaul, N., Gat, I., Jaakkola, T., Karrer, B., Chen, R. T., and Lipman, Y. Generator matching: Generative modeling with arbitrary markov processes. arXiv preprint arXiv:2410.20587, 2024.

Jain, A., Ong, S. P., Hautier, G., Chen, W., Richards, W. D., Dacek, S., Cholia, S., Gunter, D., Skinner, D., Ceder, G., et al. Commentary: The materials project: A materials genome approach to accelerating materials innovation. APL materials, 1(1):011002, 2013.

Jiao, R., Huang, W., Lin, P., Han, J., Chen, P., Lu, Y., and Liu, Y. Crystal structure prediction by joint equivariant diffusion. In Advances in Neural Information Processing Systems, 2023. URL https://arxiv.org/abs/ 2309.04475.

Jiao, R., Huang, W., Liu, Y., Zhao, D., and Liu, Y. Space group constrained crystal generation. In International Conference on Learning Representations, 2024. URL https://arxiv.org/abs/2402.03992.

Joshi, C. K., Fu, X., Liao, Y.-L., Gharakhanyan, V., Miller, B. K., Sriram, A., and Ulissi, Z. W. All-atom diffusion transformers: Unified generative modelling of molecules and materials. In Forty-second International Conference on Machine Learning, 2025.

Kazeev, N., Nong, W., Romanov, I., Zhu, R., Ustyuzhanin, A. E., Yamazaki, S., and Hippalgaonkar, K. Wyckoff transformer: Generation of symmetric crystals. In Fortysecond International Conference on Machine Learning, 2025.

Kelvinius, F. E., Andersson, O. B., Parackal, A. S., Qian, D., Armiento, R., and Lindsten, F. Wyckoffdiff–a generative diffusion model for crystal symmetry. In Forty-second International Conference on Machine Learning, 2025.

Khastagir, S., Das, K., Goyal, P., Lee, S.-C., Bhattacharjee, S., and Ganguly, N. LLM meets diffusion: A hybrid framework for crystal material generation. In Advances in Neural Information Processing Systems, 2025.

Kim, M., Kim, N., Kim, H., and Ahn, S. CatFlow: Cogeneration of slab-adsorbate systems via flow matching. arXiv preprint arXiv:2602.05372, 2026a.

Kim, N., Kim, H., Yu, S., Kim, M., Kim, S., and Ahn, S. AtomMOF: All-atom flow matching for MOF-adsorbate structure prediction. arXiv preprint arXiv:2602.07351, 2026b.

Kim, N., Kim, S., and Ahn, S. Flexible MOF generation with torsion-aware flow matching. Advances in Neural Information Processing Systems, 38:13790–13820, 2026c.

Kusaba, M., Liu, C., and Yoshida, R. Crystal structure prediction with machine learning-based element substitution. Computational Materials Science, 211:111496, 2022.

Levy, D., Panigrahi, S. S., Kaba, S.-O., Zhu, Q., Lee, K. L. K., Galkin, M., Miret, S., and Ravanbakhsh, S. Symmcd: Symmetry-preserving crystal generation with diffusion models. In International Conference on Learning Representations, 2025. URL https://arxiv. org/abs/2502.03638.

Li, T. and He, K. Back to basics: Let denoising generative models denoise. arXiv preprint arXiv:2511.13720, 2025.

Lipman, Y., Chen, R. T., Ben-Hamu, H., Nickel, M., and Le, M. Flow matching for generative modeling. In The Eleventh International Conference on Learning Representations, 2022.

Lipman, Y., Havasi, M., Holderrieth, P., Shaul, N., Le, M., Karrer, B., Chen, R. T. Q., Lopez-Paz, D., Ben-Hamu, H., and Gat, I. Flow matching guide and code, 2024. URL https://arxiv.org/abs/2412.06264.

Liu, Q. Rectified flow: A marginal preserving approach to optimal transport, 2022. URL https://arxiv.org/ abs/2209.14577.

Loshchilov, I. and Hutter, F. Decoupled weight decay regularization. In International Conference on Learning Representations, 2019.

Luo, X., Wang, Z., Wang, Q., Shao, X., Lv, J., Wang, L., Wang, Y., and Ma, Y. Crystalflow: A flow-based generative model for crystalline materials. Nature Communications, 16(1):9267, 2025.

Martirossyan, M. M., Egg, T., Hoellmer, P., Karypis, G., Transtrum, M., Roitberg, A., Liu, M., Hennig, R. G., Tadmor, E. B., and Martiniani, S. All that structure matches does not glitter. In Advances in Neural Information Processing Systems, 2025.

Miller, B. K., Chen, R. T. Q., Sriram, A., and Wood, B. M. Flowmm: Generating materials with riemannian flow matching. In International Conference on Machine Learning, 2024. URL https://arxiv.org/abs/2406. 04713.

Mishra, V., Singh, S., Ahlawat, D., Zaki, M., Bihani, V., Grover, H. S., Mishra, B., Miret, S., Mausam, and Krishnan, N. M. A. A family of large language models for materials research with insights into model adaptability in continued pretraining. Nature Machine Intelligence, 8: 435–448, 2026.

Morehead, A., Cretu, M., Panescu, A., Anand, R., Weiler, M., Perez, T., Blau, S., Farrell, S., Bhimji, W., Jain, A., Sahasrabuddhe, H., Lio, P., Jaakkola, T., Gomez-Bombarelli, R., Ying, R., Erichson, N. B., and Mahoney, M. W. Zatom-1: A multimodal flow foundation model for 3D molecules and materials. arXiv preprint arXiv:2602.22251, 2026.

Noh, J., Kim, J., Stein, H. S., Sanchez-Lengeling, B., Gregoire, J. M., Aspuru-Guzik, A., and Jung, Y. Inverse design of solid-state materials via a continuous representation. Matter, 1(5):1370–1384, 2019.

Nouira, A., Sokolovska, N., and Crivello, J.-C. Crystalgan: learning to discover crystallographic structures with generative adversarial networks. arXiv preprint arXiv:1810.11203, 2018.

Ong, S. P., Richards, W. D., Jain, A., Hautier, G., Kocher, M., Cholia, S., Gunter, D., Chevrier, V. L., Persson, K. A., and Ceder, G. Python materials genomics (pymatgen): A robust, open-source python library for materials analysis. Computational Materials Science, 68:314–319, 2013.

Park, H., Onwuli, A., and Walsh, A. Exploration of crystal chemical space using text-guided generative artificial intelligence. Nature Communications, 16(1), 2025.

Peebles, W. and Xie, S. Scalable diffusion models with transformers. In Proceedings ofthe IEEE/CVF International Conference on Computer Vision, pp. 4195–4205, 2023.

Pickard, C. J. and Needs, R. Ab initio random structure searching. Journal ofPhysics: Condensed Matter, 23(5): 053201, 2011.

Prince, E. (ed.). International Tables for Crystallography, Volume C: Mathematical, physical and chemical tables. Springer Science & Business Media, 2004.

Puny, O., Lipman, Y., and Miller, B. K. Space group conditional flow matching. arXiv preprint arXiv:2509.23822, 2025.

Rhodes, B., Vandenhaute, S., Simkus, V., Gin, J., Godwin, <sup>ˇ</sup> J., Duignan, T., and Neumann, M. Orb-v3: Atomistic simulation at scale. arXiv preprint arXiv:2504.06231, 2025.

Rojas, K., Zhu, Y., Zhu, S., Ye, F. X., and Tao, M. Diffuse everything: Multimodal diffusion models on arbitrary state spaces. In Forty-second International Conference on Machine Learning, 2025.

Siron, M., Djafar, I., Ramlaoui, A., du Fayette, E., Rossello, A., Fako, E., McDermott, M., Therrien, F., Barroso-Luque, L., Cipcigan, F., Schwaller, P., Wolf, T., and Duval, A. LeMat-Bulk: Aggregating, and de-duplicating quantum chemistry materials databases. arXiv preprint arXiv:2511.05178, 2025.

Song, Y., Sohl-Dickstein, J., Kingma, D. P., Kumar, A., Ermon, S., and Poole, B. Score-based generative modeling through stochastic differential equations. In International Conference on Learning Representations, 2020.

Sriram, A., Miller, B. K., Chen, R. T., and Wood, B. M. FlowLLM: Flow matching for material generation with large language models as base distributions. In The Thirtyeighth Annual Conference on Neural Information Processing Systems, 2024.

Takahara, I., Mizoguchi, T., and Liu, B. Accelerated inorganic materials design with generative AI agents. Cell Reports Physical Science, 6(12), 2025.

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., and Polosukhin, I. Attention is all you need. Advances in neural information processing systems, 30, 2017.

Wang, Y., Lv, J., Zhu, L., and Ma, Y. Crystal structure prediction via particle-swarm optimization. Physical Review B, 82(9):094116, 2010.

Wang, Y., Lv, J., Zhu, L., and Ma, Y. Calypso: A method for crystal structure prediction. Computer Physics Communications, 183(10):2063–2070, 2012.

Wood, B. M., Dzamba, M., Fu, X., Gao, M., Shuaibi, M., Barroso-Luque, L., Abdelmaqsoud, K., Gharakhanyan, V., Kitchin, J. R., Levine, D. S., Michel, K., Sriram, A., Cohen, T., Das, A., Rizvi, A., Sahoo, S. J., Ulissi, Z. W., and Zitnick, C. L. UMA: A family of universal models for atoms. In Advances in Neural Information Processing Systems, 2025.

Wu, H., Song, Y., Gong, J., Cao, Z., Ouyang, Y., Zhang, J., Zhou, H., Ma, W.-Y., and Liu, J. A periodic Bayesian flow for material generation. In International Conference on Learning Representations, 2025.

Wyckoff, R. W. G. The analytical expression of the results of the theory of space groups. Number 318 in Carnegie Institution of Washington Publication. Carnegie Institution of Washington, 1930.

Xie, T. and Grossman, J. C. Crystal graph convolutional neural networks for an accurate and interpretable prediction of material properties. Physical review letters, 120 (14):145301, 2018.

Xie, T., Fu, X., Ganea, O.-E., Barzilay, R., and Jaakkola, T. Crystal diffusion variational autoencoder for periodic material generation. In International Conference on Learning Representations, 2022.

Xu, A., Desai, R., Wang, L., Hope, G., and Ritz, E. PLaID++: A preference aligned language model for targeted inorganic materials design. arXiv preprint arXiv:2509.07150, 2025.

Yang, M., Cho, K., Merchant, A., Abbeel, P., Schuurmans, D., Mordatch, I., and Cubuk, E. D. Scalable diffusion for materials generation. In International Conference on Learning Representations, 2024.

Yi, X., Xu, G., Xiao, X., Zhang, Z., Liu, L., Bian, Y., and Zhao, P. Crystaldit: A diffusion transformer for crystal generation. arXiv preprint arXiv:2508.16614, 2025.

Zeni, C., Pinsler, R., Zugner, D., Fowler, A., Horton, M.,¨ Fu, X., Shysheya, S., Crabbe, J., Sun, L., Smith, J., et al.´ MatterGen: a generative model for inorganic materials design. Nature, 639:624–632, 2025. URL https:// arxiv.org/abs/2312.03687.

Zhu, R., Nong, W., Yamazaki, S., and Hippalgaonkar, K. Wycryst: Wyckoff inorganic crystal generator framework. Matter, 7(10):3469–3488, 2024.

## A. Notations and Backgrounds

Table A.1. Summary of Notations

<table><tr><td>Symbol</td><td>Description</td></tr><tr><td>C</td><td>Infinite periodic crystal</td></tr><tr><td>N</td><td>Number of atoms in the primitive unit cell</td></tr><tr><td>A</td><td>Atom types sequence ( $[a_i]_{i=1}^N \in \mathcal{A}^{1 \times N}$ )</td></tr><tr><td>F</td><td>Fractional coordinates ( $[f_i]_{i=1}^N \in [0, 1)^{3 \times N}$ )</td></tr><tr><td>X</td><td>Cartesian coordinates (X = LF)</td></tr><tr><td>L</td><td>Lattice matrix</td></tr><tr><td> $L^l$ </td><td>Lattice lengths ( $\{a, b, c\} \in \mathbb{R}^{1 \times 3}$ )</td></tr><tr><td> $L^a$ </td><td>Lattice angles ( $\{\alpha, \beta, \gamma\} \in [60^\circ, 120^\circ]^{1 \times 3}$ )</td></tr><tr><td>G</td><td>Space group</td></tr><tr><td>O</td><td>Orbits ( $\{g \cdot f \mid g \in G\}$ )</td></tr><tr><td> $G_f$ </td><td>Site symmetry group ( $\{g \mid g \cdot f = f\}$ )</td></tr><tr><td>W</td><td>Wyckoff position</td></tr><tr><td>S</td><td>Discrete state space (e.g., atom type space A)</td></tr><tr><td>u(xt,t)</td><td>Velocity field (continuous) or rate vector (discrete)</td></tr><tr><td>pt</td><td>Probability path at time t</td></tr><tr><td>t,s</td><td>Flow time coordinates (t: atom types, s: structure)</td></tr><tr><td>π</td><td>Coupling distribution between p0 and p1</td></tr><tr><td>δxt</td><td>Probability vector with δxt(xt) = 1 on discrete space</td></tr><tr><td> $\mathbb{T}^{3 \times N}$ </td><td>Torus manifold for fractional coordinates ( $\mathbb{R}^{3 \times N}/\mathbb{Z}^{3 \times N}$ )</td></tr><tr><td>proj(·)</td><td>Projection onto the torus (x (mod 1))</td></tr></table>

We first formalize periodic crystals and symmetry (space groups, Wyckoff positions), then review flow-based generative models on various state spaces. Table A.1 summarizes the key notations used throughout this paper.

## A.1. Crystal Representation

We represent crystals as infinite periodic arrangements of primitive unit cells. The unit cell is represented by atom types $A = \bar { [ } a _ { i } ] _ { i = 1 } ^ { N } \in \bar { \mathbb { Z } } ^ { 1 \times N }$ , fractional coordinates $\bar { F } = [ f _ { i } ] _ { i = 1 } ^ { N } \stackrel { \textstyle \cdot } { \in } [ 0 , 1 ) ^ { 3 \times N }$ , and a lattice matrix $L = [ l _ { i } ] _ { i = 1 } ^ { 3 } \in \mathbb { R } ^ { 3 \times 3 }$ . While there are many possible choices of primitive unit cells, we use Niggli reduction (Grosse-Kunstleve et al., 2004) to fix a canonical representative (up to numerical tolerance). The lattice matrix L can be also represented as roto-translation invariant lattice parameters: three side lengths $L ^ { l } = \{ a , b , c \} \in \mathbb { R } ^ { 1 \times 3 }$ and three internal angles $L ^ { a } = \{ \alpha , \beta , \gamma \} \in [ 6 0 ^ { \circ } , 1 2 0 ^ { \circ } ] ^ { 1 \times 3 }$ of the unit cell. Given this lattice representation L, the 3D Cartesian coordinates $\bar { X ^ { } } = [ x _ { i } ] _ { i = 1 } ^ { N } \mathbf { \bar { \xi } } \in \mathbb { R } ^ { 3 \times \bar { N } }$ are obtained by the linear combination of lattice vectors with fractional coefficients: $X = L F$ . The infinite periodic crystal C is then defined as:

$$
C = \{(a _ {i}, x _ {i} + L k) \mid i \in \{1, \dots , N \}, \quad k \in \mathbb {Z} ^ {3} \}\tag{12}
$$

where $k _ { j }$ denotes the integral translation along the j-th lattice vector $l _ { j }$ .

## A.2. Crystal Symmetry

Space groups (Hiller, 1986) characterize the invariances of infinite periodic structures.

Space groups. A space group G is a group of isometries that tile $\mathbb { R } ^ { 3 }$ with repeating unit cells, i.e., a set of operation g under which the transformed crystal C is identical to the original crystal where operation $g = ( R , t ) \in G$ consists of an orthogonal matrix $R \in O ( 3 )$ and a translation $t \in \mathbb { R } ^ { 3 }$ . Its action on a Cartesian coordinate $x \in \mathbb { R } ^ { 3 }$ denotes $g \cdot x : = R x + t$ . When expressed in fractional coordinates f with $x = L f$ , we use the corresponding induced action

$$
g \cdot f := L ^ {- 1} (R (L f) + t) \pmod {1},\tag{13}
$$

where (mod 1) is applied component-wise, identifying fractional coordinates that differ by lattice translations. A space group operation first acts on atomic positions in Cartesian space and then maps the result back into the unit cell via fractional coordinates modulo lattice translations.

A crystal C is said to be invariant under space group G if for every $g \in G$ , there exists a permutation $\sigma _ { g } \in S _ { N }$ of the atom indices such that the transformed atomic positions coincide with the original ones up to lattice translations and a permutation of atom indices preserving atom types. This permutation $\sigma _ { g }$ rearranges indices changed by the symmetry operation g while preserving their atom types. Every crystal has space group symmetry which is one of the 230 distinct space groups, a unique way a crystal’s atoms can be arranged periodically.

Wyckoff positions. Given a space group G, Wyckoff positions (Wyckoff, 1930) describe crystal symmetry at the level of atomic sites. For a fractional coordinate $f ,$ a set of equivalent atoms generated by group $G ,$ called orbit, is

$$
G \cdot f := \{g \cdot f \mid g \in G \},
$$

Site symmetry group of $f$ is a subgroup of the space group consisting of operations that leave the site invariant (up to lattice translations):

$$
G _ {f} := \{g \in G \mid g \cdot f = f \}.
$$

We can classify site symmetry groups based on conjugate relation, which is equivalent relation, up to basis change by space group, between $G _ { f }$ and $G _ { f ^ { \prime } }$ defined by $G _ { f } = g G _ { f ^ { \prime } } g ^ { - 1 }$ for some $g \in G$ . The conjugate relation induces an equivalence class $[ G _ { f } ]$ of site symmetry groups

$$
[ G _ {f} ] := \{g G _ {f} g ^ {- 1} \mid g \in G \}.
$$

Wyckoff position is a set of orbits whose site symmetry groups have conjugate relation:

$$
\mathcal {W} _ {[ G _ {f} ]} := \{G \cdot f ^ {\prime} \mid G _ {f ^ {\prime}} \in [ G _ {f} ] \}.
$$

The size of its orbit $| G \cdot f |$ is called the Wyckoffmultiplicity. Wyckoff positions are conventionally labeled by letters $a , b , c , \ldots$ called the Wyckoffletter. The letter is assigned according to the site symmetry following the IUCr convention (Prince, 2004). Ordering atoms by Wyckoff position encodes crystallographic symmetry information that is useful for transformer models.

## A.3. Flow Generative Model

We provide a self-contained background on flow-based models and flow matching in various state spaces. For a more comprehensive guide and practical implementation details of flow matching, we refer the reader to Lipman et al. (2024). Flow models naturally extend to multimodal settings by combining continuous and discrete state spaces under a unified generator matching framework (Holderrieth et al., 2024).

Flow-based generative model. Flow-based generative model (Chen et al., 2018), or simply flow model, transports a base distribution $p _ { 0 } ( x _ { 0 } ) = p _ { \mathrm { b a s e } }$ to data distribution $p _ { 1 } ( x _ { 1 } ) = p _ { \mathrm { d a t a } }$ by solving an ordinary differential equation (ODE) characterized by a time-dependent velocity field $u ( x _ { t } , t )$ for $t \in [ 0 , 1 ]$

$$
\frac {d x _ {t}}{d t} = u (x _ {t}, t), \quad x _ {0} \sim p _ {0}.\tag{14}
$$

Flow models construct and learn $u ( x _ { t } , t )$ which corresponds to probability path $\{ p _ { t } \} _ { t \in [ 0 , 1 ] }$ evolving from $p _ { 0 } = p _ { \mathrm { b a s e } }$ to $p _ { 1 } = p _ { \mathrm { d a t a } }$

Flow matching. Flow matching (FM) is a simulation-free training method to learn the constructed velocity field $u ( x _ { t } , t )$ (Lipman et al., 2022; Liu, 2022). Given a neural network $u _ { \theta } ( x _ { t } , t )$ , the objective is to minimize the squared distance

$$
\mathcal {L} _ {\mathrm{FM}} (\theta) = \mathbb {E} _ {t, x _ {t}} \left[ \| u _ {\theta} (x _ {t}, t) - u (x _ {t}, t) \| ^ {2} \right],\tag{15}
$$

where $t \sim \mathcal { U } [ 0 , 1 ]$ and $x _ { t } \sim p _ { t }$ . Lipman et al. (2022) defines the probability path as a mixture of tractable conditional probability paths $p _ { t } ( \cdot | x _ { 0 } , x _ { 1 } )$ •

$$
p _ {t} (x) = \int p _ {t} (x | x _ {0}, x _ {1}) d \pi (x _ {0}, x _ {1}),
$$

(16)

where $\pi ( x _ { 0 } , x _ { 1 } )$ is a independent coupling distribution over the base and data distributions, $\mathrm { i . e . , } \pi ( x _ { 0 } , x _ { 1 } ) = p _ { 0 } ( x _ { 0 } ) p _ { 1 } ( x _ { 1 } )$ Lipman et al. (2022) introduces conditional flow matching (CFM) which minimizes the distance between $u _ { \theta } ( x _ { t } , t )$ with tractable conditional velocity field $u ( x _ { t } , t \vert x _ { 0 } , x _ { 1 } )$

$$
\mathcal {L} _ {\mathrm{CFM}} (\theta) = \mathbb {E} _ {t, x _ {0}, x _ {1}, x _ {t}} \left[ \| u _ {\theta} (x _ {t}, t) - u (x _ {t}, t | x _ {0}, x _ {1}) \| ^ {2} \right],\tag{17}
$$

where pairs $( x _ { 0 } , x _ { 1 } )$ are sampled from the coupling distribution $\pi ( x _ { 0 } , x _ { 1 } )$ , and conditional flow $x _ { t }$ is sampled from conditional probability path $p _ { t } ( \cdot | x _ { 0 } , x _ { 1 } )$ . The conditional flow matching objective induces the same gradient with respect to $\theta$ as the marginal flow matching objective, i.e., $\nabla _ { \boldsymbol { \theta } } \mathcal { L } _ { \mathrm { F M } } ( \boldsymbol { \theta } ) = \nabla _ { \boldsymbol { \theta } } \mathcal { L } _ { \mathrm { C F M } } ( \boldsymbol { \theta } )$

A simple and commonly used conditional flow is linear interpolation $x _ { t } = ( 1 - t ) x _ { 0 } + t x _ { 1 }$ between two endpoints $x _ { 0 }$ and $x _ { 1 }$ , corresponding to the conditional velocity field:

$$
u (x _ {t}, t \mid x _ {0}, x _ {1}) = \frac {x _ {1} - x _ {t}}{1 - t}.\tag{18}
$$

We can construct the marginal velocity field $u ( x _ { t } , t )$ , constructed via posterior expectation over $\pi \cdot$

$$
u (x _ {t}, t) = \mathbb {E} _ {x _ {0}, x _ {1}} \left[ u (x _ {t}, t | x _ {0}, x _ {1}) \mid x _ {t} \right],\tag{19}
$$

ensuring transports from $p _ { 0 }$ to $p _ { 1 }$ . The CFM objective extends the squared distance loss to a Bregman divergence $D _ { \Phi } ( u , v ) = \Phi ( u ) - \Phi ( v ) - \langle \nabla \Phi ( v ) , u - v \rangle ;$ :

$$
\mathbb {E} _ {t, x _ {0}, x _ {1}, x _ {t}} \left[ D (u _ {\theta} (x _ {t}, t), u (x _ {t}, t | x _ {0}, x _ {1})) \right],\tag{20}
$$

where $\Phi$ is a convex function. Bregman divergences are used since they preserve the gradient equivalence between conditional and marginal flow matching objectives. This formulation allows different choices of Φ and recovers the squared distance loss $D ( u , v ) = \| u - v \| ^ { 2 }$ when $\Phi ( u ) = \| u \| ^ { 2 }$

Riemannian flow model. The above flow model assumes that data lie in Euclidean space. When data distribution is on Riemannian manifold M, Riemannian flow model (Chen & Lipman, 2024) transports base distribution on the manifold to the data distribution with velocity field $u ( x _ { t } , t )$ in tangent space $T _ { x _ { t } } { \mathcal { M } }$ . The construction $u ( x _ { t } , t )$ from the conditional velocity field $u ( x _ { t } , t \mid x _ { 0 } , x _ { 1 } )$ is obtained by replacing straight-line paths with geodesics: $x _ { t } = \exp _ { x _ { 0 } } ( t \log _ { x _ { 0 } } ( x _ { 1 } ) )$ ) where $\exp _ { x }$ and $\log _ { x }$ denote the Riemannian exponential and logarithmic maps. The corresponding conditional velocity field is

$$
u (x _ {t}, t | x _ {0}, x _ {1}) = \frac {\log_ {x _ {t}} (x _ {1})}{1 - t} \in T _ {x _ {t}} \mathcal {M}.\tag{21}
$$

Flow matching regresses $u _ { \theta } ( x _ { t } , t )$ onto the target $u ( x _ { t } , t \vert x _ { 0 } , x _ { 1 } )$ in the tangent space. A commonly used Bregman divergence is $D ( u , v ) = \| u - v \| _ { g } ^ { 2 }$ for a Riemannian metric $g$ on the manifold $\mathcal { M }$

Discrete flow model. To extend flow models on continuous space to flow model on discrete state space $s ,$ we convert solving ODE with the velocity field $u ( x _ { t } , t )$ into transition probability vector $p _ { t + h | t } ( \cdot | x _ { t } )$ from current state $x _ { t }$ for small increment $h > 0$ , called continuous-time Markov chain (CTMC):

$$
p _ {t + h | t} (\cdot | x _ {t}) = \delta_ {x _ {t}} + h u (x _ {t}, t) + o (h),\tag{22}
$$

where rate vector $u ( x _ { t } , t )$ governs CTMC and $\delta _ { x _ { t } }$ is the probability vector for current state $x _ { t }$ which satisfies $\delta _ { x _ { t } } ( x _ { t } ) = 1$ and $\delta _ { x _ { t } } ( x ) = 0 \mathrm { i f } x \neq x _ { t }$ . Discrete flow model aims to learn the rate vector $u ( x _ { t } , t )$ which transports the base probability vector $p _ { 0 }$ to the data probability vector $p _ { 1 }$ through probability vector path $\{ p _ { t } \} _ { t \in [ 0 , 1 ] }$ . We use masked flow model where the base probability vector $p _ { 0 } = \delta _ { M }$ for the masked state M.

Discrete flow matching. Analogous to the continuous case, we match the parameterized and target rate vectors, $u _ { \theta } ( x _ { t } , t )$ and $u ( x _ { t } , t )$ , respectively, given the current state $x _ { t }$ . A commonly used Bregman divergence is the generalized KL divergence $\begin{array} { r } { D ( u , v ) = \sum _ { j } u _ { j } \log ( u _ { j } / v _ { j } ) - \sum _ { j } u _ { j } + \sum _ { j } v _ { j } } \end{array}$ and the FM objective has the same form with Equation (20) where marginal rate vector are constructed by conditional rate vector as in Equation (19). Discrete flow model also extends to CFM objective for tractability. A commonly used conditional probability vector path is the independent mixture path between the base state $x _ { 0 } = M$ and the target state $x _ { 1 }$ sampled from $p _ { 1 } \colon$

$$
p _ {t} (\cdot | x _ {0}, x _ {1}) = (1 - t) \delta_ {x _ {0}} + t \delta_ {x _ {1}},\tag{23}
$$

which is the discrete analog of linear interpolation. The corresponding conditional rate vector is given by:

$$
u (x _ {t}, t | x _ {0}, x _ {1}) = \frac {\delta_ {x _ {0}} (x _ {t}) \delta_ {x _ {1}}}{1 - t}.\tag{24}
$$

where $x _ { 0 } = M$ . While continuous and discrete flow matching are defined on different frameworks, ODE and CTMC, they can be unified into generator matching on continuous-time Markov process (Holderrieth et al., 2024). This unifying perspective enables joint generative processes in which continuous and discrete dynamics evolve simultaneously over different components of the state space.

Table B.1. Configurations for Multimodal Flow Matching. We leverage the flexibility of the flow matching framework to design components for each modality. The Base dist. column specifies the prior distribution $p _ { 0 } ,$ selected to match the support of each modality. The Cond. target column defines the conditional target vector fields or rate vectors derived from data pairs, utilizing linear interpolation for Euclidean space, geodesic paths for the torus, and independent mixture paths for discrete atom types. The Parameterization column describes how to approximate the target velocity field from the clean data prediction $( F _ { \theta } , L _ { \theta } ^ { l } , L _ { \theta } ^ { a } )$ or the target categorical posterior distribution via atom type logit prediction $A _ { \theta } .$ . Finally, the Bregman div. column lists the specific divergence metric minimized during training to match the parameterized and target velocity field or rate vector. Since the torus is flat and locally Euclidean, the Bregman divergence on fractional coordinates is the squared Euclidean distance in the tangent space.

<table><tr><td>Modality (m)</td><td>Base dist.  $p_0$ </td><td>Cond. target</td><td>Parameterization  $u_\theta^m$ </td><td>Bregman div.  $D_m(u,v)$ </td></tr><tr><td>Atom type (A)</td><td> $\delta_M$ </td><td> $\frac{\delta_{A_0}(A_t)\delta_{A_1}}{1-t}$ </td><td> $\frac{\delta_{A_0}(A_t)\text{Cat}(\text{softmax}(A_\theta))}{1-t}$ </td><td> $\sum_j u_j \log\left(\frac{u_j}{v_j}\right) - \sum_j u_j + \sum_j v_j$ </td></tr><tr><td>Frac. coord. (F)</td><td> $\mathcal{U}[0,1)^{3\times N}$ </td><td> $\frac{\log_{F_s}(F_1)}{1-s}$ </td><td> $\frac{\log_{F_s}(\text{proj}(F_\theta))}{1-s}$ </td><td> $\|u-v\|^2$ </td></tr><tr><td>Length ( $L^l$ )</td><td>LogNorm( $\mu,\sigma$ )</td><td> $\frac{L_1^l - L_s^l}{1-s}$ </td><td> $\frac{L_\theta^l - L_s^l}{1-s}$ </td><td> $\|u-v\|^2$ </td></tr><tr><td>Angle ( $L^a$ )</td><td> $\mathcal{U}[60^\circ,120^\circ]^{1\times 3}$ </td><td> $\frac{L_1^a - L_s^a}{1-s}$ </td><td> $\frac{L_\theta^a - L_s^a}{1-s}$ </td><td> $\|u-v\|^2$ </td></tr></table>

## B. Multimodal Flow Details

We provide detailed configurations for each modality in Table B.1.

Riemannian flow on the torus for fractional coordinates. We model fractional coordinates $F$ on the torus manifold $\mathbb { T } ^ { 3 \times N }$ to enforce the periodicity of crystal structures. The corresponding Riemannian exponential and logarithmic maps are given by

$$
\exp_ {f} (v) = (f + v) \pmod {1}, \quad \log_ {f} (f ^ {\prime}) = \frac {1}{2 \pi} \mathrm{atan2} (\sin (2 \pi (f ^ {\prime} - f)), \cos (2 \pi (f ^ {\prime} - f))).\tag{25}
$$

This Riemannian formulation ensures that generated fractional coordinates remain within the fundamental domain $[ 0 , 1 )$ by construction.

Parameterization details. We use $x _ { 1 }$ -prediction across all modalities and convert the predicted clean data into velocity fields or rate vectors according to the underlying state space of each modality. For lattice lengths and angles in Euclidean space, the network outputs $L _ { \theta } ^ { l }$ and $L _ { \theta } ^ { a }$ , which are converted to conditional velocity targets via $( L _ { \theta } ^ { l } - L _ { s } ^ { l } ) / ( 1 - s )$ and $( L _ { \theta } ^ { a } - L _ { s } ^ { a } ) / ( 1 - s )$ , respectively. For fractional coordinates on the torus $\mathbb { T } ^ { 3 \times N }$ , the network predicts $F _ { \theta } { } _ { : }$ which is first projected component-wise onto the torus via $\mathrm { p r o j } ( F ) = F$ (mod 1). The velocity field is then obtained by applying the logarithmic map on the torus, $\log _ { F _ { s } } ( \mathrm { p r o j } ( F _ { \theta } ) ) / ( 1 - s )$ , ensuring that the resulting flow respects the periodic topology of fractional coordinates. For discrete atom types, the network predicts logits A<sub>θ</sub> corresponding to the target atom types $A _ { 1 }$ These logits define a posterior categorical distribution $p _ { \theta } = \mathrm { C a t } ( \operatorname { s o f t m a x } ( A _ { \theta } ) )$ , which induces the rate vector of the CTMC as $\delta _ { A _ { 0 } } ( A _ { t } ) p _ { \theta } / ( 1 - t )$ . To mitigate numerical instability near the terminal times, we clip the flow times t and s to 0.9 during training, following Campbell et al. (2024).

Base distribution details. For lattice lengths, the parameters of the LogNormal prior are fitted to training data statistics via maximum likelihood. During inference, the number of atoms N is sampled from the empirical distribution of the training set, which determines the dimensionality of the base distribution.

## C. Algorithm

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 MCFlow preprocessing and training

1: Input: dataset D, clean data (and logit) prediction network  $f_{\theta}$ , joint base dist.  $p_{0}$ , weights  $\{w_{m}\}_{m\in\{A,F,L^{a},L^{l}\}}$ .

2: Preprocessing:
3: Group atoms into orbits for each crystal in D.

4: Sort orbits lexicographically by electronegativity and Wyckoff position for each crystal.

Training:
5: Sample  $(A_{1},X_{1})\sim\mathcal{D}$  where  $X_{1}=(F_{1},L_{1}^{l},L_{1}^{a})$ .

6: Apply inter- and intra-orbit permutations.

7: Apply global modulo translation.

8: Sample  $t,s\sim\mathcal{U}[0,1]$  and  $(A_{0},F_{0},L_{0}^{l},L_{0}^{a})\sim p_{0}(A_{0},X_{0})$ .

9: Sample (or evaluate) intermediates from endpoint-conditioned paths:

 $A_{t}\sim\mathrm{Cat}((1-t)\delta_{A_{0}}+t\delta_{A_{1}}),\quad F_{s}\leftarrow\exp_{F_{0}}(s\log_{F_{0}}(F_{1})),\quad L_{s}^{l}\leftarrow(1-s)L_{0}^{l}+sL_{1}^{l},\quad L_{s}^{a}\leftarrow(1-s)L_{0}^{a}+sL_{1}^{a}.$ 

10: Construct modality-wise conditional target velocity field or rate vector:

 $u^{\mathrm{A}}=\frac{\delta_{A_{0}}(A_{t})\delta_{A_{1}}}{1-t},\quad u^{\mathrm{F}}\leftarrow\frac{\log_{F_{s}}(F_{1})}{1-s},\quad u^{\mathrm{L}^{l}}\leftarrow\frac{L_{1}^{l}-L_{s}^{l}}{1-s},\quad u^{\mathrm{L}^{a}}\leftarrow\frac{L_{1}^{a}-L_{s}^{a}}{1-s}.$ 

11: Predict  $(A_{\theta},F_{\theta},L_{\theta}^{l},L_{\theta}^{a})\leftarrow f_{\theta}(A_{t},X_{s},t,s).$ 

12: Compute rate vector for atom types and velocity fields for crystal structure:

 $u_{\theta}^{\mathrm{A}}\leftarrow\frac{\delta_{A_{0}}(A_{t})\mathrm{Cat}(\mathrm{softmax}(A_{\theta}))}{1-t},\quad u_{\theta}^{\mathrm{F}}\leftarrow\frac{\log_{F_{s}}(\mathrm{proj}(F_{\theta}))}{1-s},\quad u_{\theta}^{\mathrm{L}^{l}}\leftarrow\frac{L_{\theta}^{l}-L_{s}^{l}}{1-s},\quad u_{\theta}^{\mathrm{L}^{a}}\leftarrow\frac{L_{\theta}^{a}-L_{s}^{a}}{1-s}.$ 

13: Compute the multimodal flow matching objective:

 $\widehat{\mathcal{L}}(\theta)=\sum_{m\in\{A,F,L^{a},L^{l}\}}w_{m}D_{m}(u_{\theta}^{m},u^{m}),$ 

14: Update parameters  $\theta$  using AdamW with learning rate  $\eta$ .
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 MCFlow any-to-any modality generation (DNG/CSP/ATG) during inference
1: Input: trained model MCFlow $_{\theta}$ , timesteps K, empirical atom-count distribution  $p_{\mathrm{emp}}(N)$ .
2: Input: task  $\tau \in \{DNG, CSP, ATG\}$  with atom types  $A_{1}$  (CSP); structure  $X_{1}$  (ATG).
3: Output: a sample  $(A, X)$ .
4: Set task-specific trajectory  $\gamma$  and conditioning set C.
5: if  $\tau = DNG: \gamma(\lambda) = (\lambda, \lambda), C \leftarrow \emptyset.$ 
6: if  $\tau = CSP: \gamma(\lambda) = (1, \lambda), C \leftarrow \{A\}.$ 
7: if  $\tau = ATG: \gamma(\lambda) = (\lambda, 1), C \leftarrow \{X\}.$ 
8: Fix observed modality:  $A \leftarrow A_{1}$  if  $\tau = CSP; X \leftarrow X_{1}$  if  $\tau = ATG.$ 
9: Set  $N \leftarrow sample p_{\mathrm{emp}}(N)$  if  $\tau = DNG; otherwise N = |A_{1}|$  (CSP) or  $N = |X_{1}|$  (ATG).
10: If  $A \notin C$ , sample  $A \sim p_{0}(A)$ .
11: If  $X \notin C$ , sample  $X \sim p_{0}(X)$ .
12: for k = 0 to K - 1 do
13:  $(t_{k}, s_{k}) \leftarrow \gamma(k/K); (t_{k+1}, s_{k+1}) \leftarrow \gamma((k+1)/K)$ 
14:  $\Delta t \leftarrow t_{k+1} - t_{k}; \quad \Delta s \leftarrow s_{k+1} - s_{k}$ 
15:  $(u_{\theta}^{A}, u_{\theta}^{X}) \leftarrow MCFlow_{\theta}(A, X, t_{k}, s_{k})$ 
16: If  $A \notin C, A \leftarrow CTMCStep(A, u_{\theta}^{A}, \Delta t).$ 
17: If  $X \notin C, X \leftarrow ODEStep(X, u_{\theta}^{X}, \Delta s).$ 
18: end for
19: return  $(A, X)$ .
</div>

```txt
Algorithm 3 MCFlow inference with noisy guidance (CSP/ATG)

1: Input: timesteps K, guidance scale ω, noise level σ.
2: Input: task τ ∈ {CSP, ATG} with atom types A₁ (CSP); structure X₁ (ATG).
3: Output: a guided sample (A, X).
4: Set task-specific trajectory γ and conditioning set C.
5: if τ = CSP: γ(λ) = (1, λ), C ← {A}.
6: if τ = ATG: γ(λ) = (λ, 1), C ← {X}.
7: Fix observed modality: A ← A₁ if τ = CSP; X ← X₁ if τ = ATG.
8: Set N ← |A₁| (CSP) or N ← |X₁| (ATG).
9: if τ = CSP: sample X ~ p₀(X).
10: if τ = ATG: sample A ~ p₀(A).
11: for k = 0 to K - 1 do
12:    (tₖ, sₖ) ← γ(k/K);    (tₖ₊₁, sₖ₊₁) ← γ((k + 1)/K)
13:    Δt ← tₖ₊₁ - tₖ;    Δs ← sₖ₊₁ - sₖ
14:    if τ = CSP:
15:    Sample A₀ ~ p₀(A) and Aσ ~ Cat((1 - σ)δA₀ + σδA₁)
16:    uCond^X ← uθ^X(A₁, X, 1, sₖ);    ucorr^X ← uθ^X(Aσ, X, σ, sₖ)
17:    ung^X ← (1 - ω) ucorr^X + ω ucond^X
18:    X ← ODEStep(X, ung^X, Δs)
19:    if τ = ATG:
20:    Sample X₀ ~ p₀(X) and Xσ ~ pσ(Xσ | X₀, X₁)
21:    ucond^A ← uθ^A(A, X₁, tₖ, 1);    ucorr^A ← uθ^A(A, Xσ, tₖ, σ)
22:    ung^A ← (1 - ω) ucorr^A + ω ucond^A
23:    A ← CTMCStep(A, ung^A, Δt)
24: end for
25: return (A, X).
```

## D. Ordering and Augmentation Analysis

Permutation space reduction analysis. To quantify the impact of our hierarchical permutation augmentation, we evaluate search space complexity in the MP-20 training set. For each crystal structure, we calculate the size of the reduced permutation space using the formula $\begin{array} { r } { \prod _ { i } | \mathcal { W } ^ { i } | ! \prod _ { j } | O _ { j } ^ { i } | ! } \end{array}$ , where i denotes groups sharing the same element and Wyckoff position, and j denotes individual orbits within those groups. We then group these values by the number of atoms in the unit cell (N) and calculate the minimum, median, and maximum values for each group to capture the distribution across different symmetry.

Figure D.1 illustrates the size of the permutation space as a function of N. While the naive permutation space grows factorially as N!, our proposed ordering combined with the hierarchical augmentation constraints drastically restricts the residual freedom. As shown in the figure, for a unit cell with $N = 2 0$ atoms, the median reduced space size is approximately $1 0 ^ { 7 . 2 }$ , whereas the full permutation space is $2 0 ! \approx 1 0 ^ { 1 \bar { 8 } . 4 }$ This reduction of over 11 orders of magnitude provides a strong inductive bias, enabling the Diffusion Transformer to effectively learn crystallographic symmetry and compositional priors directly from data without explicit structural templates.

![](images/a727d609e7092825419da2d1297b1de9832440f09c09a16ad27e22aa4f520b99.jpg)  
Figure D.1. Permutation space reduction. Logarithmic scale comparison of full permutation space $\smash { \breve { N ! } }$ and reduced space Q $\textstyle | { \mathcal { W } } ^ { i } | ! \prod _ { j } { \dot { | } } O _ { j } ^ { i } | !$ across unit cell sizes $N = 1 \mathrm { t o } 2 0$

Table E.1. Ablation study of noisy guidance on CSP and atom type generation (ATG). Noisy guidance improves structural fidelity in CSP and yields competitive performance in ATG across datasets. Single-sample generation per composition or structure. Bold indicates the best performance within each model size group.

<table><tr><td rowspan="3">Model</td><td rowspan="3">NG</td><td colspan="4">CSP</td><td colspan="4">ATG</td></tr><tr><td colspan="2">MP-20</td><td colspan="2">MPTS-52</td><td colspan="2">MP-20</td><td colspan="2">MPTS-52</td></tr><tr><td>MR (%) ↑</td><td>RMSE ↓</td><td>MR (%) ↑</td><td>RMSE ↓</td><td>Comp (%) ↑</td><td>MR (%) ↑</td><td>Comp (%) ↑</td><td>MR (%) ↑</td></tr><tr><td>MCFlow-S</td><td>X</td><td>54.40</td><td>0.1339</td><td>22.58</td><td>0.1880</td><td>88.89</td><td>1.53</td><td>83.19</td><td>0.98</td></tr><tr><td>MCFlow-S</td><td>√</td><td>56.10</td><td>0.1269</td><td>22.88</td><td>0.1845</td><td>88.97</td><td>1.57</td><td>83.14</td><td>1.01</td></tr><tr><td>MCFlow-B</td><td>X</td><td>62.11</td><td>0.0624</td><td>25.32</td><td>0.1640</td><td>90.05</td><td>2.69</td><td>84.29</td><td>1.09</td></tr><tr><td>MCFlow-B</td><td>√</td><td>63.14</td><td>0.0611</td><td>26.46</td><td>0.1572</td><td>90.17</td><td>3.12</td><td>83.56</td><td>1.20</td></tr><tr><td>MCFlow-L</td><td>X</td><td>63.86</td><td>0.0546</td><td>26.63</td><td>0.1499</td><td>90.17</td><td>3.21</td><td>84.67</td><td>1.33</td></tr><tr><td>MCFlow-L</td><td>√</td><td>64.08</td><td>0.0561</td><td>27.16</td><td>0.1401</td><td>90.07</td><td>3.32</td><td>83.67</td><td>1.24</td></tr></table>

## E. Noisy Guidance

Noisy guidance for atom type generation. For atom type generation, we apply noisy guidance at the logit level of the categorical distribution, which induces guided rate vector for the corresponding CTMC.

Ablation study. We perform an ablation study on single-sample CSP to evaluate the effect of noisy guidance. Table E.1 shows that applying noisy guidance generally improves the match rate and RMSE on CSP across MP-20 and MPTS-52, indicating enhanced structural fidelity.

Sensitivity to noise level and guidance scale. Figure E.1 analyzes the sensitivity of noisy guidance to the atom-type noise level σ and guidance scale ω on single-sample CSP. We observe that introducing a small amount of noise (σ > 0) consistently improves both match rate and RMSE compared to the noiseless setting. Performance peaks at low noise levels σ = 0.1, while larger noise gradually degrades structural accuracy. While the method remains robust across a range of guidance scales, we observe that ω = 2.0 consistently yields strong performance.

![](images/f814cdb762d19d986358a486f682295f425af2a76e7b1928a00541204cc3a218.jpg)  
Figure E.1. Sensitivity analysis of noisy guidance. Single-sample CSP performance on MP-20 depending on the atom type noise level σ and guidance scale ω.

## F. Model, Training, and Inference Configurations

We provide model architecture (Table F.1), training (Table F.2), and inference (Table F.3) configurations.

Table F.1. MCFlow model configurations.

<table><tr><td>Model scale</td><td>Small (S)</td><td>Base (B)</td><td>Large (L)</td></tr><tr><td># Parameters</td><td>34M</td><td>134M</td><td>464M</td></tr><tr><td>Hidden dimension</td><td>384</td><td>768</td><td>1024</td></tr><tr><td>Transformer layers</td><td>12</td><td>12</td><td>24</td></tr><tr><td>Attention heads</td><td>6</td><td>12</td><td>16</td></tr></table>

Training settings. We train all models for a maximum of 10,000 epochs using the AdamW optimizer (Loshchilov & Hutter, 2019) with a constant learning rate of $1 \times 1 0 ^ { - 4 }$ and no weight decay. To balance learning dynamics across different modalities, we set the loss weights to 0.5 for atom types, 2.0 for fractional coordinates, and 1.0 for lattice parameters. The batch size is set to 256. For computational efficiency, all models are trained using Bfloat16 (BF16) mixed precision. To ensure training stability, we apply gradient clipping with a maximum norm of 10.0 and clip flow times t, s to 0.9 to mitigate numerical instability near the boundaries (Campbell et al., 2024). Additionally, we maintain an exponential moving average (EMA) of the model weights with a decay rate of 0.9999. The final model is selected by taking the latest epoch among the top three checkpoints ranked by total validity (structural and compositional) on the validation set. The LogNormal prior parameters for lattice lengths are fitted to the training data after dividing each length by $N ^ { 1 / 3 }$ (Table F.2).

Table F.2. MCFlow training configurations.

<table><tr><td>Hyperparameter</td><td>Value</td></tr><tr><td>Optimizer</td><td>AdamW</td></tr><tr><td>Learning rate</td><td> $1 \times 10^{-4}$ </td></tr><tr><td>Weight decay</td><td>0.0</td></tr><tr><td>Batch size</td><td>256</td></tr><tr><td>Max epochs</td><td>10,000</td></tr><tr><td>Precision</td><td>BF16 mixed precision</td></tr><tr><td>Gradient clipping</td><td>max norm 10.0</td></tr><tr><td>EMA decay</td><td>0.9999</td></tr><tr><td>Flow time clipping</td><td> $t, s \leq 0.9$ </td></tr><tr><td>Loss weights ( $A/F/L^{l}/L^{a}$ )</td><td>0.5 / 2.0 / 1.0 / 1.0</td></tr><tr><td>LogNormal prior ( $\mu, \sigma$ ) MP-20</td><td>(0.847, 0.973, 1.251), (0.243, 0.216, 0.289)</td></tr><tr><td>LogNormal prior ( $\mu, \sigma$ ) MPTS-52</td><td>(0.788, 0.972, 1.255), (0.249, 0.206, 0.292)</td></tr></table>

Inference settings. During sampling, we solve the probability flow ODE for continuous variables and simulate the CTMC for discrete variables using 500 integration steps to generate crystals. To improve sample fidelity in single-sample CSP and structure-conditioned atom type generation, we apply noisy guidance with a guidance scale $\omega = 2 . 0$ and a noise level $\sigma = 0 . 1$ . In contrast, for 20-sample generation, we disable noisy guidance to better capture the multimodal nature of the distribution. The number of atoms is sampled from the empirical distribution of atom counts in the training set.

Table F.3. MCFlow inference configurations.

<table><tr><td>Hyperparameter</td><td>Value</td></tr><tr><td>Integration steps</td><td>500</td></tr><tr><td>Guidance scale ω</td><td>2.0 (single-sample)</td></tr><tr><td>Noise level σ</td><td>0.1 (single-sample)</td></tr></table>

Computational resources. All experiments for the Small and Base models were conducted on a single NVIDIA GeForce RTX 3090 GPU, while experiments for the Large model were conducted on a single NVIDIA A40 GPU. Training the Base model takes approximately 2 days on MP-20 and 4 days on MPTS-52.

## G. Evaluation Metrics

Crystal structure prediction. We compare generated structures against ground-truth test structures using StructureMatcher from pymatgen (Ong et al., 2013). The Match Rate (MR) is the fraction of generated candidates that match their corresponding ground-truth structures under symmetry-aware matching with tolerances st $_ { . 0 1 = 0 . 5 }$ $\mathtt { l t o l } = 0 . 3 ,$ , and angle tol=10<sup>◦</sup>. For matched pairs only, we compute the Root Mean Square Error (RMSE) of atomic positions, normalized by $( V / N ) ^ { 1 / 3 }$ , where V is the unit cell volume and N is the number of atoms.

De novo generation. We evaluate de novo generation using LeMat-GenBench (Betala et al., 2025), a standardized benchmark that provides a unified evaluation pipeline. We sample 2,500 structures and apply the LeMat-GenBench validity filter, which checks CIF readability, interatomic distances $( d _ { i j } \ge 0 . 5 ( 0 . 7 + r _ { i } + r _ { j } )$ A using pymatgen atomic radii), density<sup>˚</sup> and lattice-parameter bounds, space-group determinability, and charge neutrality (oxidation-state analysis, tolerance 0.1). Validity is reported as the pass rate.

Thermodynamic stability is assessed via $E _ { \mathrm { h u l l } }$ using an ensemble of three MLIPs (MACE-MP (Batatia et al., 2025), UMA (Wood et al., 2025), Orb-v3 (Rhodes et al., 2025)). Each MLIP relaxes the structure and constructs its own selfconsistent convex hull from LeMat-Bulk (Siron et al., 2025), avoiding mixed MLIP–DFT inconsistencies. We report the ensemble mean and standard deviation of $E _ { \mathrm { h u l l } }$ , formation energy $( E _ { f } )$ , and relaxation RMSD; structures with $E _ { \mathrm { h u l l } } \leq 0$ are stable and those with $0 < E _ { \mathrm { h u l l } } \le 0 . 1$ eV/atom are metastable.

Novelty and uniqueness use direct structure comparison via pymatgen’s StructureMatcher with a stricter $\mathtt { l t o l } { = } 0 . 1$ than the CSP matching above $( \mathtt { l } \mathtt { t } \circ \mathtt { l } = 0 . 3 )$ , following the LeMat-GenBench convention. S.U.N. and MS.U.N. apply a stable → unique → novel funnel to the submitted set, with MS.U.N. restricted to the strict metastable range above. All count-based percentages (Valid, Unique, Novel, Stable, Metastable, S.U.N., MS.U.N.) are reported as count over the 2,500 submitted structures, following the LeMat-GenBench leaderboard convention; this caps each percentage above by the validity rate.

Atom type generation. We report compositional validity (Comp) following Xie et al. (2022): a generated composition is valid if its atomic species satisfy SMACT-based charge-neutrality and electronegativity rules. Match Rate is computed as in CSP, following Jiao et al. (2023).

Ablation study. Ablation experiments (Tables 5, H.4, H.7 and H.8) report MR and RMSE for CSP following Jiao et al. (2023), and structural and compositional validity for DNG following Xie et al. (2022): structural validity is the fraction of structures with all interatomic distances above 0.5 A, and compositional validity is the fraction of compositions satisfying<sup>˚</sup> SMACT-based charge-neutrality and electronegativity rules.

Polymorph-aware evaluation. We additionally report METRe and cRMSE on a polymorph-aware MP-20 split, both introduced by Martirossyan et al. (2025). Standard match rate uses one-to-one pairing between generated and reference structures, which fails when a composition admits multiple stable polymorphs. METRe (Match Everyone to REference) instead compares every generated structure against every reference and counts a reference as matched whenever at least one generated structure falls within tolerance; the METRe rate is the fraction of reference structures that find at least one match. The corrected RMSE (cRMSE) penalizes unmatched references by assigning them an error equal to the matching tolerance stol (with s $_ { \textrm { : O 1 } } = 0 . 5$ , the value used in our CSP evaluation):

$$
\mathrm{cRMSE} = \frac {\sum_ {i \in \mathrm{matched}} \mathrm{RMSE} _ {i} + \mathrm{stol} \cdot (N _ {\mathrm{test}} - N _ {\mathrm{matched}})}{N _ {\mathrm{test}}},\tag{26}
$$

combining coverage (METRe) and precision (RMSE) into a single score.

## H. Additional Results

We provide computational cost analysis (Table H.1), polymorph-aware METRe evaluation (Table H.2), template-conditioned CSP results (Table H.3), atom ordering and permutation ablations (Table H.4), scaling behavior (Figure H.1), filtered vs. unfiltered match rate (Table H.5), DNG on MPTS-52 (Table H.6), unified vs. task-specific training (Table H.7), and decoupled time axes ablation and comparison with adapted DNG baselines (Table H.8).

Table H.1. Computational cost comparison. MCFlow-B achieves faster per-step training and inference than the baselines despite more parameters, because Transformer dense operations are more hardware-efficient than E(3)-equivariant GNN message passing. Combined with faster metric saturation (Figure 3), MCFlow achieves lower total inference cost. We report wall-clock training time per epoch and inference time per integration step, measured on a single NVIDIA RTX 3090.

<table><tr><td>Model</td><td>Params</td><td>Batch</td><td>Train (1 Epoch)</td><td>Infer (1 Step)</td></tr><tr><td>DiffCSP</td><td>12.3M</td><td>256</td><td>26.0s</td><td>111.1ms</td></tr><tr><td>FlowMM</td><td>28.3M</td><td>256</td><td>52.11s</td><td>240.7ms</td></tr><tr><td>MCFlow-S</td><td>33.7M</td><td>256</td><td>8.54s</td><td>23.9ms</td></tr><tr><td>MCFlow-B</td><td>134.0M</td><td>256</td><td>22.27s</td><td>68.7ms</td></tr><tr><td>MCFlow-L</td><td>464.6M</td><td>128</td><td>77.68s</td><td>113.5ms</td></tr></table>

Table H.2. Polymorph-aware CSP evaluation using METRe (Martirossyan et al., 2025). MCFlow achieves the highest METRe under polymorph and original splits, indicating robustness to evaluation methodology. METRe (Match Everyone to REference) computes the fraction of reference structures that find at least one matching generated structure; this corrects the standard match rate, whose one-to-one pairing underestimates models that correctly generate multiple stable polymorphs per composition.

<table><tr><td>Split</td><td>Model</td><td>METRe (%) ↑</td><td>RMSE ↓</td><td>cRMSE ↓</td></tr><tr><td rowspan="4">Polymorph</td><td>DiffCSP</td><td>53.1</td><td>0.084</td><td>0.279</td></tr><tr><td>FlowMM</td><td>65.2</td><td>0.079</td><td>0.226</td></tr><tr><td>OMatG</td><td>70.5</td><td>0.056</td><td>0.187</td></tr><tr><td>MCFlow-B</td><td>70.7</td><td>0.068</td><td>0.195</td></tr><tr><td rowspan="6">Original</td><td>DiffCSP</td><td>58.8</td><td>0.064</td><td>0.244</td></tr><tr><td>FlowMM</td><td>67.0</td><td>0.067</td><td>0.210</td></tr><tr><td>OMatG</td><td>66.0</td><td>0.058</td><td>0.208</td></tr><tr><td>MCFlow-S</td><td>62.3</td><td>0.137</td><td>0.274</td></tr><tr><td>MCFlow-B</td><td>69.7</td><td>0.070</td><td>0.200</td></tr><tr><td>MCFlow-L</td><td>70.9</td><td>0.060</td><td>0.190</td></tr></table>

Table H.3. Template-conditioned crystal structure prediction on MP-20 and MPTS-52. MCFlow outperforms the template-conditioned baselines DiffCSP++ and SGFM on both datasets. Evaluation under structural templates extracted from the target structure; for MCFlow, MR and RMSE are computed on generated samples matching the target template.

<table><tr><td rowspan="2">Model</td><td colspan="2">MP-20</td><td colspan="2">MPTS-52</td></tr><tr><td>MR (%) ↑</td><td>RMSE ↓</td><td>MR (%) ↑</td><td>RMSE ↓</td></tr><tr><td>DiffCSP++</td><td>80.27</td><td>0.0295</td><td>46.29</td><td>0.0896</td></tr><tr><td>SGFM</td><td>82.74</td><td>0.0288</td><td>51.79</td><td>0.0827</td></tr><tr><td>MCFlow-S</td><td>79.21</td><td>0.0238</td><td>73.91</td><td>0.0415</td></tr><tr><td>MCFlow-B</td><td>85.31</td><td>0.0210</td><td>77.61</td><td>0.0361</td></tr><tr><td>MCFlow-L</td><td>85.96</td><td>0.0201</td><td>74.63</td><td>0.0386</td></tr></table>

Table H.4. Impact of atom ordering and permutation strategies on CSP and DNG. Electronegativity ordering outperforms atomic number ordering due to the direct correspondence with cation-anion roles exploited by the DiT. Full N! random permutation substantially degrades performance, as the permutation space overwhelms learning capacity. All variants use MCFlow-B on MP-20.

<table><tr><td rowspan="2">Ordering</td><td colspan="2">CSP</td><td colspan="2">DNG</td></tr><tr><td>MR (%) ↑</td><td>RMSE ↓</td><td>Struct (%) ↑</td><td>Comp (%) ↑</td></tr><tr><td>Atomic Number</td><td>59.81</td><td>0.0951</td><td>99.30</td><td>88.09</td></tr><tr><td>Rand. Perm.</td><td>54.25</td><td>0.1184</td><td>99.45</td><td>86.12</td></tr><tr><td>Electronegativity</td><td>63.14</td><td>0.0611</td><td>99.44</td><td>89.85</td></tr></table>

![](images/9700a3e6dfcdfbef6db97f3486d50c8d65f2efb584a68fcc38577a31bb2a190d.jpg)  
Figure H.1. Scaling behavior of MCFlow across model sizes. Larger MCFlow variants consistently improve training loss, DNG validity, and CSP match rate. Training loss, DNG valid rate and CSP match rate over training epochs for small, base, and large models (left). Correlation between model size and training loss, validity, and CSP match rate at epoch 4000 (right).

Table H.5. Filtered and unfiltered CSP match rates on MP-20 and MPTS-52. MCFlow-L consistently outperforms all baselines under both evaluation schemes. The unfiltered MR is included to capture physically real structures (∼10% in MP-20) that fail SMACT validity rules. Performance is reported as filtered / unfiltered MR using single-sample generation with noisy guidance. OMatG corresponds to the LinearODE variant.

<table><tr><td rowspan="2">Model</td><td colspan="2">MP-20</td><td colspan="2">MPTS-52</td></tr><tr><td>MR (%) ↑</td><td>RMSE ↓</td><td>MR (%) ↑</td><td>RMSE ↓</td></tr><tr><td>DiffCSP</td><td>52.51 / 57.82</td><td>0.0600 / 0.0627</td><td>14.29 / 15.79</td><td>0.1489 / 0.1533</td></tr><tr><td>FlowMM</td><td>59.98 / 66.22</td><td>0.0629 / 0.0661</td><td>20.28 / 22.29</td><td>0.1486 / 0.1541</td></tr><tr><td>OMatG</td><td>63.75 / 69.83</td><td>0.0720 / 0.0741</td><td>25.15 / 27.38</td><td>0.1931 / 0.1970</td></tr><tr><td>MCFlow-S</td><td>56.10 / 61.78</td><td>0.1269 / 0.1321</td><td>22.88 / 24.74</td><td>0.1846 / 0.1920</td></tr><tr><td>MCFlow-B</td><td>63.14 / 69.23</td><td>0.0611 / 0.0663</td><td>26.46 / 28.77</td><td>0.1577 / 0.1610</td></tr><tr><td>MCFlow-L</td><td>64.08 / 70.38</td><td>0.0561 / 0.0592</td><td>27.16 / 29.58</td><td>0.1401 / 0.1497</td></tr></table>

Table H.6. De novo generation results on the MPTS-52 benchmark. MCFlow achieves the highest compositional validity and competitive structural validity on MPTS-52. The MPTS-52 dataset contains 100.00% structurally valid and 88.24% compositionally valid structures. Bold and underline indicate the best and second-best results, respectively.

<table><tr><td>Model</td><td>Structural Validity (%) ↑</td><td>Compositional Validity (%) ↑</td></tr><tr><td>DiffCSP</td><td>67.47</td><td>55.80</td></tr><tr><td>SymmCD</td><td>87.11</td><td>78.18</td></tr><tr><td>DiffCSP++</td><td>99.87</td><td>77.52</td></tr><tr><td>SGEquiDiff</td><td>97.79</td><td>79.83</td></tr><tr><td>MCFlow-S</td><td>96.73</td><td>84.62</td></tr><tr><td>MCFlow-B</td><td>98.34</td><td>85.57</td></tr><tr><td>MCFlow-L</td><td>97.34</td><td>85.21</td></tr></table>

Table H.7. CSP-only vs. unified training on MP-20. CSP-only (t = 1 during training) and unified training yield nearly identical MR, indicating no destructive interference. The unified model additionally supports DNG, ATG, and masked ATG without retraining, and noisy guidance (NG) provides a further gain only available through decoupled time training.

<table><tr><td>Method</td><td>MR (%) ↑</td><td>RMSE ↓</td></tr><tr><td>CSP-only</td><td>61.92</td><td>0.0638</td></tr><tr><td>MCFlow-B w/o NG</td><td>62.11</td><td>0.0624</td></tr><tr><td>MCFlow-B</td><td>63.14</td><td>0.0611</td></tr></table>

Table H.8. Decoupled time axes ablation and comparison with adapted DNG baselines on MP-20 CSP. Decoupled time axes are essential: coupling t=s substantially degrades CSP performance. DNG-trained DiffCSP and FlowMM, adapted to CSP by overwriting composition with ground-truth values at every integration step, also achieve substantially lower MR due to their coupled noise schedules

<table><tr><td>Method</td><td>MR (%) ↑</td><td>RMSE ↓</td></tr><tr><td>DiffCSP DNG</td><td>3.76</td><td>0.3396</td></tr><tr><td>FlowMM DNG</td><td>27.01</td><td>0.1947</td></tr><tr><td>MCFlow-B coupled (t=s)</td><td>45.58</td><td>0.1499</td></tr><tr><td>MCFlow-B</td><td>63.14</td><td>0.0611</td></tr></table>

Pm3m

Fm3m

P4=mmm

Ca<sub>4</sub>Ni<sub>4</sub>O<sub>12</sub>

Pm3m

## I. Visualizations of Samples

We visualize qualitative samples from MCFlow across the three tasks: crystal structure prediction (Figure I.1), atom type generation (Figure I.2), and de novo generation (Figure I.3).

![](images/6fdbbed8d491b232578ef66d635deea7f1a7b2e7572cd5f34cf8175df8b3d5f7.jpg)  
Pm3m

![](images/e550125827c482c18d1dbce2237f9167dd41b6dad0bfe95d13edc0ec198725a7.jpg)

![](images/a607024e9115deaadf55c5756a752cf772b4b9cd7f8f6da1e5dfaf4536c9eebc.jpg)  
Fm3m

![](images/a8cf9688fc62417ca52876d1536735c6f9b7daf86e5810880af9cc0021b3d26c.jpg)  
P4=mmm

![](images/0e899d7e784b76dcd1e7cd92fe2b5f898d03a9e2e44bbb393af6861742b04c04.jpg)

P4=mmm

![](images/e19c6b07e8030c98000bffb26e44305559969388677151162e3360494ee0328b.jpg)  
P4=mmm

![](images/f2576f2e1790cde2aba665d70a8f4658a9c822aa68a97a3f14c7fb3a9f6f8784.jpg)  
Fm3m

![](images/873e2c1467b05bc010d0d049177efb2c64e9bac6ae3b8fe8e21c8b7447d9f493.jpg)

![](images/53c46b604e2d7bfc71fe6b903350d9020a2f870ae5bfe289c573a580b6feed97.jpg)

P4=mmm

![](images/a0c3e3cdb1700f3fc87db7a38fcc573fcd8cc06cd9baead98d95bd74cb22258d.jpg)

![](images/4ca30004aeb85bebba7a6c3b1344daafbf336b598dbbf967e27449495660e1d9.jpg)

![](images/d9dbdfc3910a8bc9d8b4c0a5c71fcaf7522954110e7c5ba6df7056cb2aee9c37.jpg)

![](images/ff4c37ea0ba68d19302dd91836f763d7e95955ccc807bb4d39c301f60816cde0.jpg)

![](images/904fd9e76c98fc8d137348be71e468f5702625868da3a00d864764a22bf4cf0e.jpg)  
Fm3m  
P4=mmm

![](images/29ee764316f19d2a163c84145bffdc63c208404a56fa4a5ba731bd6501fb3274.jpg)

![](images/721fee87467cd5e868fe1295f572536e9790d8004455b244fb8425a9e7811695.jpg)  
Pm3m

![](images/742c5a886a55b0c1426643956edc71878995b488bfb3fd6c1bdf7297dcd6582d.jpg)  
Fm3m

Fm3m

![](images/f8f46854f778c5be91ccdb79f683793134cac989021c2f1da78b09c3a2d33312.jpg)  
Fm3m

![](images/ddf85e474fa03add2b01663f20e52f12fa4c33636dc59b863b5cd1451045bdd0.jpg)  
P4=mmm

Fm3m

![](images/04f7016b7fb9f79d031fc87282ee0e4cc1e930f89e5f42302e54a527e7676144.jpg)

P4=mmm

![](images/a84915d284b8c47372b28fed1bb98173d1ee7790ea95c827dda5cea644158ce0.jpg)  
P4=mmm

## Figure I.1. Crystal structure prediction. MCFlow explores multiple crystal structures with different space groups conditioned on a single composition, illustrated for the alloy AlFe<sub>3</sub> (top-left, target crystal).

![](images/d44e80271d19960569700d2292a86c5df0ac3ba6394950b6e3495374a4101a2b.jpg)

![](images/aa7084da32513e152c17013154c9863a04d7a05e60c7de943f7e7f586b0350a0.jpg)

![](images/67d222f44e05971d7f6cb840fe927fc38007e0deb6390cc6794a3990e34d1724.jpg)  
Ca<sub>2</sub>Mn<sub>4</sub>O<sub>12</sub>SmY

![](images/d8d427d5cbae2fb5c537b6a2baadc9f30c249e2f08467a3b696f14164623c6ae.jpg)

Cr<sub>4</sub>Nd<sub>4</sub>O<sub>12</sub>

![](images/f099067434e17e20393ce4626797bc40930f8de6cd19d7640ca28363948a1452.jpg)  
Mn<sub>4</sub>O<sub>12</sub>Yb<sub>4</sub>

![](images/825d5e8346b9a8aafe175b6814f630bbb66298d85ca7f7d6b9337399ec30b3d0.jpg)  
Al<sub>4</sub>Ho<sub>4</sub>O<sub>12</sub>

![](images/b789cf0beed5ddf48752b104da414403792d74ac717f25a7786e773d172609ad.jpg)

![](images/aaf5d367b6bb35b28b2d6bbff08ea54a1de89233bf6d9ac4f4edaec7cf61745a.jpg)

![](images/1b2d115a5a71577876e41f9f42af62a99f5699a7a84d5bf49a2074ab12f77b09.jpg)

Ca<sub>4</sub>Fe<sub>4</sub>O<sub>12</sub>

![](images/1bee171c44e24acafb85880636cf38816b12d6fcefe26f5c2b9578a5a216319c.jpg)

![](images/95487398de30fc658f87908654b78b7e8f65efb6012e4dcc707adb5f1c2b7e4e.jpg)

Gd<sub>2</sub>Na<sub>2</sub>O<sub>12</sub>Ti<sub>4</sub>

![](images/6c9f47579bc0ebb9743cae80c88b525e12b20c2fbdb6b2f382fd8ae0956824e1.jpg)

Ca<sub>4</sub>O<sub>12</sub>Ti<sub>4</sub>

![](images/a559284cf7f835a6ba03337e6797e444d44545f2c0b6e6c4211b13836b990550.jpg)

![](images/39bb78fe476f6ecc8b9f8fb3c0db46a2236515c9905a60666702373a8a48f042.jpg)

Ca<sub>2</sub>Mn<sub>4</sub>O<sub>12</sub>Sm<sub>2</sub>

Ca<sub>4</sub>Fe<sub>4</sub>O<sub>12</sub>

Cr<sub>4</sub>La<sub>2</sub>O<sub>12</sub>Pr<sub>2</sub>

![](images/066ca3e7efa68d0aa6c7cc3c62010b4575abb41696d9618403136aed0a1f82a0.jpg)  
Co<sub>4</sub>Nd<sub>4</sub>O<sub>12</sub>

![](images/d7aecb384747316e7c64a0ec0d280d8570fab294a10c49578e777fe13507757d.jpg)  
Nd<sub>4</sub>Ni<sub>4</sub>O<sub>12</sub>

![](images/3f327d7bea9bd2e24ff3c0ffb597992ba9b776dd319ab35a959f70a11609c516.jpg)  
O<sub>12</sub>Ti<sub>4</sub>Yb<sub>4</sub>

![](images/f983a31146d2bb7ef27ba7ac857d61d2c8dccaf4a2a4c6ecdb5f819879b462e5.jpg)  
Ca<sub>2</sub>Ho<sub>2</sub>Ni<sub>4</sub>O<sub>12</sub>

![](images/92051556a53ecbd8c9da34db39a94688840f8ca435e4b2fb7ad189bd067a83ef.jpg)  
Ga<sub>4</sub>O<sub>12</sub>Yb<sub>4</sub>

![](images/408ff433ac693ee83a7ea182d4fd4e3ff733b401354ba99575202ae400c35606.jpg)  
O<sub>12</sub>Ti<sub>4</sub>Yb<sub>4</sub>

![](images/16a49a83869046605a785c2c2de950c498d52b7a967f26628b77a1c4f18dfbfe.jpg)  
Ca<sub>3</sub>LaMn<sub>4</sub>O<sub>12</sub>

Figure I.2. Atom type generation. MCFlow captures multimodal compositional distributions conditioned on a structure, generating diverse compositions for a given perovskite structure of $\mathrm { { C a _ { 4 } N i _ { 4 } O _ { 1 2 } } }$ (top-left, target crystal).

![](images/f043cf6367859ed53162044250d2f6722dc52ab4156b57294b6dbf1a065beff2.jpg)  
Figure I.3. De novo generation. MCFlow jointly generates diverse atom types and crystal structures.