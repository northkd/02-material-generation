# OneFlowSBI: One Model, Many Queries for Simulation-Based Inference

Mayank Nautiyal <sup>1</sup> <sup>2</sup> Li Ju <sup>1</sup> <sup>2</sup>

Melker Ernfors <sup>1</sup> Klara Hagland <sup>1</sup> Ville Holma <sup>1</sup> Maximilian Werko S¨ oderholm¨ Andreas Hellander <sup>1</sup> Prashant Singh <sup>1</sup> <sup>2</sup>

## Abstract

We introduce OneFlowSBI, a unified framework for simulation-based inference that learns a single flow-matching generative model over the joint distribution of parameters and observations. Leveraging a query-aware masking distribution during training, the same model supports multiple inference tasks, including posterior sampling, likelihood estimation, and arbitrary conditional distributions, without task-specific retraining. We evaluate OneFlowSBI on ten benchmark inference problems and two high-dimensional real-world inverse problems across multiple simulation budgets. OneFlowSBI is shown to deliver competitive performance against state-of-the-art generalized inference solvers and specialized posterior estimators, while enabling efficient sampling with few ODE integration steps and remaining robust under noisy and partially observed data.

## 1. Introduction

Mechanistic models and simulators are indispensable tools that complement theoretical and experimental science, enabling a deeper understanding of physical systems and accelerating scientific discovery. Simulation-based inference (SBI) has gained increasing prominence recently in various domains such as systems biology, epidemiology, physics, and climate science, as means to fit observed data to simulators (Cranmer et al., 2020). Once calibrated in this way, the simulators can be used to evaluate what-if scenarios, or explore various behaviors present in the underlying physical system. However, high-fidelity simulators are often characterized by significant complexity, rendering the model likelihood either analytically intractable or computationally prohibitive to evaluate. Because the likelihood is frequently defined implicitly through marginalization over unobserved latent variables (Lavin et al., 2021), classical likelihood-based inference methods become impractical. SBI addresses this by learning surrogate models from samples $( \pmb \theta , \mathbf y ) \sim p ( \pmb \theta ) p ( \mathbf y \mid \pmb \theta )$ , where $p ( \pmb \theta )$ is a user defined prior encoding domain knowledge or plausibility constraints, and $p ( \mathbf { y } \mid \mathbf { \theta } )$ is accessed only through simulator calls, without explicit likelihood evaluation (Sisson et al., 2018). These learned surrogates are then used within Bayesian inference pipelines to approximate a range of inference targets, including posterior distributions, likelihood functions, marginal estimates, and conditional distributions, under limited simulation budgets.

Most existing SBI methods are designed as specialized solvers for a single inference target, commonly the posterior, using expressive conditional generative models (Greenberg et al., 2019; Papamakarios & Murray, 2016; Ramesh et al., 2022; Geffner et al., 2023; Wildberger et al., 2023). While effective for standard posterior inference, this paradigm becomes restrictive in generalized settings where observations may be missing, partially observed, or corrupted by measurement noise, and where downstream workflows require access beyond the full posterior – such as likelihood surrogates for model criticism (Radev et al., 2023). These considerations motivate learning a reusable representation of the joint distribution $p ( \pmb \theta , \mathbf y )$ that supports flexible conditional queries (Gloeckler et al., 2024). However, learning the full joint distribution is substantially more challenging than learning the posterior alone, particularly when the parameter space is low-dimensional but the observations are high-dimensional (e.g., time-series/spatiotemporal modeling). This difficulty is further amplified by modality mismatch, where the structural disparity between vector-valued parameters and structured observations (e.g., images or trajectories) makes scalable joint modeling non-trivial.

To address these challenges of dimensionality and modality mismatch in the generalized inference setting, we introduce a unified framework that learns a single generative model of the joint distribution $p ( \pmb \theta , \mathbf y )$ via flow matching. Leveraging a stable regression objective rooted in optimal transport geometry, the proposed OneFlowSBI framework effectively bridges the structural gap between parameters and high-dimensional observations and supports efficient sampling through favorable flow geometry. This approach utilizes dynamic coordinate masking to enable a single trained model to answer a wide range of inference queries, including posterior estimation, likelihood evaluation, and arbitrary conditionals–without retraining. Empirically, OneFlowSBI closely matches or exceeds specialized methods across a majority of benchmarks and simulation budgets while retaining full generality, specifically outperforming baselines on complex multimodal distributions.

Contributions. (i) We introduce OneFlowSBI, a unified joint flow-matching framework that enables diverse inferential queries within a single, masked generative model.

(ii) We derive a mask-aware flow formulation using linear probability paths that enforce straight transport geometry; enabling high-fidelity conditional sampling with minimal ODE discretization overhead.

(iii) The proposed framework is empirically validated on ten benchmark problems with varying structural and statistical difficulty, together with two high-dimensional inverse problems, demonstrating competitive accuracy and robustness under noisy and partially observed data.

Outline. Section 2 reviews related work. Section 3 introduces the preliminaries. Section 4 presents the proposed method. Results and ablations are reported in Sections 5 and 6. Section 7 concludes the paper.

## 2. Related Work

The related literature is organized into three broad categories, covering specialized posterior solvers, likelihoodbased SBI approaches, and generalized SBI frameworks.

Specialized posterior solvers. A large body of neural SBI work focuses on learning the posterior $p ( \pmb { \theta } \mid \mathbf { y } )$ directly from simulated pairs $\{ ( \pmb { \theta } _ { i } , \mathbf { y } _ { i } ) \} _ { i = 1 } ^ { N }$ using expressive conditional generative models. A notable advantage is amortization: once trained, the model provides posterior inference for any new observation via a single forward pass, eliminating the need for per-instance optimization. This contrasts starkly with classical likelihood-free methods such as Approximate Bayesian Computation (ABC) (Beaumont et al., 2002) and Sequential Monte Carlo ABC (SMC-ABC) (Toni et al., 2009), which require repeated simulation with acceptance or weighting schemes, hand-crafted summary statistics, and distance metrics that may scale poorly to high-dimensional observations (Sisson et al., 2018).

Neural posterior estimation (NPE) is an early amortized posterior inference approach, learning a conditional density $q _ { \psi } ( \pmb { \theta } \mid \mathbf { y } )$ from simulations for fast posterior sampling (Papamakarios & Murray, 2016). Sequential variants improve inference performance at a fixed simulation budget by iteratively refining the estimator and concentrating simulations in regions of high posterior mass (Papamakarios & Murray, 2016; Lueckmann et al., 2017; Greenberg et al., 2019). Beyond normalizing flows, posterior inference has been explored with adversarial training (Ramesh et al., 2022) and continuous-time methods such as flow matching posterior estimation (FMPE), which learns conditional vector fields via flow matching objectives (Wildberger et al., 2023). Despite strong empirical performance, these methods specialize to $p ( \pmb \theta \mid \mathbf { y } )$ and do not readily support alternative inference queries, missing observations, or corrupted data without retraining or additional inference mechanisms.

Likelihood-based solvers. A complementary approach targets the simulator likelihood rather than the posterior. Neural likelihood estimation (NLE) trains a conditional density model $q _ { \psi } ( \mathbf { y } \mid \pmb { \theta } ) \approx p ( \mathbf { y } \mid \pmb { \theta } )$ by maximizing its conditional log-likelihood on simulated pairs, typically using normalizing flows as flexible likelihood surrogates (Cranmer et al., 2020). This separation is attractive because a learned likelihood can be reused across priors and supports downstream Bayesian queries beyond posterior sampling. However, in practice, posterior inference requires additional MCMC steps to draw samples, introducing computational overhead and tuning considerations at inference time. Sequential Neural Likelihood (SNL) iteratively refines the surrogate likelihood by selecting parameters from the current approximate posterior, requiring an inference step at each round (Papamakarios et al., 2019; Durkan et al., 2018). NLE is often more effective when the parameter space is highdimensional, whereas NPE is typically preferable when the observation space is high-dimensional, since mapping highdimensional inputs to low-dimensional outputs is generally easier (Cranmer et al., 2020).

Generalized SBI solvers. Several methods target the joint distribution $p ( \pmb \theta , \mathbf y )$ to enable multiple inference queries through conditioning. Jointly Amortized Neural Approximation of Complex Bayesian Models (JANA) trains a summary network, posterior estimator, and likelihood model simultaneously, requiring careful balancing of multiple training objectives across networks (Radev et al., 2023). Similarly, Sequential Neural Posterior and Likelihood Approximation (SNPLA) learns both posterior and likelihood models using normalizing flows sequentially, but maintains separate estimators without a unified mechanism for arbitrary conditionals (Wiqvist et al., 2021). In contrast, Simformer trains a single Transformer-based score model on $p ( \pmb \theta , \mathbf y )$ and uses conditioning masks over tokenized variables to generate diverse conditionals from one set of parameters (Gloeckler et al., 2024). However, the Transformer-backbone brings complexity: self-attention scales quadratically with token count, reverse-time diffusion requires several iterative steps at inference, and the combination introduces a large hyperparameter space that can be challenging to tune. These limitations become particularly pronounced in high-dimensional settings and when handling heterogeneous modalities such as images and spatiotemporal time series, where token counts, memory usage, and inference latency grow rapidly.

![](images/55ec99c54e9fa2f89705134dbe817c700d0d47ba6359f00a9ed07cc8bc89cbec.jpg)  
Figure 1. OneFlowSBI architecture. The flow network operates on the joint state $\mathbf { z } _ { t } = ( \theta _ { t } , \mathbf { y } _ { t } )$ , where observed and latent components are controlled by a binary mask m. Conditioned on time t, the network learns a masked velocity field, yielding a single model of the joint distribution $p ( \pmb \theta , \mathbf y )$ ).

## 3. Preliminaries

Flow matching. Given data $\{ { \bf x } _ { i } \} _ { i = 1 } ^ { n }$ with $\mathbf { x } _ { i } \sim q ( \mathbf { x } )$ , flow matching (Lipman et al., 2023) learns a generative model of $q ( \mathbf { x } )$ by constructing a continuous-time path of distributions $\{ p _ { t } \} _ { t \in [ 0 , 1 ] }$ that connects a simple base distribution $p _ { 0 }$ to the data distribution. Training minimizes the conditional flow matching (CFM) objective,

$$
\mathcal {L} _ {\mathrm{CFM}} (\phi) = \mathbb {E} _ {t, \mathbf {x} _ {1}, \mathbf {x} _ {t}} \left[ \left\| \mathbf {v} _ {t} ^ {\phi} (\mathbf {x} _ {t}) - \mathbf {v} _ {t} (\mathbf {x} _ {t} \mid \mathbf {x} _ {1}) \right\| _ {2} ^ {2} \right],\tag{1}
$$

where $\mathbf { x } _ { 1 } \sim q ( \mathbf { x } ) , \mathbf { x } _ { t } \sim p _ { t } ( \mathbf { x } _ { t } \mid \mathbf { x } _ { 1 } )$ , and $\mathbf { v } _ { t } ^ { \phi }$ is a neural timedependent vector field with parameters $\phi ,$ , while $\mathbf { v } _ { t } ( \mathbf { x } _ { t } \mid \mathbf { x } _ { 1 } )$ denotes the conditional target velocity. This conditional objective is tractable and equivalent to marginal flow matching since $p _ { t } ( \mathbf { x } _ { t } ) = \mathbb { E } _ { \mathbf { x } _ { 1 } \sim q ( \mathbf { x } ) } [ p _ { t } ( \mathbf { x } _ { t } \mid \mathbf { x } _ { 1 } ) ]$ . A common choice is optimal transport (OT), which couples $\mathbf { x } _ { 0 } \ \sim \ p _ { 0 }$ with $\mathbf { x } _ { 1 } \sim q ( \mathbf { x } )$ via $\mathbf { x } _ { t } = t \mathbf { x } _ { 1 } + \left( 1 - t \right) \mathbf { x } _ { 0 } ,$ yielding a constant conditional velocity ${ \bf v } _ { t } ( { \bf x } _ { t } \mid { \bf x } _ { 1 } ) = { \bf x } _ { 1 } - { \bf x } _ { 0 }$ . Sampling is performed by solving the ODE $\begin{array} { r } { \frac { d \mathbf { x } ( t ) } { d t } = \mathbf { v } _ { t } ^ { \phi } ( \mathbf { x } ( t ) ) } \end{array}$ forward from t = 0 to t = 1 with $\mathbf { x } _ { 0 } \sim p _ { 0 }$ , so that $\mathbf { x } _ { 1 } \sim q ( \mathbf { x } )$

Masking and Conditional Generation. Mask-based conditioning provides a flexible mechanism for learning conditional distributions within a single generative model by explicitly encoding missingness. The paradigm originates from image inpainting, where binary masks distinguish observed pixels from missing regions, enabling models to perform completion under arbitrary masking patterns without task-specific retraining (Lugmayr et al., 2022). Related ideas appear in masked token prediction for transformerbased language and vision models (Devlin et al., 2019; He et al., 2022; Chang et al., 2022), where prediction targets are defined by arbitrary masking configurations.

Flow matching naturally complements mask-based conditioning through its flexibility in specifying reference distributions (Lipman et al., 2023). Initializing generation from appropriately constructed reference distributions allows the induced flow to selectively evolve only the masked variables, while preserving observed coordinates as fixed boundary conditions throughout generation. This enables a single flow-matching model to parameterize a broad family of conditional distributions, with different conditioning patterns instantiated simply by varying the mask at generation time, without requiring separate models or retraining.

Motivated by these properties, we combine flow matching with mask-based conditioning to construct a unified framework for SBI. A single model is trained to represent the joint distribution $p ( \pmb \theta , \mathbf y )$ , from which arbitrary conditional distributions are realized through selective masking at inference time. The formal construction and training objective are presented in the next section.

## 4. Method

We model the joint distribution $p ( \pmb \theta , \mathbf y )$ using a single flowmatching generative model, where $\pmb { \theta } \in \mathbb { R } ^ { d _ { \theta } }$ and $\mathbf { y } \in \mathbb { R } ^ { d _ { \mathfrak { z } } }$ denote simulator parameters and observations of dimen sions $d _ { \theta }$ and $d _ { y }$ , respectively. Let $\mathbf { z } = [ \pmb { \theta } ; \mathbf { y } ] \in \mathbb { R } ^ { d _ { \theta } + d _ { \ y } }$ denote the joint latent variable, which defines the state space evolved by the flow. We introduce a binary mask m $\in \{ 0 , 1 \} ^ { d _ { \theta } + d _ { y } }$ , where $m _ { i } = 1$ denotes an observed coordinate that remains fixed throughout the flow, and $m _ { i } = 0$ denotes an unobserved coordinate that is transported by the flow. The mask defines subspaces over which probability mass is transported, encouraging a joint vector field that remains consistent across diverse conditioning patterns.

Building on the flow-matching formulation introduced in Section 2, we consider the following masked linear interpolant satisfying the boundary conditions ${ \bf z } _ { 0 } \sim p _ { 0 }$ , where $p _ { 0 }$ is a standard normal distribution defined on the unobserved subspace, and $\mathbf { z } _ { 1 } \sim p ( \pmb { \theta } ) p ( \mathbf { y } \mid \pmb { \theta } )$ , which is defined

for $t \in [ 0 , 1 ]$ as,

$$
\mathbf {z} _ {t} = \mathbf {m} \odot \mathbf {z} _ {1} + (\mathbf {1} - \mathbf {m}) \odot (t \mathbf {z} _ {1} + (1 - t) \mathbf {z} _ {0}),\tag{2}
$$

which induces a tractable conditional path $p _ { t } ( \mathbf { z } _ { t } \mid \mathbf { z } _ { 1 } , \mathbf { m } )$ Under this construction, transport occurs only along the unobserved coordinates, yielding a constant conditional target velocity along each trajectory,

$$
\mathbf {v} _ {t} (\mathbf {z} _ {t} \mid \mathbf {z} _ {1}, \mathbf {m}) = (\mathbf {1} - \mathbf {m}) \odot (\mathbf {z} _ {1} - \mathbf {z} _ {0}).\tag{3}
$$

To train the model, we define a masked conditional flowmatching objective derived from the conditional flowmatching loss in Eq. (1). We learn a time-dependent neural vector field $\mathbf { v } _ { t } ^ { \phi } ( \mathbf { z } _ { t } , \mathbf { m } )$ by matching the target velocity only on the coordinates designated as unobserved by the mask. We define the masked residual $\mathbf { r } _ { t } ^ { \phi } : = \mathbf { m } ^ { c } \odot \big ( \mathbf { v } _ { t } ^ { \tilde { \phi } } ( \mathbf { z } _ { t } , \mathbf { m } ) -$ $\mathbf { v } _ { t } ( \mathbf { z } _ { t } \mid \mathbf { z } _ { 1 } , \mathbf { m } ) )$ , where $\mathbf { m } ^ { c } = \mathbf { 1 } - \mathbf { m }$ selects the unknown coordinates. The resulting OneFlowSBI loss is,

$$
\mathcal {L} _ {\text { OneFlowSBI }} (\phi) = \mathbb {E} _ {t, \mathbf {z} _ {1}, \mathbf {z} _ {t}, \mathbf {m}} \left[ \frac {1}{| \mathbf {m} ^ {c} |} \left\| \boldsymbol {w} ^ {1 / 2} \odot \mathbf {r} _ {t} ^ {\phi} \right\| _ {2} ^ {2} \right],\tag{4}
$$

where $\begin{array} { r } { | { \bf m } ^ { c } | = \sum _ { i } m _ { i } ^ { c } } \end{array}$ normalizes for different numbers of generated coordinates. In SBI, observations often have much higher dimensionality than parameters $( d _ { y } \gg d _ { \theta } )$ causing the loss to be dominated by the observation block. To balance this, we set $w _ { i } = \lambda _ { \theta }$ for parameter dimensions $( i \leq d _ { \theta } )$ and $w _ { i } = 1$ for observation dimensions $( i > d _ { \theta } )$ with $\lambda _ { \theta } = d _ { y } / d _ { \theta }$ to equalize gradient magnitudes across the joint space. This masking mechanism ensures the joint vector field remains consistent across diverse conditioning patterns, enabling inference under arbitrary combinations of observed and unobserved variables.

Masking Approach. To optimize training for core SBI tasks, we define a masking distribution $p ( \mathbf { m } )$ as a mixture of primary inference modes,

$$
p (\mathbf {m}) = \alpha \delta_ {\mathbf {m} _ {\text { post }}} + \beta \delta_ {\mathbf {m} _ {\text { like }}} + (1 - \alpha - \beta) p _ {\text { partial }} (\mathbf {m}).\tag{5}
$$

where weights $\alpha , \beta \ \geq \ 0$ satisfy $\alpha + \beta \leq 1$ Here, $\delta _ { \mathbf { m } }$ denotes a Dirac point mass concentrated at m, with ${ \bf { m } } _ { \mathrm { { p o s t } } } = \left[ { \bf { 1 } } _ { d _ { \theta } } ; { \bf { 0 } } _ { d _ { y } } \right]$ and $\mathbf { m } _ { \mathrm { l i k e } } = [ \mathbf { 0 } _ { d _ { \theta } } ; \mathbf { 1 } _ { d _ { y } } ]$ targeting full posterior and likelihood inference, respectively. The component $p _ { \mathrm { p a r t i a l } }$ facilitates broader generalization via a hierarchical sampling scheme: we draw hyperparameters $\pi _ { \theta } , \pi _ { y } \sim \mathrm { B e t a } ( 0 . 5 , 0 . 5 )$ and sample mask bits independently as $m _ { i } \sim$ Bernoulli(π<sub>θ</sub>) for $\textit { i } \leq \ d _ { \theta }$ and $m _ { j } \sim$ Bernoulli $\left( \pi _ { y } \right)$ for $j > d _ { \theta }$ . We set $\alpha = \beta = 0 . 1 5$ , allocating 30% of training probability mass to the two core SBI queries, while the remaining 70% is assigned to partial conditioning. These weights lightly bias training toward the primary inference targets (posterior and likelihood) and can be adjusted to emphasize specific tasks as needed.

Inference via masking. Inference is carried out by integrating a mask-constrained ODE on the joint state space. For a fixed mask m, we initialize ${ \bf z } _ { 0 } = { \bf m } \odot { \bf z } _ { \mathrm { o b s } } + ( { \bf 1 } - { \bf m } ) \odot \varepsilon$ with $\varepsilon \sim \mathcal { N } ( { \bf 0 , I } )$ , and evolve the trajectory $\mathbf { z } _ { t }$ as,

$$
\frac {d \mathbf {z} _ {t}}{d t} = (\mathbf {1} - \mathbf {m}) \odot \mathbf {v} _ {t} ^ {\phi} (\mathbf {z} _ {t}, \mathbf {m}),\tag{6}
$$

for $t \in [ 0 , 1 ]$ . These dynamics leave the masked coordinates invariant, i.e. m $\mathbf { \hat { \mathbf { \rho } } } \mathbf { ) } \mathbf { z } _ { t } = \mathbf { m } \mathbf { \odot } \mathbf { z } _ { \mathrm { o b s } }$ for all t, while transporting probability mass only along the complementary subspace. The terminal state $\mathbf { z } _ { 1 }$ therefore constitutes a sample from the conditional distribution specified by the mask.

Standard SBI tasks are recovered as special cases of the joint model by applying specific mask configurations (Table 1). By clamping observed variables and integrating the vector field over the remaining coordinates, a single model can transition between posterior sampling, likelihood evaluation, and joint modeling. This framework naturally handles missing data by leaving the corresponding dimensions unmasked. More generally, the model supports arbitrary mixed conditionals $p ( \mathbf { z } _ { A } \mid \mathbf { z } _ { B } )$ ) for any disjoint subsets A and B, enabling flexible inference across diverse observation patterns without task-specific architectures or retraining.

Table 1. Mask specifications for SBI. Block masks use 0 for generated variables, 1 for conditioned variables, and × for ignored variables. For mixed conditionals, the full variable vector z is partitioned into disjoint subsets A (generated) and B (conditioned), with dimensions ${ \dot { d _ { A } } } = | A |$ and $d _ { B } = | B |$

<table><tr><td>Task</td><td>Target density</td><td>Mask m</td></tr><tr><td>Posterior</td><td> $p(\boldsymbol{\theta} \mid \mathbf{y}_{\text{obs}})$ </td><td> $[\mathbf{0}_{d_{\theta}}; \mathbf{1}_{d_{y}}]$ </td></tr><tr><td>Likelihood</td><td> $p(\mathbf{y} \mid \boldsymbol{\theta}_{\text{obs}})$ </td><td> $[\mathbf{1}_{d_{\theta}}; \mathbf{0}_{d_{y}}]$ </td></tr><tr><td>Joint</td><td> $p(\boldsymbol{\theta}, \mathbf{y})$ </td><td> $[\mathbf{0}_{d_{\theta}}; \mathbf{0}_{d_{y}}]$ </td></tr><tr><td>Prior</td><td> $p(\boldsymbol{\theta})$ </td><td> $[\mathbf{0}_{d_{\theta}}; \times]$ </td></tr><tr><td>Marginal</td><td> $p(\mathbf{y})$ </td><td> $[\times; \mathbf{0}_{d_{y}}]$ </td></tr><tr><td>Mixed conditional</td><td> $p(\mathbf{z}_{A} \mid \mathbf{z}_{B})$ </td><td> $[\mathbf{0}_{d_{A}}; \mathbf{1}_{d_{B}}]$ </td></tr></table>

Computational complexity. Training requires a single evaluation of the vector field $\mathbf { v } _ { t } ^ { \phi } ( \mathbf { z } _ { t } , \mathbf { m } )$ per sampled tuple $( { \bf z } _ { 1 } , { \bf z } _ { 0 } , t , { \bf m } )$ , as the objective in Eq. (4) consists of a single regression target along the masked probability path. At inference, generating one sample amounts to integrating a deterministic ODE with K discretization steps, resulting in $O ( K )$ evaluations of $\mathbf { v } _ { t } ^ { \phi }$ per sample. This cost is independent of the conditioning pattern - the mask only restricts which coordinates are updated through element-wise gating, while the vector field is evaluated once per step on the full joint state. Owing to the masked linear interpolant and the resulting smooth, near-linear transport geometry, accurate sampling is typically achieved with a small number of integration steps (Liu et al., 2023).

Model architecture. The OneFlowSBI model architecture is shown in Figure 1. We parameterize the masked vector field $\mathbf { v } _ { t } ^ { \phi } ( \mathbf { z } _ { t } , \mathbf { \bar { m } } )$ using a lightweight residual MLP with Adaptive LayerNorm (AdaLN) blocks (Peebles & Xie, 2023). The joint state $\mathbf { z } _ { t }$ and mask m are mapped to a hidden representation via a linear projection, while time t is encoded using a sinusoidal embedding (Vaswani et al., 2017) and transformed into AdaLN scale and shift parameters $( \gamma _ { \ell } , \beta _ { \ell } )$ . The backbone consists of L residual blocks indexed by ℓ, each applying LayerNorm, AdaLN modulation, and a two-layer MLP,

$$
\mathbf {h} _ {\ell + 1} = \mathbf {h} _ {\ell} + \operatorname{MLP} _ {\ell} \left(\left(\mathbf {1} + \boldsymbol {\gamma} _ {\ell}\right) \odot \operatorname{LN} \left(\mathbf {h} _ {\ell}\right) + \boldsymbol {\beta} _ {\ell}\right).\tag{7}
$$

A final linear projection outputs the velocity in $\mathbb { R } ^ { d _ { \theta } + d _ { y } }$ . We zero-initialize the AdaLN parameter heads and the output projection so that $\mathbf { v } _ { t } ^ { \phi } ( \mathbf { z } _ { t } , \mathbf { m } )$ ≈ 0 at initialization, improving training stability.

## 5. Experiments

We evaluate OneFlowSBI on the Simulation-Based Inference Benchmark (SBIBM) (Lueckmann et al., 2021), comprising 10 tasks covering diverse inference regimes including multimodal posteriors, strong parameter-observation dependencies, noisy observations, and moderately highdimensional spaces. We also consider two high-dimensional real-world problems: Bayesian image deblurring with implicit priors over Fashion-MNIST $( \pmb \theta , \mathbf y \in \mathbb R ^ { 7 8 4 } )$ (Radev et al., 2023), and the shallow water model, which infers basin depth profiles $( \pmb { \theta } \in \mathbb { R } ^ { 1 0 0 } )$ from spatiotemporal wave fields $( \mathbf { y } \in \mathbb { R } ^ { 2 0 , 2 0 0 } )$ (Ramesh et al., 2022). These tasks evaluate scalability across heterogeneous modalities, from image-based to time-dependent physical field inference.

## 5.1. Experimental setup

To study how performance scales with simulation budget (often the primary bottleneck when simulator calls are expensive), we train models with 10,000, 20,000, and 30,000 simulated pairs, reporting results over 5 independent runs for each SBIBM task and budget. At evaluation, we approximate posteriors for 10 held-out test observations by drawing 10,000 samples under the posterior mask, conditioning on the observation block while generating the parameter block. Posterior accuracy is measured using the classifier two-sample test (C2ST; Friedman, 2003), comparing learned posterior samples against SBIBM reference posteriors obtained analytically or via high-fidelity numerical approximations such as long-run MCMC (Lueckmann et al., 2021). C2ST accuracy varies within [0.5, 1], with endpoints 0.5 (perfect match) and 1 (complete mismatch).

We compare OneFlowSBI against Simformer (Gloeckler et al., 2024) in two configurations, a black-box dense setting with full interactions between all components of the parameters and data, and a structured undirected setting with mask-restricted interactions reflecting known simulator structure, alongside NPE, a widely used specialized posterior estimator that serves as a standard SBI baseline (Papamakarios & Murray, 2016). We also report maximum mean discrepancy (MMD) as a complementary metric in the supplementary material, with hyperparameters in Appendix C and full results tables and additional analyses (including posterior plots) in Appendices D and E.

## 5.2. Benchmark results

Figure 2 summarizes C2ST performance across ten SBIBM benchmarks under three simulation budgets, comparing One-FlowSBI against NPE, Simformer-Dense (Simformer-D), and Simformer-Undirected (Simformer-U). To analyze these results, we categorize the benchmarks into three regimes based on dimensionality and structural complexity:

Low-Dimensional and Structured Tasks. In lowdimensional regimes such as Two Moons and the Gaussian Mixture Model (GMM), OneFlowSBI achieves near-optimal C2ST scores (approximately 0.5), indicating high posterior fidelity. Performance is comparable to both Simformer variants across these benchmarks, while substantially outperforming NPE. On the Gaussian Linear task, OneFlowSBI matches the performance of Simformer-U while outperforming NPE and Simformer-D. In the non-conjugate Gaussian Linear Uniform setting, Simformer-U leverages its structured masking to achieve the highest accuracy, though One-FlowSBI remains competitive and consistently surpasses NPE.

High-Dimensionality and Distractors. Comparing Simple Likelihood Complex Posterior (SLCP) with its Distractors variant (with 92 noise dimensions) reveals critical tradeoff in architectural inductive biases. Simformer-U excels on vanilla SLCP by exploiting known i.i.d. observation structure through its mask, but degrades sharply on Distractors where restricted masking prevents the interactions needed to separate signal from high-dimensional noise. Conversely, Simformer-D leverages unrestricted global attention to effectively filter distractors. Notably, OneFlowSBI remains robust and outperforms the NPE baseline across both datasets. This result is achieved despite learning the full joint distribution without attention mechanisms which requires dedicating substantial capacity to irrelevant distractor structure yet still allows accurate recovery of the complex multi modal posterior geometry.

Biological and Ecological Models. OneFlowSBI achieves the lowest C2ST scores on the Bernoulli Generalized Linear Model (GLM) and its high-dimensional variant (GLM-Raw) at the largest simulation budgets. Similar accuracy gains are observed on the Susceptible-Infected-Recovered (SIR) model. For Lotka-Volterra, all methods yield C2ST values near 1.0. This is a consequence of the extremely concentrated reference posterior (per-dimension variance ≈ $1 0 ^ { - 4 } )$ which leads to C2ST saturation and limits the metric’s discriminative utility in this specific regime.

![](images/3223975b2c82fc67ff6dfc855494982e96aea1c4f940da9e8441310947b24e0f.jpg)  
Figure 2. SBIBM benchmark results. C2ST across ten benchmark tasks and three simulation budgets (10,000; 20,000; 30,000), comparing OneFlowSBI with Simformer (Dense), Simformer (Undirected), and NPE. Lower C2ST indicates higher posterior fidelity.

![](images/26cdd1f1c36fc10f8b44335b50f72b88aa0220ea46b98f1815ad65d62e63af13.jpg)  
Figure 3. Multi-query inference on Two Moons. Using a single OneFlowSBI model, we target diverse densities p(·|·) solely by varying the inference mask. Panels show the (a) posterior, (b) prior, (c) likelihood, and (d) evidence, alongside (e–g) arbitrary partial conditionals.

Unified multi-target inference. To demonstrate multiquery inference with a single trained model, we present qualitative results on the Two Moons task in Figure 3. We obtain different inference queries by modifying only the conditioning mask, generating 10,000 samples for seven settings: (a) posterior inference $p ( \pmb \theta \mid \mathbf { y } )$ , (b) prior recovery p(θ), (c) likelihood sampling p(y | θ), (d) the data marginal p(y), (e,f) partial conditionals $p ( \pmb { \theta } \ | \ y _ { 1 } )$ and $p ( \pmb { \theta } \ | \ y _ { 2 } )$ and (g) a mixed conditional $p ( \theta _ { 1 } , y _ { 2 } \mid \theta _ { 2 } , y _ { 1 } )$ . Reference samples for posteriors are provided by SBIBM, while likelihoods and marginals follow the benchmark specification. For partial and mixed conditionals, references are generated using hybrid Slice sampling and Gaussian Metropolis-Hastings (Gloeckler et al., 2024). OneFlowSBI accurately matches reference distributions across all queries, faithfully recovering the bimodal observation structure, multimodal posterior geometry, uniform prior, and lower-dimensional manifolds under partial conditioning. Notably, the partial and mixed conditionals in (e,f,g) demonstrate coherent dependencies that would each require training a separate model in traditional SBI approaches. This flexibility to query arbitrary conditionals through masking alone makes OneFlowSBI valuable for exploratory workflows where the inference task may not be fully specified in advance.

## 5.3. Real World Problems

Bayesian image deblurring. This test problem involves 784-dimensional noisy, blurred observations from Fashion-MNIST, with the goal being inference of the corresponding clean image (Ramesh et al., 2022; Radev et al., 2023). This task is challenging as blurring destroys fine-scale spatial information while noise introduces further ambiguity, yielding a multimodal posterior where multiple distinct images can plausibly explain the same observation. Additionally, this experiment tests how OneFlowSBI scales to imagemodality inference, where strong spatial structure and local correlations differ fundamentally from the vector-valued, low-dimensional SBIBM tasks (Additional details on the

![](images/1e046c86fc8b2289bfe45de7ea2236708c9c45e3aec2d64f112c50881f7e8a16.jpg)  
Figure 4. Posterior inference for Bayesian image deblurring. We visualize the ability of OneFlowSBI to recover the posterior $p ( \pmb \theta \mid \mathbf { y } )$ from a noisy, blurred observation y. The posterior samples $\hat { \pmb { \theta } } _ { 1 : 4 }$ demonstrate high-frequency detail recovery, while the uncertainty map σ (right) effectively captures the combined effects of pixel-level noise and information loss due to the blur kernel, particularly at object boundaries.

## simulation settings are provided in Appendix B.3.)

We train OneFlowSBI with a simulation budget of 30, 000 samples, and generate 1000 posterior samples for a fixed parameter-observation pair. Figure 4 visualizes posterior predictions for an example observation depicting a shirt, showing the first four samples along with the posterior standard deviation over the full sample set. The samples remain visually consistent with the underlying garment while differing in fine-scale details, indicating meaningful posterior uncertainty. Reconstructions preserve the dominant structure, with most variation concentrated in regions where blur and noise remove high-frequency information. The posterior standard deviation map exhibits clear spatial structure, with elevated uncertainty along edges and other high-frequency regions most affected by degradation, demonstrating that the model captures uncertainty rather than collapsing to a deterministic point estimate. Training procedures and hyperparameters, along with baseline comparisons and additional results are provided in Appendix D.2.

Shallow water inverse problem. Here we infer a 100- dimensional parameter vector from surface-wave observations generated by numerically solving the 1-D Saint-Venant equations (Ramesh et al., 2022). Observations are Fourierdomain wavefields with real and imaginary components over time and space, forming tensors of shape $2 \times 1 0 1 \times 1 0 0$ This inverse problem is challenging because the observation space is much larger and structurally different than the parameter space. Also, local parameter perturbations induce nonlinear propagation effects that influence the wavefield globally, yielding complex and highly nonlocal parameterobservation dependencies. Further setup details are provided in Appendix B.3.

We train OneFlowSBI using 30, 000 simulations; implementation details and hyperparameters are listed in Appendix C.3. As ground-truth posteriors are unavailable, we fix a parameter-observation pair for evaluation, drawing 100 posterior samples, and report posterior predictive checks in Figure 5. Panel (a) shows inferred depth-profile samples concentrating around the true depth, with increased uncertainty in regions where the wave observations are less informative. Panels (b-d) compare observed and predicted wave amplitudes at selected time steps, showing close agreement in both phase and amplitude across space. Full spatiotemporal wavefields in panels (e-f) further confirm that posterior predictive samples capture the global propagation dynamics over the entire observation window. See Appendix D.3 for additional results, including NPE baselines.

## 6. Ablations

In this ablation, we probe the practical deployment properties of OneFlowSBI: a single reusable inference model that supports diverse query types across modalities and remains robust under noisy or corrupted observations. We evaluate robustness under additive observation noise and partial observability, and analyze sampling efficiency by varying the number of ODE solver steps used at inference.

Quantitative robustness to observation noise. Real measurements are often noisy due to sensor constraints and the acquisition pipeline, motivating an assessment of inference methods in the presence of observation noise. We evaluate posterior inference under additive Gaussian noise, $\tilde { \mathbf { y } } _ { \mathrm { o b s } } =$ $\mathbf { y } _ { \mathrm { o b s } } + \mathcal { N } ( \mathbf { 0 } , \sigma ^ { 2 } \mathbf { I } )$ , for the Gaussian Linear, Gaussian Linear Uniform, Bernoulli GLM, and Bernoulli GLM (raw) tasks, using models trained on 30,000 simulations. We vary the noise level σ over the range {0, 0.1, 0.25, 0.5, 0.75, 1}. Figure 6(a) shows monotonic C2ST increase with σ, reflecting the expected degradation as signal-to-noise ratio decreases. The degradation pattern is strongly task-dependent: the Bernoulli GLM exhibits high sensitivity, while the Gaussian Linear task remains robust under moderate noise, with Gaussian Linear Uniform and Bernoulli GLM (raw) showing intermediate behavior. Importantly, performance remains acceptable for practical noise levels $( \sigma \leq 0 . 5 )$ across most tasks, with severe degradation only occurring at high noise levels $( \sigma \ge 0 . 7 5 )$ where observations become insufficiently informative. This ablation demonstrates that OneFlowSBI maintains reliable posterior inference under realistic measurement noise and degrades predictably only when noise severely dominates the signal.

Quantitative robustness to missing observations. In realworld experiments, observations are often incomplete due to sensor failures, occlusions, selective acquisition, or corruption, motivating an evaluation of robustness under partial observability. Using the setup as above, we perform posterior inference when only a subset of observation coordinates are available. At test time, we randomly mask a fraction $\rho \in \{ 0 . 0 , 0 . 3 , 0 . 5 , 0 . 7 , 0 . 9 \}$ of the observation dimensions (missingness rate) and sample $p ( \pmb { \theta } \mid \mathbf { y } _ { \mathrm { o b s } } )$ using the posterior mask. For each $\rho ,$ we draw 10,000 samples and compute C2ST against reference posteriors. Figure 6(b) shows monotonic C2ST increase with $\rho ,$ reflecting progressive information loss. Performance remains stable for low/moderate missingness $( \rho \le 0 . 5 )$ across tasks, demonstrating effective handling of partial observations. Sharp degradation occurs only at high missingness levels $( \rho \geq 0 . 7 )$ , where C2ST approaches 1 as expected when observations become insufficiently informative for posterior identification. This ablation confirms that OneFlowSBI robustly handles realistic missing data scenarios, with performance degrading only when the majority of observations are unavailable.

![](images/43d4e76e79185122597be412932055a2fa4bbb82ddadc041fe985bde06949e17.jpg)

![](images/254cfb86890a9565fb854985c402ed273ba907366e4051f54461f0224728e8dc.jpg)

![](images/1f3c3d64ce2dde46f8383997728d1e32274dd63d9b6dc1aa7e32091a70fc2bfb.jpg)

![](images/57c0d3ba7a229c405ea5fa21892059b8cfdb95eb4855dc0b6bcbc18501145f9a.jpg)

![](images/f1b2e1cd7077554258c11385e58174dc4603d94b2f86513a160c0349c09825ad.jpg)

![](images/c9241325509fab116b84d7addb60c7d92587248b339dab1f9f61cffd385e04ca.jpg)  
Figure 5. Posterior predictive checks for shallow water inference. (a) Posterior samples of the inferred depth profile compared to the ground truth. (b–d) Wave amplitudes at selected time steps comparing observed and posterior predictive wavefields. (e–f) Ful spatiotemporal wavefields illustrating posterior predictive reconstructions over time.

![](images/b59355412e30d127057c9d8185966aebf53905783c6374b2ba5ae0bb4cc22a1c.jpg)  
(a)

![](images/017bec2b578f87cabe72c9afb24f128d162644d73b8d8ec14a63bfeb6974abf0.jpg)  
(b)  
Figure 6. OneFlowSBI robustness. (a) Posterior robustness to additive observation noise. (b) Posterior robustness to missing observations. Both evaluated using C2ST.

Sampling efficiency. Since OneFlowSBI targets repeated and diverse inference queries with a single model, fast sampling is essential for practical deployment. We study how ODE discretization steps affect posterior accuracy on two high-dimensional problems (Shallow Water and Bayesian Denoising). For each task, we draw 100 posterior samples using an Euler solver and compute the MSE between the posterior mean and ground truth for step counts from 1 to

![](images/e10c2ac9b450336f561fcf3656ea080079e3889515a063daa37b7db39f31d29a.jpg)  
Figure 7. Mean squared error (MSE) of the posterior mean with respect to the ground-truth as a function of the number of ODE discretization steps at inference.

5. Figure 7 shows that only 2–3 steps are sufficient for near-optimal performance: error drops sharply in this range and saturates thereafter with no systematic gains beyond 3 steps. This sampling efficiency stems from the geometry induced by flow matching with masked linear interpolants. The conditional velocity field in Eq. (2) is directionally constant on unobserved coordinates and varies smoothly only in magnitude, yielding near-straight transport paths between the noise distribution and the posterior. Consequently, accurate ODE integration succeeds even under coarse discretization. In contrast, score-based diffusion methods like Simformer require iterative stochastic denoising over many steps to follow curved drift–diffusion trajectories, incurring substantially higher per-query cost (Gloeckler et al., 2024). This efficiency makes OneFlowSBI well-suited for rapid multi-query inference.

## 7. Conclusion

We presented OneFlowSBI, a unified framework for simulation-based inference that approximates the joint distribution of parameters and observations through a single flow matching model. Combining dynamic coordinate masking with a stable regression objective, the method supports a full spectrum of inference queries - from standard posterior estimation to likelihood surrogates, without the need for task-specific retraining. Empirical evaluations demonstrate that OneFlowSBI outperforms or matches state-of-the-art specialized and generalized solvers across a majority of benchmarks, while exhibiting robustness to partial or noisy data. Further, exploiting the straight-line geometry of optimal transport, the framework ensures efficient deterministic sampling independent of the underlying neural architecture. OneFlowSBI thus offers a flexible framework for amortized SBI supporting unified multi-query inference with minimal overhead across dimensionalities and modalities.

## Impact Statement

This paper introduces a unified simulation based inference method that supports multiple inference queries across scientific and engineering applications. As with any SBI approach, validity depends on the simulator and prior: misspecification can lead to biased posteriors and overconfident conclusions. In deployment, users should check modeling assumptions, perform posterior predictive diagnostics, and interpret uncertainty in line with domain knowledge and measurement noise. We do not anticipate broader societal impacts beyond the general risks associated with probabilistic machine learning models.

## References

Akiba, T., Sano, S., Yanase, T., Ohta, T., and Koyama, M. Optuna: A next-generation hyperparameter optimization framework. In The 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining, pp. 2623–2631, 2019.

Beaumont, M. A., Zhang, W., and Balding, D. J. Approximate bayesian computation in population genetics. Genetics, 162(4):2025–2035, Dec 2002. doi: 10.1093/genetics/162.4.2025.

Chang, H., Zhang, H., Jiang, L., Liu, C., and Freeman, W. T. Maskgit: Masked generative image transformer. In 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pp. 11305–11315, 2022. doi: 10.1109/CVPR52688.2022.01103.

Chen, R. T. Q. torchdiffeq, 2018. URL https://gith ub.com/rtqichen/torchdiffeq.

Cranmer, K., Brehmer, J., and Louppe, G. The frontier of simulation-based inference. Proceedings ofthe National Academy ofSciences, 117(48):30055–30062, 2020.

Devlin, J., Chang, M.-W., Lee, K., and Toutanova, K. Bert: Pre-training of deep bidirectional transformers for language understanding. In North American Chapter ofthe Associationfor Computational Linguistics, 2019.

Durkan, C., Papamakarios, G., and Murray, I. Sequential neural methods for likelihood-free inference. ArXiv, abs/1811.08723, 2018.

Friedman, J. H. On multivariate goodness-of-fit and twosample testing. Statistical Problems in Particle Physics, Astrophysics, and Cosmology, 1:311, 2003.

Geffner, T., Papamakarios, G., and Mnih, A. Compositional score modeling for simulation-based inference. In International Conference on Machine Learning, pp. 11098– 11116. PMLR, 2023.

Gloeckler, M., Deistler, M., Weilbach, C., Wood, F., and Macke, J. H. All-in-one simulation-based inference. In Proceedings ofthe 41st International Conference on Machine Learning, ICML’24. JMLR.org, 2024.

Greenberg, D., Nonnenmacher, M., and Macke, J. Automatic posterior transformation for likelihood-free inference. In International Conference on Machine Learning, pp. 2404–2414. PMLR, 2019.

He, K., Chen, X., Xie, S., Li, Y., Dollar, P., and Girshick,´ R. Masked autoencoders are scalable vision learners. In 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pp. 15979–15988, 2022. doi: 10.1109/CVPR52688.2022.01553.

Kingma, D. and Ba, J. Adam: A method for stochastic optimization. International Conference on Learning Representations, 12 2014.

Lavin, A., Zenil, H., Paige, B., Krakauer, D. C., Gottschlich, J. E., Mattson, T. G., Anandkumar, A., Choudry, S., Rocki, K., Baydin, A. G., Prunkl, C. E. A., Isayev, O., Peterson, E. J., McMahon, P. L., Macke, J. H., Cranmer, K., Zhang, J., Wainwright, H. M., Hanuka, A., Veloso, M. M., Assefa, S. A., Zheng, S., and Pfeffer, A. Simulation intelligence: Towards a new generation of scientific methods. ArXiv, abs/2112.03235, 2021.

Lee, S., Lin, Z., and Fanti, G. Improving the training of rectified flows. In The Thirty-eighth Annual Conference on Neural Information Processing Systems, 2024.

Lipman, Y., Chen, R. T. Q., Ben-Hamu, H., Nickel, M., and Le, M. Flow matching for generative modeling. In The Eleventh International Conference on Learning Representations, 2023.

Liu, X., Gong, C., and Liu, Q. Flow straight and fast: Learning to generate and transfer data with rectified flow. The Eleventh International Conference on Learning Representations, 2023.

Lueckmann, J.-M., Goncalves, P. J., Bassetto, G., Ocal, K.,<sup>¨</sup> Nonnenmacher, M., and Macke, J. H. Flexible statistical inference for mechanistic models of neural dynamics. In Advances in Neural Information Processing Systems, volume 30. Curran Associates, Inc., 2017.

Lueckmann, J.-M., Boelts, J., Greenberg, D., Goncalves, P., and Macke, J. Benchmarking simulation-based inference. In Proceedings of The 24th International Conference on Artificial Intelligence and Statistics, volume 130 of Proceedings ofMachine Learning Research, pp. 343–351. PMLR, 13–15 Apr 2021.

Lugmayr, A., Danelljan, M., Romero, A., Yu, F., Timofte, R., and Van Gool, L. Repaint: Inpainting using denoising diffusion probabilistic models. In 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pp. 11451–11461, 2022. doi: 10.1109/CVPR52688.2022.01117.

Papamakarios, G. and Murray, I. Fast ε-free inference of simulation models with bayesian conditional density estimation. Advances in neural information processing systems, 29, 2016.

Papamakarios, G., Sterratt, D., and Murray, I. Sequential neural likelihood: Fast likelihood-free inference with autoregressive flows. In Chaudhuri, K. and Sugiyama, M. (eds.), Proceedings of the Twenty-Second International Conference on Artificial Intelligence and Statistics, volume 89 of Proceedings of Machine Learning Research, pp. 837–848. PMLR, 16–18 Apr 2019.

Peebles, W. and Xie, S. Scalable diffusion models with transformers. In Proceedings ofthe IEEE/CVF International Conference on Computer Vision (ICCV), pp. 4195–4205, October 2023.

Radev, S. T., Schmitt, M., Pratz, V., Picchini, U., Kothe, U.,¨ and Burkner, P.-C. Jana: Jointly amortized neural approx-¨ imation of complex bayesian models. In Uncertainty in Artificial Intelligence, pp. 1695–1706. PMLR, 2023.

Ramesh, P., Lueckmann, J.-M., Boelts, J., Tejero-Cantero, A., Greenberg, D. S., Goncalves, P. J., and Macke, J. H.<sup>´</sup> GATSBI: Generative adversarial training for simulationbased inference. In International Conference on Learning Representations, 2022.

Sisson, S. A., Fan, Y., and Beaumont, M. Handbook of approximate Bayesian computation. CRC press, 2018.

Toni, T., Welch, D., Strelkowa, N., Ipsen, A., and Stumpf, M. P. Approximate bayesian computation scheme for parameter inference and model selection in dynamical systems. Journal of the Royal Society Interface, 6(31): 187–202, 2009. doi: 10.1098/rsif.2008.0172.

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L. u., and Polosukhin, I. Attention is all you need. In Guyon, I., Luxburg, U. V., Bengio, S., Wallach, H., Fergus, R., Vishwanathan, S., and Garnett, R. (eds.), Advances in Neural Information

Processing Systems, volume 30. Curran Associates, Inc., 2017.

Villani, C. Optimal Transport: Old and New, volume 338 of Grundlehren der mathematischen Wissenschaften. Springer, 2009.

Wildberger, J., Dax, M., Buchholz, S., Green, S., Macke, J. H., and Scholkopf, B. Flow matching for scalable¨ simulation-based inference. In Oh, A., Naumann, T., Globerson, A., Saenko, K., Hardt, M., and Levine, S. (eds.), Advances in Neural Information Processing Systems, volume 36, pp. 16837–16864. Curran Associates, Inc., 2023.

Wiqvist, S., Frellsen, J., and Picchini, U. Sequential neural posterior and likelihood approximation, 2021.

## A. Conditional Probability-Flow Validity Under Masking

OneFlowSBI implements conditioning by treating a masked subset of coordinates as observed (fixed) while learning a probability flow over the remaining unobserved coordinates. This section formalizes why these masked dynamics yield a valid, mass-conserving probability flow that is consistent with the time-evolving conditional density.

Let $\mathbf { z } = ( \pmb { \theta } , \mathbf { y } ) \in \mathbb { R } ^ { d }$ denote the joint vector of parameters and observations with density $p ( \mathbf { z } )$ . A binary mask partitions z into two disjoint components,

$$
\mathbf {z} = (\mathbf {z} _ {A}, \mathbf {z} _ {B}) \in \mathbb {R} ^ {d _ {A}} \times \mathbb {R} ^ {d _ {B}}, \qquad d = d _ {A} + d _ {B},\tag{8}
$$

where $\mathbf { z } _ { A }$ denotes the unobserved coordinates to be generated and $\mathbf { z } _ { B }$ denotes the observed coordinates used for conditioning. $\mathbf { A } \mathbf { t } t = 0$ , we initialize the unobserved block by sampling $\mathbf { z } _ { A } \sim p _ { 0 } ( \mathbf { z } _ { A } )$ from a tractable reference distribution, while fixing $\mathbf { z } _ { B }$ to observed values drawn from the data marginal $p ( { \bf z } _ { B } )$ . The initialization thus factorizes as $p _ { 0 } ( \mathbf { z } _ { A } , \mathbf { z } _ { B } ) = p _ { 0 } ( \mathbf { z } _ { A } ) p ( \mathbf { z } _ { B } )$ under the assumption that the initial noise $\mathbf { z } _ { A }$ is sampled independently of the observed constraints $\mathbf { z } _ { B }$ before the generative process introduces their coupling.

We define a time-indexed conditional probability path,

$$
p _ {t} (\mathbf {z} _ {A}, \mathbf {z} _ {B}) = p _ {t} (\mathbf {z} _ {A} \mid \mathbf {z} _ {B})   p (\mathbf {z} _ {B}), \qquad t \in [ 0, 1 ],\tag{9}
$$

with boundary conditions $p _ { 0 } ( \mathbf { z } _ { A } \mid \mathbf { z } _ { B } ) = p _ { 0 } ( \mathbf { z } _ { A } )$ and $p _ { 1 } ( \mathbf { z } _ { A } \mid \mathbf { z } _ { B } ) = p ( \mathbf { z } _ { A } \mid \mathbf { z } _ { B } )$

The masked vector field evolves only the unobserved coordinates while keeping the observed coordinates fixed,

$$
\frac {d}{d t} \mathbf {z} _ {t} = \mathbf {v} _ {t} (\mathbf {z} _ {t}), \quad \mathbf {z} _ {t} = (\mathbf {z} _ {t, A}, \mathbf {z} _ {t, B}), \quad \mathbf {v} _ {t} (\mathbf {z} _ {A}, \mathbf {z} _ {B}) = \binom{\mathbf {v} _ {t, A} (\mathbf {z} _ {A}, \mathbf {z} _ {B})}{\mathbf {0} _ {d _ {B}}},\tag{10}
$$

where ${ \bf 0 } _ { d _ { B } } \in \mathbb { R } ^ { d _ { B } }$ denotes the zero vector.

Theorem A.1 (Conditional continuity equation). Suppose the joint density $p _ { t } ( \mathbf { z } _ { A } , \mathbf { z } _ { B } )$ evolves under the masked vector field (10) and satisfies the joint continuity equation (Villani, 2009),

$$
\frac {\partial p _ {t} (\mathbf {z} _ {A} , \mathbf {z} _ {B})}{\partial t} + \nabla_ {\mathbf {z}} \cdot (p _ {t} (\mathbf {z} _ {A}, \mathbf {z} _ {B}) \mathbf {v} _ {t} (\mathbf {z} _ {A}, \mathbf {z} _ {B})) = 0,
$$

(11)

then for any fixed $\mathbf { z } _ { B }$ in the support of $\dot { \bf \rho } _ { p \left( { \bf z } _ { B } \right) }$ , the conditional density $p _ { t } ( \mathbf { z } _ { A } \mid \mathbf { z } _ { B } )$ satisfies,

$$
\frac {\partial p _ {t} (\mathbf {z} _ {A} \mid \mathbf {z} _ {B})}{\partial t} + \nabla_ {\mathbf {z} _ {A}} \cdot [ p _ {t} (\mathbf {z} _ {A} \mid \mathbf {z} _ {B}) \mathbf {v} _ {t, A} (\mathbf {z} _ {A}, \mathbf {z} _ {B}) ] = 0.\tag{12}
$$

Proof. Expanding the divergence in (11) using $\mathbf { v } _ { t , B } = \mathbf { 0 }$ yields,

$$
\frac {\partial p _ {t} (\mathbf {z} _ {A} , \mathbf {z} _ {B})}{\partial t} + \nabla_ {\mathbf {z} _ {A}} \cdot (p _ {t} (\mathbf {z} _ {A}, \mathbf {z} _ {B}) \mathbf {v} _ {t, A} (\mathbf {z} _ {A}, \mathbf {z} _ {B})) = 0.\tag{13}
$$

Substituting the factorization (9) gives,

$$
p (\mathbf {z} _ {B}) \frac {\partial p _ {t} (\mathbf {z} _ {A} \mid \mathbf {z} _ {B})}{\partial t} + \nabla_ {\mathbf {z} _ {A}} \cdot (p _ {t} (\mathbf {z} _ {A} \mid \mathbf {z} _ {B}) p (\mathbf {z} _ {B}) \mathbf {v} _ {t, A} (\mathbf {z} _ {A}, \mathbf {z} _ {B})) = 0.\tag{14}
$$

Since $p ( { \bf z } _ { B } )$ is constant with respect to $\mathbf { z } _ { A }$ and t, it factors out of the divergence,

$$
p (\mathbf {z} _ {B}) \left[ \frac {\partial p _ {t} (\mathbf {z} _ {A} \mid \mathbf {z} _ {B})}{\partial t} + \nabla_ {\mathbf {z} _ {A}} \cdot (p _ {t} (\mathbf {z} _ {A} \mid \mathbf {z} _ {B}) \mathbf {v} _ {t, A} (\mathbf {z} _ {A}, \mathbf {z} _ {B})) \right] = 0.\tag{15}
$$

For $\mathbf { z } _ { B }$ in the support of $p ( { \bf z } _ { B } )$ , we have $p ( { \bf z } _ { B } ) > 0$ , which implies (12).

This establishes that the masked ODE defines a mass-conserving conditionalflow: for each fixed $\mathbf { z } _ { B }$ , the vector field $\mathbf { v } _ { t , A }$ induces a valid probability evolution of $p _ { t } ( \mathbf { z } _ { A } \mid \mathbf { z } _ { B } )$ . Consequently, one can train $\mathbf { v } _ { t , A }$ via flow matching conditioned on $\mathbf { z } _ { B }$ , and integrating the masked ODE yields samples from $p ( \mathbf { z } _ { A } \mid \mathbf { z } _ { B } )$ at $t = 1$ while keeping $\mathbf { z } _ { B }$ fixed.

## B. Task Description

In this section, we describe the priors defining the parameter inference search space, and simulator settings used to generate the datasets for all benchmark problems reported in the main text.

## B.1. SBIBM Tasks

The Simulation-Based Inference Benchmark (SBIBM) suite comprises ten canonical problems designed to evaluate inference methods across a range of posterior structures and simulator behaviors encountered in practice. The tasks span linear and nonlinear models, stochastic dynamics, and multimodal posteriors, including Gaussian linear models, SLCP variants, Bernoulli GLMs, Gaussian mixtures, two-moons, SIR, and the Lotka-Volterra predator-prey model. We adopt the standard priors, simulators, and protocols; full specifications are in Lueckmann et al. (2021) (supplementary Tasks T.1–T.10).

## B.2. Shallow Water Problem

For this task, the goal is to infer an unknown basin depth profile, represented as a 100-dimensional vector drawn from a Gaussian prior,

$$
p (\boldsymbol {\theta}) = \mathcal {N} (\mu \mathbf {1} _ {1 0 0}, \boldsymbol {\Sigma}), \quad \Sigma_ {i j} = \sigma^ {2} \exp \left(- \frac {(i - j) ^ {2}}{\tau}\right),\tag{16}
$$

where $\mu = 1 0 , \sigma = 1 5 ,$ and $\tau = 1 0 0$ . This squared-exponential kernel induces smooth depth profiles while retaining sufficient variability for identifiability: the chosen hyperparameters yield distinct simulator responses, whereas reduced variance or excessive smoothness lead to near-degenerate observations (Ramesh et al., 2022).

The simulation model is defined as,

$$
\mathbf {y} = f (\boldsymbol {\theta}) + \sigma_ {\varepsilon} \boldsymbol {\varepsilon}, \quad \varepsilon_ {i j} \sim \mathcal {N} (0, 1),\tag{17}
$$

where $\sigma _ { \varepsilon } = 0 . 2 5$ and $f ( \pmb \theta ) \in \mathbb R ^ { 2 \times 1 0 0 \times 1 0 0 }$ is the stacked real and imaginary parts of the two-dimensional Fourier transform of the surface wave field. The wave field is obtained by solving the one-dimensional Saint-Venant equations on a spatial grid with $d x = 0 . 0 1$ over [0, 1] for duration $T = 3 6 0 0 \{ $ s using semi-implicit time-stepping with $d t = 3 0 0 \mathrm { s }$ . Dynamics are driven by a localized surface perturbation of amplitude 0.2 at $x = 0 . 0 2$ , with bottom drag coefficient 0.001, gravitational acceleration $g = 9 . 8 1 \mathrm { m / s } ^ { 2 }$ , and dry boundary conditions at depth −10. The Fourier representation emphasizes frequencylocalized features informative for depth inference.

## B.3. High-Dimensional Bayesian Denoising

The prior $p ( \pmb \theta )$ is defined implicitly over clean images $\pmb \theta \in \mathbb { R } ^ { 7 8 4 }$ (vectorized $2 8 \times 2 8$ Fashion-MNIST images), i.e., samples of θ are drawn uniformly from the dataset without assuming a tractable analytical density. The observation model simulates a blurred, photon-limited camera,

$$
\mathbf {y} = \alpha \operatorname{Poisson} (\lambda \mathcal {B} _ {\sigma} (\boldsymbol {\theta})),\tag{18}
$$

where $B _ { \sigma }$ denotes convolution with an isotropic Gaussian kernel of width $\sigma = 2 . 5$ , and $\lambda = 1 . 0 , \alpha = 0 . 5$ control pre- and post-Poisson intensity scaling. This severely ill-posed inverse problem eliminates high frequencies via blur and introduces signal-dependent noise. No labels, side information, or image-specific architectural priors are used (Radev et al., 2023; Ramesh et al., 2022).

## C. Hyperparameters

## C.1. Benchmarks Hyperparameters

We tune OneFlowSBI separately for each SBIBM task using Optuna (Akiba et al., 2019) (50 trials), selecting the configuration with the lowest validation C2ST. Across tasks, we optimize with Adam (Kingma & Ba, 2014) using $( \beta _ { 1 } , \beta _ { 2 } ) = ( 0 . 9 , 0 . 9 9 9 )$ gradient clipping at norm 1.0, and exponential moving average (EMA) weights with decay 0.999; EMA parameters are used for evaluation and sampling. We standardize both θ and y using training-set statistics. Unless noted otherwise, we apply a linear learning-rate warmup followed by cosine decay. The task-specific choices are model capacity (hidden dimension and number of residual blocks), peak learning rate, batch size, warmup length, and time sampling (Uniform or U-shaped (Lee et al., 2024)), which are reported in Table 2. All models are trained for 100,000 iterations on a single NVIDIA T4 GPU, using a 90/10 train/validation split with early stopping (patience 20; validation every 500 iterations). For all conditional sampling queries we use adaptive Runge-Kutta solver (DOPRI5) via torchdiffeq (Chen, 2018).

Table 2. SBIBM hyperparameters: Task-specific architecture and training settings selected via validation for each benchmark.

<table><tr><td rowspan="2">Task</td><td colspan="2">Architecture</td><td colspan="3">Optimization</td><td>Time sampling</td></tr><tr><td>Hidden dimension</td><td># blocks</td><td>Batch size</td><td>Peak learning rate</td><td>Warmup steps</td><td>Schedule</td></tr><tr><td>Two Moons</td><td>200</td><td>4</td><td>2048</td><td> $1 \times 10^{-3}$ </td><td>2500</td><td>Uniform</td></tr><tr><td>Gaussian Mixture</td><td>128</td><td>3</td><td>1024</td><td> $5 \times 10^{-4}$ </td><td>1500</td><td>U-shaped</td></tr><tr><td>Gaussian Linear</td><td>100</td><td>3</td><td>1024</td><td> $5 \times 10^{-4}$ </td><td>1000</td><td>Uniform</td></tr><tr><td>Gaussian Linear Uniform</td><td>128</td><td>3</td><td>512</td><td> $1 \times 10^{-3}$ </td><td>2000</td><td>Uniform</td></tr><tr><td>SIR</td><td>256</td><td>4</td><td>2048</td><td> $1 \times 10^{-3}$ </td><td>2000</td><td>Uniform</td></tr><tr><td>SLCP</td><td>128</td><td>4</td><td>2048</td><td> $5 \times 10^{-4}$ </td><td>5000</td><td>U-shaped</td></tr><tr><td>SLCP Distractors</td><td>256</td><td>4</td><td>512</td><td> $1 \times 10^{-4}$ </td><td>2000</td><td>U-shaped</td></tr><tr><td>Bernoulli GLM</td><td>512</td><td>4</td><td>1024</td><td> $5 \times 10^{-5}$ </td><td>1000</td><td>U-shaped</td></tr><tr><td>Bernoulli GLM (raw)</td><td>256</td><td>4</td><td>512</td><td> $1 \times 10^{-4}$ </td><td>1500</td><td>Uniform</td></tr><tr><td>Lotka–Volterra</td><td>256</td><td>4</td><td>1024</td><td> $5 \times 10^{-4}$ </td><td>2000</td><td>U-shaped</td></tr></table>

## C.2. Bayesian Image Deblurring Hyperparameters

For Bayesian deblurring, both the prior and the corresponding observation are single-channel $2 8 \times 2 8$ images. The joint flow vector field takes the noisy joint state ${ \bf z } _ { t } = ( \pmb { \theta } , \mathbf { y } )$ as input together with the corresponding observation mask, concatenated into a 4-channel image (two channels for the state and two for the mask) indicating observed (1) and unobserved (0) regions. The vector field is parameterized by a time-conditioned convolutional network consisting of four time-dependent FiLM residual convolutional blocks with 128 hidden channels throughout. Each block uses $3 \times 3$ convolutions with stride 1 and padding 1 to preserve spatial resolution, and applies FiLM modulation using a sinusoidal time embedding. A final $3 \times 3$ convolution maps the 128-channel features back to 2 output channels, predicting velocities for both θ and y. All other settings, including the masking scheme, follow those used for the SBIBM benchmarks. Training is performed on a budget of 30,000 simulated pairs for 100,000 iterations with batch size 1024 using Adam (learning rate $5 \times 1 0 ^ { - 4 } )$ , exponential moving average with decay 0.999, gradient clipping at 1.0, and uniform time sampling.

## C.3. Shallow Water Problem Hyperparameters

The prior is defined over basin depth profiles $\pmb { \theta } \in \mathbb { R } ^ { 1 0 0 }$ , with observations $\mathbf { y } \in \mathbb { R } ^ { 2 \times 1 0 1 \times 1 0 0 }$ representing Fourier-transformed surface wave fields (real and imaginary components). The architecture uses a dual-stream design: a θ-stream processes the depth profile and mask via a three-layer MLP with 256 hidden units and SiLU activations; a y-stream encodes spatial observations via a CNN with 128 channels, three residual blocks (GroupNorm, kernel size 3), and adaptive average pooling. Feature vectors are concatenated and processed through four AdaLN-conditioned residual blocks with sinusoidal time embeddings. Separate velocity heads predict $\mathbf { v } _ { \theta }$ (two-layer MLP) and $\mathbf { v } _ { y }$ (transposed-convolution decoder); final layers are zero-initialized. The loss applies MSE only on unobserved regions with reweighting factor 200.0 for θ. Training uses $1 0 0 { , } 0 0 0$ iterations, batch size 256, Adam optimizer (learning rate $5 \times 1 0 ^ { - 4 } )$ , gradient clipping at 1.0 and uniform time sampling.

## D. Additional Results

## D.1. Posterior visualizations on SBIBM benchmarks

We provide visualizations of the estimated posterior distribution for all ten SBIBM tasks to enable direct inspection of how well OneFlowSBI matches the SBIBM reference posterior at the maximum simulation budget (30,000). For each task, we condition on the first SBIBM test observation and draw 10,000 posterior samples from OneFlowSBI using the posterior mask. These figures complement the quantitative C2ST comparisons in the main paper by providing a visual check of mode coverage, correlation structure, and tail behaviour across heterogeneous simulators.

![](images/50f7892264a6d3b1362c1bcaf2679996246877f30e886a8dc45cb7463007fb56.jpg)  
Figure 8. Two Moons. The generated posterior matches the reference crescents and separates the two modes; the one-dimensional marginals over $\theta _ { 1 }$ and $\theta _ { 2 }$ closely overlap.

![](images/6ffebb73cb552b7e5811bf6da2542725b90d57f06c367ce608f79700db088cdf.jpg)

![](images/21966871d68d4d78659b8c4a299e9958c03e2aad0f68f89f4d044c566b85b47d.jpg)  
Figure 9. Gaussian Mixture. The generated one-dimensional marginals closely match the reference, capturing the dominant mass and tail behavior in $\theta _ { 1 }$ and $\theta _ { 2 }$  
Figure 10. SIR. The generated marginals over α and β align with the reference while showing a small shift in location, indicating mild mismatch under this observation.

![](images/92932546fa31e61ee9242c7627d4f5c373bc8a4ccc8b257487b0dadaec27e38e.jpg)  
Figure 11. Gaussian Linear. In this conjugate setting, the generated posterior marginals closely match the SBIBM reference across all dimensions, reflecting accurate recovery of the analytic posterior structure.

![](images/726a203e95f14ee8ad85a7c0943af2400c8fa3248e49bf03db78640ab0da875f.jpg)

![](images/ad1229fb2460d78f8defce52283f6dbf1d4476e1e99a53615941cbdad46db6ed.jpg)  
Figure 12. Gaussian Linear Uniform. In this non conjugate variant, the generated posterior matches the dominant marginal structure of the SBIBM reference, with mild residual deviations in a few coordinates, most visible in the tails.

![](images/af2064d628e11aea828b294bfcec8651a2dd43d2f81c9810f31095ff3bf506ab.jpg)  
Figure 13. SLCP. Generated posterior matches the reference posterior across both unimodal and multi-peaked marginals (e.g., the bimodality in $\theta _ { 3 }$ and $\theta _ { 4 } )$ , capturing the dominant modes and relative mass; remaining mismatch is concentrated in low-density regions and tail behavior (most visibly in $\theta _ { 5 } )$

![](images/f51ffb10432de5c4838bee4f6f267067d442d25c593518b5461c95383a9d1183.jpg)  
Figure 14. SLCP Distractors. For this task, observations are heavily corrupted: out of the 100 observation dimensions, only 8 are informative, while the remaining 92 are distractors drawn from a heavy-tailed mixture and randomly permuted across dimensions. Despite this, OneFlowSBI recovers the coarse posterior geometry, including multi-modal marginals; however, because the model learns the full joint distribution, a substantial fraction of training capacity is devoted to capturing irrelevant distractor structure.

![](images/34624fe4abe1d7b50f5fe7f9d9a067d90fd1ff5ae9886e44d705d4a6ff00d7e0.jpg)  
Figure 15. Bernoulli GLM. With low-dimensional summary statistics, OneFlowSBI closely matches the reference posterior across marginals, preserving concentration and overall dependence structure; small deviations appear as mild over-dispersion in a few coordinates (e.g., slightly broader peaks).

![](images/1fdbc7c75f74e35469255009042f493fcb6015b55824c5fdd2334fc4dc898b7e.jpg)

1  
![](images/670a178729a415dacdd1887e4e813da2b5186dad860d724f096f23922d204cea.jpg)  
6

![](images/492e54a807b47893cec7d31f657020c2a7b3c0e30575f0c922dbde34dff26aaa.jpg)

2  
![](images/6d66bd9c93260984be664518f433b4cd333b644dbea25465145dfc75ea6b0a37.jpg)

![](images/4f8d42ad23ac9960251db6e5afa6b3d9ac8fa4439e4d7e653b9bcda166f31629.jpg)

3  
![](images/ba6d1d80a79417150032b927df7119807fe9bd4e6670a3149f7e5ddafbbef30c.jpg)

![](images/35c5f8df66aca3d62cbe0d76c5cdab5e65ff2703d7e81ab1dc097b3a1af058d2.jpg)  
4

![](images/ef50c36dd123f96e6cabe6ffad06331df16c7cd271c042ee56c4c621538662eb.jpg)

![](images/6190cec0b172c9dd7ad2fd2196b7bbcbb57d7db112d7b49134bb675ad619d94d.jpg)

5  
![](images/8e2ad136b51c626f4eaae2618aac3521130288a3520305f6a2eb6e249ac6b957.jpg)  
10  
Figure 16. Bernoulli GLM (raw). Conditioning on raw 100-dimensional observations makes inference markedly harder: while the main posterior mass is recovered, several marginals become visibly broader and exhibit increased tail mismatch, consistent with reduced effective signal and a more challenging observation model.

![](images/6c7bc1cba0b544557d33d03867ba454af31d0c0c8ff3f5256376d02b2691a072.jpg)  
a

![](images/c7710dfaf1caa8190357dcfe16ea7ea1f9ed6f30587cd42b28500407deecdc1c.jpg)  
β

![](images/c446af7b9eeb89587e08ea3b8e9008e620623231894731b28c6516eb773e8479.jpg)  
γ

![](images/6347a7b327e104c16146a02fd27903bc663472bd430bb342e62a6ca0d3920e18.jpg)  
δ  
Figure 17. Lotka-Volterra. The reference posterior is extremely concentrated (very small variance), so even minor discrepancies in the learned posterior become visually prominent. This task is challenging due to strong parameter coupling and limited identifiability from the observation, making accurate recovery of such sharp marginals difficult.

## D.2. Bayesian Image Deblurring: Additional Results

Posterior Structure Across Image Classes. The posterior structure learned by OneFlowSBI for implicit-prior image deblurring is summarized in Figure 18. Across different Fashion-MNIST classes, posterior samples generated from a single blurred and noisy observation preserve class-consistent global structure while exhibiting meaningful variability. The posterior mean recovers the dominant shape of the underlying object despite severe degradation, whereas the posterior standard deviation is spatially structured and concentrates mostly around the boundaries and fine-scale details where the blur operator removes information. These results demonstrate that OneFlowSBI captures high-dimensional uncertainty rather than collapsing to over-smoothed point estimates, consistently across diverse image classes.

![](images/00a64fedd8ef81eae5358b7adec726f3b84697770c0b5e72f02b49006bbea8a7.jpg)  
Figure 18. Bayesian image deblurring. Posterior mean and standard deviation from 500 samples across different classes, showing accurate class-consistent reconstructions with uncertainty localized to ambiguous regions.

Robustness to Missing Observations. We evaluate robustness to partial observations by randomly masking a 10×10 patch in each input and performing posterior inference conditioned on the remaining pixels. Figure 19 shows that the posterior mean captures coarse, semantically meaningful structure, even though fine details are not fully recovered. The posterior uncertainty is concentrated in the masked regions and their vicinity, indicating increased epistemic uncertainty where information is missing. Overall, these results suggest that OneFlowSBI can accommodate missing observations and produce reasonable, uncertainty-aware posterior estimates by leveraging global structure in the learned joint distribution.

![](images/4f56e96d36d92529225a7445da56958f23bbdf28ddcc70d145ad5123f54ac016.jpg)  
Figure 19. Posterior inference with missing data. Posterior mean $\mu _ { p } ( \pmb { \theta } \mid \mathbf { y } )$ and standard deviation $\sigma _ { p } ( \pmb { \theta } \ | \ \mathbf { y } )$ estimated from 1000 posterior samples under random masking. While the full structure is not completely recovered, the model produces plausible reconstructions and correctly localizes uncertainty to the masked regions.

NPE Baseline. For comparison, we report results from Neural Posterior Estimation (NPE) (Papamakarios & Murray, 2016), where the posterior is parameterized by a neural spline flow with 100 hidden features. Unlike OneFlowSBI, NPE requires an explicit low-dimensional summary of the observation; here, the noisy image is compressed using a convolutional summary network consisting of four 3 × 3 Conv2D layers with channel sizes (64, 64, 128, 128), followed by ReLU activations, batch normalization, global average pooling, and a linear projection to a 128-dimensional embedding. The model is trained using the same simulation budget as OneFlowSBI with batch size 128 and converges after approximately 155 epochs. Figure 20 shows posterior samples obtained from NPE for a held-out observation. Compared to OneFlowSBI, the resulting posterior exhibits weaker spatial coherence and higher uncertainty, particularly around edges and fine-scale structures, consistent with information loss introduced by the learned low-dimensional summary.

![](images/5b2e43c5ef1d0f7434b8fc442d5a7eeac222132eae7480384de9dd4430121e1a.jpg)  
Figure 20. Posterior inference for Bayesian image deblurring (NPE). Posterior samples from NPE exhibit higher uncertainty and reduced spatial coherence compared to OneFlowSBI.

## D.3. Shallow Water Problem: Additional Results

Robustness to Missing Frequency Information. We evaluate robustness to incomplete observations by conditioning on progressively masked frequency-domain wavefields and examining the induced posterior over basin depth profiles. Figure 21 shows posterior samples for a test instance as the fraction of missing coefficients increases from 0% to 90%. Under mild to moderate missingness (up to 50%), the posterior remains concentrated around the true depth profile, indicating effective information propagation from observed frequencies. As missingness increases (70–90%), uncertainty grows substantiall and becomes spatially structured, reflecting genuine non-identifiability rather than numerical artifacts: the posterior mean remains smooth and physically plausible while variability increases in weakly constrained regions. OneFlowSBI degrades gracefully under severe information loss by expressing uncertainty through the posterior rather than collapsing to spurious point estimates.

![](images/1ed6a005350080776393af1864f1df0b14a78afee49c60ce15a388a8fe1bd98a.jpg)  
Figure 21. Posterior inference under observation missingness (shallow-water model). Posterior depth samples (gray) and the ground-truth profile (black) for a representative test case, shown for increasing levels of observation missingness from 0% to 90%.

NPE Baseline. For comparison, we train a specialized posterior estimator using Neural Posterior Estimation (NPE) (Papamakarios & Murray, 2016) with a neural spline flow (NSF) containing 128 hidden features. Since observations are high-dimensional $( 2 { \times } 1 0 1 { \times } 1 0 0 )$ , the flow is conditioned on a learned embedding rather than raw fields. The embedding network is a spectral-normalized convolutional encoder with five Conv2D layers (kernel size 4): 2→256 (stride 1, padding 0), 256→128 (stride 2, padding 1), 128→64 (stride 2, padding 1), 64→64 (stride 2, padding 1), and 64→1 (stride 2, padding

1). The first four layers use BatchNorm and ReLU; the final layer uses Tanh activation. The resulting feature map is pooled to $6 \times 6 ,$ , flattened, and projected via a spectral-normalized linear layer (36→128) to obtain the conditioning embedding. Training uses batch size 128; evaluation draws 1,000 posterior samples. Figure 22 shows NPE produces more diffuse depth posteriors that deviate from the reference solution, yielding posterior predictive wavefields with increased variability and weaker agreement with observed amplitudes, particularly at later time steps. This highlights the difficulty of posterior-only methods in capturing the strong global parameter–observation coupling in the shallow-water system.

![](images/180b647601c2b3332e7f33095ceb435139d4e89b4943f2d53f0c0ce065230486.jpg)

![](images/893cbe7a38915e56816a82325b9965afa6f8d6aa121120a1d60bbce6c22c1337.jpg)

![](images/7b2d5b1a25a2e176dbdbfc3ceb62499dd686cb63ceb9680e26c7642d12abf929.jpg)

![](images/162db33d61e48665c13cbbad10a49fff7669df26895e5a5b8c74f3a594c0c2b4.jpg)

![](images/e93063d2a72c874d7bf5e8e33dddb3c102159a28f216ce090735c86c83a29abc.jpg)  
Figure 22. Posterior predictive checks for shallow water using NPE. (a) Posterior samples of the inferred depth profile compared to the ground truth. (b–d) Wave amplitude at selected time steps $t \in \{ 1 0 , 3 0 , 5 0 \}$ , showing posterior predictive draws. (e–f) Full spatiotemporal wavefield reconstructions. Generated samples capture the dominant wave structure but exhibit increased dispersion and phase variability compared to reference simulations.

![](images/cdc0e84f4a3c26af8c52269a5954223f2e24a7de99d528a5ed56186c9d0c148a.jpg)

## E. Quantitative posterior metrics on SBIBM

We evaluate posterior quality on all ten SBIBM tasks using C2ST and kernel MMD, comparing OneFlowSBI against Simformer (Dense), Simformer (Undirected), and NPE. We report $\mathrm { M M D ^ { 2 } }$ with a Gaussian kernel using an unbiased estimator and median heuristic for bandwidth selection. The two Simformer variants achieve nearly identical results on low-dimensional tasks (Two Moons and GMM), suggesting that masking directionality has minimal impact in low dimensional regime. For Lotka-Volterra, C2ST saturates at 1.0 for all methods due to extreme posterior concentration (marginal standard deviations $\sim 1 0 ^ { - 4 } )$ . In such near-deterministic regimes, even minor discrepancies make samples trivially separable, reducing C2ST’s discriminative power. We therefore interpret both metrics together, noting that $\mathrm { M M D ^ { 2 } }$ provides a complementary view but remains sensitive to bandwidth and scale in highly concentrated posteriors (Lueckmann et al., 2021).

Table 3. Posterior C2ST (mean ± std. over 5 runs and 10 observations) across simulation budgets; best in bold, second-best underlined.

<table><tr><td rowspan="2">Method</td><td colspan="3">SLCP Distractors</td><td colspan="3">Bernoulli GLM (raw)</td><td colspan="3">Lotka-Volterra</td></tr><tr><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td></tr><tr><td>NPE</td><td> $0.937 \pm 0.036$ </td><td> $0.909 \pm 0.045$ </td><td> $0.897 \pm 0.049$ </td><td> $0.784 \pm 0.034$ </td><td> $0.729 \pm 0.042$ </td><td> $0.697 \pm 0.042$ </td><td> $1.000 \pm 0.00$ </td><td> $1.000 \pm 0.00$ </td><td> $1.000 \pm 0.00$ </td></tr><tr><td>Simformer (Dense)</td><td> $0.874 \pm 0.041$ </td><td> $0.837 \pm 0.048$ </td><td> $0.826 \pm 0.045$ </td><td> $0.969 \pm 0.027$ </td><td> $0.870 \pm 0.043$ </td><td> $0.819 \pm 0.043$ </td><td> $1.000 \pm 0.000$ </td><td> $1.000 \pm 0.00$ </td><td> $1.000 \pm 0.00$ </td></tr><tr><td>Simformer (Undirected)</td><td> $0.979 \pm 0.010$ </td><td> $0.979 \pm 0.010$ </td><td> $0.979 \pm 0.010$ </td><td> $0.998 \pm 0.002$ </td><td> $0.938 \pm 0.041$ </td><td> $0.871 \pm 0.081$ </td><td> $1.000 \pm 0.000$ </td><td> $1.000 \pm 0.00$ </td><td> $1.000 \pm 0.00$ </td></tr><tr><td>OneFlowSBI</td><td> $0.966 \pm 0.006$ </td><td> $0.906 \pm 0.012$ </td><td> $0.883 \pm 0.011$ </td><td> $0.921 \pm 0.050$ </td><td> $0.758 \pm 0.086$ </td><td> $0.653 \pm 0.029$ </td><td> $1.000 \pm 0.000$ </td><td> $1.000 \pm 0.00$ </td><td> $1.000 \pm 0.00$ </td></tr></table>

<table><tr><td rowspan="2">Method</td><td colspan="3">Gaussian Mixture</td><td colspan="3">Gaussian Linear</td><td colspan="3">Gaussian Linear Uniform</td><td colspan="3">SLCP</td></tr><tr><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td></tr><tr><td>NPE</td><td> $0.582 \pm 0.025$ </td><td> $0.545 \pm 0.013$ </td><td> $0.559 \pm 0.056$ </td><td> $0.583 \pm 0.029$ </td><td> $0.555 \pm 0.026$ </td><td> $0.547 \pm 0.023$ </td><td> $\underline{0.600} \pm 0.036$ </td><td> $\underline{0.565} \pm 0.018$ </td><td> $\underline{0.561} \pm 0.024$ </td><td> $0.881 \pm 0.040$ </td><td> $0.850 \pm 0.049$ </td><td> $0.837 \pm 0.056$ </td></tr><tr><td>Simformer (Dense)</td><td> $\underline{0.517} \pm 0.011$ </td><td> $\underline{0.510} \pm 0.007$ </td><td> $\underline{0.509} \pm 0.008$ </td><td> $0.669 \pm 0.061$ </td><td> $0.665 \pm 0.070$ </td><td> $0.611 \pm 0.059$ </td><td> $0.656 \pm 0.057$ </td><td> $0.638 \pm 0.048$ </td><td> $0.622 \pm 0.043$ </td><td> $\underline{0.773} \pm 0.054$ </td><td> $\underline{0.710} \pm 0.050$ </td><td> $\underline{0.674} \pm 0.064$ </td></tr><tr><td>Simformer (Undirected)</td><td> $\underline{0.516} \pm 0.008$ </td><td> $\underline{0.509} \pm 0.006$ </td><td> $\underline{0.508} \pm 0.006$ </td><td> $\underline{0.509} \pm 0.006$ </td><td> $\underline{0.506} \pm 0.004$ </td><td> $\underline{0.503} \pm 0.005$ </td><td> $\underline{0.514} \pm 0.008$ </td><td> $\underline{0.508} \pm 0.006$ </td><td> $\underline{0.505} \pm 0.004$ </td><td> $\underline{0.637} \pm 0.060$ </td><td> $\underline{0.582} \pm 0.044$ </td><td> $\underline{0.569} \pm 0.046$ </td></tr><tr><td>OneFlowSBI</td><td> $0.519 \pm 0.004$ </td><td> $0.519 \pm 0.004$ </td><td> $0.511 \pm 0.005$ </td><td> $0.550 \pm 0.012$ </td><td> $0.518 \pm 0.004$ </td><td> $0.510 \pm 0.003$ </td><td> $0.630 \pm 0.010$ </td><td> $0.586 \pm 0.002$ </td><td> $0.566 \pm 0.003$ </td><td> $0.905 \pm 0.014$ </td><td> $0.799 \pm 0.013$ </td><td> $0.735 \pm 0.017$ </td></tr></table>

<table><tr><td rowspan="2">Method</td><td colspan="3">Two Moons</td><td colspan="3">Bernoulli GLM</td><td colspan="3">SIR</td></tr><tr><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td></tr><tr><td>NPE</td><td> $0.592 \pm 0.056$ </td><td> $0.581 \pm 0.050$ </td><td> $0.572 \pm 0.052$ </td><td> $0.696 \pm 0.030$ </td><td> $\underline{0.635} \pm 0.027$ </td><td> $0.645 \pm 0.035$ </td><td> $\underline{0.824} \pm 0.128$ </td><td> $\underline{0.824} \pm 0.120$ </td><td> $\underline{0.828} \pm 0.122$ </td></tr><tr><td>Simformer (Dense)</td><td> $0.556 \pm 0.077$ </td><td> $\underline{0.514} \pm 0.013$ </td><td> $\underline{0.509} \pm 0.010$ </td><td> $\underline{0.661} \pm 0.038$ </td><td> $0.638 \pm 0.036$ </td><td> $0.624 \pm 0.030$ </td><td> $0.833 \pm 0.123$ </td><td> $0.833 \pm 0.125$ </td><td> $0.831 \pm 0.122$ </td></tr><tr><td>Simformer (Undirected)</td><td> $0.556 \pm 0.077$ </td><td> $\underline{0.514} \pm 0.013$ </td><td> $\underline{0.509} \pm 0.010$ </td><td> $\underline{0.640} \pm 0.040$ </td><td> $\underline{0.618} \pm 0.032$ </td><td> $\underline{0.595} \pm 0.027$ </td><td> $0.828 \pm 0.121$ </td><td> $0.828 \pm 0.122$ </td><td> $0.833 \pm 0.124$ </td></tr><tr><td>OneFlowSBI</td><td> $0.523 \pm 0.004$ </td><td> $\underline{0.514} \pm 0.003$ </td><td> $0.512 \pm 0.002$ </td><td> $0.684 \pm 0.049$ </td><td> $0.645 \pm 0.018$ </td><td> $\underline{0.579} \pm 0.009$ </td><td> $\underline{0.807} \pm 0.009$ </td><td> $\underline{0.810} \pm 0.013$ </td><td> $\underline{0.810} \pm 0.003$ </td></tr></table>

Table 4. Posterior MMD<sup>2</sup> reported as mean ± std. over 5 runs and 10 observations across simulation budgets; lower is better.

<table><tr><td rowspan="2">Method</td><td colspan="3">SLCP Distractors</td><td colspan="3">Bernoulli GLM (raw)</td><td colspan="3">Lotka-Volterra</td></tr><tr><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td></tr><tr><td>NPE</td><td> $\underline{0.110} \pm 0.052$ </td><td> $\underline{0.103} \pm 0.068$ </td><td> $\underline{0.097} \pm 0.065$ </td><td> $\underline{0.117} \pm 0.035$ </td><td> $\underline{0.073} \pm 0.051$ </td><td> $\underline{0.051} \pm 0.037$ </td><td> $0.855 \pm 0.339$ </td><td> $0.817 \pm 0.294$ </td><td> $0.795 \pm 0.279$ </td></tr><tr><td>Simformer (Dense)</td><td> $\underline{0.099} \pm 0.045$ </td><td> $\underline{0.094} \pm 0.057$ </td><td> $\underline{0.093} \pm 0.066$ </td><td> $0.416 \pm 0.074$ </td><td> $0.169 \pm 0.048$ </td><td> $0.102 \pm 0.036$ </td><td> $\underline{0.574} \pm 0.048$ </td><td> $0.581 \pm 0.067$ </td><td> $0.575 \pm 0.069$ </td></tr><tr><td>Simformer (Undirected)</td><td> $0.229 \pm 0.120$ </td><td> $0.228 \pm 0.119$ </td><td> $0.227 \pm 0.119$ </td><td> $0.579 \pm 0.011$ </td><td> $0.392 \pm 0.114$ </td><td> $0.137 \pm 0.088$ </td><td> $0.576 \pm 0.038$ </td><td> $\underline{0.574} \pm 0.048$ </td><td> $\underline{0.573} \pm 0.048$ </td></tr><tr><td>OneFlowSBI</td><td> $0.242 \pm 0.046$ </td><td> $0.132 \pm 0.044$ </td><td> $0.110 \pm 0.034$ </td><td> $\underline{0.234} \pm 0.084$ </td><td> $\underline{0.082} \pm 0.060$ </td><td> $\underline{0.041} \pm 0.023$ </td><td> $\underline{0.567} \pm 0.006$ </td><td> $\underline{0.558} \pm 0.010$ </td><td> $\underline{0.557} \pm 0.007$ </td></tr></table>

<table><tr><td rowspan="2">Method</td><td colspan="3">Gaussian Mixture</td><td colspan="3">Gaussian Linear</td><td colspan="3">Gaussian Linear Uniform</td><td colspan="3">SLCP</td></tr><tr><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td></tr><tr><td>NPE</td><td> $7.93 \pm 0.003$ </td><td> $5.45 \pm 0.002$ </td><td> $5.35 \pm 0.002$ </td><td> $2.76 \pm 0.018$ </td><td> $1.86 \pm 0.001$ </td><td> $1.72 \pm 0.001$ </td><td> $4.09 \pm 0.002$ </td><td> $2.34 \pm 0.009$ </td><td> $2.25 \pm 0.001$ </td><td> $0.064 \pm 0.034$ </td><td> $0.042 \pm 0.025$ </td><td> $0.041 \pm 0.023$ </td></tr><tr><td>Simformer (Dense)</td><td> $1.62 \pm 0.016$ </td><td> $\underline{0.30} \pm 0.021$ </td><td> $0.38 \pm 0.029$ </td><td> $10.02 \pm 0.009$ </td><td> $8.15 \pm 0.009$ </td><td> $5.17 \pm 0.006$ </td><td> $5.91 \pm 0.003$ </td><td> $3.86 \pm 0.002$ </td><td> $3.09 \pm 0.001$ </td><td> $0.067 \pm 0.047$ </td><td> $0.044 \pm 0.036$ </td><td> $0.028 \pm 0.036$ </td></tr><tr><td>Simformer (Undirected)</td><td> $\underline{0.98} \pm 0.001$ </td><td> $\underline{0.38} \pm 0.003$ </td><td> $\underline{0.29} \pm 0.004$ </td><td> $\underline{0.24} \pm 0.002$ </td><td> $\underline{0.17} \pm 0.001$ </td><td> $\underline{0.08} \pm 0.007$ </td><td> $\underline{0.20} \pm 0.001$ </td><td> $\underline{0.12} \pm 0.007$ </td><td> $\underline{0.11} \pm 0.008$ </td><td> $\underline{0.010} \pm 0.013$ </td><td> $\underline{0.003} \pm 0.004$ </td><td> $\underline{0.005} \pm 0.006$ </td></tr><tr><td>OneFlowSBI</td><td> $1.26 \pm 0.004$ </td><td> $0.53 \pm 0.003$ </td><td> $\underline{0.30} \pm 0.001$ </td><td> $3.41 \pm 0.011$ </td><td> $\underline{0.96} \pm 0.008$ </td><td> $\underline{0.58} \pm 0.005$ </td><td> $6.23 \pm 0.029$ </td><td> $1.43 \pm 0.002$ </td><td> $\underline{0.86} \pm 0.017$ </td><td> $0.180 \pm 0.022$ </td><td> $0.095 \pm 0.011$ </td><td> $0.040 \pm 0.013$ </td></tr></table>

<table><tr><td rowspan="2">Method</td><td colspan="3">Two Moons</td><td colspan="3">Bernoulli GLM</td><td colspan="3">SIR</td></tr><tr><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td><td>10k</td><td>20k</td><td>30k</td></tr><tr><td>NPE</td><td> $1.26 \pm 0.005$ </td><td> $1.14 \pm 0.001$ </td><td> $1.38 \pm 0.005$ </td><td> $56.62 \pm 0.029$ </td><td> $25.52 \pm 0.015$ </td><td> $34.64 \pm 0.023$ </td><td> $0.376 \pm 0.224$ </td><td> $0.381 \pm 0.209$ </td><td> $0.379 \pm 0.215$ </td></tr><tr><td>Simformer (Dense)</td><td> $1.25 \pm 0.001$ </td><td> $0.40 \pm 0.007$ </td><td> $0.24 \pm 0.001$ </td><td> $28.58 \pm 0.024$ </td><td> $18.54 \pm 0.014$ </td><td> $16.73 \pm 0.0163$ </td><td> $0.411 \pm 0.225$ </td><td> $0.416 \pm 0.217$ </td><td> $0.411 \pm 0.213$ </td></tr><tr><td>Simformer (Undirected)</td><td> $1.25 \pm 0.001$ </td><td> $0.51 \pm 0.007$ </td><td> $0.24 \pm 0.001$ </td><td> $29.47 \pm 0.024$ </td><td> $17.18 \pm 0.014$ </td><td> $10.64 \pm 0.009$ </td><td> $0.405 \pm 0.227$ </td><td> $0.407 \pm 0.215$ </td><td> $0.409 \pm 0.216$ </td></tr><tr><td>OneFlowSBI</td><td> $1.06 \pm 0.005$ </td><td> $0.39 \pm 0.003$ </td><td> $0.22 \pm 0.002$ </td><td> $25.30 \pm 0.008$ </td><td> $16.70 \pm 0.002$ </td><td> $9.05 \pm 0.002$ </td><td> $0.344 \pm 0.019$ </td><td> $0.344 \pm 0.026$ </td><td> $0.359 \pm 0.018$ </td></tr></table>

Note: For readability, MMD mean values for the Gaussian Mixture, Gaussian Linear, Gaussian Linear Uniform, Two Moons, and Bernoulli GLM tasks are reported on a scale of 10<sup>−3</sup>.