# Fine-tuning-Free Difusion Model with Adaptive

# Constraint Guidance for Inorganic Crystal

# Structure Generation

Auguste de Lambilly,†<sup>,</sup>‡ Vladimir Baturin,† David Portehault,¶ Guillaume

Lambard,∗<sup>,</sup>§<sup>,</sup>† Nataliya Sokolovska,∥ Florence d’Alche-Buc,‡ and Jean-Claude

Crivello∗<sup>,</sup>†

CNRS-Saint-Gobain-NIMS, IRL 3629, Laboratory for Innovative Key Materials and

Structures (LINK), 1-1 Namiki, 305-0044 Tsukuba, Japan

LTCI, T´el´ecom Paris, Institut Polytechnique de Paris, France

Laboratoire de Chimie de la Mati\`ere Condens´ee de Paris (LCMCP), Sorbonne Universit´e,

CNRS, 4 place Jussieu, F-75005 Paris, France

Data-driven Materials Design Group, Center for Basic Research on Materials , National

Institute for Materials Science, Ibaraki, Tsukuba, Namiki 1-1, 305-0044 Japan

Laboratory of Computational, Quantitative, and Synthetic Biology (CQSB), Sorbonne

Universit´e, CNRS, 4 place Jussieu, F-75005 Paris, France

E-mail: LAMBARD.Guillaume@nims.go.jp; jean-claude.crivello@cnrs.fr

Auguste de Lambilly and Vladimir Baturin contributed equally to this work.

## Abstract

Generative difusion models have emerged as powerful tools for the discovery of inorganic crystal structures, yet steering their sampling process toward user-defined physical and chemical objectives remains challenging.

We present a computational framework that integrates adaptive constraint guidance into a pre-trained crystal difusion model, enabling the generation of candidate structures that satisfy targeted structural and chemical requirements without model retraining. The approach incorporates diferentiable constraint functions directly during sampling, providing an interpretable mechanism for expert-driven exploration of the crystal structure space. To assess the reliability of generated candidates, we introduce a multi-stage validation workflow combining descriptor-based analysis, duplicate removal, comparison with reference crystal databases, graph neural network energy prediction, and thermodynamic stability evaluation through convex-hull analysis.

The framework is applied to several classes of inorganic compounds and to constraints involving atomic volume, local coordination environments, and near-neighbor structural motifs. Results demonstrate that adaptive guidance efectively redirects the sampling distribution toward structures exhibiting the desired characteristics while preserving chemical plausibility. Subsequent validation reveals which generated candidates remain viable after energetic and thermodynamic screening. The proposed methodology provides a practical and transparent strategy for incorporating expert knowledge into crystal generative models and establishes a general computational framework for constrained materials discovery.

Keywords: Generative AI, Inorganic chemistry, crystal structure, difusion models, constraint guidance

## 1 Introduction

Identifying and employing new functional materials has become critical to address pressing environmental (abundance, sustainability) and geopolitical challenges. <sup>1</sup> The discovery of new inorganic solids relies on both empirical and computational approaches. Empirical methods, which combine chemical design rules with trial-and-error experiments, remain timeand resource-intensive. In contrast, computational methods—particularly first-principles approaches such as density functional theory (DFT)—have enabled a deeper understanding of matter and, in some cases, prediction of atomic-scale ordering, albeit at high computational cost.<sup>2</sup>

During the past decade, data-driven science and machine learning (ML) have emerged as powerful paradigms to accelerate materials discovery, especially by guiding experiments.<sup>3–6</sup> Generative models, including Generative Adversarial Networks (GANs) <sup>7,8</sup> and more recently difusion models,<sup>9,10</sup> have enabled the direct generation of novel structures rather than the screening of large candidate spaces. <sup>11</sup> In parallel, Physics-Informed Neural Networks (PINNs) incorporate physical laws into the learning process, ensuring consistency with fundamental principles.<sup>12</sup> Meanwhile, Graph Neural Networks (GNNs) and Machine Learning Interatomic Potentials (MLIP) have become standard tools for eficient and accurate property prediction, leveraging the relational structure of crystalline materials without requiring expensive DFT calculations.<sup>13</sup>

Despite these promising approaches, a critical gap has emerged: at the moment, data alone cannot replace domain expertise and critical thinking in materials science. This became evident with large-scale models developed by leading technology companies <sup>14,15</sup> announcing impressive claims, such as Google DeepMind’s GNoME predicting 2.2 million new crystal structures.<sup>16</sup> More precise analyzes revealed fundamental flaws: many predicted structures were merely combinatorial constructs of already known compounds, without proper experimental verification.<sup>17</sup> Subsequent analyzes also raised concerns about the claims of 41 new inorganic compounds reported by the autonomous laboratory for the accelerated synthesis of novel materials (A-Lab), as several structures were found to be mischaracterized or already known in the literature. <sup>18,19</sup> These issues highlight that numerical predictions, without chemical intuition and physical validation, can lead to physically implausible or trivial ”discoveries”.

The purpose of this paper is to integrate critical human guidance grounded in chemistry into difusion models, building on our prior work on difusion-based models<sup>11</sup> and on stateof-the-art generative model MatterGen. <sup>20</sup> By introducing an additional module of chemical constraints (such as minimum interatomic distances or local chemical environments), we allow chemists, leveraging their physical intuition, to generate novel, functional crystallographic structures that (i) satisfy a pre-defined set of constraints and (ii) are (meta)stable, meaning their energy lies below a pre-defined threshold above the convex hull. Rather than generating millions of unverified candidates, our approach emphasizes quality over quantity, ensuring that the generated structures respect fundamental chemical principles and domainspecific knowledge from the outset. We focus on constraints whose satisfiability can be estimated through diferentiable functions, such as neural networks. Adding new constraints should then be straightforward and should not require additional fine-tuning.

To this end, our approach relies on a foundation model: an unconstrained generative model for inorganic materials that has been pre-trained to generate stable and diverse crystal structures across the periodic table. Here, we employ MatterGen, <sup>20</sup> a robust difusion-based model for inorganic materials. MatterGen has been pre-trained to generate stable structures by focusing on compounds within 0.10 eV/atom of the convex hull, ensuring diversity in crystal structures and supporting flexible property conditioning. While MatterGen currently handles unit cells with up to 20 atoms only, this limitation is outweighed in our setting by its optimization and demonstrated performance, making it a strong backbone for our approach.

At sampling time, we introduce a training-free guidance mechanism, <sup>21</sup> compatible with any of-the-shelf guidance function based on the Universal Guidance for Difusion Models.<sup>22</sup> This mechanism enforces user-defined physical and chemical constraints, as detailed in Section 2. Building on this foundation, Section 3 presents our fine-tuning-free generative framework for materials, demonstrated through case studies of inorganic crystal structures generated under user-defined geometrical constraints such as interatomic distances and coordination numbers. These constraints are expressed and evaluated through the analysis of their statistical distributions and energy profiles, leveraging GNN-MLIPs such as GRACE<sup>23</sup> as high-performing energy estimators. Our MatterGen-based guidance implementation is available at https://github.com/link-lab3629/scout-matter

## 2 Fine-tuning-free guidance in difusion models

## 2.1 Context of the score-based methods

Generative models can exploit an iterative denoising process (as in difusion models), a latent-variable formulation trained via variational inference (as in variational autoencoders), or an explicit likelihood-based construction, such as normalizing flows and autoregressive models.<sup>24</sup> In this work, we use a difusion model that demonstrated impressive performance in the generation of crystal structures, based on the MatterGen model.<sup>20</sup>

The unit cell is defined by a triplet (X, A, L), where X denotes the fractional atomic coordinates, A the atomic species, and L the lattice basis (see SI 1 for details). We describe below the difusion process used in the model. If not explicitly stated otherwise, we use the notation $z _ { t }$ for the sample z drawn from the distribution at time t.

Using the representation of a crystal structure described in SI 1, a difusion model for compound generation is an algorithm that is trained to recover the observations in the backward process by denoising samples corrupted in the forward procedure. The forward process – denoted by $q \mathrm { ~ - ~ }$ is defined by $z _ { t } | z _ { t - 1 } \sim \mathcal { N } ( a _ { t } z _ { t - 1 } , b _ { t } ^ { 2 } \mathbf { I } )$ , where $a _ { t }$ scales the mean of the transition $z _ { t } | z _ { t - 1 }$ , while $b _ { t }$ controls the noise variance, jointly governing the gradual noising process in the forward difusion, and I is identity. The specific features of the forward noising process are described in SI 2.1. We assume that $z _ { t } | z _ { 0 } \sim \mathcal { N } ( \alpha _ { t } z _ { 0 } ; \sigma _ { t } ^ { 2 } \mathbf { I } )$ , the complete proof can be found in SI 2.2. The relationship between b and $\sigma ^ { 2 }$ is also detailed in the supplementary material.

![](images/f9cafa5671de20dd4d775da0824c8c61fa4d7265d4b965c0db22e930727cdbc7.jpg)  
Figure 1: Difusion model for material generation based on two processes: training and sampling. The green arrow represents parameters θ estimated in the training. The guidance step is shown in red, with condition C.

We work in the context of score-based difusion models. The score of the difusion model used to generate samples is defined as

$$
s _ {\theta} (z _ {t}) \approx \nabla_ {z _ {t}} \log q (z _ {t}),
$$

where $\theta$ are parameters learned during training. This score is directly involved in the denoising process:

$$
z _ {t - 1} | z _ {t} \sim \mathcal {N} \left(\frac {z _ {t} + b _ {t} ^ {2} s _ {\theta} (z _ {t})}{a _ {t}}, \frac {\sigma_ {t - 1} ^ {2}}{\sigma_ {t} ^ {2}} b _ {t} ^ {2}\right).\tag{1}
$$

Figure 1 summarizes the difusion process adapted to crystal structure generation. The green arrow represents parameter learning of the model. The model relies on the assumption that an observation cannot be distinguished from a Gaussian noise after T noising steps. Once the model (the score) is trained, the generative process starts from a Gaussian noise and successively denoises a sample for a pre-defined number of timesteps.

## 2.2 Guidance in difusion models

The primary objective of generative models in materials science has traditionally been the generation of stable materials. However, in practice, researchers are often interested in specific materials that have to satisfy some well-defined properties and be experimentally reachable, even if they do not correspond to the most stable structures. For example, the synthesis of functional materials often involves strict constraints: the coordination number of metal centers can dictate optical properties, interatomic distances must be finely tuned to enable some catalytic mechanisms or provide mechanical properties, and the band gap must be adjusted to meet the requirements of optoelectronic applications. Incorporating mechanisms to control the generation process within such constraints is, therefore, essential to make these models more suitable to address desired properties. In the present work, we use guidance for this purpose.

Guidance methods for difusion models <sup>21,22,25</sup> aim to modify the reverse difusion process so that a certain property C is satisfied at sampling time. From a Bayesian point of view, the score function is modified to incorporate the condition C, yielding:

$$
\nabla_ {z _ {t}} \log q (z _ {t}, C) = \nabla_ {z _ {t}} \log q (z _ {t}) + \nabla_ {z _ {t}} \log q (C | z _ {t}).
$$

The score is approximated by the score network $\nabla _ { z _ { t } }$ log $q ( z _ { t } )$ , and an estimate of $\nabla _ { z _ { t } }$ log $q ( C | z _ { t } )$ must be approximated. Some details on guidance for difusion models and methods to compute the approximation are provided in SI 3.

## 2.2.1 Universal Guidance

MatterGen uses classifier-free guidance (CFG) trained on a set of selected stable compounds. The CFG allows to guide the backward difusion process toward a desired result, such as a stable structure, without requiring an additional classifier layer (more details in SI 3.2). The main issue with the CFG is that one needs to retrain the model for each specific new set of conditions. Otherwise, the model is out-of-distribution, and can yield irrelevant results, especially if the conditions are far from those used for training. To overcome this issue, the Universal Guidance method<sup>22</sup> (details provided in SI 2) uses an of-the-shelf loss function as guidance for difusion. We consider the following formulation:

$$
\nabla_ {z _ {t}} \log q (C | z _ {t}) \approx - \nabla_ {z _ {t}} \ell (C, f (z _ {t})).
$$

Indeed, the negative log-likelihood is a measure of the model’s performance widely used in machine learning. We use here the cross-entropy loss ℓ that measures how strongly the condition C is violated by $z _ { t } ;$ f is an objective function that evaluates a specific property of $z _ { t }$ and compares it to condition C. However, estimating the property is challenging for noisy samples, especially if $f$ is a black-box machine learning model trained on clean samples only. The Universal Guidance method replaces $z _ { t }$ by $\hat { z } _ { 0 \mid t }$ , the estimate of $z _ { 0 }$ at timestep t, which is the predicted final sample:

$$
\nabla_ {z _ {t}} \log q (C | z _ {t}) \approx - \nabla_ {z _ {t}} \ell (C, f (\hat {z} _ {0 | t})).
$$

We recall that $\sigma _ { 0 } = 0 \colon \hat { z } _ { 0 \mid t } = \frac { z _ { t } + \sigma _ { t } ^ { 2 } s _ { \theta } ( z _ { t } , t ) } { \alpha _ { t } }$ . This gives us the Forward Universal Guidance update:

$$
\hat {s} _ {\theta} (z _ {t}, t) = s _ {\theta} (z _ {t}, t) - \nabla_ {z _ {t}} \ell \left(C, f \left(\frac {z _ {t} + \sigma_ {t} ^ {2} s _ {\theta} (z _ {t} , t)}{\alpha_ {t}}\right)\right).\tag{2}
$$

Here, $f$ is a user-defined diferentiable function that encodes task-specific properties of the material system, such as the volume per atom, atom coordination number, bond distance, or other relevant structural or chemical descriptors. This diferentiability ensures that the gradient $\nabla _ { z _ { t } } \ell$ in the guidance update can be computed efectively. However, as detailed in,<sup>22</sup> the Forward Universal Guidance alone does not give reasonable empirical results. Therefore, the Backward Universal Guidance was introduced, in order to strengthen the constraint:

$$
\hat {s} _ {\theta} (z _ {t}, t) = s _ {\theta} (z _ {t}, t) - \frac {\alpha_ {t}}{\sigma_ {t} ^ {2}} \nabla_ {z _ {0}} \ell \left(C, f \left(\hat {z} _ {0 | t}\right)\right).\tag{3}
$$

Eq. (3) is similar to the training-free guidance. <sup>21</sup> We optimize an arbitrary small perturbation $\Delta$ on the material that best enforces C:

$$
\begin{array}{r} \Delta z _ {0} = \arg \min _ {\Delta} \ell (C, f (\hat {z} _ {0 | t} + \Delta)) \\ \hat {z} _ {0 | t} + \Delta z _ {0} = \frac {z _ {t} + \sigma_ {t} ^ {2} (s _ {\theta} (z _ {t} , t) + \frac {\alpha_ {t}}{\sigma_ {t} ^ {2}} \Delta z _ {0})}{\alpha_ {t}}. \end{array}
$$

In this perspective, one step of Backward Universal Guidance, shown as eq. (3) is equivalent to performing one step of gradient descent with a constant step size equal to 1 in the above mentioned optimization problem (starting from $\Delta = 0 )$ .

Although in the original version of the classifier-free guidance, <sup>22</sup> only the Variance Preserving (VP) case was considered, here we would like to take the best from two worlds and integrate both, VP and Variance Exploding (VE), so that we consider the general case.

Finally, the last ingredient of the Universal Guidance framework is the self-recurrence loop. This loop consists of re-noising the sample according to the forward corruption process right after the denoising step. This is repeated k times. The final estimation of $z _ { t - 1 }$ is then chosen to continue the difusion process. This allows a better exploration of the manifold of noisy samples at time t. All these elements result in the Universal Guidance algorithm drafted as Algorithm 1, which is based on the approaches introduced in<sup>21</sup> and.<sup>22</sup> The coeficients $g _ { s } , k _ { s }$ in Algorithm 1 are guidance strengths that allow for more flexibility in the guidance. Their utility is detailed in Section 2.2.2.

We derive a more formal analysis of the approach, beyond the analysis originally performed by.<sup>22</sup> By defining $( z _ { t } ^ { i } ) _ { i = 0 } ^ { k }$ and $( z _ { t - 1 } ^ { i } ) _ { i = 0 } ^ { k }$ and by using both forward and backward difusion processes, we update equations as follows:

```txt
Algorithm 1: Universal Guidance

Input:
    N : number of denoising steps    n_r : number of self-recurrence steps
    n_b : number of backward guidance steps    s_θ : score network
    a, b : parameters of the diffusion process    f : guidance function
    ℓ : loss function    C : condition for the guidance

for i = N to 1 do
    z_i' ← z_i

    Self-recurrence loop
    for j = 1 to n_r do
    s ← s_θ(z_i', t_i)
    z_0|i ← \frac{z_i' + \sigma_{t_i}^2s}{\alpha_{t_i}}
    s ← s - g_s(t_i) · ∇_{z_i'}ℓ(C, f(z_0|i))    // forward guidance

    Gradient descent loop
    for k = 1 to n_b do
    z_0|i ← \frac{z_i' + \sigma_{t_i}^2s}{\alpha_{t_i}}
    s ← s - k_s(t_i) · \frac{\alpha_{t_i}}{\sigma_{t_i}^2}\nabla_{z_0|i}\ell(C, f(z_0|i))    // backward guidance

    z_{i-1} ~ N\left(\frac{z_i' + b_{t_i}^2s}{a_{t_i}}, \frac{\sigma_{t_{i-1}}^2}{\sigma_{t_i}^2}b_{t_i}^2\right)    // sampling
    z_i' ~ N(a_{t_i}z_{i-1}, b_{t_i}^2)    // forward corruption

return z_0
```

$$
\begin{array}{l} {z _ {t - 1} ^ {i} = \frac {1}{a _ {t}} \left(z _ {t} ^ {i} + b _ {t} ^ {2} s _ {\theta} (z _ {t} ^ {i})\right) + \frac {\sigma_ {t - 1}}{\sigma_ {t}} b _ {t} \cdot \varepsilon_ {t} ^ {i}} \\ {z _ {t} ^ {i + 1} = a _ {t} \cdot z _ {t - 1} ^ {i} + b _ {t} \cdot \epsilon_ {t} ^ {i + 1}} \end{array}
$$

where the noises $\epsilon _ { t } ^ { i } , \varepsilon _ { t } ^ { i } \sim \mathcal { N } ( 0 , I )$ are mutually independent. Overall, the new reverse update takes the following form:

$$
z _ {t - 1} ^ {k} = \frac {1}{a _ {t}} \left(z _ {t} ^ {i} + b _ {t} ^ {2} \sum_ {i = 0} ^ {k} s _ {\theta} (z _ {t} ^ {i})\right) + \frac {\sigma_ {t - 1}}{\sigma_ {t}} b _ {t} \sum_ {i = 0} ^ {k} \varepsilon_ {t} ^ {i} + \frac {b _ {t}}{a _ {t}} \sum_ {i = 1} ^ {k} \epsilon_ {t} ^ {i}.
$$

Therefore, by renaming $\sum _ { i = 0 } ^ { k } { \varepsilon _ { t } ^ { i } } = \sqrt { k + 1 } \cdot \tilde { \varepsilon } _ { t }$ and $\sum _ { i = 1 } ^ { k } \epsilon _ { t } ^ { i } = \sqrt { k } \cdot \tilde { \epsilon } _ { t }$ , these updates can be rewritten:

$$
z _ {t - 1} ^ {k} = \frac {1}{a _ {t}} \left(z _ {t} ^ {0} + \left(\sqrt {k + 1} b _ {t}\right) ^ {2} \frac {1}{k + 1} \sum_ {i = 0} ^ {k} s _ {\theta} (z _ {t} ^ {i})\right) + \frac {\sigma_ {t - 1}}{\sigma_ {t}} \left(\sqrt {k + 1} b _ {t}\right) \tilde {\varepsilon} _ {t} + \frac {1}{a _ {t}} \sqrt {\frac {k}{k + 1}} \left(\sqrt {k + 1} b _ {t}\right) \tilde {\epsilon} _ {t}.
$$

This formulation highlights that if k increases, $\frac { 1 } { k + 1 } \sum _ { i = 0 } ^ { k } s _ { \theta } ( z _ { t } ^ { i } )$ gets closer to the average score in the neighborhood of the noisy sample $z _ { t }$ , while the variance, becoming proportional to $\left( { \sqrt { k + 1 } } \cdot b _ { t } \right)$ , increases. Therefore, a trade-of between eficient average score approximation and small variance is needed.

## 2.2.2 Guidance strength

The guidance strength coeficients $g _ { s } , k _ { s }$ are used to control precisely the strength of the guidance during the difusion process. Overall, three diferent cases are possible: (i) increasing functions, (ii) decreasing functions, (iii) constant functions. For example, in case where the estimator $\hat { z } _ { 0 \mid t }$ is quite noisy in the first steps, we can fix $g _ { s } ( t ) = k _ { s } ( t ) = 0$ for $t / T > 0 . 9$ As explained in,<sup>21</sup> each of these cases is adapted to specific conditions. To reduce the computational complexity, it is also possible to guide only at certain timesteps, for example:

$g _ { s } ( t ) = k _ { s } ( t ) = 0 \mathrm { ~ i f ~ } t \neq 0 \mathrm { ~ } [ M ]$ where M is the desired periodicity of the guidance. This decreases the guidance strength but improves the running time of the algorithm by reducing the number of operations, thereby accelerating the overall generation.

## 2.2.3 Gradient normalization

We faced a numerical issue when using of-the-shelf loss functions: the gradient of the guidance function and its derivative were not of the same order as the score. This can lead to misguidance, as in classical gradient descent. To address this, especially with potentially new losses added afterward without control over their units, we implemented a slight modification of the guidance score updates by normalizing the gradient. Our method is inspired by the normalized gradient descent method as explained in: <sup>26</sup>

$$
g _ {s} (t) = \frac {\gamma_ {t}}{\| \nabla \ell (C , z _ {t}) \|}; k _ {s} (t) = \frac {\kappa_ {t}}{\| \nabla \ell (C , z _ {t}) \|}
$$

In this modification, the coeficients $\gamma _ { t } , \kappa _ { t }$ play a central role: they control the guidance strength. Usually they are kept constant, but it is possible to vary them to obtain broader control over the sampling process. More generally, Spider- $\mathrm { . S F O ^ { 2 7 } }$ adds an upper bound for the coeficient:

$$
g _ {s} (t) = \min \left(\frac {\gamma_ {t}}{\| \nabla \ell (C , z _ {t}) \|}, \eta_ {t}\right)
$$

All these choices are made to simplify the theoretical smoothness condition needed for the loss function. However, we use constant values for $\gamma _ { t } , \kappa _ { t }$ and select them empirically, since the above mentioned conditions are dificult to guarantee. Finding theoretical guarantees would require an additional study.

## 2.3 Fine-tuning-free guidance for score-based stochastic diferential equations generative models

In this last methodological part, we present the algorithm that we designed for our finetuning-free guided generative model for material generation, Algorithm 2. The difusion model used by MatterGen is a stochastic diferential equations (SDE) difusion model. Overall, the SDE allows for more flexibility in the difusion process, since the time is continuous rather than discrete. It leverages a stochastic diferential equation score-based model to transform the discrete equation into a continuous process following. <sup>28</sup> Details about the induced change in the equations are available in SI 2.2.1. Predictor-corrector sampling (detailed in SI 2.3) is considered as a pure sampling method to be directly applied inside the universal guidance framework. The predictor used here is the standard sampling method for $z _ { t - 1 }$ knowing $z _ { t } .$ . We use Algorithm 2 for our numerical experiments described in the following section.

```txt
Algorithm 2: Universal Guidance: Predictor-Corrector

Input:
    N : number of denoising steps    n_r : number of self-recurrence steps
    n_b : number of backward guidance steps    s_θ : score network
    a, b : parameters of the diffusion process    f : guidance function
    ℓ : loss function    C : condition for the guidance

z_N ~ q_T
for i = N to 1 do
    z_i' ← z_i

    Self-recurrence loop
    for _ = 1 to n_r do
    s ← s_θ(z_i', t_i)
    z_0|i ← z_i' + σ_t_i^2s / α_{t_i}
    s ← s_θ(z_i', t_i) - g_s(t_i) · ∇_{z_i'}ℓ(C, f(z_0|i))    // forward guidance

    Gradient descent loop
    for _ = 1 to n_b do
    z_0|i ← z_i' + σ_t_i^2s / α_{t_i}
    s ← s - k_s(t_i) · α_{t_i} / σ_{t_i}^2∇_{z_0|i}ℓ(C, f(z_0|i))    // backward guidance

    z_{i-1} ~ N\left(\frac{z_i' + b_{t_i}^2s}{a_{t_i}}, \frac{\sigma_{t_{i-1}}^2}{\sigma_{t_i}^2}b_{t_i}^2\right)    // predictor

    Corrector loop
    for _ = 1 to n_c do
    ε ~ N(0, I_d)
    s ← s_θ(z_{i-1}, t_{i-1})
    λ ← 2α_{i-1}\left(r\frac{\|\varepsilon\|_2}{\|s\|_2}\right)^2
    z_{i-1} ← z_{i-1} + λs + \sqrt{2λ}ε

    z'_i ~ N(a_{t_i}z_{i-1}, b_{t_i}^2)    // forward corruption

return z_0
```

## 3 Case studies of crystal structures generated under constraints

Having introduced the general guidance procedure above, we now turn to its main application in this work, namely inorganic crystal structure generation. We show how physically motivated constraints can be incorporated into difusion sampling in order to control the generation of crystallographic cells. Although the discovery of new materials is not the primary objective here, we demonstrate that guidance can shift the statistical distributions of generated structures relative to non-guided sampling of the foundation model, while the generated structures are still checked for chemical consistency in the postprocessing and analysis steps described below.

We illustrate the methodology on several solid-state chemical systems taken as case studies. In these examples, structure generation is guided by diferentiable losses associated with targeted geometric descriptors. A chemical system here simply refers to the set of crystalline materials formed from a given combination of chemical elements, and the corresponding guidance loss is defined according to the imposed constraints C.

The efect of guidance is assessed by comparing guided and non-guided batches containing several hundred to several thousand generated structures. Both protocols use the same MatterGen chemical system checkpoint, trained on crystal lattices with at most 20 atoms per unit cell and energies below 0.1 eV/atom above the convex hull. <sup>29</sup> The non-guided reference follows standard MatterGen sampling, whereas our guided protocol modifies the denoising trajectory through the imposed constraint loss. Batch sizes vary across systems and guidance settings because the corresponding runs have diferent computational costs and were carried out under practical resource constraints; descriptor enrichment is therefore evaluated using normalized hit fractions and statistical tests that explicitly use the corresponding sample sizes, while the final summary table also reports the absolute number of retained targeted candidates. Our MatterGen-based guidance implementation is available at https:

//github.com/link-lab3629/scout-matter; additional technical details are provided in SI 4. For each case study, the guidance strengths k and g were chosen by testing a few candidate values so as to preserve chemically reasonable structures while still producing a measurable efect on the targeted descriptors. This led us to retain relatively low values rather than enforcing the guidance constraints too strictly.

After sampling, generated data are analyzed along two complementary directions. First, in order to assess the direct efect of guidance on the sampling procedure itself, descriptor distributions for the guided and non-guided generated structures are computed from the raw generated data, i.e. before any postprocessing. These distributions are represented by histograms or kernel-smoothed curves and compared with the corresponding reference distributions. To quantify this raw descriptor-level enrichment, we use a one-sided p-value from a two-proportion z-test comparing the fractions of generated structures that satisfy the constraint in the guided and non-guided samples. Smaller p-values indicate stronger raw-stage enrichment of constraint-satisfying structures in the guided sample; values below 0.05 are used here as a conventional threshold for statistical significance.

Second, both the guided and non-guided structure sets are processed through the same postprocessing pipeline, described in detail in SI 5. Among other steps, this pipeline includes symmetrization of nearly symmetric but slightly distorted structures, deduplication, and the removal of structures that are chemically unreasonable from the outset. The latter screening is performed using interatomic-distance criteria and, more importantly, by estimating the height above the energy convex hull defined by a combined dataset from the Alexandria,<sup>30</sup> OQMD,<sup>31</sup> and Materials Project <sup>32</sup> databases. In the following, we refer to these known structures as the “references”. They provide a consistent comparison set for the generated distributions, but should not be interpreted as an exact reconstruction of the MatterGen training set, since the latter involves atomic-number and energy cutofs.

Energies are evaluated with the GRACE model, using the “GRACE-2L-OMAT-largeft-AM” checkpoint, <sup>23</sup> which proved to be of accuracy comparable to DFT for the systems considered here. We note that energy estimates are performed without crystal relaxation in order to directly assess the quality of generation and to preserve user-imposed geometric constraints, such as the target volume in our first case study. The postprocessed data are then used to analyze, by means of Pareto fronts, the relationship between constraint satisfaction and physical plausibility, with the latter approximated by the height above the convex hull (see the first example below for definitions and details).

The objective functions used in the case studies below are either the per-atom volume or local coordination descriptors. We denote the former as $v _ { \mathrm { a } } = | \operatorname* { d e t } L | / N _ { \mathrm { a t } }$ , where L is the matrix of lattice vectors and $N _ { \mathrm { a t } }$ the number of atoms in the cell. For coordination-based constraints, CN(A B) denotes the average number of neighboring B atoms around atoms of type A within the smooth coordination descriptor used for guidance. Technical details of the proposed guidance functions for materials generation, including environment-dependent losses and equality constraints, are provided in SI 4. There, we also show that multiple guidance objectives can be combined by treating C constraints as a multidimensional objective. More precisely, given losses $( \ell _ { i } ) _ { i = 1 } ^ { d }$ associated with properties computed by functions $f = ( f _ { i } ) _ { i = 1 } ^ { d }$ , we derive the final scalar loss as detailed in SI 4. The framework itself is not limited to geometric descriptors: in principle, any objective diferentiable with respect to atomic coordinates can be used. As an example, we also implemented an energy-based guidance loss (SI 4.2); in practice, it performed comparably to the non-guided baseline, consistent with the fact that the MatterGen checkpoint is already trained to sample low-energy structures.

The following case studies range from unary to quaternary systems, progressively illustrating the scope of the proposed guidance strategy and how increasingly complex forms of structural control can be achieved.

## 3.1 Case study 1: High-density boron

In the first example we explore the dense high-pressure allotropes of boron, a system known for its structural complexity and diversity. <sup>33</sup> Our strategy consists in enforcing a single geometric constraint: a low value of the per-atom volume, $f ( z _ { t } ) = v _ { \mathrm { a } }$ . Such low per-atom volumes are characteristic of dense boron allotropes. For reference, the per-atom volumes of stable boron allotropes are 7.229 $\mathrm { \AA ^ { 3 } }$ for $\alpha { - } \mathrm { B }$ , 7.730 $\mathrm { \AA ^ { 3 } }$ for $\beta \mathrm { - B }$ , and for the densest known boron phase, orthorhombic $\gamma { \mathrm { - B } }$ , 6.982 <sup>˚</sup>A<sup>3</sup>.<sup>34</sup> The chosen target, $C = v _ { \mathrm { a 0 } } = 7 . 0 \mathrm { \ A ^ { 3 } }$ per atom, therefore corresponds closely to $\gamma { \mathrm { - B } }$ . Hence, the guidance loss function is $\ell ( C , f ( z _ { t } ) ) =$ $\lVert v _ { \mathrm { a } } - v _ { \mathrm { a 0 } } \rVert _ { 1 }$

The $\gamma { \mathrm { - B } }$ allotrope presents 28 atoms in the unit cell, which is relatively few compared to the most common boron phases (cf. β-rhombohedral boron with 105 atoms), yet it is the most recent phase to be discovered.<sup>33</sup> Because the 28-atom unit cell exceeds MatterGen’s 20-atom limit, $\gamma { \mathrm { - B } }$ itself is excluded from the checkpoint by construction. The size mismatch is not extreme, so this boron case tests whether guidance can approach a nearby high-density structural regime rather than simply reproduce an in-domain training example. In Fig. 2, we present the results summary of guided generation. Fig. 2.A, shows the distributions of the per-atom volume for the generated structures, together with the corresponding distributions for the 44 reference allotropes available in the databases. The curves show Gaussian-kernelsmoothed distributions, with smearing selected by Silverman’s rule of thumb. <sup>35</sup>

![](images/0a0323aad4c9147c33414b9a734496d8c3d406c2e16a0ffa6963504e70bc394b.jpg)

![](images/d11181fd340093645138b6469e89e00975d98bd807e22f8748e719e5e5a7ca6a.jpg)

![](images/facb1d4cc9799074ff363dc3fc06f228416cb1ec8478a0602ad1cc2f765b9f7b.jpg)  
Figure 2: A. Distributions of per-atom volumes in the reference dataset and in the datasets generated by non-guided and guided sampling with $k = g = 0 . 5$ toward a target value of $7 . 0 \mathrm { ~ \AA ^ { 3 } }$ . B. First three Pareto fronts (PF1-3) in the $\ell ~ \mathrm { v s } . e _ { \mathrm { c h } }$ coordinates for the mixture of the generated (Gen.) and reference (Ref.) datasets for high-density boron allotropes. C. Structure of γ-boron. D. Structure representing two nearly identical best generated lattices from the second Pareto front.

The non-guided generation roughly reproduces the reference distribution with the mean value around 7.8 $\mathrm { \AA ^ { 3 } }$ and a small peak around 11 $\mathrm { \AA ^ { 3 } }$ corresponding to 2D-borophene phase, for which the database entries are periodic lattices with vacuum layers separating the sheets, hence high volume.

The main result is the pronounced redistribution under guidance: about 60 % of the guided samples fall within $\pm 0 . 2 5 \mathrm { ~ \AA ^ { 3 } }$ of the target value of $7 . 0 \mathrm { ~ \AA ^ { 3 } }$ , compared to $\sim 2 0 ~ \%$ in the non-guided case. This diference is not only visually apparent in Fig. 2. A but also statistically significant: a two-proportion z-test comparing the fractions of near-target structures in the guided and non-guided samples yields $p < 1 0 ^ { - 1 2 }$ . These results provide strong quantitative evidence that guidance efectively concentrates sampling around the desired volume.

To put these near-target samples in a materials-science context, we complement structuralfeature matching with a basic thermodynamic validity check by estimating the per-atom energy above the convex hull envelope formed by the reference structures. This value, $e _ { \mathrm { c h } }$ compares a given crystal with the most stable competing mixture of reference entries of the same overall empirical formula. Non-positive $e _ { \mathrm { c h } }$ indicates thermodynamic stability. For elemental boron, $e _ { \mathrm { c h } }$ is simply the per-atom energy relative to the lowest-energy known allotrope.

To jointly consider target proximity and low $e _ { \mathrm { c h } }$ , we rank structures in the two-dimensional space defined by the guidance loss and $e _ { \mathrm { c h } }$ . In this ranking, a structure is better than another one if it has lower or equal loss and lower or equal $e _ { \mathrm { c h } }$ , with a strict improvement in at least one of the two quantities. The first Pareto front contains the structures for which no better alternative is found in the population. Subsequent fronts are then constructed iteratively: after removing the structures already assigned to fronts $1 , \ldots , i - 1$ , the i-th front contains the best remaining structures according to the same criterion.

The Pareto fronts for generated and reference data combined are shown in Fig. 2.B. The guided model successfully identified two very similar dense structures consisting of $\mathrm { B _ { 1 2 } }$ clusters with interstitial $\mathrm { B _ { 3 } }$ units (Fig. 2.D), which closely resemble the γ-boron allotrope (Fig. 2.C). This outcome underscores the eficacy of our guidance mechanism in exploring crystal structures with densities near the target. While the identified structure is not an exact match to γ-boron, its proximity highlights the potential of our approach for refining and guiding materials prediction.

## 3.2 Case study 2: Boron coordination in the Fe–Nd–B system

The Fe–Nd–based compounds are widely studied for their properties as permanent magnets, particularly for data storage applications. To enhance the localization of d-electrons of the transition metal (Fe), one efective strategy is to introduce neutral elements such as boron. <sup>36</sup> In fact, boron serves a structural role by increasing the Fe–Fe distance, which enhances the ferromagnetic moment and coercivity. The precise manner in which boron modulates Fe–Fe exchange interactions is critical to achieving superior magnetic hardness. Several stable compounds are known in this system, such as the boron-rich phases $\mathrm { N d } ( \mathrm { F e B } ) _ { 4 }$ and $\mathrm { N d _ { 5 } ( F e B _ { 3 } ) _ { 2 } }$ 2 where B is coordinated by 3 to 6 Fe atoms depending on the site. Among the known ironrich phases, and thus of particular interest for magnetism, is $\mathrm { N d _ { 2 } F e _ { 1 4 } B }$ , where Fe atoms form continuous puckered hexagonal nets linked by short Fe–Fe bonds, separated by planes containing both Nd and B atoms. <sup>37,38</sup> The compound adopts a tetragonal structure (space group $P 4 _ { 2 } / m n m )$ , comprising 68 atoms per unit cell. Since this is too large to be reproduced by MatterGen generation, we address the boron coordination sphere as a proxy of the overall crystal structure: in $\mathrm { N d _ { 2 } F e _ { 1 4 } B }$ , B atoms occupy the centers of trigonal prisms $\mathrm { [ B F e _ { 6 } ] }$ , with Fe–B bond distances of 2.09–2.14 <sup>˚</sup>A. These trigonal prisms are fundamental structural units that link the Fe layers perpendicular to the planes containing Nd, B, and some additional Fe atoms. In this case study, our aim is to generate structures that maintain these $\mathrm { [ B F e _ { 6 } ] }$ building blocks, by defining the geometric constraint for the generation. This approach favors the essential structural motifs that contribute to the exceptional magnetic hardness and energy density of the parent $\mathrm { N d _ { 2 } F e _ { 1 4 } B }$ compound, while focusing the generation task on a local coordination feature that can be evaluated within the current model constraints.

![](images/8b12f26cb3db2b5715ba43d4fc4fe615c50bf3fb5c690b380d7ab5c0c81a3d91.jpg)

A  
![](images/976b0d175686d137feec50e1b08519102d5c0c9eaf71cbe9ada47ce74ab4738d.jpg)

![](images/22e148a25d70ca3fd75c67723f13bfa51e940e9ad0e9dccf572c7157d07df2ca.jpg)  
Figure 3: Fe–Nd–B system. A. Counts of structures by B–Fe coordination number (CN) in the reference dataset and in non-guided and guided generations, the latter with $k = g = 0 . 5$ and target $\mathrm { C N } = 6$ . Each distribution is supplied with a gaussian curve with matching mean and variance. B. First three Pareto fronts PF1–3 for the guided+reference dataset. C. Reference $\mathrm { N d _ { 2 } F e _ { 1 4 } B }$ structure. D. Compact $\mathrm { N d N i _ { 4 } B – t y p e }$ motif: the reference appears on PF3, with slightly distorted generated versions on PF1. E. A distinct low-loss generated candidate at $\sim 0 . 1 5 ~ \mathrm { e V / a t o m }$ above the reference hull.

Figure 3 summarizes the sampling of B–Fe coordination, following the same analysis protocol as in the elemental boron example discussed above. All three distributions in Fig. 3A are broad and have nearly identical mean and variance, as illustrated by gaussian curves matching the true mean and variance which we provide for a rough first-glance analysis. All three exhibit pronounced maxima at coordination numbers 3, 4 and 6. Guidance, however, produces a clear enrichment of the targeted six-fold environment, demonstrating that the sampling can be steered toward a prescribed B–Fe coordination while retaining a realistic spread of local motifs. The efect of the guidance is statistically significant, with a p-value of $2 . 0 3 \times 1 0 ^ { - 1 0 }$ . After the full filter chain, the guided sample retains 18 unique, original, metastable, and target-satisfying candidates. Structural inspection of the lowloss, low-energy region of the Pareto plot shows what is recovered. The most stable Fe-rich $\mathrm { N d _ { 2 } F e _ { 1 4 } B }$ phase shown in Fig. 3C contains the ideal magnetic $\mathrm { [ B F e _ { 6 } ] }$ environment but is outside the present range of numbers of atoms in MatterGen. Within this range, however, the guided run recovers $\mathrm { N d F e _ { 4 } B }$ with the $\mathrm { N d N i _ { 4 } B – t y p e }$ motif<sup>39</sup> with planar hexagonal network of edge-sharing $\mathrm { B F e _ { 6 } }$ prisms. Several generated candidates are slightly distorted versions of the reference, which appears on the third Pareto front (Fig. 3D). The same guided run also produces an unseen low-loss candidate that remains reasonably metastable, at about 0.15 eV/atom above the reference hull (Fig. 3E). Thus, within the current size cap, guided generation reproduces the reference structure and also proposes a new metastable candidate respecting the targeted $\mathrm { B F e _ { 6 } }$ local constraint.

## 3.3 Case study 3: Co–O environment in Li–Co–O

The ternary Li–Co–O system is well-known for its prototypical compound, lithium cobalt oxide $\mathrm { L i C o O _ { 2 } }$ , a cornerstone cathode material in lithium-ion batteries. <sup>40</sup> Its layered structure enables reversible lithium intercalation, a critical feature for energy storage applications. $\mathrm { L i C o O _ { 2 } }$ exists in two primary crystalline forms: a high-temperature (HT) hexagonal phase and a low-temperature (LT) cubic spinel-related phase, with the $_ \mathrm { H T - L i C o O _ { 2 } }$ rhombohedral structure being the preferred choice for battery applications.<sup>41</sup> For this latter compound, $\mathrm { L i ^ { + } }$ cations are intercalated between sheets of edge-sharing $\mathrm { C o O _ { 6 } }$ octahedra, while cobalt in its $+ 3$ oxidation state balances the charge of the two $\mathrm { O ^ { 2 } }$ − anions. The $d ^ { 6 }$ low-spin electron configuration of $\mathrm { C o ^ { 3 + } }$ favors octahedral coordination, splitting d-orbitals to stabilize the structure through crystal field efects.

Our aim in this case study is to deliberately enrich coordination environments that are not dominant in the training database. By doing so, we seek to demonstrate that reduced coordination numbers, such as fourfold Co–O environments, can be enforced, enabling targeted in silico exploration of candidate crystalline structures.

The results of guidance toward 4-fold Co–O coordination are shown in Fig. 4. This motif, commonly associated with $\mathrm { { C o ^ { 2 + } } }$ , appears as the second-most populated coordination in both the reference dataset and the non-guided samples (Fig. 4A). Applying guidance substantially enhances this feature, and the efect is statistically significant $( p = 0 . 0 2 1 )$ . The lowest-energy reference structure with near-zero Co–O coordination loss, $\mathrm { H T - L i _ { 5 } C o O _ { 4 } \ ( F i g . 4 C ) }$ , is a spinellike compound related to the $\mathrm { L i _ { 5 } F e O _ { 4 } }$ prototype<sup>42</sup> and contains 80 atoms per cell, placing it outside the current MatterGen cell-size limit. The guided run instead yields a much smaller constraint-satisfying tetragonal $\mathrm { L i _ { 3 } C o O _ { 4 } }$ candidate with 8 atoms per primitive cell (Fig. 4B and D), which is nevertheless low in energy, at 0.10 eV/atom above the reference hull.

![](images/af874aeb8e27e702d0ad9b37375dca2f70644753950b726c6c98880d33bc0af9.jpg)

![](images/c9ebe78439560e92e1def69efb6ad59f680ad878e8b26fce2850d0c592598508.jpg)

![](images/a7ff85b904efb853576145b89658ad7b9a80f04bd1f81c2c96e2970d3fcedba2.jpg)  
Figure 4: Li–Co–O system: A. Counts of structures by average Co–O coordination number (CN) in reference dataset and datasets obtained from non-guided (NG) and guided generations $( k = 1 . 0 $ $g = 0 . 0 1$ , target = 4). B. First three Pareto fronts for guided+reference dataset, C. reference $\mathrm { H T - L i _ { 5 } C o O _ { 4 } }$ . D. $\mathrm { L i _ { 3 } C o O _ { 4 } }$ recovered from guided generation.

## 3.4 Case study 4: Cu–P environment in ternary Cu–Si–P

The Cu–Si–P chemical system is of particular interest due to its ternary compounds, which exhibit semiconductor properties and may serve as high-capacity anode materials in lithiumion and redox flow batteries, thanks to low volume expansion compared to silicon-based anodes.<sup>43</sup> Compounds like $\mathrm { C u S i _ { 2 } P _ { 3 } }$ and $\mathrm { C u S i _ { 3 } P _ { 4 } }$ adopt distorted zinc-blende structures, <sup>44</sup> making them relevant for studies in optoelectronics and energy band gap engineering. While experimental syntheses of $\mathrm { C u S i _ { 2 } P _ { 3 } }$ report a disordered arrangement of Cu and Si cations with largely covalent bonding in a tetrahedrally coordinated phosphorus environment, <sup>44,45</sup> DFT calculations from the Materials Project suggest a nearly stable ordered phase with $\mathrm { C u P _ { 4 } }$ and $\mathrm { S i P _ { 4 } }$ tetrahedra.<sup>46</sup> A similar chemical environment is observed in $\mathrm { C u _ { 4 } S i P _ { 8 } }$ , where Cu atoms form Cu–Cu pairs which are octahedrally coordinated to six P. <sup>47</sup> When combined with alkaline earth elements, other coordination environments appear, for example in $\mathrm { B a C u S i _ { 2 } P _ { 3 } }$ where copper is bonded to 3 phosphorus and 2 silicon atoms. The Cu atoms are in a near trigonal planar environment with the 3 P atoms.<sup>48</sup>

Here we used the Cu–Si–P system as a controlled testbed to quantify how strongly our guidance mechanism can reshape local-environment statistics, independently of whether the targeted motif is thermodynamically plausible, by imposing three distinct Cu–P coordination targets (3, 4, and 6 neighbors). In the reference data, fourfold Cu–P coordination is prevalent, whereas sixfold coordination is essentially absent; targeting the latter therefore provides a stringent stress test of the steering capability. As shown in Fig. 5, guidance produces clear, systematic shifts in the coordination-number peaks relative to non-guided sampling $( p < 1 0 ^ { - 1 2 }$ 2 $3 . 7 3 \times 1 0 ^ { - 3 }$ , and $2 . 6 5 \times 1 0 ^ { - 1 1 }$ for the Cu–P targets 3, 4, and 6, respectively), increasing the population of structures that satisfy the requested environment even in the extreme sixfold case. While such a coordination is chemically atypical and likely energetically unfavorable in this composition space, demonstrating that the generator responds predictably to a local structural constraint is valuable: it establishes guidance as a statistical control knob that can be used to generate counterfactual and deliberately imbalanced structure sets. These controlled distributions can, in turn, support downstream machine-learning workflows, for example, augmenting training data for environment-conditioned generators, constructing hard negative examples for coordination classifiers, or improving the robustness and calibration of surrogate property models and machine-learning interatomic potentials by exposing them to rare (or deliberately perturbed) local motifs.

## 3.5 Case study 5: Multiple constraints in Cu–Si–P–Ca quaternary system

Following our previous case study on the ternary Cu–Si–P system, we extend the investigation to the quaternary Cu–Si–P–Ca chemical space, for which no quaternary entries are present in our selected reference databases. We chose Ca to move beyond the reported ternary family into a less charted quaternary setting while remaining within the broader compositional family of alkaline-earth-containing Cu–Si–P phosphides, such as layered $\mathrm { B a C u S i _ { 2 } } P n _ { 3 }$ $( P n = \mathrm { { P } , A s ) }$ .<sup>48</sup> This provides a demanding setting in which to test whether motif-directed generation remains efective once the search is lifted into a broader compositional space.

![](images/72e08ed428b21eafba1e7d7a16bf76ad99cc0b12356571c23e14dce5faffdd3f.jpg)

![](images/26ce57c514c51ee3e1999490129373b6597e7f0eb7575f5f00418c638d8d98cd.jpg)

![](images/a9894c9bc6eaaab588b9c377f16e94c5de5ed73887dbb879699579b48b1c7980.jpg)  
Figure 5: Counts of structures by Cu–P coordination numbers (CN), for three target phosphorus environments of Cu atoms in Cu–Si–P system. Guidance was carried out with $k = g = 1 . 0$

Within this quaternary system, we target a Cu–Cu dimer stabilized in a distorted octahedral phosphorus environment, as found in $\mathrm { C u P _ { 2 } }$ and $\mathrm { C u _ { 4 } S i P _ { 8 } }$ . The interest of this motif lies in the fact that it couples a direct metal–metal contact to a specific phosphorus coordination scafold, so that successful generation requires recovering not only Cu–Cu pairing but also the local anion environment that supports it.

In the previous examples, guidance was aimed directly at isolated coordination environments. Here, by contrast, the objective is a composite local motif rather than a single coordination feature. We show that such a motif can nevertheless be targeted using multiobjective guidance built from simple coordination-number constraints. Specifically, we impose $\mathrm { { C N } ( \mathrm { { C u } - \mathrm { { C u } ) = 1 } } }$ and $\mathrm { C N } ( \mathrm { C u } { - } \mathrm { P } ) = 4$ for each Cu atom. In this representation, the target $\mathrm { { C u _ { 2 } P _ { 6 } } }$ motif is decomposed into two edge-sharing $\mathrm { C u P _ { 4 } }$ tetrahedra (Fig. 6A). The point is therefore not that the constraints themselves are more elaborate, but that their combination is suficient to specify a structurally nontrivial local arrangement.

The results of sampling are illustrated in Fig. 6B,C, where we compare the 2D kernel density estimates obtained without and with guidance. In the unguided case (Fig. 6B), the distribution is dominated by high-density regions corresponding to structures without direct Cu–Cu bonding, while the target appears only as a weak saddle-like feature. With multiobjective guidance (Fig. 6C), the dominant peaks are largely retained, but a pronounced additional local maximum emerges at the target, showing that the guidance selectively enriches the desired motif rather than simply redistributing the entire ensemble. This is supported by a p-value below $1 0 ^ { - 1 2 }$

![](images/697c40959324beebe7ce310c8a1946ee3536d09229f144213e18fde0bf0598d5.jpg)

![](images/ea09834dfeed97034ee3cf2502719ecd6c01e3339d4a260c552285fef9db7467.jpg)

![](images/7f452ce741d1ba8291414d43ecbbd4fe7499566f96bca8a66da49b28cf9a0f3b.jpg)  
Figure 6: A. Target structural pattern of a Cu–Cu dimer within a distorted P octahedron, equivalently represented as two edge-sharing $\mathrm { C u P _ { 4 } }$ tetrahedra. B. Kernel-smoothed distribution of average Cu–Cu and Cu–P coordinations for non-guided sampling of the Cu–Si–P–Ca system. C. Same for guided generation with constraints $\mathrm { { C N } ( \mathrm { { C u } - \mathrm { { C u } ) = 1 } } }$ $\mathrm { C N } ( \mathrm { C u - P } ) = 4$ (red dot) $( k = g = 0 . 8 )$

Importantly, the appearance of a local maximum at the target in Fig. 6C demonstrates only that the combined coordination constraints are satisfied more frequently under guidance; it does not, by itself, establish recovery of the intended Cu P $\mathrm { { C u _ { 2 } P _ { 6 } } }$ motif, since the same values of CN(Cu Cu) and CN(Cu P) may in principle also arise from alternative local geometries. For this reason, structural inspection is essential.

The Pareto analysis in Fig. 7A identifies a set of low-loss, low-energy candidates. The representative zero-loss structure $\mathrm { C u _ { 2 } S i _ { 2 } P _ { 5 } C a _ { 3 } }$ shown in Fig. 7B, lying 0.175 eV/atom above the convex hull, confirms that the guided search can recover not only the formal coordination counts but also the intended arrangement of a Cu–Cu dimer in a distorted octahedral phosphorus environment, realized as two edge-sharing $\mathrm { C u P _ { 4 } }$ tetrahedra rather than, for example, a stacked square-planar-like alternative. The Cu–Cu bond length is 2.27 <sup>˚</sup>A, which, even without relaxation, is close to reported values of 2.51 <sup>˚</sup>A in $\mathrm { C u } _ { 4 } \mathrm { S i P } _ { 8 }$ and 2.48 $\textup { \AA }$ in $\mathrm { C u P _ { 2 } }$ .<sup>47</sup> Taken together, these results show that combined local descriptors can do more than enrich the prescribed coordination counts: within the structural prior learned by MatterGen, they can guide sampling toward low-energy motifs compatible with those counts.

A  
![](images/b6901124746970f812e306fbecbd64177111d37a66d724301cb33c006d1141d6.jpg)

![](images/2453b8c8d77cf958210947bcc4a4e489b9258e2b7bf37dce4c505cbef3a2d9a0.jpg)  
Figure 7: A. First three Pareto fronts in energy above convex hull versus loss coordinates. B. Representative zero-loss $\mathrm { C u _ { 2 } S i _ { 2 } P _ { 5 } C a _ { 3 } }$ structure found from guided generation.

## 3.6 Summary of results and discussion

The main result of this work is that fine-tuning-free guidance can steer a pre-trained crystal difusion model toward user-defined structural descriptors, such as local coordination motifs or volume-related targets. To make this comparison explicit, Table 1 uses R for the set of raw generated structures and C for the set of structures satisfying the target constraint. The raw targeted fraction $| C | / | R |$ , together with the corresponding one-sided enrichment p-value, shows that the guided run enriches the targeted descriptor relative to the matched non-guided baseline in all showcase systems. The size of this steering efect is target-dependent: it is very large for dense boron and for several Cu–P coordination targets, modest for B–Fe and $\mathrm { C o - O }$ coordination, and strong at the raw stage for the combined Cu–P/Cu–Cu motif. Thus, at the descriptor level, the guidance loss does what it is designed to do: it reallocates probability mass in the generated distribution without retraining the foundation model.

The key question is how many structures generated under guidance remain scientifically reasonable after post-processing, and how many of those still satisfy the target constraints. Table 1 therefore also follows each generated sample through deduplication, the metastability-window filter, database matching, and the final target-constraint filter. Here, U denotes the set retained after deduplication (Unique); S, the set of structures predicted within 0.2 eV/atom of the reference hull (metaStable); and O, the set of structures not matched to the selected reference databases (Original). The non-guided rows are evaluated using exactly the same definition of C as the corresponding guided runs.

We separate two quantities that answer related but non-equivalent questions. First, we define the conditional constrained-retention factor

$$
\mathrm{SCOUT} = \frac {| U \cap S \cap O \cap C |}{| U \cap S \cap O |}
$$

which asks whether the intended motif is retained among candidates already passing the U, S, and O filters. We use the name SCOUT as a shorthand for stable, constrained, original, unique target recovery; the metric itself is defined by the ratio above and is applied identically to guided and non-guided samples. The raw-normalized counterpart

$$
Y _ {\mathrm{SCOUT}} = \frac {| U \cap S \cap O \cap C |}{| R |}
$$

instead asks how many useful targeted candidates are obtained per raw generated structure.

Both views are needed: SCOUT measures conditional selectivity after chemical filtering, whereas Y<sub>SCOUT</sub> measures the final yield of targeted candidates from the full generation run. We also report the absolute count U S O C , since small normalized yields can correspond to only a few actual structures. The table is evaluated on the full generated samples without further structural optimization; the reported p-value is the raw-stage enrichment test shown once per guided/non-guided pair.

Reading SCOUT and Y<sub>SCOUT</sub> together gives a compact view of the showcase cases. Cu–P = 4 is the clearest success: SCOUT increases from 0.308 to 0.718, and the final SCOUT yield increases from 0.119 to 0.163. B–Fe = 6 is also a positive, although more moderate, case: SCOUT increases from 0.038 to 0.088, the final SCOUT yield increases from 0.004 to 0.006, and the Pareto analysis shows recovery of compact small-cell analogues of the intended $\mathrm { [ B F e _ { 6 } ] }$ motif. $\mathrm { C o - O = 4 }$ is nearly neutral after filtering, with a small SCOUT increase from 0.061 to 0.065 and essentially unchanged Y<sub>SCOUT</sub>. For dense boron, Cu–P = 3, and the combined Cu–P/Cu–Cu target, guidance improves conditional SCOUT but not the final yield. Cu–P = 6 remains the clearest final-filter failure: despite raw-stage enrichment, the guided run produces no final $U \cap S \cap O \cap C$ candidate.

Table 1: Stage-wise retention for the showcase case studies. The table reports raw constraint enrichment and stage-wise conditional retention through deduplication, metastability, originality, and the final constraint filter; $| U \cap S \cap O \cap C |$ gives the corresponding absolute count, and $Y _ { \mathrm { S C O U T } } = | U \cap S \cap O \cap C | / | R |$ is the final SCOUT yield.

<table><tr><td>System</td><td>Target</td><td>Set</td><td> $|R|$ </td><td> $\frac{|C|}{|R|}$ </td><td>p</td><td> $\frac{|U|}{|R|}$ </td><td> $\frac{|U\cap S|}{|U|}$ </td><td> $\frac{|U\cap S\cap O|}{|U\cap S|}$ </td><td> $|U\cap S\cap O\cap C|$ </td><td>SCOUT</td><td> $Y_{SCOUT}$ </td></tr><tr><td>B</td><td>V/N=7</td><td>non-guided guided</td><td>2000 6312</td><td>0.127 0.600</td><td> $<10^{-12}$ </td><td>0.661 0.691</td><td>0.005 0.002</td><td>0.833 0.889</td><td>4 7</td><td>0.800 0.875</td><td>0.002 0.001</td></tr><tr><td>B-Fe-Nd</td><td>B-Fe=6</td><td>non-guided guided</td><td>4300 3000</td><td>0.155 0.212</td><td> $2.03\times 10^{-10}$ </td><td>0.284 0.354</td><td>0.389 0.196</td><td>0.992 0.981</td><td>18 18</td><td>0.038 0.088</td><td>0.004 0.006</td></tr><tr><td>Co-Li-O</td><td>Co-O=4</td><td>non-guided guided</td><td>1200 600</td><td>0.052 0.077</td><td>0.021</td><td>0.787 0.793</td><td>0.675 0.651</td><td>0.995 0.990</td><td>39 20</td><td>0.061 0.065</td><td>0.033 0.033</td></tr><tr><td>Cu-Si-P</td><td>Cu-P=3</td><td>non-guided guided</td><td>2500 708</td><td>0.138 0.431</td><td> $<10^{-12}$ </td><td>0.724 0.983</td><td>0.541 0.103</td><td>0.990 0.986</td><td>145 27</td><td>0.150 0.380</td><td>0.058 0.038</td></tr><tr><td>Cu-Si-P</td><td>Cu-P=4</td><td>non-guided guided</td><td>2500 716</td><td>0.404 0.459</td><td> $3.73\times 10^{-3}$ </td><td>0.724 0.888</td><td>0.541 0.258</td><td>0.990 0.994</td><td>298 117</td><td>0.308 0.718</td><td>0.119 0.163</td></tr><tr><td>Cu-Si-P</td><td>Cu-P=6</td><td>non-guided guided</td><td>2500 706</td><td>0.016 0.059</td><td> $2.65\times 10^{-11}$ </td><td>0.724 0.820</td><td>0.541 0.297</td><td>0.990 0.994</td><td>7 0</td><td>0.007 0.000</td><td>0.003 0.000</td></tr><tr><td>Cu-Si-P-Ca</td><td>Cu-P=4 Cu-Cu=1</td><td>non-guided guided</td><td>2200 1132</td><td>0.010 0.072</td><td> $<10^{-12}$ </td><td>0.742 0.718</td><td>0.555 0.226</td><td>0.986 0.978</td><td>13 4</td><td>0.015 0.022</td><td>0.006 0.004</td></tr></table>

One possible interpretation is that the guided run is not simply the non-guided distribution conditioned on C. The unguided model samples from a learned joint distribution in which local descriptors, composition, geometry, and energetic plausibility are implicitly correlated. External guidance increases the frequency of the target descriptor, but may also favor descriptor-level shortcuts: geometries that reduce the diferentiable loss without preserving the broader structural context that made the same motif compatible with metastability in the unguided distribution. This would explain why the guided run can show stronger raw enrichment in C while producing fewer structures in $U \cap S \cap O \cap C$ . Deduplication and database matching remain useful controls against collapse and rediscovery, but in the present showcase the main yield loss usually occurs at the metastability step.

The central value of fine-tuning-free guidance is therefore not that it replaces crystalstructure prediction, nor that it guarantees a higher metastable–unique–original–constrained yield. Its value is controllability: a pre-trained crystal generator can be redirected toward interpretable structural hypotheses without retraining or constructing new conditional datasets, and in favorable cases this improves both descriptor selectivity and final candidate yield. The remaining challenge is to make this control less disruptive to the learned structural prior. This points to diferentiable descriptors with more physically faithful gradients and to variable guidance-force profiles during a single sampling run, rather than a fixed postwarmup strength. In this role, guidance is a targeted proposal mechanism that expands how crystal foundation models can be queried, while still leaving thermodynamic evaluation and structural interpretation as essential filters.

## 4 Conclusions

In this work, we have shown that a foundation difusion model for crystal structure generation can be equipped with an adaptive guidance mechanism that biases sampling toward explicit physico-chemical constraints during generation, without any retraining. By relying on differentiable cost functions, in particular those based on local environments and volume, we show on several inorganic case studies (from unary to quaternary systems) that sampling can be concentrated around targeted atomic volumes, coordination numbers, and near-neighbor motifs. The postprocessing analysis further shows that this descriptor-level control does not automatically translate into a higher final yield of low-energy, unique, reference-unmatched, and constraint-satisfying candidates in every system; however, selected cases retain chemically meaningful candidates after energy-based filtering and structural inspection. Thus, the present work demonstrates that chemical and geometrical constraints can be imposed in difusion sampling using Universal Guidance, implemented here on top of MatterGen (currently limited to unit cells with up to 20 atoms), and that this strategy can redirect generated distributions toward structural regimes that difer from those dominant in the reference datasets. This framework paves the way for a more directed exploration of materials space, where crystallographic cell distributions can be oriented toward user-defined local environments and densities, providing a flexible proposal tool for the assisted design and analysis of functional inorganic materials.

## Data availability

The reference crystal structures used for comparison were obtained from the Alexandria, OQMD and Materials Project databases, as cited in the manuscript. Generated structures, processed descriptor values, energy-above-hull estimates and analysis files needed to reproduce the figures and tables will be deposited in a public repository before publication.

## Code availability

The MatterGen-based guidance implementation is available at https://github.com/link-lab3629/ scout-matter. Scripts used for postprocessing and figure generation will be deposited together with the data before publication.

## Acknowledgments

This research is part of an extensive, multidisciplinary collaboration within the international LINK unit (CNRS-NIMS-Saint-Gobain) and the French Investments for the Future Program (PIA) as part of the France 2030 Initiative operated by the National Agency for Research (ANR) through the PEPR DIADEM priority program, within the MADNESS initiative (Artificial intelligence-assisted methodology for the discovery of new materials in molten salts, grant agreement 23-PEXD-0011). F.d’A.-B. and N.S. would like to thank the Isaac Newton Institute for Mathematical Sciences, Cambridge, for support and hospitality during the programme “Representing, calibrating and leveraging prediction uncertainty from statistics to machine learning” where part of the work on this paper was undertaken. This programme was supported by EPSRC grant no EP/Z000580/1. F.d’A.-B. also received funding from the European Union’s Horizon Europe research and innovation programme under grant agreement 101120237 (ELIAS). DFT calculations were performed using HPC resources from GENCI–CINES (Grant A0060906175). We warmly thank developers of VESTA, which was essential for reproducing the crystal structure drawings in this study. <sup>49</sup>

## Author contributions

A.d.L. developed and implemented the fine-tuning-free guidance framework, adapted the MatterGen-based sampling workflow, performed the guided-generation experiments, carried out statistical analyses, and participated in the writing and the revision of the methodological sections of the manuscript; V.B. designed the atomic environment guidance loss, developed and applied the postprocessing and validation workflow, including deduplication, reference-database comparison, energy-above-hull analysis, Pareto-front analysis, structural inspection, carried out generations and subsequent analysis for the case studies, co-wrote and prepared figures for the corresponding section; D.P. contributed to the chemical motivation, selection and interpretation of the inorganic case studies, and critical assessment of the generated structures from a solid-state chemistry perspective, and participated in manuscript writing and revision; G.L. co-conceived the project, supervised the generative-AI and materials-discovery aspects, contributed to the design of the guidance strategy and validation protocol, and participated in manuscript writing and revision; N.S. contributed to the machine-learning formulation, guidance-loss design, statistical interpretation, and critical revision of the manuscript; F. d’.A.-B. originally proposed to use guidance mechanism, contributed to its design, co-supervised the machine learning aspects of the project and revised the manuscript; J.–C.C. co-conceived and supervised the project, defined the materials-science objectives and chemical constraints, coordinated the validation strategy, contributed to the interpretation of the results, and participated in manuscript writing and revision. A.d.L. and V.B. contributed equally.

All authors discussed the results, revised the manuscript, and approved the final version.

## Competing interests

The authors declare no competing interests.

## References

(1) Br´echet, Y. The Science of Materials: from Materials Discovered by Chance to Madeto-Measure Materials. La lettre du Coll\`ege de France 2014, 14, Publisher: Coll\`ege de France.

(2) Becke, A. D. Perspective: Fifty years of density-functional theory in chemical physics. The Journal of Chemical Physics 2014, 140, 18A301.

(3) Agrawal, A.; Choudhary, A. Perspective: Materials informatics and big data: Realization of the “fourth paradigm” of science in materials science. APL Materials 2016, 4, 053208.

(4) Ward, L. A general-purpose machine learning framework for predicting. npj Computational Materials 2016, 2.

(5) Isayev, O.; Oses, C.; Toher, C.; Gossett, E.; Curtarolo, S.; Tropsha, A. Universal fragment descriptors for predicting properties of inorganic crystals. Nature Communications 2017, 8, 15679.

(6) Butler, K. T.; Davies, D. W.; Cartwright, H.; Isayev, O.; Walsh, A. Machine learning for molecular and materials science. Nature 2018, 559, 547–555.

(7) Nouira, A.; Sokolovska, N.; Crivello, J.-C. CrystalGAN: Learning to Discover Crystallographic Structures with Generative Adversarial Networks. Stanford University, Palo Alto, California, USA, 2019.

(8) Kim, S.; Noh, J.; Gu, G. H.; Aspuru-Guzik, A.; Jung, Y. Generative Adversarial Networks for Crystal Structure Prediction. ACS Central Science 2020, 6, 1412–1420.

(9) Ho, J.; Jain, A.; Abbeel, P. Denoising Difusion Probabilistic Models. Advances in Neural Information Processing Systems. 2020; pp 6840–6851.

(10) Cao, H.; Tan, C.; Gao, Z.; Xu, Y.; Chen, G.; Heng, P.-A.; Li, S. Z. A Survey on Generative Difusion Models. IEEE Transactions on Knowledge and Data Engineering 2024, 1–20.

(11) Sultanov, A.; Crivello, J.-C.; Rebafka, T.; Sokolovska, N. Data-Driven Score-Based Models for Generating Stable Structures with Adaptive Crystal Cells. Journal of Chemical Information and Modeling 2023, 63, 6986–6997.

(12) Raissi, M.; Perdikaris, P.; Karniadakis, G. E. Physics Informed Deep Learning (Part I): Data-driven Solutions of Nonlinear Partial Diferential Equations. 2017; http:// arxiv.org/abs/1711.10561.

(13) Riebesell, J.; Goodall, R. E. A.; Benner, P.; Chiang, Y.; Deng, B.; Ceder, G.; Asta, M.; Lee, A. A.; Jain, A.; Persson, K. A. A framework to evaluate machine learning crystal stability predictions. Nature Machine Intelligence 2025, 7, 836–847, Publisher: Nature Publishing Group.

(14) Yang, M.; Cho, K.; Merchant, A.; Abbeel, P.; Schuurmans, D.; Mordatch, I.; Cubuk, E. D. Scalable Difusion for Materials Discovery. arXiv e-prints 2023,

(15) Wood, B. M.; Dzamba, M.; Fu, X.; Gao, M.; Shuaibi, M.; Barroso-Luque, L.; Abdelmaqsoud, K.; Gharakhanyan, V.; Kitchin, J. R.; Levine, D. S.; Michel, K.; Sriram, A.; Cohen, T.; Das, A.; Rizvi, A.; Sahoo, S. J.; Ulissi, Z. W.; Zitnick, C. L. UMA: A Family of Universal Models for Atoms. 2025; http://arxiv.org/abs/2506.23971.

(16) Merchant, A.; Batzner, S.; Schoenholz, S. S.; Aykol, M.; Cheon, G.; Cubuk, E. D. Scaling deep learning for materials discovery. Nature 2023, 624, 80–85.

(17) Cheetham, A. K.; Seshadri, R. Artificial Intelligence Driving Materials Discovery? Perspective on the Article: Scaling Deep Learning for Materials Discovery. Chemistry of Materials 2024, 36, 3490–3495.

(18) Szymanski, N. J.; Rendy, B.; Fei, Y.; Kumar, R. E.; He, T.; Milsted, D.; McDermott, M. J.; Gallant, M.; Cubuk, E. D.; Merchant, A.; Kim, H.; Jain, A.; Bartel, C. J.; Persson, K.; Zeng, Y.; Ceder, G. An autonomous laboratory for the accelerated synthesis of novel materials. Nature 2023, 624, 86–91.

(19) Leeman, J.; Liu, Y.; Stiles, J.; Lee, S. B.; Bhatt, P.; Schoop, L. M.; Palgrave, R. G. Challenges in High-Throughput Inorganic Materials Prediction and Autonomous Synthesis. PRX Energy 2024, 3, 011002.

(20) Zeni, C.; Pinsler, R.; Z¨ugner, D.; Fowler, A.; Horton, M.; Fu, X.; Wang, Z.; Shysheya, A.; Crabb´e, J.; Ueda, S.; others A generative model for inorganic materials design. Nature 2025, 1–3.

(21) Ye, H.; Lin, H.; Han, J.; Xu, M.; Liu, S.; Liang, Y.; Ma, J.; Zou, J.; Ermon, S. TFG: Unified Training-Free Guidance for Difusion Models. Advances in Neural Information Processing Systems. 2024; pp 22370–22417.

(22) Bansal, A.; Chu, H.-M.; Schwarzschild, A.; Sengupta, S.; Goldblum, M.; Geiping, J.; Goldstein, T. Universal Guidance for Difusion Models. 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW). 2023; pp 843–852.

(23) Lysogorskiy, Y.; Bochkarev, A.; Drautz, R. Graph atomic cluster expansion for foundational machine learning interatomic potentials. 2026; https://arxiv.org/abs/2508. 17936.

(24) Tomczak, J. Deep Generative Modeling; Springer International Publishing, 2022.

(25) Ho, J.; Salimans, T. Classifier-Free Difusion Guidance. NeurIPS 2021 Workshop on Deep Generative Models and Downstream Applications. 2021.

(26) Zhao, S.-Y.; Xie, Y.-P.; Li, W.-J. On the convergence and improvement of stochastic normalized gradient descent. Science China Information Sciences 2021, 64, 132103.

(27) Fang, C.; Li, C. J.; Lin, Z.; Zhang, T. SPIDER: Near-Optimal Non-Convex Optimization via Stochastic Path-Integrated Diferential Estimator. Advances in Neural Information Processing Systems. 2018.

(28) Song, Y.; Sohl-Dickstein, J.; Kingma, D. P.; Kumar, A.; Ermon, S.; Poole, B. Score-Based Generative Modeling through Stochastic Diferential Equations. International Conference on Learning Representations. 2021.

(29) Microsoft MatterGen Checkpoints for Chemical Systems. https://huggingface.co/ microsoft/mattergen/tree/main/checkpoints/chemical\_system, 2024; Accessed: 2026-04-14.

(30) Schmidt, J.; Cerqueira, T. F.; Romero, A. H.; Loew, A.; J¨ager, F.; Wang, H.-C.; Botti, S.; Marques, M. A. Improving machine-learning models in materials science through large datasets. Materials Today Physics 2024, 48, 101560.

(31) Kirklin, S.; Saal, J. E.; Meredig, B.; Thompson, A.; Doak, J. W.; Aykol, M.; R¨uhl, S.; Wolverton, C. The Open Quantum Materials Database (OQMD): assessing the accuracy of DFT formation energies. npj Computational Materials 2015, 1, 15010.

(32) Jain, A.; Ong, S. P.; Hautier, G.; Chen, W.; Richards, W. D.; Dacek, S.; Cholia, S.; Gunter, D.; Skinner, D.; Ceder, G.; Persson, K. a. The Materials Project: A materials genome approach to accelerating materials innovation. APL Materials 2013, 1, 011002.

(33) Oganov, A. R.; Solozhenko, V. L.; Gatti, C.; Kurakevych, O. O.; Le Godec, Y. The high-pressure phase of boron, γ-B28: Disputes and conclusions of 5 years after discovery. Journal of Superhard Materials 2011, 33, 363–379.

(34) Zarechnaya, E. Y.; Dubrovinsky, L.; Dubrovinskaia, N.; Filinchuk, Y.; Chernyshov, D.; Dmitriev, V.; Miyajima, N.; El Goresy, A.; Braun, H. F.; Van Smaalen, S.; Kantor, I.; Kantor, A.; Prakapenka, V.; Hanfland, M.; Mikhaylushkin, A. S.; Abrikosov, I. A.;

Simak, S. I. Superhard Semiconducting Optically Transparent High Pressure Phase of Boron. Phys. Rev. Lett. 2009, 102, 185501.

(35) Silverman, B. W. Density Estimation for Statistics and Data Analysis; Chapman and Hall: London, 1986.

(36) Sagawa, M.; Fujimura, S.; Yamamoto, H.; Matsuura, Y.; Hiraga, K. Permanent magnet materials based on the rare earth-iron-boron tetragonal compounds. IEEE Transactions on Magnetics 1984, 20, 1584–1589.

(37) l’H´eretier, P.; Chaudou´et, P.; Madar, R.; Rouault, A.; S´enateur, J.; Fruchart, R. A new serie of ferromagnetic metallic hydrides of $\mathrm { N d } _ { 2 } \mathrm { F e } _ { 1 4 } \mathrm { B H } _ { x ^ { - } } \mathrm { t y p e } \ ( 0 < x < 5 )$ . CR Acad. Sci 1984, 299, 849–852.

(38) Herbst, J. F.; Croat, J. J.; Pinkerton, F. E.; Yelon, W. B. Relationships between crystal structure and magnetic properties in $\mathrm { N d _ { 2 } F e _ { 1 4 } B }$ . Physical Review B 1984, 29, 4176–4178.

(39) Salamakha, P.; Sologub, O.; Mazumdar, C.; Alleno, E.; No¨el, H.; Potel, M.; Godart, C. $\mathrm { N d N i _ { 4 } B }$ , new structure type of the ternary intermetallic borides. Journal of Alloys and Compounds 2003, 351, 190–195.

(40) Mizushima, K.; Jones, P.; Wiseman, P.; Goodenough, J. $\mathrm { L i } _ { x } \mathrm { C o O } _ { 2 } ~ ( 0 < x < - 1 )$ : A new cathode material for batteries of high energy density. Materials Research Bulletin 1980, 15, 783–789.

(41) Antolini, E. $\mathrm { L i C o O _ { 2 } } \mathrm { . }$ formation, structure, lithium and oxygen nonstoichiometry, electrochemical behaviour and transport properties. Solid State Ionics 2004, 170, 159–171.

(42) Luge, R.; Hoppe, R. Neues ¨uber Oxoferrate(III). I. Zur Kenntnis von $\mathrm { L i _ { 5 } F e O _ { 4 } }$ [1] Mit einer Notiz ¨uber Mischkristalle $\mathrm { N a } _ { 5 } \mathrm { F e } _ { 1 - x } \mathrm { G a } _ { x } \mathrm { O } _ { 4 }$ . Zeitschrift f¨ur anorganische und allgemeine Chemie 1984, 513, 141–150.

(43) Zhang, X.; Li, W.; Chen, H. High-Capacity $\mathrm { C u S i _ { 2 } P _ { 3 } }$ -Based Semisolid Anolyte for Redox Flow Batteries. ACS Applied Materials & Interfaces 2021, 13, 40552–40561, PMID: 34423636.

(44) Wang, P.; Ahmadpour, F.; Kolodiazhnyi, T.; Kracher, A.; Cranswick, L. M. D.; Mozharivskyj, Y. Composition, structure, bonding and thermoelectric properties of $\mathrm { ^ { 6 } C u T _ { 2 } P _ { 3 } } ^ { 3 }$ and $\mathrm { ^ { 6 } C u T _ { 4 } P _ { 3 } } ^ { 3 }$ , members of the $\mathrm { T } _ { 1 - x } ( \mathrm { C u P 3 } ) _ { x }$ series with T being Si and Ge. Dalton Trans. 2010, 39, 1105–1112.

(45) Li, W.; Ma, Q.; Shen, P.; Zhou, Y.; Soule, L.; Li, Y.; Wu, Y.; Zhang, H.; Liu, M. Yolkshell structured $\mathrm { C u S i _ { 2 } P _ { 3 } }$ @Graphene nanocomposite anode for long-life and high-rate lithium-ion batteries. Nano Energy 2021, 80, 105506.

(46) Materials Data on $\mathrm { C u S i _ { 2 } P _ { 3 } }$ by Materials Project. 2020,

(47) Kaiser, P.; Jeitschko, W. Preparation and crystal structure of the Copper Silicon Polyphosphide $\mathrm { C u } _ { 4 } \mathrm { S i P } _ { 8 }$ . Zeitschrift f¨ur anorganische und allgemeine Chemie 1996, 622, 53–56.

(48) Yox, P.; Lee, S. J.; Wang, L.-l.; Jing, D.; Kovnir, K. Crystal Structure and Properties of Layered Pnictides BaCuSi2P n3 $( P n = \mathrm { P } , \mathrm { A s } )$ . Inorganic Chemistry 2021, 60, 5627– 5634, PMID: 33794094.

(49) Momma, K.; Izumi, F. VESTA 3 for three-dimensional visualization of crystal, volumetric and morphology data. Journal of Applied Crystallography 2011, 44, 1272–1276.

# Supporting Information

Fine-tuning-Free Difusion Model with Adaptive Constraint Guidance for Inorganic Crystal Structure Generation

Auguste de Lambilly Vladimir Baturin David Portehault Guillaume Lambard Nataliya Sokolovska Florence d’Alch´e-Buc Jean-Claude Crivello

Corresponding authors: Guillaume Lambard (LAMBARD.Guillaume@nims.go.jp); Jean-Claude Crivello (jean-claude.crivello@cnrs.fr)

## Contents

1 Crystal representation 3   
2 Notation of classical diffusion process 4   
2.1 Forward Diffusion Process 4   
2.1.1 Position noising 4   
2.1.2 Atom type noising 4   
2.1.3 Lattice noising 5   
2.2 Reverse diffusion Process 5   
2.2.1 Score-based diffusion model with SDE 7   
2.2.2 Variance Preserving SDE (VPSDE) 8   
2.2.3 Variance Exploding SDE (VESDE) 8   
2.3 Predictor-Corrector Sampling 9   
2.4 Architecture of the model 10   
3 Guidance for diffusion models 10   
3.1 Classifier guidance 10   
3.2 Classifier-free guidance 10   
3.3 Training-Free Guidance 11   
4 Details of the developed guidance functions for solid generation 11   
4.1 Environment 12   
4.2 Energy above hull 13   
4.3 Inequality and more general constraints 14   
4.4 Combining multiple guidance objectives 14   
5 Postprocess pipeline 14

Guidance for difusion model implementation in crystal structure prediction is built upon a MatterGen module and is available for download at https://github.com/Inirius/ scout-matter.

Additional supporting information is provided in the supplementary materials below.

## 1 Crystal representation

Except the case of quasi-crystals, a defect-free crystalline solid is described by a unit cell that contains atoms and that repeats in all directions following symmetry operations. This unit cell is represented by a triplet: $U = ( X , A , L )$ , defined as follows:

• Fractional atomic coordinate : $X = ( x ^ { i } ) _ { i = 1 } ^ { n } \in [ 0 , 1 ] ^ { 3 \times n }$

• Atomic species : $A = ( a ^ { i } ) _ { i = 1 } ^ { n } \in \mathbb { A } ^ { n }$ where A is the list of all the atoms species

• Lattice : $L = ( a , b , c ) \in \mathbb { R } ^ { 3 \times 3 }$

The lattice is here composed of the three basis vectors of the unit cell also called primitive translation vectors. Then, the material is the repetition of the unit cell in all directions:

$$
M (U) = \{(L (x ^ {i} + m), a ^ {i}) \mid i \in [   [ 1, n ]   ], m \in \mathbb {Z} ^ {3} \}.
$$

More formally, in this work, what we will call here a solid corresponds to a Bravais lattice, and we use term lattice to denote the primitive vectors of this lattice.

However, for a given solid, the unit cell is not unique. Let us denote the equivalent relation between two unit cells that describe the same solid. The solid satisfies several invariances:

• Permutation: $\forall \sigma \in \mathfrak { S } _ { n } , M ( U ) = M ( \sigma ( X ) , \sigma ( A ) , L )$

• Translation : $\forall z \in \mathbb { R } ^ { 3 } , M ( U ) \sim M ( ( X + z \mod 1 _ { \mathbb { Z } ^ { 3 } } ) , A , L )$

• Rotation : $\forall O \in O _ { 3 } ( \mathbb { R } ) , M ( U ) \sim M ( X , A , O L )$

• Periodic cell choice : $\forall C \in \mathbb { Z } ^ { 3 \times 3 }$ triangular such that det $C = 1 , M ( U ) = M ( C ^ { - 1 } X , A , L C )$

• Supercell : $\forall ( k _ { i } ) _ { i = 1 } ^ { 3 } \in \mathbb { N } ^ { * 3 } , C = d i a g ( k _ { i } ) _ { i = 1 } ^ { 3 }$

$$
M (U) = M \left(\bigoplus_ {i \in \prod_ {l = 1} ^ {3} [   [ 0, k _ {l} - 1 ]   ]} C ^ {- 1} (X + i), \bigoplus_ {i = 1} ^ {\det C} A, L C\right)
$$

where $\oplus$ is the concatenation operator.

## 2 Notation of classical difusion process

## 2.1 Forward Difusion Process

The forward difusion process is the noising/corruption process. Here, for the solid, we assume that this process is independent, meaning it can be decomposed with separate noising processes for each atom position, atom type and for the lattice:

$$
q (M _ {t} | M _ {t - 1}) = \left(\prod_ {i = 1} ^ {n} q (x _ {t} ^ {i} | x _ {t - 1} ^ {i}) q (a _ {t} ^ {i} | a _ {t - 1} ^ {i})\right) q (L _ {t} | L _ {t - 1}).
$$

However, this independence hypothesis could be discussed, as the Cartesian coordinates of the atoms depend on both the fractional coordinate and the lattice. In Xie et al. (2022) for example, the Cartesian coordinates are chosen instead of the fractional ones, but this is not suited for this framework because the lattice also evolves, so atom coordinates could go outside the unit cell.

We then describe independently each forward difusion process.

## 2.1.1 Position noising

The positions are translation invariant, and the difusion process should stay within $[ 0 , 1 )$ so a wrapped normal distribution is used. More specifically. It behaves like a Gaussian distribution around each equivalent position that is wrapped afterward:

$$
q (x _ {t} \mid x _ {t - 1}) \propto \sum_ {k \in \mathbb {Z} ^ {3}} \exp \left(- \frac {\| x _ {t} - x _ {t - 1} + k \| ^ {2}}{2 (\sigma_ {t} ^ {2} - \sigma_ {t - 1} ^ {2})}\right).
$$

## 2.1.2 Atom type noising

The atom type is in a discrete set ${ \mathcal { A } } .$ . Therefore, the noising process uses a discrete denoising difusion probabilistic model (D3PM). It is a Markov process with an absorbing state [MASK] corresponding to the absence of an atom at this coordinate:

$$
\begin{array}{c} {q (a _ {t} \mid a _ {t - 1}) = \mathrm{Cat} (a _ {t - 1} Q _ {t}),} \\ {\mathrm{where} \forall x, y \in \mathcal {A} \cup \{[ M A S K ] \}, [ Q _ {t} ] _ {x y} = q (a _ {t} = y \mid a _ {t - 1} = x)} \end{array}
$$

Cat is defined as $: X \sim \operatorname { C a t } ( p ) , \quad p \in \Delta ^ { d - 1 }$ , where $\Delta ^ { d - 1 } = \big \{ p \in \mathbb { R } ^ { d } : p _ { i } \geq 0 , \sum _ { i = 1 } ^ { d } p _ { i } = 1 \big \}$ is the probability simplex. The distribution Cat(p) is supported on the canonical one-hot vectors $\{ e _ { 1 } , \ldots , e _ { d } \} \subset \mathbb { R } ^ { d }$ with

$$
\operatorname * {P r} [ X = e _ {i} ] = p _ {i}, \quad i \in [ 1, d ].
$$

Note that the probability of change could depend on the timestep.

## 2.1.3 Lattice noising

The lattice is rotation invariant, therefore, instead of noise $L _ { t }$ directly, a rotation matrix $O \in S O _ { 3 } ( \mathbb { R } )$ is fixed to decompose : $L _ { t } = O \hat { L } _ { t }$ , with $\hat { L } _ { t }$ symmetric. The noising process is therefore:

$$
q (L _ {t} \mid L _ {t - 1}) = q (\hat {L} _ {t} \mid \hat {L} _ {t - 1}) = \mathcal {N} (\alpha_ {t} \hat {L} _ {t - 1}; \sigma_ {t} ^ {2} \mathbf {I}).
$$

Unfortunately, the simple Gaussian distribution tends to give overly flat lattices. Therefore, to avoid such noisy cells, a tendency toward a cubic lattice is added:

$$
q (\hat {L} _ {t} | \hat {L} _ {t - 1}) = \mathcal {N} (\alpha_ {t} \hat {L} _ {t - 1} + (1 - \alpha_ {t}) \sqrt [ 3 ]{n c} I _ {3}; \sigma_ {t} ^ {2} (n \nu) ^ {\frac {2}{3}} I _ {3}),
$$

where C is the inverse of the desired density and ν is a noise constant.

## 2.2 Reverse difusion Process

The reverse difusion process is the denoising part of the difusion model. In this section, we consider a general case of a Gaussian forward difusion process: $z _ { t } | z _ { t - 1 } \sim \mathcal { N } ( a _ { t } z _ { t - 1 } , b _ { t } ^ { 2 } \mathbf { I } )$ . In most of the paper, a special case where $a _ { t } ^ { 2 } + b _ { t } ^ { 2 } = 1$ is considered, which corresponds to the variance-preserving case. However, we also need the formula for the variance exploding case $( a _ { t } = 1 , \ b _ { t } ^ { 2 } = \sigma _ { t } ^ { 2 } - \sigma _ { t - 1 } ^ { 2 } )$ We can compute $z _ { t } | z _ { 0 } \mathrm { . }$

$$
\begin{array}{l} z _ {t} = a _ {t} z _ {t - 1} + b _ {t} \epsilon_ {t} \quad \text {where} \epsilon_ {t} \sim \mathcal {N} (0, \mathbf {I}) \\ = a _ {t} a _ {t - 1} z _ {t - 2} + (a _ {t} b _ {t - 1} \epsilon_ {t - 1} + b _ {t} \epsilon_ {t}) \\ = \dots \\ = \left(\prod_ {i = 1} ^ {t} a _ {i}\right) z _ {0} + \sum_ {i = 1} ^ {t} b _ {i} \left(\prod_ {j = i + 1} ^ {t} a _ {j}\right) \epsilon_ {i}. \end{array}
$$

Therefore, due to the mutual independence of $( \epsilon _ { i } ) _ { i = 1 } ^ { t }$ , we have:

$$
z _ {t} | z _ {0} \sim \mathcal {N} \left(\left(\prod_ {i = 1} ^ {t} a _ {i}\right) z _ {0}; \left(\sum_ {i = 1} ^ {t} b _ {i} ^ {2} \prod_ {j = i + 1} ^ {t} a _ {j} ^ {2}\right) \mathbf {I}\right).
$$

For the sake of simplicity, we note: $z _ { t } | z _ { 0 } \sim \mathcal { N } ( \alpha _ { t } z _ { 0 } ; \sigma _ { t } ^ { 2 } \mathbf { I } )$ . With this notation, we get for $z _ { t } | z _ { t - 1 }$ , by reversing the formula:

$$
z _ {t} | z _ {t - 1} \sim \mathcal {N} \left(\frac {\alpha_ {t}}{\alpha_ {t - 1}} z _ {t - 1}; \left(\sigma_ {t} ^ {2} - \sigma_ {t - 1} ^ {2} \frac {\alpha_ {t} ^ {2}}{\alpha_ {t - 1} ^ {2}}\right) \mathbf {I}\right).
$$

So this gives the formulas:

$$
\left\{ \begin{array}{l l} a _ {t} & = \frac {\alpha_ {t}}{\alpha_ {t - 1}} \\ b _ {t} ^ {2} & = \sigma_ {t} ^ {2} - \sigma_ {t - 1} ^ {2} \frac {\alpha_ {t} ^ {2}}{\alpha_ {t - 1} ^ {2}}. \end{array} \right.
$$

Unfortunately, in general this formula is untractable. However, conditioning over $z _ { 0 }$ makes it tractable:

$$
\begin{array}{r l} & {\log q (z _ {t - 1} | z _ {t}, z _ {0}) = \log q (z _ {t} | z _ {t - 1}, z _ {0}) + \log q (z _ {t - 1} | z _ {0}) - \log q (z _ {t} | z _ {0})} \\ & {\qquad = \log q (z _ {t} | z _ {t - 1}) - \frac {\| z _ {t - 1} - \alpha_ {t - 1} z _ {0} \| ^ {2}}{2 \sigma_ {t - 1} ^ {2}} + \frac {\| z _ {t} - \alpha_ {t} z _ {0} \| ^ {2}}{2 \sigma_ {t} ^ {2}} + K _ {1} \quad (\mathrm{Markovproperty})} \\ & {\qquad = - \frac {\| z _ {t} - a _ {t} z _ {t - 1} \| ^ {2}}{2 b _ {t} ^ {2}} - \frac {\| z _ {t - 1} - \alpha_ {t - 1} z _ {0} \| ^ {2}}{2 \sigma_ {t - 1} ^ {2}} + \frac {\| z _ {t} - \alpha_ {t} z _ {0} \| ^ {2}}{2 \sigma_ {t} ^ {2}} + K _ {2}} \\ & {\qquad = - \frac {1}{2} \left(\frac {\sigma_ {t} ^ {2} / \sigma_ {t - 1} ^ {2}}{b _ {t} ^ {2}} z _ {t - 1} ^ {2} - \left\langle \frac {a _ {t}}{b _ {t} ^ {2}} z _ {t} + \frac {\alpha_ {t - 1}}{\sigma_ {t - 1} ^ {2}} z _ {0} \middle | z _ {t - 1} \right\rangle\right) + K _ {3} (z _ {t}, z _ {0}).} \end{array}
$$

However, $z _ { 0 }$ is not known before the end of the process, so it should be replaced by $z _ { 0 } = \frac { z _ { t } - \sigma _ { t } \varepsilon _ { t } } { \alpha _ { t } }$ , which gives:

$$
\begin{array}{r} \log q (z _ {t - 1} | z _ {t}, z _ {0}) = - \frac {1}{2} \left(\frac {\sigma_ {t} ^ {2} / \sigma_ {t - 1} ^ {2}}{b _ {t} ^ {2}} z _ {t - 1} ^ {2} - \frac {1}{a _ {t}} \left\langle \frac {\sigma_ {t} ^ {2} / \sigma_ {t - 1} ^ {2}}{b _ {t} ^ {2}} z _ {t} - \frac {\sigma_ {t}}{\sigma_ {t - 1} ^ {2}} \varepsilon_ {t} \bigg | z _ {t - 1} \right\rangle\right) + K _ {3} (z _ {t}, z _ {0}) \\ = - \frac {1}{2} \cdot \frac {\sigma_ {t} ^ {2} / \sigma_ {t - 1} ^ {2}}{b _ {t} ^ {2}} \left(z _ {t - 1} ^ {2} - \frac {1}{a _ {t}} \left\langle z _ {t} - \frac {b _ {t} ^ {2}}{\sigma_ {t}} \varepsilon_ {t} | z _ {t - 1} \right\rangle\right) + K _ {4} (z _ {t}, z _ {0}). \end{array}
$$

Now, it is clear that unless $\varepsilon _ { t }$ is known, this distribution remains untractable. This is the reason why a neural network is trained to predict $\varepsilon _ { t }$ from $z _ { t }$ and t. This neural network is named the noise network, and is denoted by $\varepsilon _ { \theta } : ( z _ { t } , t ) \mapsto \varepsilon _ { \theta } ( z _ { t } , t )$ , parametrized with θ.

Another approach Song and Ermon (2019) uses the score, which is defined as :

$$
\begin{array}{r l} & {\nabla_ {z _ {t}} \log q (z _ {t}) = \nabla_ {z _ {t}} \mathbb {E} _ {q (z _ {0})} [ \log q (z _ {t} | z _ {0}) ]} \\ & {\quad = \mathbb {E} _ {q (z _ {0})} [ \nabla_ {z _ {t}} \log q (z _ {t} | z _ {0}) ]} \\ & {\quad = \mathbb {E} _ {q (z _ {0})} \left[ - \frac {z _ {t} - \alpha_ {t} z _ {0}}{\sigma_ {t} ^ {2}} \right]} \\ & {\quad = \mathbb {E} _ {q (z _ {0})} \left[ - \frac {\varepsilon_ {t}}{\sigma_ {t}} \right].} \end{array}
$$

Therefore, the score network $s _ { \theta } : ( z _ { t } , t ) \mapsto s _ { \theta } ( z _ { t } , t )$ , in charge of approximating the score, is related to the noise network with:

$$
s _ {\theta} (z _ {t}, t) \approx \nabla_ {z _ {t}} \log q (z _ {t}) = \mathbb {E} _ {q (z _ {0})} \left[ - \frac {\varepsilon_ {t}}{\sigma_ {t}} \right] \approx \mathbb {E} _ {q (z _ {0})} \left[ - \frac {\varepsilon_ {\theta} (z _ {t} , t)}{\sigma_ {t}} \right] = - \frac {\varepsilon_ {\theta} (z _ {t} , t)}{\sigma_ {t}}.
$$

Depending on the structure of the object to generate, this neural network can have diferent architecture.

The parameters $\alpha _ { t } , \sigma _ { t }$ can have diferent profiles. We describe two kinds: Variance Preserving (VP) and Variance Exploding (VE). But first, let us describe more specifically the generative model used here based on Stochastic Diferential Equations (SDE).

## 2.2.1 Score-based difusion model with SDE

The core idea of using SDE for difusion models Song et al. (2021) is to transform the discrete process into a continuous process. For the general case, we have:

$$
\begin{array}{l l} z _ {t} = a _ {t} \cdot z _ {t - 1} + b _ {t} \cdot \epsilon_ {t} & \text {where} \epsilon_ {t} \sim \mathcal {N} (0, \mathbf {I}) \\ \downarrow \quad \downarrow \quad \downarrow \quad \downarrow \quad \downarrow \\ \mathrm{d} x = \tilde {a} (t) x \mathrm{d} t + \tilde {b} (t) \mathrm{d} w & \text {where} w \text {is a Wiener process.} \end{array}
$$

So that this transformation makes sense, we should consider that for $i \in [ 1 , N ] \colon x \left( { \frac { i } { N } } \right) =$ $x _ { i }$ and consider the case $N \to + \infty$ . Let us write:

$$
\begin{array}{l}\int_ {(i - 1) / N} ^ {i / N} \mathrm{d} x = \int_ {(i - 1) / N} ^ {i / N} \tilde {a} (t) x \mathrm{d} t + \int_ {(i - 1) / N} ^ {i / N} \tilde {b} (t) \mathrm{d} w\\x _ {i} - x _ {i - 1} = \int_ {(i - 1) / N} ^ {i / N} \tilde {a} (t) x \mathrm{d} t + \sqrt {\int_ {(i - 1) / N} ^ {i / N} \tilde {b} (t) ^ {2} \mathrm{d} t} \cdot \epsilon_ {t} \quad \text {where} \epsilon_ {t} \sim \mathcal {N} (0, \mathbf {I})\\x _ {i} - x _ {i - 1} \stackrel {{N \rightarrow + \infty}} {{=}} \tilde {a} \left(\frac {i}{N}\right) x _ {i - 1} \frac {1}{N} + \sqrt {\tilde {b} \left(\frac {i}{N}\right) ^ {2} \frac {1}{N}} \cdot \epsilon_ {t} + o (\frac {1}{N})\\x _ {i} = \left(1 + \tilde {a} \left(\frac {i}{N}\right) \cdot \frac {1}{N}\right) x _ {i - 1} + \tilde {b} \left(\frac {i}{N}\right) \frac {1}{\sqrt {N}} \cdot \epsilon_ {t} + o (\frac {1}{N})\end{array}
$$

Therefore, we can now draw the link between the continuous and discrete formulas:

$$
\bullet a _ {i} = 1 + \tilde {a} \left(\frac {i}{N}\right) \cdot \frac {1}{N},
$$

$$
\bullet b _ {i} = \tilde {b} \left(\frac {i}{N}\right) \frac {1}{\sqrt {N}}.
$$

By integrating the SDE we can find the continuous forward corruption process for $s < t$

$$
x _ {t} | x _ {s} \sim \mathcal {N} \bigg (\frac {\tilde {\alpha} _ {t}}{\tilde {\alpha} _ {s}} x _ {s}, \tilde {\sigma} _ {t} ^ {2} - \frac {\tilde {\alpha} _ {t} ^ {2}}{\tilde {\alpha} _ {s} ^ {2}} \tilde {\sigma} _ {s} ^ {2} \bigg),
$$

where for all $t \in \mathbb { R }$

$$
\bullet \tilde {\alpha} (t) = e ^ {\int_ {0} ^ {t} \tilde {a} (u) \mathrm{d} u}
$$

$$
\bullet \tilde {\sigma} (t) ^ {2} = \int_ {0} ^ {t} \tilde {b} (u) ^ {2} e ^ {\int_ {u} ^ {t} \tilde {a} (v) \mathrm{d} v} \mathrm{d} u.
$$

With the same reasoning as in the discrete case, we can compute the new formula for the reverse difusion process:

$$
x _ {s} | x _ {t} \sim \mathcal {N} \left(\frac {\tilde {\alpha} _ {s}}{\tilde {\alpha} _ {t}} \left(x _ {t} + \left(\tilde {\sigma} _ {t} ^ {2} - \frac {\tilde {\sigma} _ {s} ^ {2} \tilde {\alpha} _ {t} ^ {2}}{\tilde {\alpha} _ {s} ^ {2}}\right) s _ {\theta} (x _ {t}, t)\right), \frac {\tilde {\sigma} _ {s} ^ {2}}{\tilde {\sigma} _ {t} ^ {2}} \left(\tilde {\sigma} _ {t} ^ {2} - \tilde {\sigma} _ {s} ^ {2} \frac {\tilde {\alpha} _ {t} ^ {2}}{\tilde {\alpha} _ {s} ^ {2}}\right)\right).\tag{1}
$$

## 2.2.2 Variance Preserving SDE (VPSDE)

In the variance preserving case, as the name indicates, the aim is to avoid that $x _ { t }$ becomes too big and keep the variance lower than 1. The parameters are: $\left\{ \begin{array} { l l } { a _ { i } } & { = \sqrt { 1 - \beta _ { i } } } \\ { b _ { i } } & { = \sqrt { \beta _ { i } } . } \end{array} \right.$ When transforming it into a continuous process, we get: $\left\{ \begin{array} { l l } { \displaystyle { \tilde { a } \left( \frac { \dot { i } } { N } \right) } } & { = N ( \sqrt { 1 - \beta _ { i } } - 1 ) } \\ { \displaystyle { \tilde { b } \left( \frac { i } { N } \right) } } & { = \sqrt { N \beta _ { i } } . } \end{array} \right.$ We now assume that $N \beta _ { i } \xrightarrow [ N ] { } \beta ( t )$ . Usually the choice for $\begin{array} { r } { \dot { \beta } ( t ) \mathrm { ~ i s ~ } \dot { \beta } : t \mapsto ( 1 - t ) \beta _ { 0 } + t \beta _ { 1 } } \end{array}$ This leads to: $N ( \sqrt { 1 - \beta _ { i } } - 1 ) \underset { \frac { i } { N }  t } { = } N ( \sqrt { 1 - \frac { \beta ( t ) } { N } + o ( \frac { 1 } { N } ) } - 1 ) \underset { \frac { i } { N }  t } { = } N \cdot ( - \frac { \beta ( t ) } { 2 N } ) \underset { \frac { i } { N }  t } { = } - \frac { 1 } { 2 } \beta ( t )$ We can summarize the VPSDE case: $\begin{array} { r } { \left\{ \begin{array} { l l } { \displaystyle d x = - \frac 1 2 \beta ( t ) x d t + \sqrt { \beta ( t ) } d w } \\ { \displaystyle \beta ( t ) = ( 1 - t ) \beta _ { 0 } + t \beta _ { 1 } } \\ { \displaystyle x _ { t } | x _ { 0 } \sim \mathcal { N } \left( x _ { 0 } e ^ { - \displaystyle \frac 1 2 \displaystyle \int _ { 0 } ^ { t } \beta ( u ) d u } \ ; I \left( 1 - e ^ { - \displaystyle \int _ { 0 } ^ { t } \beta ( u ) d u } \right) \right) } \end{array} \right. } \end{array}$

## 2.2.3 Variance Exploding SDE (VESDE)

Unlike the VPSDE case, the aim of the VESDE is to have a variance that increases from $\sigma _ { 0 }$ to $\sigma _ { 1 }$ . The parameters are: $\left\{ \begin{array} { l l } { a _ { i } } & { = 1 , } \\ { b _ { i } } & { = \sqrt { \sigma _ { i } ^ { 2 } - \sigma _ { i - 1 } ^ { 2 } } . } \end{array} \right.$ When transforming it into a continuous process, we get: $\left\{ \begin{array} { l l } { \displaystyle \tilde { a } \left( \frac { i } { N } \right) } & { = 0 , } \\ { \displaystyle \tilde { b } \left( \frac { i } { N } \right) } & { = \sqrt { N \sigma _ { i } ^ { 2 } - N \sigma _ { i - 1 } ^ { 2 } } . } \end{array} \right.$ We assume that $\sigma _ { i } \xrightarrow [ \frac { i } { N }  t ] { } \sigma ( t )$ . Usually, by choosing $\sigma : t \mapsto \sigma _ { 0 } \left( { \frac { \sigma _ { 1 } } { \sigma _ { 0 } } } \right) ^$ t . This leads to: $N ( \sigma _ { i } ^ { 2 } - \sigma _ { i - 1 } ^ { 2 } ) \underset { \frac { i } { N }  t } { = } N ( \frac { \mathrm { d } \sigma ^ { 2 } ( t ) } { \mathrm { d } t } \cdot \frac { 1 } { N } + o ( \frac { 1 } { N } ) ) \underset { \frac { i } { N }  t } { = } \frac { \mathrm { d } \sigma ^ { 2 } ( t ) } { \mathrm { d } t } + o ( 1 )$ We can summarize the VESDE case: $\{ \begin{array} { l l } { \displaystyle d x = \sqrt { \frac { d \sigma ^ { 2 } ( t ) } { d t } } d w , } \\ { \displaystyle \sigma ^ { 2 } ( t ) = \sigma _ { 0 } ^ { 2 } ( \frac { \sigma _ { 1 } } { \sigma _ { 0 } } ) ^ { 2 t } , } \\ { \displaystyle x _ { t } | x _ { 0 } \sim \mathcal { N } ( x _ { 0 } ; ( \sigma ^ { 2 } ( t ) - \sigma _ { \mathrm { - } } ^ { } } \end{array} $ <sup>2</sup><sub>0</sub>)I) .

## 2.3 Predictor-Corrector Sampling

The predictor-corrector sampler was introduced in Song et al. (2021) to correct errors in the evolution of the discretized reverse-time SDE, so it is an improvement of the simple denoising process that only uses the reverse difusion formula 1. It is composed of a corrector and a predictor. The corrector uses a Monte-Carlo Markov Chain (MCMC) score-based approach by correcting the marginal distribution of the estimated sample given by the predictor, which comes from the reverse difusion process SDE formula (1).

The overall algorithm is presented thereafter as Algorithm 1.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1: Predictor-Corrector Sampling.

Input: N : number of denoising steps (discretization steps for the reverse-time SDE)

 $n_{c}$  : number of corrector steps

for i = N to 1 do

 $z_{i-1} \leftarrow \text{Predictor}(z_{i})$ 

for j = 1 to  $n_{c}$  do

 $z_{i} \leftarrow \text{Corrector}(z_{i})$ 

return  $z_{0}$
</div>

## The predictor step

The predictor function can be any sampling method that computes $z _ { i - 1 } | z _ { i }$ , either random or deterministic. In our case, this computation uses the reverse difusion equation 1, which is random to enable more diversity in the generated samples. However, a deterministic method could be useful when reproducibility is needed.

## The corrector step

As for the predictor step, several algorithms can be used in the corrector step. In the MatterGen code, Langevin steps are used as corrector step:

$$
x _ {t - 1} = x _ {t} + \delta \cdot s _ {\theta} (x _ {t}, t) + \sqrt {2 \cdot \delta} \cdot \varepsilon_ {t},
$$

where $\varepsilon _ { t } \sim \mathcal { N } ( 0 , \mathbf { I } )$ , and the step size $\delta$ is defined as follows:

$$
\delta = \min (2 \alpha_ {t} \left(r \frac {\| \varepsilon_ {t} \|}{\| s _ {\theta} (x _ {t} , t) \|}\right) ^ {2}, \bar {\delta}),
$$

with $\bar { \delta }$ being the maximum step size (1 here), and $r ,$ the signal-to-noise ratio (0.2 here).

This algorithm is the Corrector algorithm (VPSDE) from Song et al. (2021). It serves as a stochastic refinement step, repeatedly pulling samples closer to high-density regions of the data distribution, thus compensating for discretization errors made by the predictor and improving sample quality.

## 2.4 Architecture of the model

Having described more precisely each part of the difusion models for material generation, we will focus more precisely on the one we will use: MatterGen.

MatterGen exploits an SE(3)-equivariant graph neural network based on the GemNet architecture Gasteiger et al. (2021) to predict scores for the lattice, atom positions, and atom types during the denoising process. The model adapts GemNet-dT, the non-conservative force prediction variant of GemNet, which eficiently captures directional, two-body, and three-body interactions to ensure SO(3)-equivariance. MatterGen employs four messagepassing layers, a $7 \mathrm { \AA }$ cutof radius for neighbor list construction, and sets hidden node and edge feature dimensions to 512. Ideally, this cutof radius should be dependent on the atom type. However we chose to keep it fixed so that the results can be compared. It is trained to predict Cartesian coordinate scores that are equivariant to rotation and permutation, invariant to translation, and subsequently transforms these scores into fractional coordinates.

## 3 Guidance for difusion models

In this section, we describe the main ways to guide a difusion process.

## 3.1 Classifier guidance

This guidance introduced in Dhariwal and Nichol (2021) is based on a classifier $f _ { \phi }$ that is trained to classify the noisy sample $z _ { t }$ with respect to the property C. The term ”classifier” is employed here because usually the property C is a class label for $z _ { t }$ . In this context:

$$
\nabla_ {z _ {t}} \log q (c | z _ {t}) \approx \nabla_ {z _ {t}} \log f _ {\phi} (C, z _ {t}, t)
$$

The weakness of this method is that it needs an accurate and eficient classifier that obtains decent accuracy for noisy samples at each timestep. It is therefore generally impossible to use of-the-shelf classifier network, as those are trained on existing stable materials, so for a noisy sample the classification error increases. With a bad classification, the guidance becomes erratic.

## 3.2 Classifier-free guidance

To address the issue of designing a classifier, in Ho and Salimans (2021) the authors came up with a way to avoid its use. Using the Bayes rules:

$$
\nabla_ {z _ {t}} \log q (c | z _ {t}) = \nabla_ {z _ {t}} \log q (z _ {t} | c) - \nabla_ {z _ {t}} \log q (z _ {t})
$$

The model is therefore trained as a conditional score model with the condition $C$ as an input so that: $s _ { \theta } ( z _ { t } , t , c ) = \nabla _ { z _ { t } } \log q ( z _ { t } | c )$ . Therefore, with an empty condition, we retrieve the unconditional score model $: \ s _ { \theta } ( z _ { t } , t , \emptyset ) = \nabla _ { z _ { t } } \log q ( z _ { t } )$ . However, if this approximation is used directly, the term $\nabla _ { z _ { t } } \log { q ( z _ { t } ) }$ vanishes and only the conditional model remains.

Therefore, the guidance scale $\gamma$ is used to control a trade-of between the conditional and unconditional models:

$$
\begin{array}{r} \nabla_ {z _ {t}} \log q (z _ {t}, c) = s _ {\theta} (z _ {t}, t, \emptyset) + \gamma (s _ {\theta} (z _ {t}, t, c) - s _ {\theta} (z _ {t}, t, \emptyset)) \\ = (1 - \gamma) s _ {\theta} (z _ {t}, t, \emptyset) + \gamma s _ {\theta} (z _ {t}, t, c) \end{array}
$$

$\gamma = 0$ corresponds to the unconditional model, and $\gamma = 1$ to the conditional model. The innovation of the classifier-free guidance is to use $\gamma > 1$ , which leads to significantly better alignment with the conditioning signal, but at the cost of a lack of diversity.

## 3.3 Training-Free Guidance

The most recent improvement in guidance methods for difusion models that do not require retraining is the unified Training-Free Guidance (TFG) Ye et al. (2024). This work proposes a unified framework that brings together various training-free guidance techniques used in difusion models. Overall the method is almost exactly the same as the Universal Guidance, the only diference lies in the guidance function. In order to avoid local issues with its gradient, this method replaces f with a time-dependent smooth function $\tilde { f } _ { t }$ instead of:

$$
\tilde {f} _ {t} (x) = \mathbb {E} _ {\delta \sim \mathcal {N} (0, I)} [ f (x + \gamma \sigma_ {t} \delta) ].
$$

Called Implicit Dynamic, the expectation is approximated using a Monte Carlo method. However, reducing the number of Monte Carlo samples does not hurt performance much, suggesting that it is not the precise estimation that matters here, but the noise-driven dynamics.

We choose not to use this additional method, since, as shown in the analysis of the selfrecurrence loop, the score is already averaged with a random dynamics in this self-recurrence loop by averaging the score over all the $z _ { t } ^ { i }$

## 4 Details of the developed guidance functions for solid generation

We have developed some guidance functions for solid generation. Simple guidance functions like a target cell volume, choice of the chemical environment (nature and number of first neighbors environment) have been implemented. The results of the tests on selected casestudies are presented in the main text. The guidance functions should be diferentiable to be compatible with our algorithm. Because we used Pytorch Paszke et al. (2019), the gradient is automatically calculated with torch.autograd as long as the function is rightly implemented. The parameters on which the derivative is computed should have requires grad $\ d s = T r u e ,$ and every operations should be done so that the grad fn is kept all along. This last requirement is easy to satisfy when using machine learning predictor, only minor adaptations are needed. However for already existing functions written with numpy, the code must be entirely rewritten using Pytorch in order to be used eficiently as a guidance function.

To support material generation within our framework, we have developed several dedicated guidance functions. These functions address specific objectives, such as controlling local atomic environments, ensuring material stability, and handling multi-objective optimization. Our difusion-guidance implementation built on top of MatterGen is available at: https://github.com/Inirius/scout-matter.

## 4.1 Environment

The environment loss computes the average number of atoms of type B in the neighborhood of atoms of type A, both atoms can be of the same nature, chemical element, so B can be equal to $A ,$ , under a certain distance and compare it to a predefined objective. Such condition will be written $A - B : n$ , where n is the desired objective.

More intuitively, the property that is targeted is the number of atoms in the first coordination shell of a given chemical-type. The loss used between the computed number and the objective $C$ can be l1, l2 or huber. We recall that the huber loss is $\ell _ { \delta } ( a ) \ =$ $\int { \frac { 1 } { 2 } } a ^ { 2 }$ for $| a | \leq \delta ,$ 8 with the parameter $\delta > 0$ , which controls the switch between $\begin{array} { r } {   \delta \cdot ( \vert a \vert - \frac { 1 } { 2 } \delta )  } \end{array}$ otherwise.

the quadratic and the linear behaviors.

$$
\ell (C, f (\hat {z} _ {0 | t})) = \left\{ \begin{array}{l l} \| c - f (\hat {z} _ {0 | t}) \| _ {1} & \text { for } l 1 \\ \| c - f (\hat {z} _ {0 | t}) \| _ {2} & \text { for } l 2 \\ \ell_ {\delta} (c - f (\hat {z} _ {0 | t})) & \text { for   huber   with } \delta = 1. 5 \end{array} \right.
$$

The goal of this guidance function is to enforce one specific environment around type A atoms.

![](images/c12bdf58b2efebf6980663e2e2cc90be1d4695b8b724f42338bc3603b87ff468.jpg)  
Figure 1: Schematic representation of the atoms smearing.

Technically speaking, it computes a diferentiable species-pair value $f ( \hat { z } _ { 0 \mid t } ) = [ A , B ]$ under periodic boundary conditions (PBC):

$$
[ A, B ] = \frac {1}{| \mathcal {A} _ {A} |} \sum_ {i \in \mathcal {A} _ {A}} \sum_ {j \in \mathcal {A} _ {B}} g (d _ {i j}),
$$

Where $\mathcal { A } _ { X }$ is the set of atoms of type $X , d _ { i j }$ is the distance between the atoms i and $j , g ( d )$ is either:

• Gaussian: $\begin{array} { r } { \exp \left( - \left( \frac { d } { \sigma } \right) ^ { 2 } \right) } \end{array}$

• Soft-cutof: $\sigma \left( \alpha \cdot ( R _ { \mathrm { c u t } } - d ) \right)$ ),

where $\sigma$ is the sigmoid function $: \sigma ( x ) = \frac { 1 } { 1 + e ^ { - x } }$ , and α a sharpness parameter for the sigmoid. We chose to use the soft-cutof function to handle more precisely the cutof.

This smoothing method enables to have a diferentiable function that corresponds to the desired property of counting the number of atoms of type B in vicinity of the type A atoms.

Noting that this loss guide toward the average neighborhood, it is possible to get undesired results due to averaging. For example, when guiding toward 4 neighbors, one material could get half of type A atoms with 2 neighbors, and half with 6. To face this issue, we came up with a more general loss. By considering the (discrete) distribution of the neighborhood of type A atoms, it can be compared to a desired distribution that can control the fraction of each desired environment. The loss is here a divergence between the two distributions.

However, because the number of atoms is not directly computed but rather approximated smoothly, the choice of the divergence is important. Indeed, the absolute continuity of the desired distribution with respect to the computed one is needed for the KL divergence. So it could not be used. Therefore, divergences like Wasserstein metric or Jensen-Shannon divergence should rather be used.

## 4.2 Energy above hull

The convex hull is the lower envelope of formation energies over composition. For guidance, we directly use the energy above the convex hull (i.e., the deviation from the hull) as the guidance function:

$$
\ell (C, f (\hat {z} _ {0 | t})) = E _ {\mathrm{ch}} (\hat {z} _ {0 | t})
$$

Indeed, the lower the energy, the more stable the solid is. The exact energy being really costly to compute, we use an of-the-shelf estimator from Microsoft: MatterSim Yang et al. (2024) (unlike the GRACE estimator used for postprocessing). Some adaptations were needed due to incompatibilities with the dependencies and also because it was designed for numpy. The energy on the convex hull is subtracted according to the composition of $\hat { z } _ { 0 \mid t }$ by using the known databases. The databases used were the classical DFT database used by the community: Alexandria Schmidt et al. (2024), Materials Project Jain et al. (2013) and OQMD Kirklin et al. (2015).

Several guided energy optimization runs were also tested but are not included in the main manuscript. Specifically, we attempted to bias the generation process toward structures lying below the convex hull, i.e., thermodynamically stable phases, for several chemical systems. However, neither the distribution nor the statistical metrics of the generated structures changed significantly compared to the reference model, such as MatterGen. This result further confirms that MatterGen was originally trained on stable structures selected within 10 meV of the convex hull and therefore naturally tends to generate crystal structures with the lowest possible energy for a given composition.

## 4.3 Inequality and more general constraints

Our framework until this point was mainly focused on equality constraints, with ℓ being a diference measure between the objective C and the estimated property $f ( \hat { z } _ { 0 \mid t }$ , either a distance or a divergence. However, for inequality constraints, the objective C is no more a point, in the same space as $f ( \hat { z } _ { 0 \mid t }$ but rather a set of desired points. Therefore, the best solution would be to use the distance between a point y and a set  defined as follows:

$$
\ell (\mathcal {C}, y) = \min _ {c \in \mathcal {C}} \ell (C, y)
$$

With this broader definition, the objective can be a set of objectives $\mathcal { C }$

## 4.4 Combining multiple guidance objectives

One might have multiple desired structural features for the solids to generate. We came up with a simple way to handle this, which is working with C as a multi-dimension objective. More precisely, C has dimension d equal to the number of desired properties. Then, assuming that $( \ell _ { i } ) _ { i = 1 } ^ { d }$ are the losses for each of these properties, and $f = ( f _ { i } ) _ { i = 1 } ^ { d }$ the function that computes the desired properties, the final loss needs to be real-valued. So they need to be combined. We then defined:

$$
\ell (C, f (\hat {z} _ {0 | t}) = \| (\ell_ {i} (c _ {i}, f _ {i} (\hat {z} _ {0 | t}) \| _ {1}
$$

The choice of the norm $\| \cdot \| _ { 1 }$ is arbitrary, other norms might be used for combining the losses.

## 5 Postprocess pipeline

To assess the quality of generated structures we developed a postprocess workflow as shown in Fig.2.

After parsing the data into the in-house data format (1), we perform a symmetrization procedure (2) using the spglib packageTogo et al. (2024). This step is necessary because the generated structures frequently appear with $C _ { 1 }$ symmetry, although they are in fact only slightly distorted variants of structures with higher symmetry. We then screen the structures for unphysically short interatomic distances (3). Subsequently, duplicate entries are removed by means of a fingerprint-based similarity analysis (4), where the fingerprint is constructed from radial distribution functionsValle and Oganov (2010).

To place the results in the context of existing knowledge, the generated structures are compared against reference databases. In the present study, we use the AlexandriaSchmidt et al. (2024), OQMDKirklin et al. (2015), and Materials ProjectJain et al. (2013) databases. The corresponding procedure (5) consists of sequentially querying these three databases and retaining only those structures that have not been encountered previously. This filtering is performed using the same similarity-analysis approach as in step (4). Prior to deduplication, we optionally exclude entries lying more than 0.5 eV/atom above the convex hull, based on the energies reported in the databases themselves. This is motivated by our primary interest in assessing how newly generated low-energy candidate structures are positioned relative to the reference convex hull. Finally, we perform joint energy estimation and calculate the energies above the reference-based convex-hull (7).

![](images/5fbe036e9c4e7e57bcfe19185138a8718554f9ed3c65ebc1996bfe77dca0a46d.jpg)  
Figure 2: Postprocessing workflow for generated samples.

## References

Xie, T.; Fu, X.; Ganea, O.-E.; Barzilay, R.; Jaakkola, T. S. Crystal Difusion Variational Autoencoder for Periodic Material Generation. International Conference on Learning Representations. 2022.

Song, Y.; Ermon, S. Proceedings of the 33rd International Conference on Neural Information Processing Systems; Curran Associates Inc.: Red Hook, NY, USA, 2019.

Song, Y.; Sohl-Dickstein, J.; Kingma, D. P.; Kumar, A.; Ermon, S.; Poole, B. Score-Based Generative Modeling through Stochastic Diferential Equations. International Conference on Learning Representations. 2021.

Gasteiger, J.; Becker, F.; G¨unnemann, S. GemNet: Universal Directional Graph Neural Networks for Molecules. Advances in Neural Information Processing Systems. 2021; pp 6790–6802.

Dhariwal, P.; Nichol, A. Q. Difusion Models Beat GANs on Image Synthesis. Advances in Neural Information Processing Systems. 2021.

Ho, J.; Salimans, T. Classifier-Free Difusion Guidance. NeurIPS 2021 Workshop on Deep Generative Models and Downstream Applications. 2021.

Ye, H.; Lin, H.; Han, J.; Xu, M.; Liu, S.; Liang, Y.; Ma, J.; Zou, J.; Ermon, S. TFG: Unified Training-Free Guidance for Difusion Models. Advances in Neural Information Processing Systems. 2024; pp 22370–22417.

Paszke, A.; Gross, S.; Massa, F.; Lerer, A.; Bradbury, J.; Chanan, G.; Killeen, T.; Lin, Z.; Gimelshein, N.; Antiga, L.; others Pytorch: An imperative style, high-performance deep learning library. Advances in neural information processing systems 2019, 32.

Yang, H. et al. MatterSim: A Deep Learning Atomistic Model Across Elements, Temperatures and Pressures. arXiv preprint arXiv:2405.04967 2024,

Schmidt, J.; Cerqueira, T. F.; Romero, A. H.; Loew, A.; J¨ager, F.; Wang, H.-C.; Botti, S.; Marques, M. A. Improving machine-learning models in materials science through large datasets. Materials Today Physics 2024, 48, 101560.

Jain, A.; Ong, S. P.; Hautier, G.; Chen, W.; Richards, W. D.; Dacek, S.; Cholia, S.; Gunter, D.; Skinner, D.; Ceder, G.; Persson, K. a. The Materials Project: A materials genome approach to accelerating materials innovation. APL Materials 2013, 1, 011002.

Kirklin, S.; Saal, J. E.; Meredig, B.; Thompson, A.; Doak, J. W.; Aykol, M.; R¨uhl, S.; Wolverton, C. The Open Quantum Materials Database (OQMD): assessing the accuracy of DFT formation energies. npj Computational Materials 2015, 1, 15010.

Togo, A.; Shinohara, K.; Tanaka, I. Spglib: a software library for crystal symmetry search. Science and Technology of Advanced Materials: Methods 2024, 4, 2384822.

Valle, M.; Oganov, A. R. Crystal fingerprint space–a novel paradigm for studying crystalstructure sets. Acta Crystallogr A 2010, 66, 507–517.