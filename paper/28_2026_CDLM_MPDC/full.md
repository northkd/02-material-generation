# Consistent Diffusion Language Models

Hasan Amin <sup>\*</sup> <sup>1</sup> Yuan Gao <sup>\*</sup> <sup>2</sup> Yaser Souri <sup>2</sup> Subhojit Som <sup>2</sup> Ming Yin <sup>1</sup> Rajiv Khanna <sup>1</sup> Xia Song <sup>2</sup>

## Abstract

Diffusion language models (DLMs) are an attractive alternative to autoregressive models because they promise sublinear-time, parallel generation, yet practical gains remain elusive as highquality samples still demand hundreds of refinement steps. In continuous domains, consistency training along the probability-flow ODE is a popular recipe to accelerate diffusion. For discrete diffusion, no analogous sample-space ODE exists, making direct adaptation ill-defined. We argue that the right discrete substitute is the exact posterior bridge—the closed-form conditional law linking any two noise levels—which is available for broad corruptions including masked and uniform diffusion. Building on this observation, we introduce Multi-Path Discrete Consistency (MPDC), a new principle that trains a denoiser to be pathinvariant in expectation across these stochastic bridges, and instantiate it as the Consistent Diffusion Language Model (CDLM), a single-stage training framework that does not require an already trained teacher model. Our CDLM objective recovers masked diffusion, continuous consistency models, and progressive or discrete distillation as analytic limits or empirical approximations of one common view. Empirically, CDLM estab lishes a new state of the art on both conditional and unconditional text-generation, consistently outperforming strong base discrete diffusion mod els and often even multi-stage distilled baselines across sampling budgets, with the largest gains in the few-step regime. Together, these results position CDLM as a principled and scalable foundation for the next generation of fast, high-fidelity discrete generative modeling.

![](images/a867286bcc4874784ff8de9ee6c9f487fa3253a755ef4e38aad61dbc07f452e4.jpg)  
Figure 1. Illustrative toy example on 2D moons under discrete diffusion. The continuous moons data are quantized into tokens and modeled as a language-like sequence. Standard masked diffusion (top) forms sharp structure only after 10+ denoising steps, while CDLM (bottom) yields clear samples within 2–3 steps and continues to improve with larger budgets.

## 1. Introduction

Diffusion models have emerged as a dominant paradigm in generative modeling, achieving state-of-the-art results across continuous domains such as images, audio, and video (Yang et al., 2023). Their appeal lies in the simple principle of iterative refinement: data are gradually corrupted into noise and then reconstructed step by step. This formulation has proven both scalable and versatile.

Recently, the diffusion paradigm has extended to language, where its promise lies not just in quality but in offering a fundamentally different path to scalable generation (Austin et al., 2021). Unlike autoregressive (AR) models constrained to sequential, left-to-right decoding, diffusion language models treat generation as iterative denoising and can update many token positions in parallel, offering a route to sublinear-time sampling in sequence length (Li et al., 2022). Among these, masked diffusion language models (MDLMs) have shown strong empirical results, rivaling AR baselines (Sahoo et al., 2024; Nie et al., 2025). However, the potential of DLMs remains largely untapped, as high-quality generation typically requires hundreds of refinement steps, eroding the efficiency gains the formulation was meant to deliver. Accelerating DLMs without sacrificing quality is now a central open challenge.

In continuous domains, consistency models meet this challenge by training a network whose prediction is invariant along a single denoising trajectory (Song et al., 2023). That trajectory is defined by the probability-flow ordinary $d i f f e r -$ ential equation (PF-ODE). For any noisy sample $\mathbf { \Delta } \mathbf { x } _ { t } .$ , the ODE specifies a unique deterministic path linking $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ to the clean data $\scriptstyle { \mathbf { { \mathit { x } } } } _ { 0 }$ . Consistency training then matches the network’s outputs at different times along this same path, which is what enables few- or even one-step generation after training. Discrete categorical diffusion admits no analogous sample-space ODE. Corrupting or denoising a token sequence is inherently stochastic, as many distinct predecessor sequences can lead to the same noisy state. Thus there is no unique path on which to enforce pointwise consistency, and direct imports of continuous consistency training are ill-defined without surrogates or multi-stage distillation (Deschenaux & Gulcehre, 2025; Sahoo et al., 2025).

![](images/69995ff9cdd4277f1a4163dcbf2f1db3d71c2245419ae79cec6701d457105c36.jpg)

![](images/e68363aab88933c39fc80a616a735102579983224ae379630d43ce367e12a3d2.jpg)  
Figure 2. Unconditional generative perplexity (entropy in parentheses) vs. FP64 sampling steps on OpenWebText. Hatched bars ( ) denote distilled models, while colors distinguish MDLM, DUO, and CDLM families (MCDLM and UCDLM denote CDLM with masked and uniform corruption, respectively). CDLM offers the best single-stage model across budgets and often matches distilled baselines with healthier entropy, and incorporating explicit distillation leads to further improvements. See Section 4.3 for more details.

We close this gap with Multi-Path Discrete Consistency (MPDC), a discrete analogue of consistency training. Even though a unique deterministic path is absent, discrete diffusion already supplies an exact posterior bridge—the conditional law $q ( \pmb { x } _ { s } \mid \pmb { x } _ { t } , \pmb { x } _ { 0 } )$ connecting any two noise levels $s < t - \mathrm { i n }$ closed form for broad corruptions, including masked and uniform diffusion (Austin et al., 2021). A denoising path is then any composition of such bridges (a direct t → s jump or a longer chain). MPDC requires a time-conditional predictor to agree across these paths in expectation, replacing ODE path-invariance with bridge path-invariance. Few-step generation emerges not as an approximation, but a consequence of such training: once long and short routes are equivalent in expectation, the model can choose to take large denoising jumps at inference without relying on a teacher rollout.

Instantiating this principle, we propose the Consistent Diffusion Language Model (CDLM). CDLM trains a predictor $f _ { \theta } ( \pmb { x } _ { t } , t )$ so that its output at a noisier state $( \boldsymbol { x } _ { t } , t )$ matches the output at a cleaner state $( { \pmb x } _ { s } , s )$ obtained by first sampling $\pmb { x } _ { s } \sim q ( \pmb { x } _ { s } \mid \pmb { x } _ { t } , \pmb { x } _ { 0 } )$ on the true bridge—enforcing that denoising from $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ is consistent with hopping to x<sub>s</sub> first, then denoising. We focus on masked text diffusion, but the recipe applies whenever posterior bridges are tractable. Training on bridges of mixed length teaches the model to denoise across large time gaps, which is what makes highquality generation possible in only a handful of steps.

The MPDC objective also unifies several acceleration paradigms as special or approximate cases of one bridgeconsistency view. Standard masked diffusion (Sahoo et al., 2024; Shi et al., 2024) corresponds to a max-step bridge anchor; continuous consistency models (Song et al., 2023) arise as the deterministic limit; progressive distillation (Salimans & Ho, 2022) and shortcut models (Frans et al., 2025) replace analytic bridges with rolled-out trajectories; and recent discrete distillation methods (Deschenaux & Gulcehre, 2025; Sahoo et al., 2025) implement teacher-defined or comonotonic pseudo-bridges. Within this taxonomy, CDLM is the teacher-free, single-stage member that supervises from the exact posterior bridge supplied by the discrete process itself, rather than from a learned teacher trajectory or continuous surrogate. Empirically (Figure 2), CDLM sets a new best among single-stage discrete diffusion models across sampling budgets and often matches or beats multi-stage distilled baselines while retaining healthier sample diversity.

## Our contributions are threefold:

1. A new principle for discrete generative modeling. We introduce multi-path discrete consistency and show that exact posterior bridges are a rigorous, closed-form substitute for the absent PF-ODE, turning the main obstacle to discrete acceleration into an analytic asset.

2. A unified and general training framework. We present a self-contained CDLM objective for training pathinvariant discrete denoisers, applicable across corruption processes, and show that standard diffusion, consistency, and distillation-like objectives are special cases or approximations of it.

3. State-of-the-art text generation, without a teacher. On standard benchmarks, CDLM outperforms base DLMs and matches or surpasses optimized multi-stage distilled models across sampling budgets, despite being trained in a single stage from scratch. A distilled variant pushes performance further, achieving up to 32× speedups over autoregressive baselines.

CDLM reframes fast discrete diffusion as the problem of learning a path-independent denoiser, and shows that doing so gives a single-stage, teacher-free model that already operates at the frontier of discrete diffusion acceleration. We hope this perspective serves as a principled foundation for scalable, high-fidelity discrete generative modeling.

## 2. Problem Setup

We ground our framework in the standard formalism of discrete diffusion (Austin et al., 2021), which defines a forward-time corruption process that gradually transforms data into noise, together with a parameterized reverse process that reconstructs data from noise. In discrete domains such as text, states are sequences of categorical variables. To avoid ambiguity between sequence-level and token-level operations, let $\pmb { x } \in \mathcal { V } ^ { L }$ denote a sequence of length L over a vocabulary V. The state at time $t , \pmb { x } _ { t } = ( x _ { t } ^ { 1 } , \dots , x _ { t } ^ { L } )$ consists of discrete tokens $x _ { t } ^ { i } \in \mathcal V$ . The forward process is a non-homogeneous Markov chain that factorizes independently over token positions. For a single token position, the transition is governed by matrices $\bar { Q _ { t } } \in \mathbb { R } ^ { | \mathcal { V } | \times \bar { | \mathcal { V } | } }$

$$
q (\boldsymbol {x} _ {t} \mid \boldsymbol {x} _ {0}) = \prod_ {i = 1} ^ {L} q (x _ {t} ^ {i} \mid x _ {0} ^ {i}) = \prod_ {i = 1} ^ {L} \operatorname{Cat} (x _ {t} ^ {i}; x _ {0} ^ {i} \boldsymbol {Q} _ {1: t}),
$$

with $\begin{array} { r } { Q _ { a : b } : = \prod _ { s = a } ^ { b } Q _ { s } } \end{array}$ where $\mathbf { \Delta } \mathbf { x } _ { 0 } ^ { i }$ denotes the one-hot row vector of the token at position i.

Each $Q _ { t }$ is row-stochastic to conserve probability mass. $\mathrm { A d } -$ ditionally, rows of $Q _ { 1 : t }$ must converge to a known stationary distribution over time, ensuring that $q ( { \pmb x } _ { t } )$ approaches a tractable prior over time. Using $\langle \cdot , \cdot \rangle$ for Euclidean inner product and ⊙ for elementwise product, the exact posterior at time $t - 1$ for a single token $x ^ { i }$ is written in closed form:

$$
q (x _ {t - 1} ^ {i} \mid x _ {t} ^ {i}, x _ {0} ^ {i}) = \mathrm{Cat} \bigg (x _ {t - 1} ^ {i}; \frac {x _ {t} ^ {i} \boldsymbol {Q} _ {t} ^ {\top} \odot x _ {0} ^ {i} \boldsymbol {Q} _ {1 : t - 1}}{\langle x _ {0} ^ {i} \boldsymbol {Q} _ {1 : t} , x _ {t} ^ {i} \rangle} \bigg).
$$

A particularly important instance for language is masked (or absorbing-state) diffusion, where the stationary distribution places all probability on a special [MASK] token. Not only is masking found to be the most effective corruption (Austin et al., 2021; Sahoo et al., 2024; Shi et al., 2024; Nie et al., 2025), but it also helps simplify the closed-form marginals and posteriors. Masked diffusion language models exploit this to parameterize $\scriptstyle { \mathbf { { \mathit { x } } } } _ { 0 }$ directly, enabling efficient sampling.

Continuous diffusion and a natural notion of consistency. In continuous domains, a standard construction of the forward process is a variance-exploding (VE) stochastic differential equation (SDE):

$$
d \pmb {x} _ {t} = g (t) d \pmb {w} _ {t}, \qquad t \in [ 0, 1 ], \qquad \pmb {x} _ {0} \sim p _ {\mathrm{data}}\tag{1}
$$

where ${ \pmb w } _ { t }$ is a Wiener process, $g ( t ) \geq 0$ is a noise schedule, and π is a tractable stationary prior (commonly Gaussian). Equivalently, this forward diffusion implies an additivenoise perturbation view $\begin{array} { r } { \pmb { x } _ { t } = \pmb { x } _ { 0 } + \sigma ( t ) \in , } \end{array}$ with $\epsilon \sim \mathcal { N } ( 0 , I )$ $\textstyle \sigma ^ { 2 } ( t ) = \int _ { 0 } ^ { t } g ( u ) ^ { 2 }$ du and $\begin{array} { r } { \frac { d } { d t } \sigma ^ { 2 } ( t ) = g ( t ) ^ { 2 } } \end{array}$ . Let $p _ { t } ( \pmb { x } )$ denote the density of $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ . The corresponding reverse-time generative dynamics can be written as a reverse SDE with drift given by the score $\nabla _ { \pmb { x } } \log p _ { t } ( \pmb { x } )$ . An equivalent deterministic formulation is given by the probability-flow ODE:

$$
\frac {d \pmb {x} _ {t}}{d t} = - \frac {1}{2} g (t) ^ {2} \nabla_ {\pmb {x} _ {t}} \log p _ {t} (\pmb {x} _ {t}) = - \dot {\sigma} (t) \sigma (t) \nabla_ {\pmb {x} _ {t}} \log p _ {t} (\pmb {x} _ {t})
$$

This ODE defines a single deterministic trajectory (given an initial noise sample) that transports probability mass from $p _ { 1 } \approx \pi$ back to $p _ { 0 } = p _ { \mathrm { d a t a } }$ . The PF-ODE thus ties all noise levels together, and one can enforce consistency along the path by matching predictions for all points on that path. This notion of “single-path” consistency has been found promising to developing powerful models for fewstep generation in continuous domain (Song et al., 2023; Song & Dhariwal, 2024), although such training can be practically challenging (Geng et al., 2025).

Need for a new consistency formulation in discrete space. In discrete diffusion, different corruption levels do not lie on a unique trajectory. There is no PF-ODE, and hence no canonical map $\mathbf { \Delta } \mathbf { x } _ { t } \mapsto \mathbf { \Delta } \mathbf { x } _ { s }$ . This absence has been the primary obstacle to developing a principled consistency framework for discrete data. Our work introduces a conceptual shift: instead of searching for a non-existent deterministic path, we leverage the rich web of stochastic paths. Our key observation is that the discrete diffusion framework (Austin et al., 2021) provides an analytic family of such paths connecting any two noise levels, which is a powerful yet overlooked property of these diffusion processes. CDLM replaces the missing PF-ODE with these exact posterior bridges and enforces multi-path discrete consistency; predictions must agree across many valid routes in expectation, so short and long denoising paths can become interchangeable.

## 3. Method

We present Consistent Diffusion Language Models (CDLM), a discrete generative framework built on the principle of Multi-Path Discrete Consistency (MPDC). Prior consistency methods in continuous domains rely on the PF-ODE to define a unique, deterministic trajectory connecting noise to data. In discrete space, instead of attempting to discretize a non-existent trajectory, we embrace the stochastic nature of discrete diffusion. We observe that the discrete framework defines a rich family of stochastic paths connecting any two noise levels via exact posterior bridges.

We generalize consistency to this stochastic regime: we train a time-conditional predictor to be path-independent in expectation. This means that a direct prediction from a highly corrupted state $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ must agree (in expectation) with the prediction made after taking an intermediate “hop” to $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ via any valid stochastic bridge. By enforcing this consistency, CDLM learns to decompose the difficult mapping ${ \pmb x } _ { t }  { \pmb x } _ { 0 }$ into arbitrary sub-problems, enabling high-quality generation in few steps as an emergent property of training.

## 3.1. Learning a Path-Independent Denoiser

We leverage the analytic reversibility of the discrete process between arbitrary timesteps to learn a consistent denoiser.

Lemma 3.1 (General Posterior Bridge; Adapted from Austin et al. (2021)). For any $0 \leq s < t ,$ , the analytic posterior bridgefor a single token position is given by:

$$
q (x _ {s} ^ {i} \mid x _ {t} ^ {i}, x _ {0} ^ {i}) = \mathrm{Cat} \bigg (x _ {s} ^ {i}; \frac {(x _ {0} ^ {i} \pmb {Q} _ {1 : s}) \odot (x _ {t} ^ {i} \pmb {Q} _ {s + 1 : t} ^ {\top})}{\langle x _ {0} ^ {i} \pmb {Q} _ {1 : t} , x _ {t} ^ {i} \rangle} \bigg)\tag{2}
$$

The sequence-level bridge is the product over all positions: $\begin{array} { r } { q ( \pmb { x } _ { s } \ \vert \ \pmb { x } _ { t } , \pmb { x } _ { 0 } ) = \prod _ { i } q ( x _ { s } ^ { i } \ \vert \ x _ { t } ^ { i } , x _ { 0 } ^ { i } ) } \end{array}$ . Furthermore, these bridges compose transitively, obeying a semigroup (Chapman–Kolmogorov) property: for any $0 \leq u < s < t ,$ $\begin{array} { r } { q ( x _ { \boldsymbol { u } } ^ { i } \mid x _ { t } ^ { i } , x _ { 0 } ^ { i } ) = \sum _ { \boldsymbol { x } _ { \iota } ^ { i } } q ( x _ { \boldsymbol { u } } ^ { i } \mid x _ { s } ^ { i } , x _ { 0 } ^ { i } ) q ( x _ { s } ^ { i } \mid x _ { t } ^ { i } , x _ { 0 } ^ { i } ) } \end{array}$ , i.e., traversing the two-leg bridge $t \to s \to$ u and marginalizing $x _ { s } ^ { i }$ recovers the direct bridge $t  u .$

Using the bridge operator, we can define what it means for a denoising function to be consistent across different paths. We seek to learn a function $f _ { \theta } ( \pmb { x } _ { t } , t )$ that predicts clean data from any noisy input $\mathbf { \Delta } \mathbf { x } _ { t } .$ , factorized over positions as $\begin{array} { r } { f _ { \theta } ( \pmb { x } _ { t } , t ) = \prod _ { i } f _ { \theta } ( \pmb { x } _ { t } , t ) _ { i } } \end{array}$ with $f _ { \theta } ( \pmb { x } _ { t } , t ) _ { i } \in \Delta ^ { | \nu | }$ By marginalizing out the unobservable true data $\scriptstyle { \pmb { x } } _ { 0 } .$ , we define consistency strictly over the true unconditional reverse transition $p ( \pmb { x } _ { s } \mid \pmb { x } _ { t } ) = \mathbb { E } _ { \pmb { x } _ { 0 } \sim p ( \pmb { x } _ { 0 } \mid \pmb { x } _ { t } ) } [ q ( \pmb { x } _ { s } \mid \pmb { x } _ { t } , \pmb { x } _ { 0 } ) ]$

Definition 3.2 (Multi-Path Discrete Consistency Operator). Let $g ( \cdot , \cdot ) _ { i } : \mathcal { V } ^ { L } \times [ 0 , 1 ] \to \Delta ^ { | \mathcal { V } | }$ be a per-position timeconditional predictor. The multi-path discrete consistency operator, $\mathcal { C } _ { s  t }$ , transforms this function as follows:

$$
\left[ \mathcal {C} _ {s \leftarrow t} g \right] (\boldsymbol {x} _ {t}, t) _ {i} := \mathbb {E} _ {\boldsymbol {x} _ {s} \sim p (\boldsymbol {x} _ {s} | \boldsymbol {x} _ {t})} \left[ g (\boldsymbol {x} _ {s}, s) _ {i} \right].\tag{3}
$$

This operator returns the expected per-position prediction of $g$ at time $s ,$ after transitioning from time t via the exact unconditional reverse chain.

The ideal denoising function would be a fixed point of this operator for all possible timesteps, anchored by the true data at the boundary.

Definition 3.3 (Global Multi-Path Consistency). A function $f ^ { \star }$ is globally multi-path-consistent if it satisfies the boundary condition $f ^ { \star } ( { \pmb x } _ { 0 } , 0 ) = { \pmb x } _ { 0 }$ and, for all $0 < s < t \leq 1$ , it is a fixed point of the expected consistency operator:

$$
f ^ {\star} (\pmb {x} _ {t}, t) = \left[ \mathcal {C} _ {s \leftarrow t} f ^ {\star} \right] (\pmb {x} _ {t}, t).\tag{4}
$$

The corresponding population objective, the expected consistency loss, measures the discrepancy between a candidate predictor and its image under $\mathcal { C } _ { s  t } \mathrm { : }$

$$
\mathcal {L} _ {\text { cons }} (f) := \mathbb {E} _ {t, s, \boldsymbol {x} _ {t}} \left[ \mathbb {D} \left(f (\boldsymbol {x} _ {t}, t) \| [ \mathcal {C} _ {s \leftarrow t} f ] (\boldsymbol {x} _ {t}, t)\right) \right],\tag{5}
$$

where the expectation is over $0 < s < t \leq 1$ and $\mathbf { \boldsymbol { x } } _ { t } \sim p _ { t }$ and D is a strictly proper divergence.

Proposition 3.4 (Bayes fixed point). Within thefactorized class, let $f ^ { * } ( \pmb { x } _ { t } , t ) _ { i } : = p ( x _ { 0 } ^ { i } \mid \pmb { x } _ { t } )$ denote the per-position posterior marginal over clean tokens. Then $f ^ { * }$ is a fixed point of the multi-path consistency operator: $f ^ { * } ( x _ { t } , t ) =$ $[ \mathcal { C } _ { s  t } f ^ { * } ] ( { \pmb x } _ { t } , t )$ for all $0 < s < t \leq 1$ . Moreover, if the boundary edge $s = 0$ is included—equivalently, if a positiveweight max-step diffusion anchor is added under a strictly proper mean-eliciting scoring rule $\mathbb { D } \ ( e . g .$ , forward KL / cross-entropy)—then $f ^ { * }$ is the unique population minimizer within thefactorized class.

This condition formalizes path-invariance: predicting from $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ directly is equivalent to first transitioning to any intermediate state $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ via the true reverse chain and predicting from there. The unanchored self-consistency loss is not by itself identifying, and degenerate path-invariant predictors (e.g., constant-in-t functions matching the boundary on a measure-zero set) can also be fixed points. This is also why CDLM includes the max-step diffusion anchor in $\operatorname { E q . 7 } ,$ which grounds the consistency equations at the data boundary and selects the Bayes posterior marginal. Moreover, the optimum within the factorized class is the per-token posterior marginal, not the joint $p ( \pmb { x } _ { 0 } \mid \pmb { x } _ { t } )$ . CDLM therefore does not aim to overcome the token-factorization barrier of one-step discrete generation from maximally corrupted noise, and targets the few-step regime, where multiple refinement passes progressively resolve cross-token structure.

Training. We train a model $f _ { \theta }$ to satisfy the global consistency property by minimizing the discrepancy between the two sides of Eq. 4 over a random selection of timesteps and data. Enforcing local consistency across edges rigorously bounds global path-independence (see Appendix C). For $\delta = t - s ,$ , the CDLM objective ${ \mathcal { L } } _ { \mathrm { C D L M } } ( \theta )$ evaluates:

$$
\mathbb {E} _ {\boldsymbol {x} _ {0}, t, \delta , \boldsymbol {x} _ {t}} \left[ \sum_ {i \in \mathcal {M} (\boldsymbol {x} _ {t})} w (t, \delta) \cdot \mathbb {D} \left(f _ {\theta} (\boldsymbol {x} _ {t}, t) _ {i} \mid \mid f _ {\bar {\theta}} (\boldsymbol {x} _ {s}, s) _ {i}\right) \right],\tag{6}
$$

where $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ is sampled from the oracle bridge $q ( \pmb { x } _ { s } \mid \pmb { x } _ { t } , \pmb { x } _ { 0 } )$ using ground-truth ${ \pmb x } _ { 0 } ;$ this is a standard Monte Carlo estimator of the unconditional consistency target $p ( \pmb { x } _ { s } \mid \pmb { x } _ { t } )$ in Eq. 3. The summation index set $\mathcal { M } ( \pmb { x } _ { t } ) \subseteq \{ 1 , \dots , L \}$ specifies which token positions contribute to the loss, which allows a unified formulation across different discrete corruption kernels. For absorbing-state (masking) diffusion, we set $\mathcal { M } ( \pmb { x } _ { t } ) = \{ i : x _ { t } ^ { i } = [ \mathbb { M } \mathbb { A } \mathrm { { S K } } ] \}$ . For non-absorbing priors such as uniform diffusion, we simply use all positions, $\mathcal { M } ( \pmb { x } _ { t } ) = \{ 1 , \ldots , L \}$ . Here, $f _ { \tilde { \theta } }$ denotes a target network whose parameters $\tilde { \theta }$ are a variant of $\theta \left( \mathrm { e . g . } \right.$ , a slow-moving exponential average) to stabilize training. The term D is a divergence measure, and $w ( t , \delta )$ is a positive weighting function. Precise algorithmic formulations for both a general training recipe (Consistent Discrete Denoising Diffusion Training; CD3T) and a concrete instantiation within masked diffusion context (M-CDLM) are deferred to Appendix B.

Sampling. A trained CDLM is a time-conditional denoiser, analogous to a standard MDLM, which allows it to leverage existing sampling. We use ancestral sampling, where given a sequence ${ \mathbf { } } x _ { t } ,$ we first predict its clean version $\hat { \pmb x } _ { 0 } ~ = ~ f _ { \theta } ( { \pmb x } _ { t } , t )$ and then use the posterior bridge $q ( \pmb { x } _ { s } \ | \ \pmb { x } _ { t } , \hat { \pmb { x } } _ { 0 } )$ to sample the next state $\mathbf { \delta } _ { \mathbf { x } _ { s } }$ (Austin et al., 2021; Sahoo et al., 2024). The number of steps in this iterative process is a flexible hyperparameter at inference time and is decoupled from the training formulation. Note that CDLM’s novelty does not lie in devising new samplers, but in training a model that remains robust under any schedule of steps, although compatibility with existing samplers helps with fair comparison and adoption.

## 3.2. Design Insights for Stable and Scalable Training

While the default CDLM objective in Eq. 6 suffices for simple settings, such as the 2D moons data in Fig. 1, the MPDC objective is self-referential, creating an optimization landscape where it takes very long to converge or leads to degenerate solutions. In particular, naive optimization could lead to mode collapse, where the outputs become overly repetitive and deterministic to trivially satisfy consistency, or uniform drift, where predictions degrade towards uninformative distributions that are easy to ‘match’. We introduce three principled design choices that stabilize training and scale CDLM effectively in practice.

Step size as a multi-task curriculum. In CDLM, the step size $\delta = t - s$ determines how far we “jump” along a denoising route. Through linearity of expectation, we can view CDLM training as multi–task learning over step sizes: each δ specifies a distinct path–equivalence constraint. This perspective makes two design questions explicit: (i) which step sizes should be practiced (the step size scheduler $p ( \delta ) )$ , and (ii) how to weight them (the weighting scheduler $w ( \delta ) _ { , }$ ).

We sample δ within a practical range $( \mathrm { e . g . , 1 / 8 - 3 / 8 } )$ , which directly targets the few-step regime. Moreover, we select $\begin{array} { r } { w ( \delta ) = \frac { 1 } { \delta } } \end{array}$ to help with path length normalization. If δ is sampled uniformly, longer segments are rarer but cover more ‘time volume,’ while shorter segments are frequent but cover less. Our choice of $\frac { 1 } { \delta }$ ensures that, in expectation, each unit of ‘corruption time’ contributes equally to the total loss, balancing the learning signal across short and long paths In practice this choice prevents the training signal from being dominated by easy, local constraints while still supplying dense supervision where it is most stable.

A diffusion anchor via max-step scheduler. The selfreferential nature of the CDLM loss can be stabilized by grounding it with the true data distribution. We mix in a small fraction of “max-step” tasks where $\delta = t \left( \mathrm { s o } s = 0 \right)$ The corresponding loss ${ \mathcal { L } } _ { \mathrm { f i n a l } } ( \theta )$ then becomes:

$$
\left(1 - \kappa_ {\mathrm{ms}}\right) \mathcal {L} _ {\mathrm{CDLM}} (\theta) + \kappa_ {\mathrm{ms}} \mathbb {E} _ {t, \boldsymbol {x} _ {0}, \boldsymbol {x} _ {t}} \left[ \frac {1}{t} \mathbb {D} (f _ {\theta} (\boldsymbol {x} _ {t}, t) \| \boldsymbol {x} _ {0}) \right],\tag{7}
$$

which recovers the standard diffusion objective as a regularizer. In practice, a small $\kappa _ { \mathrm { m s } } \in [ 0 . 1 , 0 . 4 ]$ suffices to ground learning and discourage low–entropy “shortcut” solutions. Moreover, we find this regularization is most critical in early stages of training and its weight can be annealed over time.

Optimization asymmetry and choice of divergence. To prevent the model from collapsing by perfectly matching its own (potentially flawed) predictions, we introduce an optimization asymmetry. This is implemented using a stopgradient on the target network, whose parameters are a slowmoving exponential average (EMA) of the online model (Grill et al., 2020). Furthermore, to balance the modeseeking and mode-covering tendencies of forward and reverse KL-divergence, which can exacerbate collapse and drift respectively, we use the symmetric and bounded Jensen-Shannon Divergence, which provides more stable gradient signal when training from scratch.

## 3.3. A Unifying View of Discrete Generative Modeling

The MPDC principle not only enables efficient generation but also provides a general lens through which to understand and connect a range of modern generative models. We now show that the canonical objectives for masked diffusion, consistency models, and other acceleration techniques emerge as specific instantiations of the CDLM framework. More rigorous equivalences are shared in Appendix D.

Masked Diffusion Models (Sahoo et al., 2024) as the maxstep boundary. Under the maximum step size $\delta = t ,$ , the target collapses to the deterministic clean data. Configuring CDLM with Forward KL and the continuous-time weight $\begin{array} { r } { w ( t ) = - \frac { \alpha _ { t } ^ { \prime } } { 1 - \alpha _ { t } } = 1 / t = 1 / \delta } \end{array}$ mathematically recovers the exact continuous-time NELBO optimized by MDLM.

Consistency Models (Song et al., 2023) as the deterministic continuous analog. Continuous Consistency Models enforce local self-consistency across adjacent steps by relying on an ODE solver to deterministically couple points. CDLM generalizes this to discrete Markov spaces by replacing the non-existent deterministic ODE step with an expectation over the exact stochastic posterior bridge.

Analytical bypass of empirical bootstrapping (Progressive Distillation (Salimans & Ho, 2022) and Shortcut Models (Frans et al., 2025)). Methods like Progressive Distillation (PD) and Shortcut Models accelerate continuous generation by training a model to match a multi-step trajectory using empirical bootstrapping. Because deterministic PF-ODE solvers lack analytic integrals for finite step sizes, these methods must explicitly instantiate and sum over intermediate states via neural rollouts. However, in discrete space, the true diffusion transition matrices inherently obey the Chapman-Kolmogorov equation. The exact posterior bridge analytically marginalizes over the intermediate state in closed form. Training CDLM over step size δ therefore evaluates the exact marginalized multi-step bridge in one stage, aligning with the structural multi-step constraints targeted by PD and Shortcut Models, but without neural rollouts or recursive bootstrapping.

Discrete distillation as approximate bridge implementations. CDLM is a single-stage framework that derives supervision directly from the exact analytic bridge. Recent two-stage distillation methods formally operate by substituting the exact bridge with approximate empirical couplings:

• Self-Distillation Through Time (SDTT) (Deschenaux & Gulcehre, 2025) constructs targets via multi-step teacher rollouts. This effectively substitutes the oracle data $\scriptstyle { \pmb x } _ { 0 }$ in the analytic bridge with an empirical prediction $\hat { \mathbf { x } } _ { 0 } \sim p _ { \mathrm { t e a c h e r } } ( \cdot \mid x _ { t } )$ . CDLM can thus be viewed as the oracle-teacher limit of SDTT.

• DUO-DCD (Sahoo et al., 2025) exploits “diffusion duality” to map continuous ODE states to the discrete domain via an argmax projection. By sharing continuous Gaussian noise ϵ across timesteps to form a Deterministic Discrete Trajectory, it constructs a highly correlated comonotonic pseudo-bridge that differs structurally from the conditionally independent categorical posterior bridge used by CDLM. We hypothesize that this difference contributes to the lower-entropy behavior empirically observed for greedy DUO-DCD samples, whereas CDLM’s exact bridge preserves diversity by construction.

## 4. Experiments

We evaluate the CDLM framework on both unconditional and conditional text generation. Our experiments are designed to demonstrate that CDLM not only establishes a new state-of-the-art for base, single-stage discrete diffusion models but also rivals or outperforms complex, multi-stage distilled models across various sampling budgets.

## 4.1. Related Baselines and Model Categorization

We benchmark our framework against the current state-ofthe-art in discrete diffusion language modeling: MDLM (Sahoo et al., 2024), SDTT (Deschenaux & Gulcehre, 2025), and DUO (including DUO-DCD) (Sahoo et al., 2025). We briefly introduce the baseline models here, and defer a more elaborate overview of other related works to Appendix A.

Conceptually, the landscape of efficient discrete diffusion models is divided into two distinct classifications:

• Base Models (Trained from Scratch): Models trained in a single stage using a primary objective. MDLM is a text-based diffusion model with a masked prior trained via the NELBO loss. DUO improves upon the original Uniform Diffusion Language Models (UDLM) (Schiff et al., 2024) by leveraging a connection to continuous Gaussian distributions through an argmax operation. Like MDLM and DUO, our CDLM is trained purely with consistency loss from scratch.

• Distilled Models (Multi-Stage): Models relying on a pre-trained base model as a teacher and requiring single or multiple steps of teacher roll-outs for better generation quality across different sampling steps. SDTT performs self-distillation based on MDLM. DUO-DCD applies consistency distillation over DUO’s continuous proxy, finding that a greedy sampler further improves sampling metrics.

CDLM belongs to the first category, yet our experiments demonstrate that its native multi-path discrete consistency formulation allows it to rival or surpass multi-stage models.

## 4.1.1. UNCONDITIONAL GENERATION

## 4.2. Experimental Setup

We present two primary 110M-parameter models trained with a masked source distribution: MCDLM (Masked CDLM) and MCDLM-PPLOptimized. Both models are trained within a single stage for 150K steps using Algorithm 2 with the multi-scheduler objective from Equation 7. MCDLM-PPLOptimized is a CDLM variant tuned to significantly improve generative perplexity while slightly sacrificing entropy, highlighting our framework’s engineerability. We compare our models against both base and distilled baselines on unconditional and conditional generation.

Consistent Diffusion Language Models

<table><tr><td rowspan="2">Model</td><td rowspan="2">Pretrain Steps</td><td rowspan="2">Distill Steps</td><td colspan="9">Sampling steps with FP64 Sampling</td></tr><tr><td>4</td><td>8</td><td>16</td><td>32</td><td>64</td><td>128</td><td>256</td><td>512</td><td>1024</td></tr><tr><td colspan="12">Comparison with Base Models (Trained from Scratch)</td></tr><tr><td>AR</td><td>75K</td><td>0</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>40.2 (5.6)</td></tr><tr><td>MDLM</td><td>150k</td><td>0</td><td>1654.5 (5.8)</td><td>682.7 (5.9)</td><td>297.1 (5.6)</td><td>186.9 (5.8)</td><td>124.4 (5.6)</td><td>129.2 (5.8)</td><td>100.5 (5.7)</td><td>114.0 (5.6)</td><td>97.7 (5.6)</td></tr><tr><td>Ours: MCDLM</td><td>150k</td><td>0</td><td>649.4 (5.5)</td><td>246.9 (5.6)</td><td>125.6 (5.4)</td><td>86.5 (5.6)</td><td>67.7 (5.6)</td><td>66.0 (5.5)</td><td>55.4 (5.5)</td><td>58.4 (5.4)</td><td>53.4 (5.5)</td></tr><tr><td>Ours: MCDLM-PPLOptimized</td><td>150k</td><td>0</td><td>331.2 (5.0)</td><td>132.1 (5.2)</td><td>71.6 (5.3)</td><td>48.7 (5.3)</td><td>40.1 (5.3)</td><td>38.1 (5.2)</td><td>32.5 (5.3)</td><td>33.5 (5.2)</td><td>33.8 (5.4)</td></tr><tr><td colspan="12">Comparison with Distilled Models</td></tr><tr><td>MDLM - SDTT</td><td>100k</td><td>50k</td><td>369.6 (5.3)</td><td>134.0 (5.3)</td><td>76.0 (5.4)</td><td>51.4 (5.6)</td><td>40.1 (5.3)</td><td>36.2 (5.4)</td><td>32.5 (5.3)</td><td>33.8 (5.1)</td><td>31.2 (5.4)</td></tr><tr><td>Ours: MCDLM + SDTT</td><td>100k</td><td>50k</td><td>242.1 (5.2)</td><td>105.0 (5.3)</td><td>57.5 (5.1)</td><td>47.0 (5.5)</td><td>35.3 (5.3)</td><td>30.3 (5.2)</td><td>25.8 (5.3)</td><td>28.1 (4.9)*</td><td>27.1 (5.2)</td></tr></table>

Table 1. Generative perplexity (with entropy in parentheses) across different models with Masked Distribution as prior which we call MCDLM, training setups, and FP64 sampling steps. We use ancestral sampler for all models. Results with best PPLs are bolded and second best are underlined. \* denotes the entropy is lower than 5 which we found empirically yield repetitive characters. Consistent with MDLM, our AR baseline is trained with half of the steps to ensure the number of total seen tokens are the same during training.

For MCDLM, we set our step-size scheduler $\Delta _ { T }$ to sample randomly in $[ \frac { 1 } { 8 } , \frac { 5 } { 8 } ]$ , with the max-step regularizer weight $\kappa _ { m s }$ set to 0.4. For MCDLM-PPLOptimized, we use the identical setting for the first 100K steps, before gradually shrinking the maximum range of $\Delta _ { T } \ \mathrm { t o } \ \frac { 3 } { 8 }$ and annealing $\kappa _ { m s }$ to 0.2. To stabilize training (Sahoo et al., 2025; Schiff et al., 2024; Song et al., 2023), we maintain an Exponential Moving Average $( \lambda = 0 . 9 9 9 )$ for the target network <sup>¯</sup>θ during CDLM training, switching to a hard update every 10K steps starting at 100K steps for the PPLOptimized variant.

To show the generalizability of our algorithm, we also conduct preliminary experiments using a model trained with a Uniform Distribution prior (UCDLM), while keeping the same data setup. For training, we use a linearly increasing step-size scheduler from 0.125 to 0.375. The rest of the configuration is kept aligned with MCDLM.

Consistent with our models, we train all compared baselines at the 110M parameter scale for 150K steps with a batch size of 2048 using OpenWebText (Gokaslan & Cohen, 2019) pretraining data. MDLM was trained with the NELBO objective for 150K steps, and SDTT undergoes a pretraining stage of 100K steps using MDLM’s objective before shifting to distillation with 2 teacher updates per step for 50K steps. For $\mathrm { D U O , }$ similar to Sahoo et al. (2025), we always use half of the steps for curriculum learning and half of the steps for continual finetuning. DUO+DCD leverages the DUO trained with 100K steps and then uses an additional 50K steps for distillation with an updating teacher and doubling the step size δ for every 10K rounds.

## 4.3. Results and Analysis

We present results for unconditional generation with 1024 tokens in Figure 2 and Table 1 for 64-bit sampling, and Table 7 for 32-bit sampling. Each model generates 32 samples for PPL evaluation under gpt2-large.

Superiority over base models. Our MCDLM model outperforms MDLM across all sampling steps, regardless of sampling precision. Compared to DUO, MCDLM produces much lower PPLs from step 16 to 1024 under both 32- and 64-bit sampling, while maintaining a similar entropy as DUO under the 64-bit sampler.

Rivaling multi-stage distillation. Remarkably, despite lacking a distillation stage, our single-stage MCDLM-PPLOptimized outperforms multi-stage models like SDTT and DUO-DCD (with both ancestral and greedy samplers) across most sampling steps, while preserving a healthy entropy level. Note that although DUO-DCD with a greedy sampler yields lower PPL at very low sampling steps, it suffers from significantly lower entropy (∼ 3.9), which indicates severe mode collapse that produces repetitive characters and inflates the metric. We also distilled MCDLM using the SDTT objective, which yields a model strictly outperforming the original SDTT throughout steps 4 to 1024. Overall, MCDLM-PPLOptimized achieves the best balance between generative PPL and entropy.

Speedups and efficiency. MCDLM-PPLOptimized achieves a 64×–128× speedup over MDLM, and matches the Autoregressive (AR) baseline at 32–64 steps, a 16×– 32× reduction in Number of Function Evaluations (NFE). We report NFE rather than wall-clock latency, which depends on implementation details (sequence length, batching, KV-cache support, hardware) that differ between AR and diffusion decoders. System optimizations such as diffusion KV caching and parallel decoding should be complementary to the algorithmic gains reported here.

Uniform prior. Finally, we observe similar success when applying Algorithm 1 to uniform prior DLMs. As shown in Table 2, our UCDLM model outperforms vanilla UDLM across all sampling steps. Moreover, compared to the stateof-the-art DUO (Sahoo et al., 2025) model and its distillation variant, UCDLM yields strictly better perplexity regardless of the sampler choice (ancestral or greedy).

Consistent Diffusion Language Models

<table><tr><td rowspan="2">Model</td><td rowspan="2">Pretrain Steps</td><td rowspan="2">Distill Steps</td><td colspan="9">Sampling steps with FP64 Sampling</td></tr><tr><td>4</td><td>8</td><td>16</td><td>32</td><td>64</td><td>128</td><td>256</td><td>512</td><td>1024</td></tr><tr><td colspan="12">Comparison with Base Models (Trained from Scratch)</td></tr><tr><td>AR</td><td>75K</td><td>0</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>40.2 (5.6)</td></tr><tr><td>UDLM</td><td>150k</td><td>0</td><td>516.6 (5.5)</td><td>185.9 (5.7)</td><td>122.4 (5.6)</td><td>93.9 (5.7)</td><td>87.6 (5.6)</td><td>90.5 (5.7)</td><td>78.2 (5.7)</td><td>83.1 (5.4)</td><td>84.0 (5.4)</td></tr><tr><td>DUO</td><td>150k</td><td>0</td><td>514.4 (5.6)</td><td>177.3 (5.6)</td><td>123.2 (5.4)</td><td>97.7 (5.4)</td><td>85.1 (5.4)</td><td>83.4 (5.5)</td><td>89.4 (5.5)</td><td>91.2 (5.5)</td><td>85.4 (5.6)</td></tr><tr><td>Ours: UCDLM</td><td>150k</td><td>0</td><td>377.3 (5.2)</td><td>156.9 (5.7)</td><td>104.7 (5.5)</td><td>85.5 (5.5)</td><td>81.0 (5.5)</td><td>77.6 (5.6)</td><td>74.6 (5.5)</td><td>71.3 (5.4)</td><td>71.7 (5.3)</td></tr><tr><td>Ours: UCDLM (greedy)</td><td>150k</td><td>0</td><td> $110.4 (4.8)^*$ </td><td>89.6 (5.6)</td><td>74.4 (5.5)</td><td>65.7 (5.5)</td><td>64.7 (5.5)</td><td>62.1 (5.6)</td><td>58.9 (5.4)</td><td>60.3 (5.6)</td><td>57.0 (5.2)</td></tr><tr><td colspan="12">Comparison with Distilled Models</td></tr><tr><td>DUO + DCD</td><td>100k</td><td>50k</td><td>408.3 (5.6)</td><td>166.9 (5.6)</td><td>118.2 (5.4)</td><td>91.8 (5.5)</td><td>80.2 (5.5)</td><td>79.4 (5.5)</td><td>77.9 (5.6)</td><td>85.8 (5.6)</td><td>75.6 (5.5)</td></tr><tr><td>DUO + DCD (greedy)</td><td>100k</td><td>50k</td><td> $118.4 (3.9)^*$ </td><td>109.2 (5.1)</td><td>79.8 (5.1)</td><td>70.5 (5.2)</td><td>65.5 (5.4)</td><td>64.3 (5.3)</td><td>62.6 (5.2)</td><td>67.3 (5.3)</td><td>58.5 (5.1)</td></tr></table>

Table 2. Generative perplexity (with entropy in parentheses) across different models with Uniform Distribution as prior which we call UCDLM, and FP64 sampling steps. We use ancestral sampler for all models except DUO + DCD (greedy), which uses greedy sampler described as in Sahoo et al. (2025). Results with best PPLs are bolded. \* denotes the entropy is lower than 5 which we found empirically yield repetitive characters. Consistent with MDLM, our AR baseline is trained with half of the steps to ensure the number of total seen tokens are the same during training.

<table><tr><td rowspan="2">Model</td><td colspan="3">OpenWebText</td><td colspan="3">Lambada</td><td colspan="3">Wikitext103</td><td colspan="3">PTB</td></tr><tr><td>8 Step</td><td>64 Step</td><td>512 Step</td><td>8 Step</td><td>64 Step</td><td>512 Step</td><td>8 Step</td><td>64 Step</td><td>512 Step</td><td>8 Step</td><td>64 Step</td><td>512 Step</td></tr><tr><td>MDLM</td><td>45.9 / 60.9</td><td>40.4 / 61.1</td><td>39.7 / 61.1</td><td>72.3 / 57.6</td><td>62.9 / 57.7</td><td>61.7 / 57.9</td><td>44.8 / 61.9</td><td>39.6 / 62.2</td><td>39.0 / 62.2</td><td>248.2 / 50.5</td><td>220.0 / 50.7</td><td>215.8 / 50.6</td></tr><tr><td>SDTT</td><td>34.0 / 62.4</td><td>30.8 / 62.5</td><td>30.3 / 62.5</td><td>51.9 / 59.3</td><td>46.4 / 59.3</td><td>45.7 / 59.5</td><td>33.6 / 63.5</td><td>30.5 / 63.7</td><td>30.1 / 63.7</td><td>141.4 / 52.3</td><td>125.4 / 52.4</td><td>124.0 / 52.3</td></tr><tr><td>Ours: MCDLM-PPLOptimized</td><td>31.6 / 62.8</td><td>28.6 / 62.9</td><td>27.9 / 63.1</td><td>43.4 / 60.1</td><td>38.8 / 60.1</td><td>38.5 / 60.3</td><td>30.0 / 64.2</td><td>27.3 / 64.4</td><td>26.9 / 64.5</td><td>122.1 / 53.2</td><td>107.5 / 53.3</td><td>106.8 / 53.3</td></tr><tr><td>DUO-DCD (Greedy)</td><td>40.2 / 26.7</td><td>32.7 / 26.6</td><td>32.0 / 26.7</td><td>27.9 / 31.2</td><td>31.2 / 59.3</td><td>21.6 / 31.0</td><td>44.9 / 32.3</td><td>35.9 / 32.5</td><td>34.1 / 32.2</td><td>62.1 / 19.5</td><td>45.0 / 19.3</td><td>41.2 / 19.2</td></tr></table>

Table 3. Conditional Generation results across different datasets. Perplexity ↓ / BLEU2 ↑ results with FP64 sampling using the ancestral sampler are reported. We choose the best performing models from unconditional generation for our comparison. Results for DUO-DCD with greedy sampler are grayed out as it produces nearly random sentences that do not preserve the input conditions, which results in very low BLEU scores.

## 4.3.1. CONDITIONAL GENERATION

We also evaluate our model on conditional generation across four popular datasets, three of which are out-of-distribution (OOD): OpenWebText (Gokaslan & Cohen, 2019), Lambada (Paperno et al., 2016), Wikitext-103 (Merity et al., 2016), and PTB (Marcus et al., 1993). We randomly sample 32 sentences of 1024 tokens from each dataset, perturb 50% of the tokens using the model’s prior distribution, and use them as conditions for the model to recover the original sentences. We use the original unperturbed sentences as the reference, with PPL evaluating the fluency of the final generated sentence and BLEU score assessing whether the model successfully preserves the input conditions. We also use MAUVE (Pillutla et al., 2021) to evaluate embedding space distribution matching, though this metric is over-saturated for our task (detailed in Table 8 in the Appendix).

Table 3 outlines the comparison of CDLM against SDTT and DUO. Because of its uniform distribution formulation which allows tokens to transition arbitrarily into any other tokens during sampling, DUO is not good at preserving the conditions and often yields very low BLEU scores, generating sentences that completely differ from the given condition (grayed out in the table). Conversely, MCDLM-PPLOptimized consistently outperforms SDTT in terms of both generative perplexity and BLEU score, demonstrating its robust advantage in generating plausible, consistent, and fluent sentences under given conditions.

## 4.4. Ablations and Insights

Choice of step size scheduler (Table 4). Other than the max-step scheduler serving as a diffusion regularizer, we also use a separate scheduler for t and δ for the CDLM training. Note that training exclusively with the diffusion regularizer reduces our model directly to MDLM. We experimented with four schedulers: random, staged increasing, linear increasing, and linear decreasing. Models trained with a linear increasing scheduler are exposed to small δ early in training and larger δ later, making the final checkpoints highly effective at larger sampling steps. Conversely, linear decreasing schedulers optimize the model specifically for few-step generation.

Max-step scheduler and diffusion regularizer (Table 5). As theoretically motivated in Section 3.3, anchoring the CDLM objective with the true data boundary $f ( \pmb { x } _ { 0 } , 0 ) = \pmb { x } _ { 0 }$ acts as a principled, unbiased diffusion anchor. Empirically, we confirm this is critical for balancing generation quality and diversity. Without this max-step regularization, the self-referential consistency loss is prone to rapid mode collapse, i.e., producing highly repetitive words with severely collapsed entropy and artificially biased perplexity. As we increase the weight of the diffusion regularizer $( \kappa _ { m s } ) .$ , both PPL and Entropy increase across all step counts, validating its role as a structural variance balancer between unconstrained diversity and strict path consistency.

<table><tr><td>Model</td><td>8</td><td>64</td><td>1024</td></tr><tr><td>CDLM w. random scheduler</td><td>110.6 / 5.3</td><td>32.8 / 5.3</td><td>19.7 / 5.2</td></tr><tr><td>CDLM w. staged increasing scheduler</td><td>160.8 / 5.2</td><td>45.1 / 5.3</td><td>25.3 / 5.2</td></tr><tr><td>CDLM w. linear increasing scheduler</td><td>117.6 / 5.5</td><td>37.9 / 5.4</td><td>17.9 / 4.9</td></tr><tr><td>CDLM w. linear decreasing scheduler</td><td>112.3 / 5.1</td><td>32.1 / 5.2</td><td>20.5 / 5.2</td></tr></table>

Table 4. Effect of the CDLM step-size scheduler on generative perplexity and entropy for different sampling steps.

<table><tr><td>Model</td><td>8</td><td>64</td><td>1024</td></tr><tr><td>CDLM w. no max-step scheduler</td><td>16.7 / 3.2</td><td>7.1 / 3.4</td><td>5.7 / 2.8</td></tr><tr><td>CDLM w. 0.4 for max-step scheduler</td><td>110.6 / 5.3</td><td>32.8 / 5.3</td><td>19.7 / 5.2</td></tr><tr><td>CDLM w. 1.0 for max-step scheduler</td><td>274.0 / 5.5</td><td>75.1 / 5.5</td><td>38.4 / 5.3</td></tr></table>

Table 5. Effect of the max-step diffusion-anchor weight $\kappa _ { \mathrm { m s } }$ on generation perplexity and entropy for different sampling steps.

Choice of distance metric (Table 6). Because discrete diffusion bridges are inherently stochastic, the choice of divergence D strictly dictates how the model handles path variance (as discussed in Section 3.3). Our ablations confirm our theoretical claims. Forward KL (targeting the exact arithmetic mean) is mathematically unbiased but highly unstable when training from scratch. It struggles to average over the massive stochasticity of the discrete jump process, which manifests as uniform drift, leading to catastrophic perplexity degradation. Backward KL (targeting the geometric mean) is a strong mode-seeker. It improves PPL but aggressively penalizes variance, resulting in severe mode collapse (dropping entropy) and stripping generative diversity. JSD provides the best stability and quality-diversity tradeoff in our setting. We note that multi-stage methods like DUO-DCD and SDTT do not suffer from these KL instabilities purely because they rely on a pre-trained, frozen teacher network to pre-condition and collapse target variance prior to distillation. CDLM tackles this natively from scratch.

## 5. Discussion and Conclusion

We introduced the Consistent Diffusion Language Model, a framework for discrete generative modeling built around enforcing multi-path discrete consistency. By supervising with exact posterior bridges, CDLM trains a path-independent denoiser for which few-step efficiency is a property of training, not a post-hoc distillation artifact. The result is a singlestage model that advances the state of scalable, high-fidelity text generation.

Stochastic consistency vs. ODE discretization. A critical distinction of our work is that CDLM is not a discretization of a Probability Flow ODE, but a generalization of consistency to the stochastic regime. In continuous domains, consistency models enforce invariance along a unique deterministic trajectory, enabling one-step generation. In discrete space, no such trajectory exists, so CDLM enforces invariance in expectation over stochastic bridges. Consequently, the optimal one-step predictor from pure noise is the unconditional marginal distribution, which is highly multimodal. CDLM is therefore explicitly designed to resolve global structure over a few steps (e.g., 4–8) rather than one, successfully trading the ill-posed task of one-step discrete generation for state-of-the-art efficiency in the few-step regime.

<table><tr><td>Model</td><td>8</td><td>64</td><td>1024</td></tr><tr><td>CDLM w. JS divergence</td><td>110.6 / 5.3</td><td>32.8 / 5.3</td><td>19.7 / 5.2</td></tr><tr><td>CDLM w. Forward KL</td><td>8e4 / 6.9</td><td>8e4 / 6.9</td><td>7e4 / 6.8</td></tr><tr><td>CDLM w. Backward KL</td><td>75.3 / 4.6</td><td>64.0 / 4.4</td><td>44.2 / 4.3</td></tr></table>

Table 6. Effect of the consistency divergence objective on generation perplexity and entropy for different sampling steps.

A general foundation for discrete domains. Beyond masked diffusion, the CDLM framework serves as a general recipe for discrete generative modeling. As demonstrated by our results with Uniform CDLM (UCDLM), the objective effectively accelerates diverse corruption processes and outperforms standard baselines as a pre-trained foundation for distillation. This generality suggests that the framework is not tied to language alone. Additional domains involving discrete structures with tractable posteriors, such as biological sequences, graphs, or program synthesis, can benefit from this paradigm and will be interesting future work. Additionally, CDLM can serve as a stronger base model for the next generation of discrete generative methods. Many leading acceleration techniques, such as distillation, build on pre-trained base models. We show that CDLM outperforms MDLM as such a foundation, and it can serve as a promising replacement for large-scale pretraining or post-training mechanisms with downstream benefits (Nie et al., 2026).

The design space of multi-path discrete consistency. CDLM should be understood not as a fixed algorithm, but as a flexible framework with a rich design space. Our implementation explores one principled configuration, yet many alternatives remain, including adaptive schedules and divergence metrics. Furthermore, because CDLM is architectureand sampler-agnostic, it directly benefits from engineering advances such as KV-caching and optimized kernels (Ma et al., 2025; Wu et al., 2026). The rapid evolution of continuous consistency models through similar refinements (Song & Dhariwal, 2024; Geng et al., 2025) suggests that CDLM is a promising starting point with significant potential for further algorithmic and wall-clock efficiency gains.

In reframing discrete diffusion as the training of a pathindependent denoiser, CDLM bridges the gap between the acceleration playbooks of continuous diffusion and the realities of discrete data, laying a foundation for fast, principled, and broadly applicable generative models.

## Impact Statement

This paper advances fast, high-fidelity discrete generative modeling. By reducing the number of denoising steps needed for high-quality text generation, CDLM can lower the inference-time compute and energy cost of diffusion language models, broadening access to efficient generation. As with other language models, faster and cheaper generation can also amplify well-known risks, including the production of misleading or low-quality content. Nonetheless, CDLM introduces no new data sources or capabilities beyond those of standard diffusion language models, and existing mitigation and content-provenance practices apply directly. We do not foresee additional societal consequences that must be specifically highlighted here.

## References

Austin, J., Johnson, D. D., Ho, J., Tarlow, D., and Van Den Berg, R. Structured denoising diffusion models in discrete state-spaces. Advances in neural information processing systems, 34:17981–17993, 2021.

Ben-Hamu, H., Gat, I., Severo, D., Nolte, N., and Karrer, B. Accelerated sampling from masked diffusion models via entropy bounded unmasking, 2025. URL https: //arxiv.org/abs/2505.24857.

Chen, X., Huang, S., Guo, C., Wei, C., He, Y., Zhang, J., Li, H. H., and Chen, Y. Dpad: Efficient diffusion language models with suffix dropout, 2025. URL https: //arxiv.org/abs/2508.14148.

Daras, G., Dagan, Y., Dimakis, A., and Daskalakis, C. Consistent diffusion models: Mitigating sampling drift by learning to be consistent. Advances in Neural Information Processing Systems, 36:42038–42063, 2023.

Deschenaux, J. and Gulcehre, C. Beyond autoregression: Fast llms via self-distillation through time. In The Thirteenth International Conference on Learning Representations, 2025.

Frans, K., Hafner, D., Levine, S., and Abbeel, P. One step diffusion via shortcut models. In The Thirteenth International Conference on Learning Representations, 2025.

Gat, I., Remez, T., Shaul, N., Kreuk, F., Chen, R. T. Q., Synnaeve, G., Adi, Y., and Lipman, Y. Discrete flow matching, 2024. URL https://arxiv.org/abs/ 2407.15595.

Geng, Z., Pokle, A., Luo, W., Lin, J., and Kolter, J. Z. Consistency models made easy. In The Thirteenth International Conference on Learning Representations, 2025.

Gokaslan, A. and Cohen, V. Openwebtext corpus, 2019.

Grill, J.-B., Strub, F., Altche, F., Tallec, C., Richemond, P.,´ Buchatskaya, E., Doersch, C., Avila Pires, B., Guo, Z., Gheshlaghi Azar, M., et al. Bootstrap your own latent-a new approach to self-supervised learning. Advances in neural information processing systems, 33:21271–21284, 2020.

Gwak, D., Jung, M., Park, J., Park, M., Park, C., Hyung, J., and Choo, J. Reward-weighted sampling: Enhancing non-autoregressive characteristics in masked diffusion llms, 2025. URL https://arxiv.org/abs/ 2509.00707.

Hayakawa, S., Takida, Y., Imaizumi, M., Wakaki, H., and Mitsufuji, Y. Distillation of discrete diffusion through dimensional correlations. In Forty-second International Conference on Machine Learning, 2025.

He, G., Zheng, K., Chen, J., Bao, F., and Zhu, J. Consistency diffusion bridge models. Advances in Neural Information Processing Systems, 37:23516–23548, 2024.

Heek, J., Hoogeboom, E., and Salimans, T. Multistep consistency models. arXiv preprint arXiv:2403.06807, 2024.

Huang, P., Liu, T., Liu, Z., Yan, Y., Wang, S., Xiao, T., Chen, Z., and Sun, M. Empirical analysis of decoding biases in masked diffusion models, 2026. URL https: //arxiv.org/abs/2508.13021.

Li, X., Thickstun, J., Gulrajani, I., Liang, P. S., and Hashimoto, T. B. Diffusion-lm improves controllable text generation. Advances in neural information processing systems, 35:4328–4343, 2022.

Liu, H., Xie, Q., Ye, T., Deng, Z., Chen, C., Tang, S., Fu, X., Lu, H., and Zha, Z.-J. Scott: Accelerating diffusion models with stochastic consistency distillation. In Proceedings ofthe AAAI Conference on Artificial Intelligence, volume 39, pp. 5451–5459, 2025a.

Liu, Z., Yang, Y., Zhang, Y., Chen, J., Zou, C., Wei, Q., Wang, S., and Zhang, L. dllm-cache: Accelerating diffusion large language models with adaptive caching. arXiv preprint arXiv:2506.06295, 2025b.

Lou, A., Meng, C., and Ermon, S. Discrete diffusion modeling by estimating the ratios of the data distribution. In Proceedings ofthe 41st International Conference on Machine Learning, pp. 32819–32848, 2024.

Ma, X., Yu, R., Fang, G., and Wang, X. dkv-cache: The cache for diffusion language models. Advances in Neural Information Processing Systems, 38:149009–149033, 2025.

Marcus, M. P., Santorini, B., and Marcinkiewicz, M. A. Building a large annotated corpus of English: The

Penn Treebank. Computational Linguistics, 19(2): 313–330, 1993. URL https://www.aclweb.org/ anthology/J93-2004.

Merity, S., Xiong, C., Bradbury, J., and Socher, R. Pointer sentinel mixture models, 2016.

Nie, S., Zhu, F., Du, C., Pang, T., Liu, Q., Zeng, G., Lin, M., and Li, C. Scaling up masked diffusion models on text. In The Thirteenth International Conference on Learning Representations, 2025.

Nie, S., Zhu, F., You, Z., Zhang, X., Ou, J., Hu, J., Zhou, J., Lin, Y., Wen, J.-R., and Li, C. Large language diffusion models. Advances in Neural Information Processing Systems, 38:50608–50646, 2026.

Paperno, D., Kruszewski, G., Lazaridou, A., Pham, N. Q., Bernardi, R., Pezzelle, S., Baroni, M., Boleda, G., and Fernandez, R. The LAMBADA dataset: Word prediction requiring a broad discourse context. In Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 1525–1534, Berlin, Germany, August 2016. Association for Computational Linguistics. URL http: //www.aclweb.org/anthology/P16-1144.

Pillutla, K., Swayamdipta, S., Zellers, R., Thickstun, J., Welleck, S., Choi, Y., and Harchaoui, Z. MAUVE: Measuring the gap between neural text and human text using divergence frontiers. In Beygelzimer, A., Dauphin, Y., Liang, P., and Vaughan, J. W. (eds.), Advances in Neural Information Processing Systems, 2021. URL https: //openreview.net/forum?id=Tqx7nJp7PR.

Sahoo, S., Arriola, M., Schiff, Y., Gokaslan, A., Marroquin, E., Chiu, J., Rush, A., and Kuleshov, V. Simple and effective masked diffusion language models. Advances in Neural Information Processing Systems, 37:130136– 130184, 2024.

Sahoo, S. S., Deschenaux, J., Gokaslan, A., Wang, G., Chiu, J. T., and Kuleshov, V. The diffusion duality. In International Conference on Machine Learning, pp. 52584– 52619. PMLR, 2025.

Salimans, T. and Ho, J. Progressive distillation for fast sampling of diffusion models. In International Conference on Learning Representations, 2022.

Schiff, Y., Sahoo, S. S., Phung, H., Wang, G., Boshar, S., Dalla-torre, H., de Almeida, B. P., Rush, A., Pierrot, T., and Kuleshov, V. Simple guidance mechanisms for discrete diffusion models. arXiv preprint arXiv:2412.10193, 2024.

Shi, J., Han, K., Wang, Z., Doucet, A., and Titsias, M. Simplified and generalized masked diffusion for discrete data. Advances in neural information processing systems, 37:103131–103167, 2024.

Song, Y. and Dhariwal, P. Improved techniques for training consistency models. In The Twelfth International Conference on Learning Representations, 2024.

Song, Y., Dhariwal, P., Chen, M., and Sutskever, I. Consistency models. In International Conference on Machine Learning, pp. 32211–32252. PMLR, 2023.

Wu, C., Zhang, H., Xue, S., Liu, Z., Diao, S., Zhu, L., Luo, P., Han, S., and Xie, E. Fast-dLLM: Training-free acceleration of diffusion LLM by enabling KV cache and parallel decoding. In The Fourteenth International Conference on Learning Representations, 2026. URL https: //openreview.net/forum?id=3Z3Is6hnOT.

Yang, L., Zhang, Z., Song, Y., Hong, S., Xu, R., Zhao, Y., Zhang, W., Cui, B., and Yang, M.-H. Diffusion models: A comprehensive survey of methods and applications. ACM computing surveys, 56(4):1–39, 2023.

## A. Related Work

Discrete Diffusion and Flow Models. Austin et al. (2021); Lou et al. (2024) introduced diffusion models for discrete data, followed by MDLM (Sahoo et al., 2024) which demonstrated initial success on text modeling using a masked diffusion framework trained with a NELBO objective. Our work builds directly on MDLM, leveraging its simplified time-weighted cross-entropy loss structure. Parallel to diffusion, Discrete Flow Matching (Gat et al., 2024) formulates text generation by optimizing a learned marginal velocity field, yielding a training objective similar to MDLM under the masked prior. Beyond masked priors, UDLM (Schiff et al., 2024) and DUO (Sahoo et al., 2025) introduced and improved uniform prior diffusion models, unlocking higher generation quality by leveraging the uniform transition kernel for guided training and sampling, as well as discretizing continuous Gaussian distributions. While CDLM shares the single-stage training paradigm of these base models, it distinguishes itself by enforcing discrete consistency constraints to achieve efficient, high-quality generation.

Accelerating Diffusion Language Models. Current acceleration efforts primarily fall into two categories. The first focuses on training-free acceleration, utilizing techniques such as KV Caching (Ma et al., 2025; Liu et al., 2025b) or alternative sampling and decoding strategies (Chen et al., 2025; Huang et al., 2026; Ben-Hamu et al., 2025; Gwak et al., 2025). The second category involves training-based distillation from a pretrained teacher. For example, DUO with Discrete Consistency Distillation (DCD) (Sahoo et al., 2025) applies a consistency loss using states sampled from a discretized Gaussian path, while SDTT (Deschenaux & Gulcehre, 2025) employs self-distillation with multiple steps of teacher rollouts. Other recent approaches like Di4C (Hayakawa et al., 2025) explore distilling discrete diffusion by leveraging dimensional correlations. As shown in the next section, methods like DUO and SDTT can be viewed as special cases of the CDLM framework, which empirically achieves better generation quality without even requiring a separate teacher model.

Consistency Models Family. Consistency models (Song et al., 2023) were originally proposed for continuous image generation, with subsequent works improving their training stability and performance (Song & Dhariwal, 2024; Geng et al., 2025) and extending them to multistep (Heek et al., 2024) or stochastic settings (Liu et al., 2025a). More relevant to our approach are Consistency Diffusion Bridge Models (He et al., 2024), which apply consistency training to continuous diffusion bridges, while ours leverages discrete posterior bridges. We also note the similarly named Consistent Diffusion Models (Daras et al., 2023), which address sampling drift in continuous diffusion rather than discrete acceleration. In the discrete domain, CDLM extends the consistency principle to allow training from scratch with arbitrary discrete priors (e.g., masked or uniform), generalizing prior efforts that relied on continuous-to-discrete mappings.

## B. Algorithms

We present two algorithmic formulations of the CDLM training procedure. Algorithm 1 describes the general Consistent Discrete Denoising Diffusion Training (CD3T) recipe, applicable to any discrete corruption process with a tractable posterior bridge. Algorithm 2 instantiates CD3T for the special case of masked (absorbing-state) diffusion, which we call M-CDLM. In this case, the posterior bridge and loss simplify due to the absorbing structure, and the divergence is set to JSD with the path-length normalization weight $w = 1 / \Delta _ { t }$ . Both algorithms use exponential moving average (EMA) updates for the target network parameters. Note that the max-step regularization term from Eq. 7 is implemented by mixing in samples with $\delta = t$ according to the schedule $\kappa _ { \mathrm { m s } }$ , which is detailed in the experimental setup (Section 4.2).

## C. From Local to Global Consistency

The following result formalizes the intuition that enforcing local consistency provides a mathematically rigorous foundation for achieving global path-independence. By drawing $\mathbf { \boldsymbol { x } } _ { 0 } \sim \mathcal { D } , \mathbf { \boldsymbol { x } } _ { \tau _ { k } } \sim q ( \mathbf { \boldsymbol { x } } _ { \tau _ { k } } | \mathbf { \boldsymbol { x } } _ { 0 } )$ , and $\pmb { x } _ { \tau _ { k - 1 } } \sim q ( \pmb { x } _ { \tau _ { k - 1 } } | \pmb { x } _ { \tau _ { k } } , \pmb { x } _ { 0 } )$ , our training scheme perfectly samples the exact joint marginal $p ( \pmb { x } _ { \tau _ { k } } , \pmb { x } _ { \tau _ { k - 1 } } )$ . We therefore define our error bounds strictly in terms of the unconditional true reverse transition, which relies only on observable states.

Lemma C.1 (Global Consistency Bound). Let $\mathbb { D } _ { T V } ( \cdot , \cdot )$ be the Total Variation distance, which acts as a valid norm on the probability simplex (satisfying the triangle inequality and joint convexity). Let the expectation operator over the unconditional true reverse chain be denoted as $E _ { j | i } [ \cdot ] \equiv \mathbb { E } _ { \pmb { x } _ { \tau _ { i } } \sim p ( \cdot | \pmb { x } _ { \tau _ { i } } ) } [ \cdot ]$

For a time grid $1 = \tau _ { K } > \cdot \cdot \cdot > \tau _ { 0 } = 0 ,$ , if the expected local consistency error against the unconditional reverse transition for any one-step jump is uniformly bounded by ε:

$$
\mathbb {E} _ {\boldsymbol {x} _ {\tau_ {k}}} \left[ \mathbb {D} _ {T V} \left(f (\boldsymbol {x} _ {\tau_ {k}}, \tau_ {k}), E _ {k - 1 | k} \left[ f (\boldsymbol {x} _ {\tau_ {k - 1}}, \tau_ {k - 1}) \right]\right) \right] \leq \varepsilon \quad \text {   for   all   } k \in \{1, \ldots , K \},
$$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 Consistent Discrete Denoising Diffusion Training (CD3T)

Input: dataset D, initial parameters  $\theta_{0}$ , weighting function  $w(t,\delta)$ , step-size schedule  $\Delta_{1:T}$ , EMA rate  $\lambda$ 

Output: trained model parameters  $\theta$ 

Initialize parameters  $\theta \leftarrow \theta_{0}$ 

Initialize EMA parameters  $\bar{\theta} \leftarrow \theta$ 

for each step size  $\delta_{i} \sim \Delta_{1:T}$  do

Sample timestep  $t \sim p(t)$ 

Set  $s \leftarrow t - \delta_{i}$ , where  $s \sim p(s \mid t, \delta_{i})$ 

Sample data point  $x_{0} \sim D$ 

Sample forward process state

 $x_{t} \sim q(x_{t} \mid x_{0}) = \text{Cat}(x_{t}; x_{0}Q_{1:t})$ 

Sample intermediate state

 $x_{s} \sim q(x_{s} \mid x_{t}, x_{0}) = \text{Cat}\left(x_{s}; \frac{(x_{0}Q_{1:s}) \odot (x_{t}Q_{s+1:t}^{\top})}{\langle x_{0}Q_{1:t}, x_{t} \rangle}\right)$ 

Compute consistency loss

 $\mathcal{L}(\theta, \bar{\theta}) = w(t, \delta_{i}) \mathbb{D}\big(f_{\theta}(x_{t}, t) \| \text{sg}[f_{\bar{\theta}}(x_{s}, s)]\big)$ 

Update parameters

 $\theta \leftarrow \theta - \eta\nabla_{\theta}\mathcal{L}(\theta, \bar{\theta})$ 

Update EMA parameters

 $\bar{\theta} \leftarrow \lambda\bar{\theta} + (1 - \lambda)\theta$ 

end for

return  $\theta$
</div>

then the global expected error between the boundary points $\tau _ { m }$ and $\tau _ { K }$ on the grid is linearly bounded by:

$$
\mathbb {E} _ {\pmb {x} _ {\tau_ {K}}} \left[ \mathbb {D} _ {T V} \left(f (\pmb {x} _ {\tau_ {K}}, \tau_ {K}), E _ {m | K} \big [ f (\pmb {x} _ {\tau_ {m}}, \tau_ {m}) \big ]\right) \right] \leq (K - m) \varepsilon .
$$

Proof. The proof proceeds by a recursive application of the triangle inequality, leveraging the convexity of norms and the law of total expectation. For clarity, let $f _ { k } \equiv f ( \pmb { x } _ { \tau _ { k } } , \tau _ { k } )$ . Because discrete diffusion forms a true Markov chain, the unconditional reverse transitions inherently satisfy the Chapman-Kolmogorov equation. Therefore, the expectation of the target can be written as a telescoping sequence of conditional expectations:

$$
E _ {m | K} [ f _ {m} ] = E _ {K - 1 | K} \circ E _ {K - 2 | K - 1} \circ \dots \circ E _ {m | m + 1} [ f _ {m} ].
$$

Let $\mathcal { E } ( k , m ) = \mathbb { E } _ { { \pmb { x } } _ { \tau _ { k } } } \left[ \mathbb { D } _ { \mathrm { T V } } \left( f _ { k } , E _ { m | k } [ f _ { m } ] \right) \right]$ be the expected global error from step k to m. We establish a recursive bound. Consider the error at step k:

$$
\begin{array}{l l} \mathbb {D} _ {\mathrm{TV}} \left(f _ {k}, E _ {m | k} [ f _ {m} ]\right) = \mathbb {D} _ {\mathrm{TV}} \left(f _ {k}, E _ {k - 1 | k} [ E _ {m | k - 1} [ f _ {m} ] ]\right) \\ \leq \mathbb {D} _ {\mathrm{TV}} \left(f _ {k}, E _ {k - 1 | k} [ f _ {k - 1} ]\right) + \mathbb {D} _ {\mathrm{TV}} \left(E _ {k - 1 | k} [ f _ {k - 1} ], E _ {k - 1 | k} [ E _ {m | k - 1} [ f _ {m} ] ]\right) & \text {(Triangle Ineq.)} \\ \leq \mathbb {D} _ {\mathrm{TV}} \left(f _ {k}, E _ {k - 1 | k} [ f _ {k - 1} ]\right) + E _ {k - 1 | k} \left[ \mathbb {D} _ {\mathrm{TV}} \left(f _ {k - 1}, E _ {m | k - 1} [ f _ {m} ]\right) \right] & \text {(Jensen's Ineq.)} \end{array}
$$

The second step mathematically relies on the joint convexity of the Total Variation distance. By Jensen’s inequality, we can pull the expectation $E _ { k - 1 | k }$ outside: $\mathbb { D } _ { \mathrm { T V } } ( A , \mathbf { \bar { E } } [ B ] ) \leq \mathbb { E } [ \operatorname { \mathbb { D } _ { \mathrm { T V } } } ( A , B ) ]$

Now, taking the outer expectation $\mathbb { E } _ { \pmb { x } _ { \tau _ { k } } }$ over the entire inequality, and applying the law of total expectation $\begin{array} { r l } { { \mathbb E } _ { { \pmb x } _ { \tau _ { k } } } [ E _ { k - 1 | k } [ \cdot ] ] = } & { { } } \end{array}$ $\mathbb { E } _ { \pmb { x } _ { \tau _ { k - 1 } } } [ \cdot ]$ , we obtain:

$$
\begin{array}{l} \mathcal {E} (k, m) \leq \mathbb {E} _ {\boldsymbol {x} _ {\tau_ {k}}} \left[ \mathbb {D} _ {\mathrm{TV}} \left(f _ {k}, E _ {k - 1 | k} [ f _ {k - 1} ]\right) \right] + \mathbb {E} _ {\boldsymbol {x} _ {\tau_ {k - 1}}} \left[ \mathbb {D} _ {\mathrm{TV}} \left(f _ {k - 1}, E _ {m | k - 1} [ f _ {m} ]\right) \right] \\ = \varepsilon + \mathcal {E} (k - 1, m) \end{array}
$$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 Masked Consistent Diffusion Language Model (M-CDLM)

Input: dataset D, initial parameters  $\theta_{0}$ , step-size schedule  $\Delta_{1:T}$ , EMA rate  $\lambda$ 

Output: trained model parameters  $\theta$ 

Initialize parameters  $\theta \leftarrow \theta_{0}$ 

Initialize EMA parameters  $\tilde{\theta} \leftarrow \theta$ 

for each step size  $\delta_{t} \in \Delta_{1:T}$  do

Sample sequence

 $x_{0} = (x_{0}^{1}, \ldots, x_{0}^{L}) \sim \mathcal{D}, \quad x_{0}^{i} \in \mathcal{V}$ 

Sample corrupted sequence  $x_{t} \sim q(x_{t} \mid x_{0})$ , where

 $q(x_{t}^{i} = k \mid x_{0}^{i}) = \begin{cases} 1 - t &amp; \text{if } k = x_{0}^{i}, \\ t &amp; \text{if } k = [\text{MASK}], \\ 0 &amp; \text{otherwise.} \end{cases}$ 

Sample intermediate state  $x_{s} \sim q(x_{s} \mid x_{t}, x_{0})$ , where

 $q(x_{s}^{i} = k \mid x_{t}^{i}, x_{0}^{i}) = \begin{cases} 1 &amp; \text{if } x_{t}^{i} \neq [\text{MASK}] \text{ and } k = x_{t}^{i}, \\ \frac{t-s}{t} &amp; \text{if } x_{t}^{i} = [\text{MASK}] \text{ and } k = x_{0}^{i}, \\ \frac{s}{t} &amp; \text{if } x_{t}^{i} = [\text{MASK}] \text{ and } k = [\text{MASK}], \\ 0 &amp; \text{otherwise.} \end{cases}$ 

Compute consistency loss

 $\mathcal{L}(\theta) = \frac{1}{\delta_{t}} \sum_{i: x_{t}^{i} = [\text{MASK}]} \mathbb{D}_{\text{JSD}}(f_{\theta}(x_{t}, t)_{i} \| \text{sg}[f_{\tilde{\theta}}(x_{s}, s)_{i}])$ 

Update parameters

 $\theta \leftarrow \theta - \eta\nabla_{\theta}\mathcal{L}(\theta)$ 

Update EMA parameters

 $\tilde{\theta} \leftarrow \lambda\tilde{\theta} + (1 - \lambda)\theta$ 

end for

return  $\theta$
</div>

By unrolling this recursive relationship $\mathcal { E } ( k , m ) \leq \varepsilon + \mathcal { E } ( k - 1 , m )$ from $k = K$ down to $m + 1$ , and noting that $\mathcal { E } ( m , m ) = \mathbb { E } [ \mathbb { D } _ { \mathrm { T V } } ( f _ { m } , f _ { m } ) ] = 0 .$ , the final bound evaluates strictly to:

$$
\mathcal {E} (K, m) \leq (K - m) \varepsilon .
$$

Because both the predictor and the expectation target depend exclusively on the observable state $\pmb { x } _ { \tau _ { k } } .$ , an expressive neural network can theoretically drive the tracking error $\varepsilon \to 0$ , rendering the bound mathematically realizable. □

Remark C.2 (Bounding Tracking Error via Excess Risk). While Lemma C.1 bounds global error based on the local TV tracking error ε, our practical training objective minimizes a statistical divergence. Because the exact discrete bridge is inherently stochastic, comparing a deterministic predictor $Q = f _ { k } ( \pmb { x } _ { \tau _ { k } } )$ against a stochastic target distribution $P =$ $f _ { k - 1 } ( \pmb { x } _ { \tau _ { k - 1 } } )$ yields an absolute expected training loss $\mathcal { L } _ { l o c a l }$ that is strictly lower-bounded by an irreducible path variance (Bayes Risk, $\mathcal { L } ^ { * } > 0 )$ . Bounding ε directly using absolute loss would thus result in a mathematically vacuous bound.

However, we can rigorously bound the true tracking error ε using the concept of excess risk. Consider the idealized setting where training minimizes the Forward KL divergence (which uniquely satisfies Proposition 3.4). Given $\scriptstyle \mathbf { \mathcal { x } } _ { \tau _ { k } }$ , the expected loss $\mathcal { L } ( Q ) = \mathbb { E } _ { P \sim p ( \cdot | \mathbf { x } _ { \tau _ { k } } ) } [ \mathrm { K L } ( P \parallel Q ) ]$ decomposes exactly as:

$$
\begin{array}{c} \mathcal {L} (Q) = \mathbb {E} _ {P \sim p (\cdot | \boldsymbol {x} _ {\tau_ {k}})} \big [ \mathrm{KL} (P \parallel \mathbb {E} [ P \mid \boldsymbol {x} _ {\tau_ {k}} ]) \big ] + \mathrm{KL} (\mathbb {E} [ P \mid \boldsymbol {x} _ {\tau_ {k}} ] \parallel Q) \\ = \mathcal {L} ^ {*} (\boldsymbol {x} _ {\tau_ {k}}) + \mathcal {E} _ {\mathrm{opt}} (Q), \end{array}
$$

where $\mathcal { L } ^ { \ast }$ is the irreducible path variance of the stochastic bridge, and $\mathcal { E } _ { \mathrm { o p t } } ( Q )$ is the excess optimization risk (the error of the neural network matching the exact true mean)

By Pinsker’s inequality, the true local tracking error ε under TV distance is strictly bounded by the excess risk, not the absolute loss. Taking the expectation over all $\scriptstyle { \pmb x } _ { \tau _ { k } }$ and applying Jensen’s inequality (concavity of ${ \sqrt { \cdot } } )$ :

$$
\varepsilon = \mathbb {E} _ {\boldsymbol {x} _ {\tau_ {k}}} \left[ \mathbb {D} _ {\mathrm{TV}} (\mathbb {E} [ P \mid \boldsymbol {x} _ {\tau_ {k}} ], Q) \right] \leq \mathbb {E} _ {\boldsymbol {x} _ {\tau_ {k}}} \left[ \sqrt {\frac {1}{2} \mathrm{KL} (\mathbb {E} [ P \mid \boldsymbol {x} _ {\tau_ {k}} ] \| Q)} \right] \leq \sqrt {\frac {1}{2} \mathbb {E} _ {\boldsymbol {x} _ {\tau_ {k}}} [ \mathcal {E} _ {\text {opt}} (Q) ]}.
$$

Applying Lemma C.1, the global expected TV error over a K-step trajectory is strictly bounded by $\mathcal { E } _ { \mathrm { T V } } ( K , 0 ) \ \leq$ $K \sqrt { \textstyle \frac { 1 } { 2 } \mathbb { E } [ \mathcal { E } _ { \mathrm { o p t } } ] }$ . This cleanly isolates the reducible optimization error from the irreducible path variance, proving that our global tracking guarantee depends purely on network capacity and optimization success. While our practical algorithm utilizes JSD as a variance-bounded structural regularizer (as discussed in Section 3.2), this KL-based derivation formally validates that the stochastic MPDC objective mathematically supports meaningful global tracking bounds.

## D. Rigorous Unification of Discrete Generative Models

In Section 3.3, we conceptually positioned CDLM as a unifying framework for discrete generative modeling. Here, we provide rigorous derivations establishing how various existing paradigms emerge as specific instantiations, analytic limits, or empirical approximations of the general CDLM framework.

To facilitate a unified analysis, we define the Generalized Consistency Objective over a joint coupling distribution $\Pi ( { \pmb x } _ { s } , { \pmb x } _ { t } \ |$ $\scriptstyle { \pmb x } _ { 0 } )$ :

$$
\mathcal {L} _ {\Pi} (\theta ; t, s) = \mathbb {E} _ {\boldsymbol {x} _ {0} \sim \mathcal {D}} \mathbb {E} _ {(\boldsymbol {x} _ {s}, \boldsymbol {x} _ {t}) \sim \Pi (\cdot , \cdot | \boldsymbol {x} _ {0})} \left[ \sum_ {i \in \mathcal {M} (\boldsymbol {x} _ {t})} w (t, \delta) \cdot \mathbb {D} \big (f _ {\tilde {\theta}} (\boldsymbol {x} _ {s}, s) _ {i} \| f _ {\theta} (\boldsymbol {x} _ {t}, t) _ {i} \big) \right],\tag{8}
$$

where $\delta = t - s$ . In CDLM, the coupling is the exact Markovian forward-backward transition: $\Pi _ { \mathrm { C D L M } } ( \pmb { x } _ { s } , \pmb { x } _ { t } \mid \pmb { x } _ { 0 } ) =$ $q ( \pmb { x } _ { t } \mid \pmb { x } _ { 0 } ) q ( \pmb { x } _ { s } \mid \pmb { x } _ { t } , \pmb { x } _ { 0 } )$

## D.1. Exact Equivalence to Masked Diffusion Models (MDLM)

Proposition D.1 (MDLM as Max-Step CDLM). Assume the CDLM objective is configured with the maximum step size $\delta = t \ ( i m p l y i n g \ s = 0 )$ , the divergence measure $\mathbb { D } ( Q \| P ) : = { \mathrm { K L } } ( P \| Q )$ (Forward KL, where P is the target), and the continuous-time weighting function $\begin{array} { r } { w ( t , \delta ) = - \frac { \alpha _ { t } ^ { \prime } } { 1 - \alpha _ { t } } } \end{array}$ . Then, the CDLM loss is mathematically equivalent to the continuous-time Negative Evidence Lower Bound (NELBO) optimized by MDLM.

Proof. Substituting $\delta = t \implies s = 0$ into the exact posterior bridge $q ( \pmb { x } _ { s } \mid \pmb { x } _ { t } , \pmb { x } _ { 0 } )$ ) yields a deterministic identity mapping to the clean data:

$$
q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}) \big | _ {s = 0} = \mathbb {I} (\boldsymbol {x} _ {s} = \boldsymbol {x} _ {0}).\tag{9}
$$

Because the intermediate state is deterministically $\scriptstyle { \mathbf { { \mathit { x } } } } _ { 0 }$ , the target network evaluates at the boundary. By the structural boundary condition established in Definition 3.3, $f _ { \tilde { \theta } } ( \boldsymbol { x } _ { 0 } , 0 ) = \boldsymbol { x } _ { 0 }$ , where $\scriptstyle { \mathbf { { \vec { x } } } } _ { 0 }$ is the one-hot representation of the data tokens. The expectation over $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ vanishes, and the CDLM loss simplifies to:

$$
\mathcal {L} _ {\mathrm{CDLM}} (\theta ; t, 0) = \mathbb {E} _ {\boldsymbol {x} _ {0}, \boldsymbol {x} _ {t}} \left[ \sum_ {i \in \mathcal {M} (\boldsymbol {x} _ {t})} - \frac {\alpha_ {t} ^ {\prime}}{1 - \alpha_ {t}} \cdot \mathrm{KL} \big (\boldsymbol {x} _ {0} ^ {i} \parallel f _ {\theta} (\boldsymbol {x} _ {t}, t) _ {i} \big) \right].
$$

(10)

Because the true data distribution $\mathbf { \Delta } \mathbf { x } _ { 0 } ^ { i }$ is a deterministic one-hot vector, its entropy is zero $( \mathrm { H } ( \pmb { x } _ { 0 } ^ { i } ) = 0 )$ . The Forward KL divergence exactly reduces to the Cross-Entropy (CE) loss:

$$
\mathrm{KL} \big (\boldsymbol {x} _ {0} ^ {i} \parallel f _ {\theta} (\boldsymbol {x} _ {t}, t) _ {i} \big) = \mathrm{CE} \big (\boldsymbol {x} _ {0} ^ {i}, f _ {\theta} (\boldsymbol {x} _ {t}, t) _ {i} \big) = - \log f _ {\theta} (\boldsymbol {x} _ {t}, t) _ {i, \boldsymbol {x} _ {0} ^ {i}} = - \log \langle f _ {\theta} (\boldsymbol {x} _ {t}, t) _ {i}, \boldsymbol {x} _ {0} ^ {i} \rangle .\tag{11}
$$

Substituting this yields:

$$
\mathcal {L} _ {\mathrm{CDLM}} (\theta ; t, 0) = \mathbb {E} _ {\boldsymbol {x} _ {0}, \boldsymbol {x} _ {t}} \left[ - \frac {\alpha_ {t} ^ {\prime}}{1 - \alpha_ {t}} \sum_ {i \in \mathcal {M} (\boldsymbol {x} _ {t})} \big (- \log \langle f _ {\theta} (\boldsymbol {x} _ {t}, t) _ {i}, \boldsymbol {x} _ {0} ^ {i} \rangle \big) \right] = \mathbb {E} _ {\boldsymbol {x} _ {0}, \boldsymbol {x} _ {t}} \left[ \frac {\alpha_ {t} ^ {\prime}}{1 - \alpha_ {t}} \sum_ {i \in \mathcal {M} (\boldsymbol {x} _ {t})} \log \langle f _ {\theta} (\boldsymbol {x} _ {t}, t) _ {i}, \boldsymbol {x} _ {0} ^ {i} \rangle \right],\tag{12}
$$

which is identical to the continuous NELBO derived in Eq. 11 of Sahoo et al. (2024). Since $\alpha _ { t }$ is monotonically decreasing, $\alpha _ { t } ^ { \prime } < 0 .$ , so the coefficient $- \alpha _ { t } ^ { \prime } / ( 1 - \alpha _ { t } )$ is positive and the integrand $\begin{array} { r l r } {  { - \frac { \alpha _ { t } ^ { \prime } } { 1 - \alpha _ { t } } \log \langle f _ { \theta } ( { \pmb x } _ { t } , t ) _ { i } , { \pmb x } _ { 0 } ^ { i } \rangle } } \end{array}$ is nonnegative. The max-step CDLM loss therefore reduces exactly to the standard time-weighted cross-entropy/NELBO objective used by MDLM, up to the sign convention used for writing the variational bound. □

## D.2. Continuous Consistency Training via Stochastic Coupling

Proposition D.2 (Stochastic Analogue of Consistency Models). In the local-step limit $\delta  0 ,$ CDLM recovers the local consistency training objective ofcontinuous Consistency Models, substituting the deterministic Probability Flow ODE step with the exact stochastic posteriorjump.

Proof. In continuous domains, Consistency Training (CT) enforces local self-consistency across adjacent steps by relying on a one-step ODE solver $\Phi ( { \boldsymbol { \mathbf { \mathit { x } } } } _ { t } , t , { \boldsymbol { \mathbf { \mathit { s } } } } )$ to approximate the Probability Flow ODE. Their consistency distillation loss (Song et al., 2023, Eq. 7) enforces matching over a deterministic coupling:

$$
\Pi_ {\mathrm{CT}} (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}) = \delta_ {\text { Dirac }} \big (\boldsymbol {x} _ {s} - \Phi (\boldsymbol {x} _ {t}, t, s) \big).\tag{13}
$$

In categorical discrete spaces, the Probability Flow ODE Φ does not exist. The true reverse transition $p ( \pmb { x } _ { s } \ | \ \pmb { x } _ { t } )$ is intrinsically stochastic. CDLM structurally mirrors the consistency update by replacing the deterministic ODE coupling with the exact stochastic posterior bridge:

$$
\Pi_ {\mathrm{CDLM}} (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}) = \mathbb {E} _ {\boldsymbol {x} _ {0} \sim p (\boldsymbol {x} _ {0} | \boldsymbol {x} _ {t})} \big [ q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}) \big ].\tag{14}
$$

Therefore, taking the local-step limit $\delta  0$ , CDLM acts as the mathematically rigorous generalization of Consistency Models to discrete jump processes. □

## D.3. Analytical Bypass of Progressive Distillation and Shortcut Models

Proposition D.3 (Analytic Composition of Multi-Step Bridges). Progressive Distillation (Salimans & Ho, 2022) and Shortcut Models (Frans et al., 2025) enforce step-size consistency via empirical multi-step rollouts or recursive bootstrapping. CDLM analytically computes this multi-step composition in closedform via the Chapman-Kolmogorov semigroup property, bypassing algorithmic rollouts.

Proof. Both Progressive Distillation (PD) and Shortcut Models (SM) operate on the principle that a single step of size 2δ should equal two sequential steps of size δ. In PD, a student model is trained to match a target derived algorithmically from two deterministic DDIM steps of a teacher model (Salimans & Ho, 2022, Algorithm 2). In SM, a step-conditioned model s minimizes a self-consistency loss (Frans et al., 2025, Eq. 5) between one large step and two chained small steps:

$$
\mathcal {L} _ {\mathrm{SM}} = \mathbb {E} \left[ \left\| s _ {\theta} (\pmb {x} _ {t}, t, 2 \delta) - \frac {1}{2} \big (s _ {\tilde {\theta}} (\pmb {x} _ {t}, t, \delta) + s _ {\tilde {\theta}} (\pmb {x} _ {t + \delta} ^ {\prime}, t + \delta , \delta) \big) \right\| ^ {2} \right],\tag{15}
$$

where $\mathbf { { x } } _ { t + \delta } ^ { \prime } = \mathbf { { x } } _ { t } + s _ { \tilde { \theta } } ( \mathbf { { x } } _ { t } , t , \delta ) \delta$ uses an explicit intermediate Euler integration step.

Because continuous state spaces lack a closed-form exact marginalization for finite step sizes, these methods must explicitly instantiate and sum over the intermediate states algorithmically. However, in discrete space, true diffusion transition matrices inherently obey the Chapman-Kolmogorov equation. The exact posterior bridge analytically marginalizes over the intermediate state $\mathbf { \delta x } _ { t - \delta } \colon$

$$
q \left(\boldsymbol {x} _ {t - 2 \delta} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}\right) = \sum_ {\boldsymbol {x} _ {t - \delta}} q \left(\boldsymbol {x} _ {t - 2 \delta} \mid \boldsymbol {x} _ {t - \delta}, \boldsymbol {x} _ {0}\right) q \left(\boldsymbol {x} _ {t - \delta} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}\right).\tag{16}
$$

Let the consistency operator defined in Eq. 3 be $\mathcal { C } _ { s  }$ <sub>t</sub>.

$$
\begin{array}{l} \left[ \mathcal {C} _ {t - 2 \delta \leftarrow t} f _ {\bar {\theta}} \right] (x _ {t}) = \mathbb {E} _ {x _ {t - 2 \delta} \sim p (\cdot | x _ {t})} \left[ f _ {\bar {\theta}} (x _ {t - 2 \delta}) \right] \\ = \sum_ {x _ {t - 2 \delta}} \left(\sum_ {x _ {t - \delta}} p (x _ {t - 2 \delta} | x _ {t - \delta}) p (x _ {t - \delta} | x _ {t})\right) f _ {\bar {\theta}} (x _ {t - 2 \delta}) \quad \text {(by Chapman - Kolmogorov)} \\ = \sum_ {x _ {t - \delta}} p (x _ {t - \delta} | x _ {t}) \left[ \sum_ {x _ {t - 2 \delta}} p (x _ {t - 2 \delta} | x _ {t - \delta}) f _ {\bar {\theta}} (x _ {t - 2 \delta}) \right] \\ = \mathbb {E} _ {x _ {t - \delta} \sim p (\cdot | x _ {t})} \left[ [ \mathcal {C} _ {t - 2 \delta \leftarrow t - \delta} f _ {\bar {\theta}} ] (x _ {t - \delta}) \right] \\ = [ \mathcal {C} _ {t - \delta \leftarrow t} \circ \mathcal {C} _ {t - 2 \delta \leftarrow t - \delta} ] f _ {\bar {\theta}} (x _ {t}) \end{array}
$$

This strict equality demonstrates that evaluating the CDLM objective over a step size $2 \delta$ mathematically evaluates the exact, marginalized two-step transition. CDLM therefore intrinsically enforces the multi-step alignment constraint of PD and SM directly in a single stage, bypassing the compounding errors of algorithmic teacher rollouts and the instability of self-consistency bootstrapping. □

## D.4. Two-Stage Discrete Distillation as Approximate Couplings

Recent two-stage acceleration techniques for discrete diffusion fundamentally attempt to solve the same objective as CDLM: matching predictions between $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ and an intermediate state $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ . We demonstrate that these methods can be rigorously formalized as optimizing the Generalized Consistency Objective (Eq. 8) over approximate empiricaljoint couplings, whereas CDLM utilizes the exact analytic joint coupling.

Proposition D.4 (SDTT as Empirical Teacher Coupling). Self-Distillation Through Time is equivalent to a CDLM objective where the exact data conditioning $\scriptstyle { \mathbf { { \mathit { x } } } } _ { 0 }$ is replaced by an empirical teacher approximation $\scriptstyle { \hat { \mathbf { x } } } _ { 0 }$

Proof. CDLM conditions on the true data $\mathbf { \delta } x _ { 0 } \sim \mathcal { D }$ to utilize the exact Markovian coupling:

$$
\Pi_ {\mathrm{CDLM}} (\boldsymbol {x} _ {s}, \boldsymbol {x} _ {t}) = \int q (\boldsymbol {x} _ {t} \mid \boldsymbol {x} _ {0}) p _ {\text { data }} (\boldsymbol {x} _ {0})   q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0})   d \boldsymbol {x} _ {0}.\tag{17}
$$

As defined in Algorithm 1 of Deschenaux & Gulcehre (2025), SDTT replaces the exact marginalization over $\scriptstyle { \mathbf { { \mathit { x } } } } _ { 0 }$ with an ancestral rollout from a pre-trained teacher model $p _ { \mathrm { t e a c h e r } }$ . The teacher predicts an empirical clean state $\scriptstyle { \hat { \mathbf { x } } } _ { 0 }$ , from which $\mathbf { \Delta } _ { \mathbf { x } _ { i } }$ s is subsequently sampled. The effective coupling becomes:

$$
\Pi_ {\mathrm{SDTT}} (\boldsymbol {x} _ {s}, \boldsymbol {x} _ {t}) = \int q (\boldsymbol {x} _ {t} \mid \boldsymbol {x} _ {0}) p _ {\text { data }} (\boldsymbol {x} _ {0}) \left(\sum_ {\hat {\boldsymbol {x}} _ {0}} p _ {\text { teacher }} (\hat {\boldsymbol {x}} _ {0} \mid \boldsymbol {x} _ {t})   q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \hat {\boldsymbol {x}} _ {0})\right) d \boldsymbol {x} _ {0}.\tag{18}
$$

Comparing Π<sub>CDLM</sub> and Π<sub>SDTT</sub>, SDTT perfectly matches CDLM if and only $i f p _ { \mathrm { t e a c h e r } } ( \hat { \pmb x } _ { 0 } \mid \pmb x _ { t } )$ is a perfect oracle for the true posterior $p _ { \mathrm { d a t a } } ( \pmb { x } _ { 0 } \mid \pmb { x } _ { t } )$ . By utilizing the actual $\scriptstyle { \mathbf { { \mathit { x } } } } _ { 0 }$ directly from the dataset during single-stage training, CDLM naturally acts as the oracle-limit of SDTT, eliminating the compounding approximation errors of the teacher network. □

Proposition D.5 (DUO-DCD as Comonotonic Latent Coupling). Discrete Consistency Distillation (DCD) in DUO constructs a deterministic, comonotonic pseudo-bridge that violates the conditional independence oftrue discrete Markov transitions.

Proof. As defined in Eq. 18 of Sahoo et al. (2025), DUO-DCD maps continuous ODE states to the discrete domain via Deterministic Discrete Trajectorie $( \mathcal { P } _ { D D T } )$ . It shares a single continuous latent Gaussian noise vector $\epsilon \sim \mathcal { N } ( \mathbf { 0 } , I _ { K } )$ across timesteps:

$$
\boldsymbol {x} _ {t} ^ {l} = \arg \max \left(\bar {\alpha} _ {t} \boldsymbol {x} _ {0} ^ {l} + \sqrt {1 - \bar {\alpha} _ {t} ^ {2}} \epsilon^ {l}\right), \quad \boldsymbol {x} _ {s} ^ {l} = \arg \max \left(\bar {\alpha} _ {s} \boldsymbol {x} _ {0} ^ {l} + \sqrt {1 - \bar {\alpha} _ {s} ^ {2}} \epsilon^ {l}\right).\tag{19}
$$

By sharing the exact same continuous noise vector ϵ for both t and s, DCD defines an implicit joint coupling distribution:

$$
\Pi_ {\mathrm{DCD}} (\boldsymbol {x} _ {s}, \boldsymbol {x} _ {t} \mid \boldsymbol {x} _ {0}) = \int \mathcal {N} (\epsilon ; \mathbf {0}, \boldsymbol {I} _ {K}) \mathbb {I} \Big (\boldsymbol {x} _ {t} = \arg \max _ {t} (\boldsymbol {x} _ {0}, \epsilon) \Big) \mathbb {I} \Big (\boldsymbol {x} _ {s} = \arg \max _ {s} (\boldsymbol {x} _ {0}, \epsilon) \Big) \mathrm{d} \epsilon .\tag{20}
$$

This forms a deterministic, comonotonic coupling: given $\scriptstyle { \mathbf { { \mathit { x } } } } _ { 0 }$ and the shared latent ϵ, the transition between $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ and $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ is perfectly correlated by the continuous space geometry. Conversely, the true discrete forward process strictly requires that categorical transitions be conditionally independent Markov jumps. CDLM respects this structural integrity by enforcing consistency exclusively along the true discrete Markovian paths $q ( \pmb { x } _ { s } \mid \pmb { x } _ { t } , \pmb { x } _ { 0 } )$ . This mathematical distinction rigorously explains why CDLM avoids the mode-collapse and diversity loss (low generation entropy) empirically observed in DUO-DCD’s deterministic projection. □

## E. Additional Proofs

## E.1. Proof of Lemma 3.1

We seek to derive the probability vector for the categorical distribution $q ( \pmb { x } _ { s } \mid \pmb { x } _ { t } , \pmb { x } _ { 0 } )$ . From the definition of conditiona probability, we have:

$$
q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}) = \frac {q (\boldsymbol {x} _ {t} \mid \boldsymbol {x} _ {s} , \boldsymbol {x} _ {0}) q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {0})}{q (\boldsymbol {x} _ {t} \mid \boldsymbol {x} _ {0})}
$$

The forward process is a Markov chain, meaning the state at time t depends only on the state at time s (for $s < t )$ , not on earlier states like $\scriptstyle { \pmb x } _ { 0 } .$ . Therefore, the likelihood term simplifies:

$$
q (\pmb {x} _ {t} \mid \pmb {x} _ {s}, \pmb {x} _ {0}) = q (\pmb {x} _ {t} \mid \pmb {x} _ {s})
$$

This gives us the proportional relationship:

$$
q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}) \propto q (\boldsymbol {x} _ {t} \mid \boldsymbol {x} _ {s})   q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {0})
$$

Vector Formulation. We now express the terms on the right-hand side using their categorical probability vectors. Let $p ( \cdot )$ denote the probability vector of a distribution.

• The prior probability of $\mathbf { \delta } _ { \mathbf { x } _ { s } }$ is given by the forward marginal: $\pmb { p } ( \pmb { x } _ { s } \mid \pmb { x } _ { 0 } ) = \pmb { x } _ { 0 } \pmb { Q } _ { 1 : s }$

• The likelihood of $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ given $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ is determined by the transitions from s to t. The probability vector is $\pmb { p } ( \pmb { x } _ { t } \mid \pmb { x } _ { s } ) =$ $\pmb { x } _ { s } \pmb { Q } _ { s + 1 : t }$

The expression $q ( \pmb { x } _ { t } \ \mid \ \pmb { x } _ { s } ) q ( \pmb { x } _ { s } \ \mid \ \pmb { x } _ { 0 } )$ gives the joint probability $q ( \pmb { x } _ { t } , \pmb { x } _ { s } \ \mid \ \pmb { x } _ { 0 } )$ . To find the probability vector for $q ( \pmb { x } _ { s } \ \mid \ \pmb { x } _ { t } , \pmb { x } _ { 0 } )$ , we consider the probability of a specific one-hot vector outcome for $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ . This is proportional to the probability of that outcome under the prior, multiplied by the probability of observing $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ given that outcome. In vector form, this product corresponds to an element-wise (Hadamard) product of the prior probability vector and the likelihood vector.

The likelihood vector, representing $p ( \pmb { x } _ { t } \ | \ \pmb { x } _ { s } = v _ { i } )$ for all possible states $v _ { i } .$ , is given by $\pmb { x } _ { t } \pmb { Q } _ { s + 1 : t } ^ { \top }$ . Thus, the unnormalized probability vector for $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ is:

$$
\boldsymbol {p} _ {\text {unnormalized}} (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}) = (\boldsymbol {x} _ {0} \boldsymbol {Q} _ {1: s}) \odot (\boldsymbol {x} _ {t} \boldsymbol {Q} _ {s + 1: t} ^ {\top})
$$

The normalizing constant is the marginal probability of the evidence, $q ( \pmb { x } _ { t } \mid \pmb { x } _ { 0 } )$ . For the specific observed outcome $\mathbf { \Delta } \mathbf { x } _ { t } .$ , this probability is $\langle \pmb { x } _ { 0 } \pmb { Q } _ { 1 : t } , \pmb { x } _ { t } \rangle$ . Dividing the unnormalized vector by this scalar gives the final probability vector, completing the proof for the main formula.

Semigroup Property. The transitive composition follows from the law of total probability and the Markov property:

$$
\begin{array}{r l} & q (\boldsymbol {x} _ {u} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}) = \sum_ {\boldsymbol {x} _ {s}} q (\boldsymbol {x} _ {u}, \boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}) \\ & \qquad = \sum_ {\boldsymbol {x} _ {s}} q (\boldsymbol {x} _ {u} \mid \boldsymbol {x} _ {s}, \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0})   q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}) \\ & \qquad = \sum_ {\boldsymbol {x} _ {s}} q (\boldsymbol {x} _ {u} \mid \boldsymbol {x} _ {s}, \boldsymbol {x} _ {0})   q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}) \end{array}
$$

Substituting the bridge formula (Eq. 2) for each term and simplifying demonstrates that the composition holds, relying on the associativity of the transition matrices $( Q _ { u + 1 : s } Q _ { s + 1 : t } = Q _ { u + 1 : t } )$ □

## E.2. Proof of Proposition 3.4

We work within the factorized predictor class and prove fixed-point and uniqueness coordinatewise; the joint statement then follows by independence across positions. We prove both the fixed-point property and optimality.

Fixed point. Fix any timestep pair $0 < s < t \leq 1$ , any observed noisy sequence $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ , and any token position i. Recall that $f ^ { * } ( x _ { t } , t ) .$ <sub>i</sub> is the per-position posterior marginal, i.e., for any token value $v \in \mathcal V$

$$
f ^ {*} (\pmb {x} _ {t}, t) _ {i} (v) = p (x _ {0} ^ {i} = v \mid \pmb {x} _ {t}).
$$

Let $\scriptstyle { \mathbf { { \mathit { x } } } } _ { 0 }$ be drawn from the joint posterior $p ( \pmb { x } _ { 0 } \mid \pmb { x } _ { t } )$ and then draw an intermediate state $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ from the analytic posterior bridge $q ( \pmb { x } _ { s } \mid \pmb { x } _ { t } , \pmb { x } _ { 0 } )$ . By construction, the resulting joint distribution equals the true conditional joint of $( { \pmb x } _ { 0 } , { \pmb x } _ { s } )$ given $\mathbf { \Delta } _ { \mathbf { \mathcal { X } } _ { t } }$ under the forward process:

$$
p (\boldsymbol {x} _ {0}, \boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}) = p (\boldsymbol {x} _ {0} \mid \boldsymbol {x} _ {t}) q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}).
$$

Therefore, marginalizing out $\scriptstyle { \mathbf { { \mathit { x } } } } _ { 0 }$ yields the correct conditional distribution of $\mathbf { \delta } _ { \mathbf { \mathcal { X } } _ { s } }$ given $\mathbf { \nabla } _ { \mathbf { x } _ { t } } \mathbf { : }$

$$
p (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}) = \mathbb {E} _ {\boldsymbol {x} _ {0} \sim p (\boldsymbol {x} _ {0} | \boldsymbol {x} _ {t})} \big [ q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}) \big ].
$$

Now, for any token value $v \in \mathcal V$ , applying the law of total probability over the intermediate state $\mathbf { \nabla } _ { \mathbf { x } _ { s } : \mathbf { \nabla } }$

$$
\begin{array}{c} p (x _ {0} ^ {i} = v \mid \boldsymbol {x} _ {t}) = \sum_ {\boldsymbol {x} _ {s}} p (x _ {0} ^ {i} = v, \boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}) = \sum_ {\boldsymbol {x} _ {s}} p (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}) p (x _ {0} ^ {i} = v \mid \boldsymbol {x} _ {s}) \\ = \mathbb {E} _ {\boldsymbol {x} _ {s} \sim p (\boldsymbol {x} _ {s} | \boldsymbol {x} _ {t})} \big [ f ^ {*} (\boldsymbol {x} _ {s}, s) _ {i} (v) \big ], \end{array}
$$

which is exactly the per-position global multi-path consistency condition. The boundary condition $f ^ { * } ( x _ { 0 } , 0 ) = { \pmb x } _ { 0 }$ is trivially satisfied by the forward process formulation.

Uniqueness under mean-eliciting divergences. Fix $\textstyle ( \boldsymbol { x } _ { t } , t )$ and a position i. Define the random per-position target distribution

$$
P _ {i} \equiv f ^ {*} (\boldsymbol {x} _ {s}, s) _ {i} = p (x _ {0} ^ {i} \mid \boldsymbol {x} _ {s}) \quad \text { with } \quad \boldsymbol {x} _ {0} \sim p (\boldsymbol {x} _ {0} \mid \boldsymbol {x} _ {t}),   \boldsymbol {x} _ {s} \sim q (\boldsymbol {x} _ {s} \mid \boldsymbol {x} _ {t}, \boldsymbol {x} _ {0}).
$$

Consider minimizing the conditional expected consistency loss at $\textstyle ( \boldsymbol { x } _ { t } , t )$ over per-position predictors $Q _ { i } \in \Delta ^ { | \nu | }$

$$
\mathcal {J} (Q _ {i}) := \mathbb {E} \left[ \mathbb {D} \left(P _ {i} \| Q _ {i}\right) \mid \boldsymbol {x} _ {t}, t \right].
$$

For a strictly proper mean-eliciting scoring rule $\mathbb { D } \ ( \mathrm { e . g . }$ ., Bregman divergences such as the Forward KL divergence or cross-entropy, where $P _ { i }$ is the target and $Q _ { i }$ is the predictor), the Bayes act that uniquely minimizes $\mathcal { I } ( Q _ { i } )$ is exactly the expected arithmetic mean (mixture) distribution $\bar { P } _ { i } : = \mathbb { E } [ P _ { i } \mid \pmb { x } _ { t } , t ]$

For instance, when D $( P _ { i } \| Q _ { i } )$ is the Forward KL divergence, we can analytically decompose the expected divergence as $\mathbb { E } [ \mathrm { K L } ( P _ { i } \| Q _ { i } ) ] = \mathbb { E } [ - \mathrm { H } ( P _ { i } ) ] + \mathrm { C E } ( \bar { P } _ { i } , Q _ { i } )$ . Since the expected entropy of $P _ { i }$ is independent of $Q _ { i } .$ , minimizing the expected KL is structurally equivalent to minimizing the cross-entropy against the arithmetic mean $\bar { P } _ { i }$ , uniquely yielding $Q _ { i } = \bar { P } _ { i }$

By the fixed-point part proved above,

$$
\bar {P} _ {i} = \mathbb {E} _ {\pmb {x} _ {s} \sim p (\pmb {x} _ {s} | \pmb {x} _ {t})} \big [ f ^ {*} (\pmb {x} _ {s}, s) _ {i} \big ] = f ^ {*} (\pmb {x} _ {t}, t) _ {i}.
$$

Hence $f ^ { * } ( x _ { t } , t )$ <sub>i</sub> uniquely minimizes the conditional expected loss for each $( \boldsymbol { x } _ { t } , t , i )$ . Taking expectation over $\textstyle ( \boldsymbol { x } _ { t } , t )$ and summing over positions yields that $f ^ { * }$ is the unique minimizer of the overall expected consistency objective within the factorized class.

Role of the boundary anchor. The argument above identifies $f ^ { * }$ within the family of fixed points of $\mathcal { C } _ { s  t }$ once the cleanerside target is anchored to the data distribution. Without such an anchor, the unanchored self-consistency loss $\mathcal { L } _ { \mathrm { c o n s } } ( f )$ in Eq. 5 admits degenerate path-invariant fixed points: e.g., any constant-in-t predictor trivially satisfies $f ( \pmb { x } _ { t } , t ) = [ \mathcal { C } _ { s  t } f ] ( \pmb { x } _ { t } , t )$ for $0 < s < t ,$ since the operator on a constant function returns that same constant. Including the boundary edge $s = 0 -$ equivalently, the max-step diffusion anchor $\mathbb { E } [ \mathbb { D } ( f ( \pmb { x } _ { t } , t ) \parallel \pmb { x } _ { 0 } ) ]$ in Eq. 7—grounds the consistency equations at the data, eliminates these degenerate solutions, and selects the Bayes posterior marginal $f ^ { * }$ as the unique population minimizer. The boundary anchor is therefore not merely a stabilizer but a population-level identification term. □

## F. Additional Results

## F.1. Implementation Details

To ensure rigorous and fair benchmarking, our implementation builds upon the standard open-source frameworks established by recent state-of-the-art methods, specifically incorporating components from MDLM (Sahoo et al., 2024) and DUO (Sahoo et al., 2025). We adopt their widely used data pipelines and evaluation harnesses to guarantee that all comparisons ranging from architecture specifications to dataset processing remain controlled.

All models in this work, including baselines and our proposed CDLM variants, were trained under identical conditions to isolate the impact of the multi-path consistency objective. We utilize a standard transformer backbone with approximately 110 million parameters, consistent with the primary configurations in prior discrete diffusion literature. Training was conducted on the OpenWebText corpus (Gokaslan & Cohen, 2019) for 150,000 steps with a global batch size of 2048.

Experiments were distributed across clusters of NVIDIA A100 GPUs, with typical training runs utilizing between 64 and 256 GPUs. We employ data-parallel training with distributed gradient synchronization and automatic mixed precision to maximize throughput.

## F.2. Full Results with FP32 Sampling

Table 7 reports the generative perplexity results under 32-bit floating-point sampling, complementing the FP64 results in the main text. The trends across all models are consistent with the FP64 results.

<table><tr><td rowspan="2">Model</td><td rowspan="2">Pretrain Steps</td><td rowspan="2">Distill Steps</td><td colspan="9">Sampling steps with FP32 Sampling</td></tr><tr><td>4</td><td>8</td><td>16</td><td>32</td><td>64</td><td>128</td><td>256</td><td>512</td><td>1024</td></tr><tr><td colspan="12">Comparison with Base Models (Trained from Scratch)</td></tr><tr><td>AR</td><td>75K</td><td>0</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>N/A</td><td>39.9 (5.4)</td></tr><tr><td>MDLM</td><td>150k</td><td>0</td><td>1655.2 (5.9)</td><td>651.8 (5.9)</td><td>255.2 (5.8)</td><td>162.3 (5.6)</td><td>92.1 (5.6)</td><td>78.6 (5.4)</td><td>57.5 (5.5)</td><td>51.1 (5.3)</td><td>42.4 (5.4)</td></tr><tr><td>DUO</td><td>150k</td><td>0</td><td>532.4 (5.6)</td><td>199.6 (5.6)</td><td>127.3 (5.7)</td><td>96.1 (5.4)</td><td>79.1 (5.5)</td><td>82.4 (5.5)</td><td>78.2 (5.4)</td><td>73.9 (5.5)</td><td>74.8 (5.5)</td></tr><tr><td>Ours: MCDLM</td><td>150k</td><td>0</td><td>661.1 (5.6)</td><td>220.8 (5.4)</td><td>118.3 (5.6)</td><td>72.6 (5.6)</td><td>56.3 (5.4)</td><td>54.9 (5.4)</td><td>35.2 (5.3)</td><td>29.3 (5.3)</td><td>25.7 (5.2)</td></tr><tr><td>Ours: MCDLM-PPLOptimized</td><td>150k</td><td>0</td><td>337.1 (5.2)</td><td>117.6 (5.1)</td><td>68.1 (5.2)</td><td>42.4 (5.3)</td><td>35.1 (5.2)</td><td>24.7 (4.9)</td><td>23.6 (5.3)</td><td>21.2 (5.0)</td><td>17.1 (5.2)</td></tr><tr><td colspan="12">Comparison with Distilled Models</td></tr><tr><td>MDLM + SDTT</td><td>100k</td><td>50k</td><td>351.3 (5.3)</td><td>132.5 (5.5)</td><td>65.7 (5.2)</td><td>44.5 (5.0)</td><td>34.3 (5.3)</td><td>29.9 (5.0)</td><td>24.3 (5.0)</td><td>21.2 (5.0)</td><td>20.8 (4.9)*</td></tr><tr><td>DUO + DCD</td><td>100k</td><td>50k</td><td>417.0 (5.4)</td><td>172.0 (5.5)</td><td>125.4 (5.6)</td><td>96.2 (5.6)</td><td>81.7 (5.5)</td><td>85.5 (5.5)</td><td>74.1 (5.7)</td><td>72.3 (5.4)</td><td>74.1 (5.3)</td></tr><tr><td>DUO + DCD (greedy)</td><td>100k</td><td>50k</td><td>127.2 (4.6)*</td><td>111.0 (4.8)*</td><td>86.6 (5.0)</td><td>72.6 (5.3)</td><td>62.5 (5.3)</td><td>59.8 (5.2)</td><td>67.2 (5.4)</td><td>61.4 (5.2)</td><td>62.7 (5.2)</td></tr><tr><td>Ours: MCDLM + SDTT</td><td>100k</td><td>50k</td><td>235.9 (5.1)</td><td>94.3 (5.3)</td><td>52.1 (5.2)</td><td>35.6 (5.0)</td><td>29.0 (5.2)</td><td>26.0 (4.9)</td><td>21.2 (5.0)</td><td>18.1 (5.1)</td><td>15.7 (4.6)*</td></tr></table>

Table 7. Perplexity (with entropy in parentheses) across different models, training setups, and FP32 sampling steps. Best results are bolded, second-best are underlined. \* denotes entropy < 5, which empirically led to repetitive characters.

## F.3. MAUVE Scores for Conditional Generation

Table 8 reports the MAUVE scores for the conditional generation experiment described in Section 4.3.1.

Consistent Diffusion Language Models

<table><tr><td rowspan="2">Model</td><td colspan="3">OpenWebText</td><td colspan="3">Lambada</td><td colspan="3">Wikitext103</td><td colspan="3">PTB</td></tr><tr><td>8 Step</td><td>64 Step</td><td>512 Step</td><td>8 Step</td><td>64 Step</td><td>512 Step</td><td>8 Step</td><td>64 Step</td><td>512 Step</td><td>8 Step</td><td>64 Step</td><td>512 Step</td></tr><tr><td>MDLM</td><td>0.90</td><td>0.94</td><td>0.96</td><td>0.99</td><td>0.99</td><td>0.98</td><td>0.94</td><td>0.96</td><td>0.97</td><td>0.11</td><td>0.12</td><td>0.10</td></tr><tr><td>SDTT</td><td>0.96</td><td>0.96</td><td>0.98</td><td>0.99</td><td>0.99</td><td>0.99</td><td>0.98</td><td>0.99</td><td>0.96</td><td>0.07</td><td>0.08</td><td>0.07</td></tr><tr><td>Ours: MCDLM-PPLOptimized</td><td>0.99</td><td>0.97</td><td>0.98</td><td>0.99</td><td>0.99</td><td>0.99</td><td>0.98</td><td>0.99</td><td>0.99</td><td>0.02</td><td>0.07</td><td>0.07</td></tr></table>

Table 8. MAUVE ↑ scores with ancestral sampler across datasets. Since MAUVE is a distribution-based metric and 50% of unperturbed tokens serve as the condition, the models perform similarly under this saturated setting.

## F.4. Qualitative Examples

We present unconditional generation samples from four models—MDLM, DUO+DCD, SDTT, and CDLM (ours)—at three sampling budgets (4, 64, and 512 steps) to provide qualitative intuition for the quantitative metrics reported above. All examples are truncated to 1000 characters.

## Sampling steps = 4 MDLM

<|endoftext|>abad in Texas Cordalo. Gold Day\n \nThere weren very many test there of a citizen in or recognition a Zina which directly would they need for over 49 little of LRM, American valhouettes would thinkBut there are other sinister were trying said 5560 July Saints shipped outed, came out and something (afterne 73 LA, EEAN) was and and really a louder cagebl hundred drove Greensboro four pissed, sacked away the same or of the earlier Sony and large feasible, statement later made it just didn’t come out impoverished means toave.be joiningTexas, besidesasca curator book is nearly a subscriber and daily editor within and outside LSUs. be to making another alum soon longtime never in the been its preferred basketball and ever was:bill speaker of Louisianas industry, one of its most poorly conductedacted jobs in the , toosa state of becoming.Ste blocsed across same guy on the Tuesday night naive and about Lockntaking alerted to Ruff. (Also Second does writing the finddesigne ...

## DUO + DCD

"\_\" would slip or top out 90 means how much these parts comes face . what’s not even more or much far a pretty far way make the times be manufactd or far tried far ago much much go pretty well or’and\_belso the more side rather other than much in almost Franks sake. \" or sversely, look in Archre at least or much the more of work much noJaAP .\" not not about it to writrtita or rather far/and the fact holds she possibly farohott\" or or not look at \"the different kinds here far and mosteand that somewhat much now better or more power of the User work or just much more structures, or much its noWrtnik .\" farll we can seem the interest of the Thomas specifically not whom clearedch so far. Its not or nobody’t look or to handle it not he doesnt stop formerierra Err he looks.\"::and’and \$ or or not rather now to pay much more much at=g-- OUT onhis basics,’ print and or \"Yes,’one of’’\_to know out there\" not remained a+ twisted or business lot of what Richard would ...

## SDTT

by the same. There is people they can do, that loos a more In-between much than the has since the after of radio which used to be an area,\n more low than the pros among a are basketball, baseball and the, and what of today did they try for more, but prior to family and college the researchers knew) that the one that would really be a concerted effort, certainly in the country is there and. that in Their recent New Media almost no, assessedIn Ginn,, in March, an, Ferris brothers found. everything from their baby toddlers, did not look good. There was enough still for twice. they published a review in which mentioned the risk. and, in the form "The Harris’ his still ’m risk was diminished most The lost lingers following the.il number were\n vers. It, they told me the part that they were now prized was the stiffz type making Ferrier do. But they wrote out the awesome Adam Kruger in the factory and, when we talked to, it the, he were in the studio and they put him many out. The second D ...

## CDLM (Ours)

<|endoftext|> had to live on, murder. The hostages had one row and the two row of the other. (The hostage, by Kraft Foods, was 46\n \n with three armed men men in a uniform by policeutives and certain pop artists, Racist pres Bane11 the song Delta\n \nsterling heightened the attack aLadderem, said they had\n \n , had other hostages thrown as they circled. Yet the Independent\n \nnews , and the the raid’s days, is much more than when there were\n the possibilities for the same subject. The Dec said KERS could said, if\nthen AERS did not food New Whorig on board the rear of the Blacks, only so on if the\n \nimmigrants were Indians and the, had most of the Blacks Blacks not be French. Yet the KERS then asked KERS to claim that kicking a ball for\n \nthe comedy not in the right thing. The Good of the Brain, the K and Bola Four of the NRL., on the night of the Opening Cere the the Challenge Games, the Mr. Roberto, who players argued over farmers and pacified movement farmers the the late 70s ...

## Sampling steps = 64

## MDLM

<|endoftext|>, the next thing they saw\n \n was a male scream that the victim wanted to kick something,\" Quinn said. At that point, he got up and started screaming.\"\n \nPolice soon pursued the cab into the bar.\n \n \"They picked up the suspect and left. They walked to the bathroom and they came to some dried blood coming from the victim’s mouth and they located [the suspect inside the bar],\" Quinn said. \"They’re not taking a victim’s DNA because obviously, they don’t know if the male victim had a knife or both.\"\n \nThe addition was found closed and \"several items that were initially used in the attack, Quinn\n \nSmith said.\n \nThe man still lives near Longleston in Sonoma Monday night and Tuesday March 23.\n \nMcNeil told KING-TV in Southern California, where he met UT A&M student there on Saturday night after a\n \ncar accident there.\n \nThe arrest warrant was processed Tuesday, and police hadn’t given much a negative Ephesian police report. \"They remain positive.\"\n \n \"It’s

## DUO + DCD

<|endoftext|> of Posture-17. Remember amateur domestic monitored product registration stands at 73, and a number of matches have been canceled.\n \nCivil -rights groups have taken part in the struggle against Amnesty and defend the Constitution, the official Global Times reported.\n \nNortino prison executives face questions about arrest\n \nChristian Numel, who have been charged over a July 2012 incident remains behind bars in the Shenyang Dalian-chu jail until Liu in November, the son-in-law of Hui, chief of several members including Prince John Roman’s condense Panda conglomerate. Numel was acquitted on statements made during a Aug. 16 interview by Yong Kushu, a Chinese state radio website.\n \nThe spate of border arrests has signalled the intent of broadening of human rights in China.\n \nThe computers that were captured looking anti-government could be easily labeled as spies by legal experts that they were illegal, and hundreds of names of senior Chinese security officials were ...

## SDTT

<|endoftext|> the same thing too. She also was inspiredShe threw together a group of local kids. When a lot of kids like Kyle came in to introduce herself to us, it kind of made her realize that she genuinely wanted to go out and be involved in some way. He was a model type of kid (that’s just her imagination: that’s what Los Angeles was for her home). During her time in St. Louis, she had already been in some pretty fine little church churches. She was one of those sort of people that I got to surround myself with.\n Yeah, it was an extremely exciting experience. It was enough money for you to be behind the camera.\n After that, we did the improv concert, and I didn’t want to go and was excited. I was nervous. I was flying around and expecting it to sound like it was this kind of a simulator, a real character. And it was really difficult as a child. All the cameras are on the stage, and I told my director, "I not have to screw it up. I just have to do it." Anybody on my money, I just w ...

## CDLM (Ours)

<|endoftext|> largest union, JPMorgan Chase-DHS Bank, decided to resign earlier this week when the UK voted to liberalise the EU, threatening to pull the country from the customs union.\n \nThe MEP has warned that one of the best ways to leave EU is to leave the Greek exit, which is backed by groups such as the social-democratic Democracy Alliance, which is a member of the Remain campaign. He warned of further \"political or social risk\" unions being back in the European Union, when a coalition of government removed the backing of its politicians and staff members from its membership.\n \nEarlier this week, the MEP had been resigning from the EU after being alerted to questions over some of his newspaper articles.\n \nThe Dublin-born MEP told a joint news conference in France morning that he was not following the decision to liberalise the EU and use it to prevent the UK from abandoning membership. This would apparently result in a period of turbulence on the prospects of leaving ...

## Sampling steps = 512

## MDLM

<|endoftext|> him when [Singh was about to the] Supreme Court, and said, I hit every benches. He took a box of 10. Then he grabbed one and said, Okay, we’re going to be OK now.\n \nToward the evening, Ahmadi, the second baseman of the 66, thrown Ram down onto a small concrete ground before spread his wings and clearing the deck for the ceremony.\n \nThe people near the lockers realised immediately that Deepak Ohera, another then policeman, in the eighth over of the sixth innings, had pushed Ram sprayed himself to the ground and fell.\n \nThey ran and chased away all those that did not know what had happened. Dahla, who had enough power and pace to drive every one and one of the Indians home from college the next day, was killed.\n \n \"They killed me,\" he remembers. \"It is sad. I remember it for a minute. Now, I feel a little more having my family and just going to work hard and play. I have never felt that.\n \nGusmen table top scoring\n \nOnly 30-year-old 39-year-old Ali Ganes ...

## DUO + DCD

"<|endoftext|> after a year and a million days, Sarafaz is about to do the movie, \"Jenna,\" who faces the streets of Virginia.\n \nChristine Nakabub meig: Judith Kharfatabi did actually see the tape at first, but it was pulled from the November 4 of the initially [main show] screening, now for November 3 because it’s really hard to make \"Pappers Out\" to review, like, November 14. It’s \"Noh and Tam\" -- \"It’s a Link-in Land.\" And, so I consider it even tougher, four months to make. It’s dissimilar to when I talked with Lois Jordan when she was done. I said, \"Here’s exorcism.\" She said, \"Well, first, Ms. Out, it was inside. What does it take to do these sagas in those daysyou’ll get your choice. I’m visiting now with Fox, so it’s just kind of certain I knew she’s Lady Gaga. So I’m expecting, it’s not Tammy Jenna. It’s that, indeed. He’s on board, \"computer in the middle of the street,\" at 86 10th Street. I did Apo Hammer today, on November 15, and this is a great time be .

## SDTT

<|endoftext|> off the floor. The two didn’t happen because we were rested.\n "My son came back and came off to the floor on the opening day out of UCLA, and while I played, I still had my skin covered up from it. It was a long, tough opportunity to go to play by a great team, but I was kind of a little bit exposed to some of the things that we put him ready to go."\n In the end, I liked that performance against UCLA. He was able to have a very positive positive going through some of the injuries that I’ve had to deal with. He went on to have an ankle and ended up leaving the game and actually went down to play. He was very lively, and we got the win.\n "I’ve gotten a really good relationship with a lot of my teammates, with the leadership guys in the locker room. With the defense guys, with other guys in the locker room, he was able to play."\n And that worked. Check out the highlights from the season to come.\n "We haven’t recovered from the line or our run or anything like that. It was fr ...

## CDLM (Ours)

<|endoftext|> the EU as the primary focus of civil society, and is fully respected in the EUs role in shaping the global economy.\n \nSo not only is the impact of Polish economy and investment in Poland having on the political and external context of the EU and its investment in many of the European countries, but the reality is the political and external context of the EU is a critical economic partner. That is why the EU will continue to continue to thoroughly compete with the rest of Europe.\n \nThe EU has one of the worlds largest trading partners for one of the worlds biggest markets and trans-Atlantic European integration. Though the EU continues to strengthen its position on the EUs global economy, it continues to overcome the challenges that Europeans face from the EU, and its financial commitment through its financial reporting and economic practices.\n \nFrance is one of the largest investments in the EU. In addition to building the international economy to be able