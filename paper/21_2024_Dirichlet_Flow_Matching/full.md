# Dirichlet Flow Matching with Applications to DNA Sequence Design

Hannes Stark <sup>\*</sup> <sup>1</sup> Bowen Jing <sup>\*</sup> <sup>1</sup> Chenyu Wang <sup>1</sup> Gabriele Corso <sup>1</sup> Bonnie Berger <sup>1</sup> <sup>2</sup> Regina Barzilay <sup>1</sup> Tommi Jaakkola <sup>1</sup>

## Abstract

Discrete diffusion or flow models could enable faster and more controllable sequence generation than autoregressive models. We show that na¨ıve linear flow matching on the simplex is insufficient toward this goal since it suffers from discontinuities in the training target and further pathologies. To overcome this, we develop Dirichletflow matching on the simplex based on mixtures of Dirichlet distributions as probability paths. In this framework, we derive a connection between the mixtures’ scores and the flow’s vector field that allows for classifier and classifier-free guidance. Further, we provide distilled Dirichlet flow matching, which enables one-step sequence generation with minimal performance hits, resulting in O(L) speedups compared to autoregressive models. On complex DNA sequence generation tasks, we demonstrate superior performance compared to all baselines in distributional metrics and in achieving desired design targets for generated sequences. Finally, we show that our classifierfree guidance approach improves unconditional generation and is effective for generating DNA that satisfies design targets. Code is available at https://github.com/HannesStark/ dirichlet-flow-matching.

## 1. Introduction

Flow matching (FM) is a generative modeling framework that provides a simulation-free means of training continuous normalizing flows (CNFs) between noise and data distributions (Lipman et al., 2022; Liu et al., 2022; Albergo & Vanden-Eijnden, 2022). Such flow models can be viewed as generalizing diffusion models (Song et al., 2021) to permit more flexible design of iterative noising processes, which have proven useful in generative modeling on non-euclidean spaces such as compact Riemannian manifolds (Chen & Lipman, 2023; Bose et al., 2023). However, existing formu lations of flow matching have focused on continuous spaces and have yet to treat discrete categorical data—a notable shortcoming considering the many important applications of discrete generative modeling such as text generation and biological sequence design (Avdeyev et al., 2023).

In this work, we introduce Dirichletflow matching for generative modeling of discrete categorical data and sequences over such data. We frame such modeling as a transport problem between a uniform density over the probability simplex and a finitely supported distribution over the vertices of the simplex. We then learn a continuous vector field to parameterize this transport based on a conditional noising process that generates a time-evolving Dirichlet distribution. Na¨ıvely, it may appear more straightforward to define a noising process that linearly interpolates between data and noise, as is the dominant approach in flow matching on R<sup>n</sup> (Liu et al., 2022; Lipman et al., 2022; Pooladian et al., 2023) and which can be trivially adapted to the simplex. However, we show that such an approach—which we call linear flow matching—suffers from pathological behavior due to the contracting support of the resulting conditional probability paths. We carefully engineer Dirichlet FM to avoid these shortcomings while retaining the advantages of flow matching by being significantly simpler—both computationally and conceptually—than DDSM (Avdeyev et al., 2023), a discrete diffusion model that also relaxes data onto the simplex. Thanks to these properties, we posit (and confirm) that Dirichlet FM is significantly more fit for modeling complex discrete distributions than either linear FM or DDSM.

Dirichlet FM is equipped with several features that showcase its potential as a generative modeling framework. A key aspect of modern frameworks such as diffusion is the ability to implement guidance towards a target class or attribute (Dhariwal & Nichol, 2021; Ho & Salimans, 2022). While flow matching guidance has been explored for (diffusionlike) Gaussian noising processes in R<sup>n</sup> (Dao et al., 2023; Zheng et al., 2023), no general theory of flow matching guidance is available. However, by deriving a relationship between the score of a mixture of Dirichlets and the resulting flow, we implement both classifier guidance and classifier-free guidance within the framework of Dirichlet FM. Additionally, unlike autoregressive models or diffusion models that inject categorical noise (Austin et al., 2021; Hoogeboom et al., 2021; Campbell et al., 2022), the sampling process of Dirichlet FM defines a deterministic map between noise and data. Hence, we can distill the sampling process and generate arbitrarily long sequences in a single forward pass.

![](images/644f3ab73e448009db55867b9e4fc752f35b7b96428f955ac0836fc8e20e02ed.jpg)  
Figure 1. Overview of Dirichlet flow matching. We represent a sequence of discrete variables as a sequence of simplices. Here, we only show the simplex of one of the sequence positions. Left: starting from uniform noise on the probability simplex, we define conditiona probability paths that approach a point mass at the vertex via a one-parameter family of Dirichlet distributions. We view a sequence of tokens as a sequence of simplices for which the probability path corresponds to noising tokens via superposition with all other possible tokens (during inference, the simplices depend on each other through a joint denoiser). Right: Comparison of the marginal probability paths and vector fields of Dirichlet and linear FM. The vector fields of Dirichlet FM are smooth in time and space, unlike linear FM.

We evaluate Dirichlet FM on three DNA sequence datasets with several complex tasks that pose diverse challenges. First, we demonstrate that Dirichlet FM better generates promoter DNA sequences with desired regulatory activity compared to baselines such as an autoregressive language model or discrete diffusion models, including DDSM (Avdeyev et al., 2023). Second, we show on two enhancer DNA sequence datasets that Dirichlet FM improves upon autoregressive language modeling in capturing the data distribution with an FBD (distributional similarity) of 1.9 vs. 36.0 in Melanoma DNA and 1.0 vs. 25.2 in Fly Brain DNA. Third, we demonstrate that Dirichlet FM guidance can improve unconditional sequence generation and generate cell-type specific enhancer DNA sequences that improve upon the (experimentally validated) sequences of Taskiran et al. (2023). Lastly, distilled Dirichlet FM generates sequences in a single step, resulting in orders-of-magnitude speedups with minimal performance degradation.

## 2. Background

## 2.1. Flow Matching

In flow matching (Lipman et al., 2022; Liu et al., 2022; Albergo & Vanden-Eijnden, 2022), we consider a noisy distribution $\mathbf { x } _ { 0 } \sim q _ { 0 }$ and data distribution $\mathbf { x } _ { 1 } \sim p _ { \mathrm { d a t a } }$ and regress a neural network against a vector field that transports $q ( \mathbf { x } _ { 0 } )$ to $p _ { \mathrm { d a t a } } ( \mathbf { x } _ { 1 } )$ . To do so, we define a conditional probability path—a time-evolving distribution $p _ { t } ( \mathbf { x _ { \delta \alpha } } \mid \mathbf { x } _ { 1 } ) , t \in [ 0 , 1 ]$ conditioned on $\mathbf { x } _ { 1 }$ with boundary conditions $p _ { 0 } ( \mathbf { x } \mid \mathbf { x } _ { 1 } ) =$ $q ( \mathbf { x } )$ and $p _ { 1 } ( \mathbf { x _ { \delta \alpha } } | \mathbf { x _ { 1 } } ) \approx \delta ( \mathbf { x _ { \delta \alpha } } - \mathbf { x _ { 1 } } )$ . We additionally assume knowledge of a conditional vector field $u _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ that generates $p _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ , i.e. satisfying the transport equation

$$
\frac {\partial}{\partial t} p _ {t} + \nabla \cdot (p _ {t} u _ {t}) = 0\tag{1}
$$

Then, the marginal probability path

$$
p _ {t} (\mathbf {x}) = \int p _ {t} (\mathbf {x} \mid \mathbf {x} _ {1}) p _ {\mathrm{data}} (\mathbf {x} _ {1}) d \mathbf {x} _ {1}\tag{2}
$$

interpolates between noise $p _ { 0 } = q _ { 0 }$ and data $p _ { 1 } \approx p _ { \mathrm { d a t a } }$ and is generated by the marginal vectorfield

$$
v _ {t} (\mathbf {x}) = \int u _ {t} (\mathbf {x} | \mathbf {x} _ {1}) \frac {p _ {t} (\mathbf {x} | \mathbf {x} _ {1}) p _ {\mathrm{data}} (\mathbf {x} _ {1})}{p _ {t} (\mathbf {x})} d \mathbf {x} _ {1}\tag{3}
$$

Thus, by learning and integrating a neural network $\hat { v } ( \mathbf { x } , t ; \theta ) \approx v _ { t } ( \mathbf { x } )$ , we can generate data from noisy samples $\mathbf { x } _ { 0 } \sim \mathbf { \rho } q .$ . The core design decision is the choice of appropriate conditional probability path $p _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ and associated vector field $u _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ . Although it is possible to define these directly, it is often simpler to instead define a conditional flow map $\psi _ { t } ( \mathbf { x } _ { 0 } \mid \mathbf { x } _ { 1 } )$ that directly transports $\mathbf { x } _ { 0 } \sim q$ to the intermediate distribution $p _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ . The flow map immediately provides the corresponding vector field:

$$
u _ {t} (\mathbf {x} \mid \mathbf {x} _ {1}) = \frac {d}{d t} \psi_ {t} (\mathbf {x} _ {0} \mid \mathbf {x} _ {1})\tag{4}
$$

With this formulation, the required boundary conditions simplify to $\psi _ { 0 } ( \mathbf { x } _ { 0 } \mid \mathbf { x } _ { 1 } ) = \mathbf { x }$ and $\psi _ { 1 } ( \mathbf { x } _ { 0 } \mid \mathbf { x } _ { 1 } ) = \mathbf { x } _ { 1 }$ . As advocated by several works (Liu et al., 2022; Lipman et al., 2022; Pooladian et al., 2023; Tong et al., 2023), the flow map (also called interpolant) is often chosen to follow the simplest possible path between the two endpoints—e.g., linear in Euclidean spaces and geodesic on Riemannian manifolds (Chen & Lipman, 2023).

## 2.2. Related Discrete Diffusion Model Works

Existing discrete diffusion frameworks can be split into 4 categories. Firstly, simplex-based approaches frame discrete data as vertices of a simplex and generate it starting from a Dirichlet prior over the whole simplex (Richemond et al., 2022; Floto et al., 2023). Among those, DDSM (Avdeyev et al., 2023) is most related to our work and converges to a Dirichlet distribution via Jacobi diffusion processes and the stick-breaking transform. We note that none of these simplex-based approaches feature Dirichlet distributions as intermediate distributions of the noising process—a key aspect of our approach.

The second class of discrete diffusion models fully relaxes discrete data into continuous space without any constraints and uses, e.g., a standard Gaussian as prior (Han et al., 2022; Chen et al., 2023; Frey et al., 2024). The third paradigm, established by D3PM (Austin et al., 2021), operates on discrete samples of noise distributions constructed by injecting discrete noise into data (Campbell et al., 2022; Igashov et al., 2024; Vignac et al., 2023; Penzar et al., 2023). Lastly, latent discrete diffusion models train an additional network to obtain continuous latents for which they train a conventional diffusion model (Dieleman et al., 2022; Li et al., 2023).

## 2.3. Promoter and Enhancer DNA

DNA is a sequence with base pairs as tokens (3 billion for humans) and a vocabulary of 4 nucleotides (A, T, C, G). Parts of DNA encode genes that are transcribed into mRNA and then translated to functional proteins. Promoters and enhancers refer to noncoding portions of DNA that regulate the expression level of these genes and play important roles in eukaryotic organisms such as humans (Dunham et al., 2012; Luo et al., 2020). More specifically, a promoter for a gene is the DNA sequence next to the gene where the transcriptional machinery binds and starts transcribing DNA to mRNA (Haberle & Stark, 2018). Meanwhile, enhancers are sequences that can be distant in the DNA sequence (millions of base pairs) but are close in 3D space (Panigrah & O’Malley, 2021) and regulate the recruitment of this transcriptional machinery. Unlike promoters, enhancers often regulate transcription in specific cell types. Hence, while both types of DNA subsequences are important for gene therapy (Whalen, 1994), the cell type specificity of enhancers enables targeting, e.g., only cancer cells.

Designing enhancers. Recently Taskiran et al. (2023) and de Almeida et al. (2023) demonstrated cell type-specific enhancer design via an optimization procedure starting from an initial sequence guided by a cell-type activity classifier. However, such sequence designs may not follow the empirical distribution of enhancers, which would be captured by a generative model. Our work sets the foundation for more principled conditional sequence design by learning and drawing from conditional data distributions.

## 3. Method

## 3.1. Flow Matching on the Simplex

Let $S _ { K }$ be the probability simplex in K-dimensional space:

$$
S _ {K} = \left\{\mathbf {x} = (x _ {1}, \dots x _ {K}) ^ {T} \in \mathbb {R} ^ {K} \mid \mathbf {1} ^ {T} \mathbf {x} = 1, \mathbf {x} \geq 0 \right\}\tag{5}
$$

Given a K-class categorical distribution with probabilities $p _ { i } , \sum _ { i = 1 } ^ { K } p _ { i } = 1$ , we relax this distribution into continuous space by converting it to a mixture of point masses at the vertices of $S _ { k }$ (with $\mathbf { e } _ { i }$ as the ith one-hot vector):

$$
p _ {\mathrm{data}} (\mathbf {x}) = \sum_ {i = 1} ^ {K} p _ {i} \delta (\mathbf {x} - \mathbf {e} _ {i})\tag{6}
$$

We then define the noisy prior to be the uniform density on the simplex, or a Dirichlet distribution with parameter vector α given by the all ones vector:

$$
q _ {0} (\mathbf {x}) = \mathrm{Dir} (\mathbf {x}; \boldsymbol {\alpha} = (1, \ldots 1) ^ {T}) = \Gamma (K)\tag{7}
$$

Our objective is then to learn a vector field, using some choice of conditional probability path (discussed later), to transport $q _ { 0 }$ to $p _ { \mathrm { d a t a } } .$ . Typically, the neural network directly parameterizes the vector field and is trained via the $L _ { 2 } .$ -like conditional flow-matching loss

$$
\mathcal {L} (\theta) = \mathbb {E} [ \| u _ {t} (\mathbf {x} | \mathbf {x} _ {1}) - \hat {v} (\mathbf {x}, t; \theta) \| ^ {2} ]\tag{8}
$$

where the expectation is taken over $t \sim \mathcal { U } [ 0 , 1 ] , \mathbf { x } _ { 1 } \sim$ $p _ { \mathrm { d a t a } } , \mathbf { x } \sim p _ { t } ( \mathbf { \cdot } \mid \mathbf { x } _ { 1 } )$ ). However, we instead train a denoising classifier via a cross-entropy loss

$$
\mathcal {L} (\theta) = - \mathbb {E} [ \log \hat {p} (\mathbf {x} _ {1} \mid \mathbf {x}; \theta) ]\tag{9}
$$

At inference time, we then parameterize the vector field via

$$
\hat {v} (\mathbf {x}, t; \theta) = \sum_ {i = 1} ^ {K} u _ {t} (\mathbf {x} \mid \mathbf {x} _ {1} = \mathbf {e} _ {i}) \hat {p} (\mathbf {x} _ {1} = \mathbf {e} _ {i} \mid \mathbf {x}; \theta)\tag{10}
$$

It can be shown (Appendix A) that the two losses have the same minimizer, and thus, the cross-entropy is a valid flow-matching objective. The advantages of this approach are twofold: (1) it ensures that the learned vector field is restricted to the tangent plane of the simplex (i.e., the components sum to zero), and (2) the conditional vector field does not need to be evaluated at training time.

![](images/483a7292d8f793c9faa1201b7fe0961c9058f739f1eaad91d26afea977dc2996.jpg)  
Figure 2. Pathological behavior of linear flow matching on the simplex with $K = 4 \left( t o p \right)$ and $K = 3$ (bottom). Each color represents a conditional probability path evolving over time toward its target vertex. $\mathrm { A t } \ t = 1 / 4 , t = 1 / 3 ,$ , and $t = 1 / 2$ , the region of overlap between $4 , 3 ,$ , and 2 conditional probability paths disappears, respectively, corresponding to a shrinking set of possible values of $\mathbf { x } _ { 1 } \mid \mathbf { x }$ for any x.

For simplicity, our discussion focuses on modeling categorical data on the simplex. However, in practice, we are interested in sequences of variables relaxed onto the multisimplex $S _ { K } ^ { N }$ . At inference time, the simplices depend on each other through a learned denoiser that outputs tokenwise logits conditioned on all noisy inputs. This extension to a sequence of categorical tokens is analogous to the development in previous works, such as D3PM ((Austin et al., 2021) pg 3) and DDSM (Avdeyev et al., 2023). In particular, noise is added to each token independently to produce a noisy sequence, and the model is trained to predict the denoised token at each site. The model makes this prediction using information about all noisy tokens, thus injecting dependencies between positions into the generative process. The flow field is then constructed independently at each sequence position from the corresponding logits.

## 3.2. Designing Simplex Flow Matching

As outlined in Section 2.1, there are two options to define a conditional probability path $p _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ and corresponding vector field $u _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ to train a flow model with:

1. Interpolant perspective: Define an interpolant $\psi _ { t } ( \mathbf { x } _ { 0 } \mid \mathbf { x } _ { 1 } )$ , which provides the density $p _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ implicitly but allows one to easily sample from it, and obtain the conditional vector field trivially by taking the derivative $u _ { t } = \partial _ { t } \psi _ { t }$

2. Probability path perspective: Define $p _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ explicitly and solve for $u _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ ) that satisfies the transport equation which can be non-trivial.

Following extant works on flow matching, the most natural way to proceed for the simplex would be to follow the interpolant perspective and use the linear flow map employed in Lipman et al. (2022); Pooladian et al. (2023):

$$
\psi_ {t} (\mathbf {x} _ {0} \mid \mathbf {x} _ {1}) = (1 - t) \mathbf {x} _ {0} + t \mathbf {x} _ {1}\tag{11}
$$

$$
u _ {t} (\mathbf {x} \mid \mathbf {x} _ {1}) = \frac {\mathbf {x} _ {1} - \mathbf {x}}{1 - t} = \mathbf {x} _ {1} - \mathbf {x} _ {0}\tag{12}
$$

Since $S _ { K }$ is a Euclidean space, these operations remain well-defined, and the interpolant transports all points on the simplex to $\mathbf { x } _ { 1 }$ at $t = 1$ via straight paths. However, a pathological property emerges when such conditional probability paths are marginalized over $p _ { \mathrm { d a t a } } ( \mathbf { x } _ { 1 } )$ over the course of flow matching training:

Proposition 1. Suppose that a flow matching model is trained with the linearflow map (Equation 11). Then,for all $k = 2 , \ldots K$ and $\mathbf { x } \sim p _ { t } ( \mathbf { x } )$ , the converged model posterior $p ( \mathbf { x } _ { 1 } \mid \mathbf { x } ) \propto p _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } ) p _ { d a t a } ( \mathbf { x } _ { 1 } )$ has support over at most $k - 1$ verticesfor times $t > 1 / k$

Conceptually, this means that as the model transports samples on the simplex at $t = 0$ to the vertices of the simplex at $t = 1$ , it must eliminate or rule out a possible destination vertex at each of the times $\begin{array} { r } { \frac { 1 } { K } , \frac { 1 } { K - 1 } , \ldots \frac { 1 } { 2 } , } \end{array}$ if not earlier. $\boldsymbol { \mathrm { A s } } \boldsymbol { K }$ becomes large, an increasingly large fraction of the model capacity must be allocated to a smaller and smaller fraction of the total time and trajectory length—indeed, for all $K$ , the posterior for times $t > 1 / 2$ reduces to the arg max operator. Further, since the marginal field is increasingly discontinuous (i.e., rapidly changing directions and settings entries to zero corresponding to eliminated vertices), the model becomes increasingly sensitive to integration step size. We posit—and empirically verify in Section 4—that these factors significantly hurt the performance of linear flow matching, especially for higher dimensionalities K.

Upon examination of the conditional probability paths (Figure 2), it becomes clear that this pathological behavior is due to the shrinking support of the conditional paths that arise from linear FM. Unfortunately, by following the interpolant perspective, we are unable to directly control the conditional path. Hence, to obtain a method that does not suffer from linear FM’s pathologies, we proceed with the probability path perspective and directly define the conditional probability path so that it has support on the entire simplex at all times, as described next.

## 3.3. Dirichlet Flow Matching

Probability path $p _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ . Recall the Dirichlet distribution’s probability density function (where $\boldsymbol { B }$ is the beta function as in Equation 29):

$$
\operatorname{Dir} (\mathbf {x}; \alpha_ {1}, \dots \alpha_ {K}) = \frac {1}{\mathcal {B} (\alpha_ {1} , \dots \alpha_ {K})} \prod_ {i = 1} ^ {K} x _ {i} ^ {\alpha_ {i} - 1}\tag{13}
$$

Following the probability path perspective, we first define a conditional probability path with $t \in [ 0 , \infty )$ as:

$$
p _ {t} (\mathbf {x} \mid \mathbf {x} _ {1} = \mathbf {e} _ {i}) = \mathrm{Dir} (\mathbf {x}; \boldsymbol {\alpha} = \mathbf {1} + t \cdot \mathbf {e} _ {i})\tag{14}
$$

When $t = 0$ , this is equal to the uniform noise distribution (Equation 7). $\mathbf { A s } t  \infty$ , the ith entry of the α parameter vector increases while the others remain constant, concentrating the density towards a point mass on the ith vertex, corresponding to the $t = 1$ boundary condition in standard flow matching.<sup>1</sup> Hence, this family of Dirichlet distributions provides a conditional probability path with the required boundary conditions while retaining support over the entire simplex, as desired.

Vector field $u _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ . Since we have chosen a conditional probability path directly rather than implicitly via an interpolant, it is more difficult to obtain the corresponding conditional vector field $u _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } )$ . Indeed, there is an infinite number of such fields that generate the desired evolution of $p _ { t }$ . Motivated by the basic form of the linear FM, we generalize it via the following ansatz:

$$
u _ {t} (\mathbf {x} \mid \mathbf {x} _ {1} = \mathbf {e} _ {i}) = C (x _ {i}, t) (\mathbf {e} _ {i} - \mathbf {x})\tag{15}
$$

That is, the flow still points directly towards the target vertex $\mathbf { e } _ { i } .$ , but is rescaled by a $x _ { i }$ -dependent factor. The conditional vector field of linear FM satisfies this form with $C ( x _ { i } , t ) =$ $1 / ( 1 - t )$ dependent only on $t ;$ we introduce the additional x<sub>i</sub>-dependence to control the contraction of probability mass towards $\mathbf { e } _ { i }$ . In Appendix $\mathrm { A . 1 } .$ , we derive the $C ( x _ { i } , t )$ , which gives rise to Dirichlet probability paths to be:

$$
C (x _ {i}, t) = - \tilde {I} _ {x _ {i}} (t + 1, K - 1) \frac {\mathcal {B} (t + 1 , K - 1)}{(1 - x _ {i}) ^ {K - 1} x _ {i} ^ {t}}\tag{16}
$$

where

$$
\tilde {I} _ {x} (a, b) = \frac {\partial}{\partial a} I _ {x} (a, b)\tag{17}
$$

is a derivative of the regularized incomplete beta function $I _ { x } ( a , b )$

Proposition 2. The proposed vectorfield (Eq 15) and probability path (Eq 14) together satisfy the transport equation (Eq. 1) and therefore constitute a validflow-matchingframework. (Proofin Appendix A.1).

Figure 3 compares the magnitude of the resulting vector field with that of linear FM as a function of distance from the target vertex. As anticipated, the field vanishes both at the target vertex and on the $\left( K - 2 \right)$ -dimensional face directly opposite it instead of monotonically scaling with distance from the target vertex as in linear FM. This second condition means the probability density is never fully drawn away from the face and resolves the pathological behavior of linear FM. The resulting probability paths and vector fields are visualized on the simplex in Figure 1; they are continuous and smooth, unlike in linear FM.

![](images/97a4144baeac87c1c48c2360a6f585cbd5ff75163bc110143184854fdc9e992b.jpg)  
Figure 3. Vector field magnitudes of the conditional flow field $u _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } = \mathbf { e } _ { i } )$ as a function of x<sub>i</sub> (the ith element of x) plotted for varying values of t. In Dirichlet FM, the field vanishes at both $x _ { i } = 1 ( \mathrm { i . e }$ ., the target vertex) and $x _ { i } = 0$ (the opposite face).

## 3.4. Guidance

A key attribute of iterative generative models is the ability to continuously and gradually bias the generative process towards a class label with user-specified strength, a technique known as guidance (Dhariwal & Nichol, 2021; Ho & Salimans, 2022). Initially proposed in the context of diffusion models, where the generative process follows the score $\hat { s } ( \mathbf { x } , t ; \theta ) \approx \nabla _ { \mathbf { x } } \log p _ { t } ( \mathbf { x } )$ of the noisy data distribution, guidance is implemented by taking a linear combination of the unconditional and conditional score models

$$
\hat {s} _ {\mathrm{CFG}} (\mathbf {x}, t, y; \theta) = \gamma \hat {s} (\mathbf {x}, t, y; \theta) + (1 - \gamma) \hat {s} (\mathbf {x}, t, \varnothing ; \theta)\tag{18}
$$

with $\gamma > 0$ and running the generative process with this adjusted score. In the context of flow matching, Dao et al. (2023); Zheng et al. (2023) derived a relationship between the score and marginal flow for certain Gaussian probability paths and implemented flow guidance by propagating the effects of standard score adjustments to the resulting flow fields. We implement guidance for Dirichlet FM by deriving a similar relationship between the score and flow field, detailed below. Note that when $\gamma = 1$ , this adjustment precisely mimics the flow that would result from training only on points with class label $y ;$ however, similar to prior works, we find $\gamma > 1$ futher enhances the guidance efficacy.

Relationship between flow and score. For the Dirichlet marginal probability path, the score can be obtained from the model posterior via the denoising score-matching identity (Song & Ermon, 2019):

$$
\hat {s} (\mathbf {x}, t; \theta) = \sum_ {i = 1} ^ {K} s _ {t} (\mathbf {x} | \mathbf {x} _ {1} = \mathbf {e} _ {i}) \hat {p} (\mathbf {x} _ {1} = \mathbf {e} _ {i} | \mathbf {x}; \theta)\tag{19}
$$

We can differentiate Equation 14 to obtain a matrix equation

$$
\hat {s} = \mathbf {D} \hat {p}, \quad \mathrm{where} \quad \mathbf {D} _ {i j} = \delta_ {i j} \frac {t}{x _ {i}}\tag{20}
$$

Here, D is a $K \times K$ diagonal matrix dependent on ${ \bf x } , t$ and $\hat { s } , \hat { p } \in \mathbb R ^ { n }$ . (Technically, sˆ contains both on-simplex and off-simplex components, the latter of which is ignored.) Meanwhile, the computation of the marginal flow (Equation 10) can also be written as a very similar matrix equation $\hat { v } = \mathbf { U } \hat { p }$ where the entries of U are given by Equation 15. Combining these, we obtain

$$
\hat {v} = \mathbf {U D} ^ {- 1} \hat {s}\tag{21}
$$

where D is invertible since it is diagonal with nonnegative entries. Thus, a linear relationship exists between the marginal flow and the score arising from the same model posterior.

Classifier-free guidance. Suppose we have classconditional and unconditional flow models $\hat { v } ( \mathbf x , t , y ; \theta )$ and $\hat { v } ( \mathbf { x } , t , \theta ; \theta )$ . Since a linear combination of scores results in a linear combination of flows, we similarly implement guidance by integrating

$$
\hat {v} _ {\mathrm{CFG}} (\mathbf {x}, t, y; \theta) = \gamma \hat {v} (\mathbf {x}, t, y; \theta) + (1 - \gamma) \hat {v} (\mathbf {x}, t, \varnothing ; \theta).\tag{22}
$$

In practice, we linearly combine the probabilities that correspond to the conditional and unconditional vector fields through the derived linear relationship. When using $\gamma > 1$ , this can result in negative values in $\hat { p }$ and we project the vector back onto the simplex via the algorithm of Wang $\&$ Carreira-Perpinan´ (2013).

Classifier guidance. In cases where a conditional flow model is unavailable, we use the gradient of a noisy classifier to obtain a conditional score from an unconditional score:

$$
\hat {s} (\mathbf {x}, t, y; \theta) = \hat {s} (\mathbf {x}, t, \varnothing ; \theta) + \nabla_ {\mathbf {x}} \log \hat {p} (y \mid \mathbf {x}, t; \theta)\tag{23}
$$

The conditional scores can then be converted into a model posterior $\hat { p }$ and then a marginal flow $\hat { v }$ via Equation 21. However, a direct application is not possible because the classifier gradients do not have the appropriate off-simplex components to ensure a valid model posterior $( { \mathrm { i . e . , } } { \hat { p } } \in S _ { K } )$ when operated on by $\mathbf { D } ^ { - 1 }$ . Instead, we modify Equation 21 via

$$
\tilde {\mathbf {D}} = \left(I - \frac {1}{K} \mathbf {1 1} ^ {T}\right) \mathbf {D}\tag{24}
$$

corresponding to projecting the score onto the tangent plane of the simplex (i.e., $\mathbf { 1 } ^ { T } \hat { s } = 0 )$ . As now D is no longer invertible, we obtain the conditional model posterior from the score by solving $\hat { s } = \tilde { \mathbf { D } } \hat { p }$ with the additional constraint $\mathbf { 1 } ^ { T } \hat { p } = 1$ . This can result in negative values in $\hat { p }$ and we project to the simplex via the algorithm of Wang & Carreira-Perpinan´ (2013).

![](images/8ea99b454a41fef5ddea1ccf86425b73a45b8780b6ebc7071dc00298a11535eb.jpg)  
Figure 4. Scaling to higher simplex dimensions. We train on simple categorical distributions with an increasing number of categories K and measure the KL divergence between the generated distributions (512k samples) and the training target distribution. Dirichlet FM scales to larger K much better than linear FM.

## 3.5. Distillation

The aim of distillation (Salimans & Ho, 2022; Song et al., 2023; Yin et al., 2023) is to reduce the inference time of the iterative generative process by reducing the number of steps while retaining sample quality. However, for discrete diffusion models (see Section 2.2) or autoregressive language models, no distillation techniques exist, and it is unclear how to distill generative models based on discrete noise. For Dirichlet FM, inference is a deterministic ODE integration defining a map between the prior and target distribution. Hence, we can employ standard distillation approaches and distill the teacher model (using 100 steps in our experiments) into a student model representing the map. For this, we sample the teacher to obtain pairs of noise and training targets. We use these to train the student model to reproduce the teacher distribution in a single step. With this, we are able to reduce inference times and provide the first demonstration of distillation for flow matching and for iterative generative models of discrete data.

## 4. Experiments

## 4.1. Simplex dimension toy experiment

We first evaluate Dirichlet FM and linear FM in a simple toy experiment where the KL divergence of the generated distribution to the target distribution can be evaluated under increasing simplex dimensions. For this, we train both methods to reproduce a categorical distribution $q ( \mathbf { x } ) \mathbf { \alpha } = { }$ $\operatorname { C a t } ( K , \mathbf { a } )$ where the class probabilities a are sampled from a uniform Dirichlet $\mathbf { a } \sim \mathrm { D i r } ( \mathbf { a } ; \mathbf { 1 } )$ . To evaluate, we use the KL-divergence $\operatorname { K L } ( \tilde { p } \parallel q )$ where $\tilde { p }$ is the empirical distribution of 512, 000 model samples.

Table 1. Evaluation of transcription profile conditioned promoter DNA sequence design. Conditioned on a transcription profile, each method is tasked to generate a DNA sequence with that profile. The MSE is between the predicted regulatory activity of the designed sequence and the ground truth sequence. NFE refers to the number of function evaluations required for sampling. Numbers with \* are from Avdeyev et al. (2023).

<table><tr><td>METHOD</td><td>MSE</td><td>NFE</td></tr><tr><td>BIT DIFFUSION (BIT-ENCODING)*</td><td>.0414</td><td>100</td></tr><tr><td>BIT DIFFUSION (ONE-HOT ENCODING)*</td><td>.0395</td><td>100</td></tr><tr><td>D3PM-UNIFORM*</td><td>.0375</td><td>100</td></tr><tr><td>DDSM*</td><td>.0334</td><td>100</td></tr><tr><td>LANGUAGE MODEL</td><td>.0333</td><td>1024</td></tr><tr><td>LINEAR FM</td><td>.0281</td><td>100</td></tr><tr><td>DIRICHLET FM</td><td>.0269</td><td>100</td></tr><tr><td>DIRICHLET FM DISTILLED</td><td>.0278</td><td>1</td></tr></table>

Figure 4 shows these KL-divergences for increasing sizes K of the categorical distribution. Dirichlet FM is able to overfit on the simple distribution regardless of K. Meanwhile, Linear FM is unable to overfit on simple categorical distributions as K increases, illustrating the practical implications of the pathological probability paths and discontinuous vector fields as discussed in Section 3.2.

## 4.2. Promoter DNA sequence design

We next assess the ability of Dirichlet FM to design DNA promoter sequences conditioned on a desired promoter profile. The experimental setup and evaluation closely follow that of DDSM (Avdeyev et al., 2023).

Data. We use a dataset of 100, 000 promoter sequences with 1, 024 base pairs extracted from a database of human promoters (Hon et al., 2017). Each sequence has a CAGE signal (Shiraki et al., 2003) annotation available from the FANTOM5 promoter atlas (Forrest et al., 2014), which indicates the likelihood of transcription initiation at each base pair $( \mathbf { r } \in \mathbb { R } ^ { 1 0 2 4 } )$ . Sequences from chromosomes 8 and 9 are used as a test set, and the rest for training.

Task. We train Dirichlet FM conditioned on a profile by providing it as additional input to the vector field. Following Avdeyev et al. (2023), we evaluate generated sequences with the mean squared error (MSE) between their predicted regulatory activity and that of the original sequence corresponding to the input profile. The regulatory activity is determined by the promoter-related predictions of SEI (Chen et al., 2022), a model trained on various regulatory signals.

Baselines. We compare Dirichlet FM with linear FM, discrete diffusion methods, and a language model that autoregressively generates the base pairs. The discrete diffusion baseline most related to our work is the simplex-based

Table 2. Evaluation of unconditional enhancer generation. Each method generates 10k sequences, and we compare their empirical distributions with the data distribution using our Frechet´ Biological distance (FBD) analogous to FID for image generative models. NFE refers to number of function evaluations. The RANDOM SEQUENCE baseline shows the FBD for the same number and length of sequences with uniform randomly chosen nucleotides. DIRICHLET FM DIST. refers to our one-step distilled model and DIRICHLET FM CFG to classifier-free guidance towards all classes with their empirical frequencies.

<table><tr><td>METHOD</td><td>MELANOMA FBD</td><td>FLY BRAIN FBD</td><td>NFE</td></tr><tr><td>RANDOM SEQUENCE</td><td>622.8</td><td>876</td><td>-</td></tr><tr><td>LANGUAGE MODEL</td><td>36.0</td><td>25.2</td><td>500</td></tr><tr><td>LINEAR FM</td><td>19.6</td><td>15.0</td><td>100</td></tr><tr><td>DIRICHLET FM</td><td>5.3</td><td>15.2</td><td>100</td></tr><tr><td>DIRICHLET FM DIST.</td><td>6.1</td><td>15.8</td><td>1</td></tr><tr><td>DIRICHLET FM CFG</td><td>1.9</td><td>1.0</td><td>200</td></tr></table>

DDSM (Avdeyev et al., 2023). Our two other diffusion baselines are Bit Diffusion (Chen et al., 2023) and D3PM (Austin et al., 2021). All methods use the same DNA modeling architecture and training protocol that was designed and tuned by (Avdeyev et al., 2023) for DDSM. See Appendix B.1 for implementation details.

Results. Dirichlet FM improves upon Linear FM, which are the only two methods that outperform the language model baseline (Table 1). The second best method in this comparison is the distilled version of Dirichlet FM, which retains almost the same performance. This means that our distilled Dirichlet FM outperforms all other methods in a single step, which is a 100× speedup compared to the diffusion models and a 1, 024× speedup compared to the language model in terms of number of function evaluations (NFE).

## 4.3. Enhancer DNA design

We now assess the performance of Dirichlet FM on DNA enhancer sequences and design evaluations that quantify both unconditional and conditional sample quality. Implementation and architecture details are in Appendix B.1.

Data. We evaluate on two enhancer sequence datasets from fly brain cells (Janssens et al., 2022) and from human melanoma cells (Atak et al., 2021). These contain 104k fly brain and 89k melanoma sequences of length 500 with cell class labels determined from ATAC-seq data (Buenrostro et al., 2013). Overall, there are 81 such classes of cells in the fly brain data and 47 in melanoma data (see Appendix B.2 for more data details).

![](images/7a17ea0a9abd645f4265f13982b41325fd9db07758eae5b4a4851d86a1bb9bdc.jpg)

![](images/f7631c2b5d1abec7f59b0cef83174286aa919d7bdd4cbfe87c11113203ac3950.jpg)  
Figure 5. Classifier-free guidance for cell type conditional enhancer design. We generate enhancers that are only active in cell class via classifier-free guidance with varying γ. Shown are 4 classes of the Fly Brain cell data. The left y-axis FBD is computed between the generated sequences and the data distribution conditioned on the target class. For the first class,“PNG”, functional sequences of Taskiran et al. (2023) are available, and we show their FBD. The right y-axis PROB. refers to the target class probability of a classifier for the generated sequences in percent.

Metric. To score the similarity between a data distribution and a generative model’s distribution, we employ a metric similar to the Frechet inception distance (FID) that is com-´ monly used to evaluate image generative models (Heusel et al., 2017) and was adapted to molecule generative models as Frechet ChemNet distance (FCD) (´ Preuer et al., 2018). We follow this established principle and call our metric Frechet Biological distance (FBD). Hence, we train a clas-´ sifier model to predict cell types and use its hidden representations as embeddings of generated samples and data distribution samples. Then, the FBD is calculated as the Wasserstein distance between Gaussians fit to embeddings from the two distributions (10k each).

Q1: How well can Dirichlet FM capture the sequence distribution? We compare with an autoregressive language model (the best baseline in the promoter design experiments in Section 4.2) and with Linear FM. To evaluate, we calculate the FBD between the models’ generated sequences and the unconditional data distribution. Dirichlet FM outperforms the language model by a large margin on both datasets and linear FM for human melanoma cell enhancer generation (Table 2). Moreover, distillation minimally impacts FBD while speeding up inference by 3 orders of magnitude compared to the language model and 2 to Dirichlet FM (distilled Dirichlet FM only requires 1 step). Such speedups, compared to autoregressive models, make Dirichlet FM a promising direction for other applications with high sequence lengths where inference times are important.

![](images/a934ba6bb7cd8f43f3df67257ad4108ef80f84afdcc9523f172c171e042788c3.jpg)  
Figure 6. Classifier-free guidance for unconditional enhancer generation. We generate unconditional sequences with classifierfree guidance by sampling the target class based on its empirical frequency. We show the FBD between the generated data and the full data distribution for varying levels of guidance γ.

Q2: Can guided Dirichlet FM produce class-specific sequences and improve upon the state-of-the-art? We condition Dirichlet FM on different target cell-type classes via guidance (Section 3.4). To quantify how well the generated sequences match the target class distribution, we use the FBD between the generated distribution and the data distribution conditioned on the target class. Additionally, we train a separate cell-type classifier and evaluate the probability it assigns to the target class for a generated sequence.

Sequences of classifier-free guided Dirichlet FM for the celltype perineurial glia (PNG) have better FBD (Figure 5) than the sequences of Taskiran et al. (2023), of which several were experimentally validated as functioning enhancers (we show this comparison only for the PNG class since their sequences are available for it). For the other classes, guidance is similarly effective; by increasing the guidance factor γ, the classifier probability for generated sequences to belong to the target class can be improved close to 100%, and the FBD improves significantly until reaching a minimum (after the minimum the diversity decreases and the FBD worsens). The improvements with classifier guidance (Appendix Figure 9) are still significant but smaller.

Q3: Can guidance improve unconditional generation? We generate unconditional sequences with classifier-free guided Dirichlet FM by first sampling a class (based on its empirical frequency) and then guiding toward that class. This significantly improves sample quality compared to unguided Dirichlet FM (Figure 6) and baselines (Table 2). Thus, guided Dirichlet FM via the connection we derive between flow and score reproduces the success in image diffusion models of enhancing sample quality via conditioning (Rombach et al., 2022; Saharia et al., 2022). Furthermore, like guidance for images (Xu et al., 2023), the FBD first improves under increased guidance (Figure 6) until reaching a minimum, after which increased guidance deteriorates sample diversity and, therefore, FBD.

## 5. Conclusion

We presented Dirichlet flow matching for modeling discrete data via a generative process on the simplex. This solves the pathological behavior of linear flow matching on the simplex, which we identified. Compared with autoregressive methods or diffusion with discrete noise, Dirichlet FM enables distillation and conditional generation via guidance, which we derived via a connection between the marginal flow and the scores of a mixture of Dirichlets.

Experimental results on important regulatory DNA sequence design tasks across 3 datasets demonstrate Dirichlet FM’s effectiveness and utility for hard generative modeling tasks over long sequences. The results confirm Dirichlet FM’s superiority to linear FM and multiple discrete diffusion approaches. Distilling Dirichlet FM only marginally impacts performance while enabling one-step generation, leading to multiple orders of magnitude speedups compared to autoregressive generative models for long sequences. Lastly, we demonstrated effective class conditional generation via guided Dirichlet FM to design cell-type specific enhancers - an important task for gene therapies. Hence, Dirichlet FM is a flexible framework (guidance, distillation) with strong performance for biological sequence generation and a promising direction for further discrete data applications.

## Acknowledgements

We thank Andrew Campbell, Yaron Lipman, Felix Faltings, Jason Yim, Ruochi Zhang, Rachel Wu, Jason Buenrostro, Bernardo Almeida, Gokcen Eraslan, Ibrahim I. Taskiran, and Pavel Avdeyev for helpful discussions.

This work was supported by the NSF Expeditions grant (award 1918839: Collaborative Research: Understanding the World Through Code), the Machine Learning for Pharmaceutical Discovery and Synthesis (MLPDS) consortium, the Abdul Latif Jameel Clinic for Machine Learning in Health, the DTRA Discovery of Medical Countermeasures Against New and Emerging (DOMANE) Threats program, the DARPA Accelerated Molecular Discovery program, the NSF AI Institute CCF-2112665, the NSF Award 2134795, the GIST-MIT Research Collaboration grant, the National Institute of General Medical Sciences of the National Institutes of Health under award number 1R35GM141861-01 and the U.S. Department of Energy, Office of Science, Office of Advanced Scientific Computing Research, Department of Energy Computational Science Graduate Fellowship under Award Number DE-SC0022158.

## Impact Statement

We present Dirichlet flow matching, an iterative generative modeling process for discrete data, and employ it for controllable sequence generation. For this general framework, there are many possible societal impacts, none of which need specific highlighting. We apply our method to regulatory DNA design. Current societal impacts of this application are overwhelmingly positive, with use cases in discovering biological regulatory mechanisms, drug development, gene therapy, and other therapies.

## References

Albergo, M. S. and Vanden-Eijnden, E. Building normalizing flows with stochastic interpolants. In The Eleventh International Conference on Learning Representations, 2022.

Atak, Z. K., Taskiran, I. I., Demeulemeester, J., Flerin, C., Mauduit, D., Minnoye, L., Hulselmans, G., Christiaens, V., Ghanem, G.-E., Wouters, J., and Aerts, S. Interpretation of allele-specific chromatin accessibility using cell state-aware deep learning. Genome Res., 2021.

Austin, J., Johnson, D. D., Ho, J., Tarlow, D., and Van Den Berg, R. Structured denoising diffusion models in discrete state-spaces. Advances in Neural Information Processing Systems, 2021.

Avdeyev, P., Shi, C., Tan, Y., Dudnyk, K., and Zhou, J. Dirichlet diffusion score model for biological sequence generation. arXiv preprint arXiv:2305.10699, 2023.

Bose, A. J., Akhound-Sadegh, T., Fatras, K., Huguet, G., Rector-Brooks, J., Liu, C.-H., Nica, A. C., Korablyov, M., Bronstein, M., and Tong, A. Se (3)-stochastic flow matching for protein backbone generation. arXiv preprint arXiv:2310.02391, 2023.

Buenrostro, J. D., Giresi, P. G., Zaba, L. C., Chang, H. Y., and Greenleaf, W. J. Transposition of native chromatin for fast and sensitive epigenomic profiling of open chromatin, dna-binding proteins and nucleosome position. Nature Methods, 2013.

Campbell, A., Benton, J., De Bortoli, V., Rainforth, T., Deligiannidis, G., and Doucet, A. A continuous time framework for discrete denoising models. Advances in Neural Information Processing Systems, 35:28266–28279, 2022.

Chen, K. M., Wong, A. K., Troyanskaya, O. G., and Zhou, J. A sequence-based global map of regulatory activity for deciphering human genetics. Nature Genetics, 2022.

Chen, R. T. and Lipman, Y. Riemannian flow matching on general geometries. arXiv preprint arXiv:2302.03660, 2023.

Chen, T., ZHANG, R., and Hinton, G. Analog bits: Generating discrete data using diffusion models with selfconditioning. In The Eleventh International Conference on Learning Representations, 2023.

Dao, Q., Phung, H., Nguyen, B., and Tran, A. Flow matching in latent space. arXiv preprint arXiv:2307.08698, 2023.

de Almeida, B. P., Schaub, C., Pagani, M., Secchia, S., Furlong, E. E. M., and Stark, A. Targeted design of synthetic enhancers for selected tissues in the drosophila embryo. Nature, 2023.

Dhariwal, P. and Nichol, A. Diffusion models beat gans on image synthesis. Advances in neural information processing systems, 34:8780–8794, 2021.

Dieleman, S., Sartran, L., Roshannai, A., Savinov, N., Ganin, Y., Richemond, P. H., Doucet, A., Strudel, R., Dyer, C., Durkan, C., et al. Continuous diffusion for categorical data. arXiv preprint arXiv:2211.15089, 2022.

Dunham, I., Kundaje, A., Aldred, S. F., Collins, P. J., Davis, C. A., Doyle, F., Epstein, C. B., Frietze, S., Harrow, J., Kaul, R., Khatun, J., Lajoie, B. R., Landt, S. G., Lee, B.-K., Pauli, F., Rosenbloom, K. R., Sabo, P., Safi, A., Sanyal, A., Shoresh, N., Simon, J. M., Song, L., Trinklein, N. D., Altshuler, R. C., Birney, E., Brown, J. B., Cheng, C., Djebali, S., Dong, X., Ernst, J., Furey, T. S., Gerstein, M., Giardine, B., Greven, M., Hardison, R. C., Harris, R. S., Herrero, J., Hoffman, M. M., Iyer, S., Kellis, M., Kheradpour, P., Lassmann, T., Li, Q., Lin, X., Marinov, G. K., Merkel, A., Mortazavi, A., Parker, S. C. J., Reddy, T. E., Rozowsky, J., Schlesinger, F., Thurman, R. E., Wang, J., Ward, L. D., Whitfield, T. W., Wilder, S. P., Wu, W., Xi, H. S., Yip, K. Y., Zhuang, J., Bernstein, B. E., Green, E. D., Gunter, C., Snyder, M., Pazin, M. J., Lowdon, R. F., Dillon, L. A. L., Adams, L. B., Kelly, C. J., Zhang, J., Wexler, J. R., Good, P. J., Feingold, E. A., Crawford, G. E., Dekker, J., Elnitski, L., Farnham, P. J., Giddings, M. C., Gingeras, T. R., Guigo, R., Hubbard,´ T. J., Kent, W. J., Lieb, J. D., Margulies, E. H., Myers, R. M., Stamatoyannopoulos, J. A., Tenenbaum, S. A., Weng, Z., White, K. P., Wold, B., Yu, Y., Wrobel, J., Risk, B. A., Gunawardena, H. P., Kuiper, H. C., Maier, C. W., Xie, L., Chen, X., Mikkelsen, T. S., Gillespie, S., Goren, A., Ram, O., Zhang, X., Wang, L., Issner, R., Coyne, M. J., Durham, T., Ku, M., Truong, T., Eaton,

M. L., Dobin, A., Tanzer, A., Lagarde, J., Lin, W., Xue, C., Williams, B. A., Zaleski, C., Roder, M., Kokocin-¨ ski, F., Abdelhamid, R. F., Alioto, T., Antoshechkin, I., Baer, M. T., Batut, P., Bell, I., Bell, K., Chakrabortty, S., Chrast, J., Curado, J., Derrien, T., Drenkow, J., Dumais, E., Dumais, J., Duttagupta, R., Fastuca, M., Fejes-Toth, K., Ferreira, P., Foissac, S., Fullwood, M. J., Gao, H., Gonzalez, D., Gordon, A., Howald, C., Jha, S., Johnson, R., Kapranov, P., King, B., Kingswood, C., Li, G., Luo, O. J., Park, E., Preall, J. B., Presaud, K., Ribeca, P., Robyr, D., Ruan, X., Sammeth, M., Sandhu, K. S., Schaeffer, L., See, L.-H., Shahab, A., Skancke, J., Suzuki, A. M., Takahashi, H., Tilgner, H., Trout, D., Walters, N., Wang, H., Hayashizaki, Y., Reymond, A., Antonarakis, S. E., Hannon, G. J., Ruan, Y., Carninci, P., Sloan, C. A., Learned, K., Malladi, V. S., Wong, M. C., Barber, G. P., Cline, M. S., Dreszer, T. R., Heitner, S. G., Karolchik, D., Kirkup, V. M., Meyer, L. R., Long, J. C., Maddren, M., Raney, B. J., Grasfeder, L. L., Giresi, P. G., Battenhouse, A., Sheffield, N. C., Showers, K. A., London, D., Bhinge, A. A., Shestak, C., Schaner, M. R., Ki Kim, S., Zhang, Z. Z., Mieczkowski, P. A., Mieczkowska, J. O., Liu, Z., McDaniell, R. M., Ni, Y., Rashid, N. U., Kim, M. J., Adar, S., Zhang, Z., Wang, T., Winter, D., Keefe, D., Iyer, V. R., Zheng, M., Wang, P., Gertz, J., Vielmetter, J., Partridge, E., Varley, K. E., and Gasper, C. An integrated encyclopedia of dna elements in the human genome. Nature, 2012.

Floto, G., Jonsson, T., Nica, M., Sanner, S., and Zhu, E. Z. Diffusion on the probability simplex. arXiv preprint arXiv:2309.02530, 2023.

Forrest, A. R. R., Kawaji, H., Rehli, M., Kenneth Baillie, J., de Hoon, M. J. L., Haberle, V., Lassmann, T., Kulakovskiy, I. V., Lizio, M., Itoh, M., Andersson, R., Mungall, C. J., Meehan, T. F., Schmeier, S., Bertin, N., Jørgensen, M., Dimont, E., Arner, E., Schmidl, C., Schaefer, U., Medvedeva, Y. A., Plessy, C., Vitezic, M., Severin, J., Semple, C. A., Ishizu, Y., Young, R. S., Francescatto, M., Alam, I., Albanese, D., Altschuler, G. M., Arakawa, T., Archer, J. A. C., Arner, P., Babina, M., Rennie, S., Balwierz, P. J., Beckhouse, A. G., Pradhan-Bhatt, S., Blake, J. A., Blumenthal, A., Bodega, B., Bonetti, A., Briggs, J., Brombacher, F., Maxwell Burroughs, A., Califano, A., Cannistraci, C. V., Carbajo, D., Chen, Y., Chierici, M., Ciani, Y., Clevers, H. C., Dalla, E., Davis, C. A., Detmar, M., Diehl, A. D., Dohi, T., Drabløs, F., Edge, A. S. B., Edinger, M., Ekwall, K., Endoh, M., Enomoto, H., Fagiolini, M., Fairbairn, L., Fang, H., Farach-Carson, M. C., Faulkner, G. J., Favorov, A. V., Fisher, M. E., Frith, M. C., Fujita, R., Fukuda, S., Furlanello, C., Furuno, M., Furusawa, J.-i., Geijtenbeek, T. B., Gibson, A. P., Gingeras, T., Goldowitz, D., Gough, J., Guhl, S., Guler, R., Gustincich, S., Ha, T. J., Hamaguchi, M., Hara, M., Har-

Frey, N. C., Berenberg, D., Zadorozhny, K., Kleinhenz, J., Lafrance-Vanasse, J., Hotzel, I., Wu, Y., Ra, S., Bonneau, R., Cho, K., Loukas, A., Gligorijevic, V., and Saremi, S. Protein discovery with discrete walk-jump sampling. In The Twelfth International Conference on Learning Representations, 2024.

Haberle, V. and Stark, A. Eukaryotic core promoters and

the functional basis of transcription initiation. Nat. Rev. Mol. Cell Biol., 2018.

Han, X., Kumar, S., and Tsvetkov, Y. Ssd-lm: Semiautoregressive simplex-based diffusion language model for text generation and modular control. arXiv preprint arXiv:2210.17432, 2022.

Heusel, M., Ramsauer, H., Unterthiner, T., Nessler, B., and Hochreiter, S. Gans trained by a two time-scale update rule converge to a local nash equilibrium. Advances in Neural Information Processing Systems, 2017.

Ho, J. and Salimans, T. Classifier-free diffusion guidance. arXiv preprint arXiv:2207.12598, 2022.

Hon, C.-C., Ramilowski, J. A., Harshbarger, J., Bertin, N., Rackham, O. J. L., Gough, J., Denisenko, E., Schmeier, S., Poulsen, T. M., Severin, J., Lizio, M., Kawaji, H., Kasukawa, T., Itoh, M., Burroughs, A. M., Noma, S., Djebali, S., Alam, T., Medvedeva, Y. A., Testa, A. C., Lipovich, L., Yip, C.-W., Abugessaisa, I., Mendez, M., Hasegawa, A., Tang, D., Lassmann, T., Heutink, P., Babina, M., Wells, C. A., Kojima, S., Nakamura, Y., Suzuki, H., Daub, C. O., de Hoon, M. J. L., Arner, E., Hayashizaki, Y., Carninci, P., and Forrest, A. R. R. An atlas of human long non-coding rnas with accurate 5 ends. Nature, 2017.

Hoogeboom, E., Gritsenko, A. A., Bastings, J., Poole, B., Berg, R. v. d., and Salimans, T. Autoregressive diffusion models. arXiv preprint arXiv:2110.02037, 2021.

Igashov, I., Schneuing, A., Segler, M., Bronstein, M., and Correia, B. Retrobridge: Modeling retrosynthesis with markov bridges. In The Twelfth International Conference on Learning Representations, 2024.

Janssens, J., Aibar, S., Taskiran, I. I., Ismail, J. N., Gomez, A. E., Aughey, G., Spanier, K. I., De Rop, F. V., Gonzalez-´ Blas, C. B., Dionne, M., Grimes, K., Quan, X. J., Papasokrati, D., Hulselmans, G., Makhzami, S., De Waegeneer, M., Christiaens, V., Southall, T., and Aerts, S. Decoding gene regulation in the fly brain. Nature, 2022.

Li, Z., Ni, Y., Huygelen, T., Das, A., Xia, G., Stan, G.-B., and Zhao, Y. Latent diffusion model for DNA sequence generation. In NeurIPS 2023 AI for Science Workshop, 2023.

Lipman, Y., Chen, R. T., Ben-Hamu, H., Nickel, M., and Le, M. Flow matching for generative modeling. In The Eleventh International Conference on Learning Representations, 2022.

Liu, X., Gong, C., and Liu, Q. Flow straight and fast: Learning to generate and transfer data with rectified flow. arXiv preprint arXiv:2209.03003, 2022.

Luo, Y., Hitz, B. C., Gabdank, I., Hilton, J. A., Kagda, M. S., Lam, B., Myers, Z., Sud, P., Jou, J., Lin, K., Baymuradov, U. K., Graham, K., Litton, C., Miyasato, S. R., Strattan, J. S., Jolanki, O., Lee, J.-W., Tanaka, F. Y., Adenekan, P., O’Neill, E., and Cherry, J. M. New developments on the encyclopedia of dna elements encode data portal. Nucleic Acids Res., 2020.

Panigrahi, A. and O’Malley, B. W. Mechanisms of enhancer action: the known and the unknown. Genome Biology, 2021.

Penzar, D., Nogina, D., Noskova, E., Zinkevich, A., Meshcheryakov, G., Lando, A., Rafi, A. M., de Boer, C., and Kulakovskiy, I. V. LegNet: a best-in-class deep learning model for short DNA regulatory regions. Bioinformatics, 39, 2023.

Pooladian, A.-A., Ben-Hamu, H., Domingo-Enrich, C., Amos, B., Lipman, Y., and Chen, R. Multisample flow matching: Straightening flows with minibatch couplings. arXiv preprint arXiv:2304.14772, 2023.

Preuer, K., Renz, P., Unterthiner, T., Hochreiter, S., and Klambauer, G. Frechet chemnet distance: A metric for´ generative models for molecules in drug discovery. Journal ofChemical Information and Modeling, 2018.

Richemond, P. H., Dieleman, S., and Doucet, A. Categorical sdes with simplex diffusion. arXiv preprint arXiv:2210.14784, 2022.

Rombach, R., Blattmann, A., Lorenz, D., Esser, P., and Ommer, B. High-resolution image synthesis with latent diffusion models. In Proceedings ofthe IEEE/CVF Conference on Computer Vision and Pattern Recognition, 2022.

Saharia, C., Chan, W., Saxena, S., Li, L., Whang, J., Denton, E., Ghasemipour, S. K. S., Gontijo-Lopes, R., Ayan, B. K., Salimans, T., Ho, J., Fleet, D. J., and Norouzi, M. Photorealistic text-to-image diffusion models with deep language understanding. In Advances in Neural Information Processing Systems, 2022.

Salimans, T. and Ho, J. Progressive distillation for fast sampling of diffusion models. In International Conference on Learning Representations, 2022.

Shiraki, T., Kondo, S., Katayama, S., Waki, K., Kasukawa, T., Kawaji, H., Kodzius, R., Watahiki, A., Nakamura, M., Arakawa, T., Fukuda, S., Sasaki, D., Podhajska, A., Harbers, M., Kawai, J., Carninci, P., and Hayashizaki, Y. Cap analysis gene expression for high-throughput analysis of transcriptional starting point and identification of promoter usage. Proc. Natl. Acad. Sci. U. S. A., 2003.

Song, Y. and Ermon, S. Generative modeling by estimating gradients of the data distribution. Advances in neural information processing systems, 32, 2019.

Song, Y., Sohl-Dickstein, J., Kingma, D. P., Kumar, A., Ermon, S., and Poole, B. Score-based generative modeling through stochastic differential equations. In International Conference on Learning Representations, 2021.

Song, Y., Dhariwal, P., Chen, M., and Sutskever, I. Consistency models. Proceedings ofthe 40th International Conference on Machine Learning, pp. 32211–32252, 2023.

Taskiran, I. I., Spanier, K. I., Dickmanken, H., Kempynck,¨ N., Pancˇ´ıkova, A., Ek ´ s¸i, E. C., Hulselmans, G., Ismail, J. N., Theunis, K., Vandepoel, R., Christiaens, V., Mauduit, D., and Aerts, S. Cell-type-directed design of synthetic enhancers. Nature, 2023.

Tong, A., Malkin, N., Huguet, G., Zhang, Y., Rector-Brooks, J., Fatras, K., Wolf, G., and Bengio, Y. Improving and generalizing flow-based generative models with minibatch optimal transport. In ICML Workshop on New Frontiers in Learning, Control, and Dynamical Systems, 2023.

Vignac, C., Krawczuk, I., Siraudin, A., Wang, B., Cevher, V., and Frossard, P. Digress: Discrete denoising diffusion for graph generation. In The Eleventh International Conference on Learning Representations, 2023.

Wang, W. and Carreira-Perpinan, M. A. Projection onto´ the probability simplex: An efficient algorithm with a simple proof, and an application. arXiv preprint arXiv:1309.1541, 2013.

Whalen, R. G. Promoters, Enhancers, and Inducible Elements for Gene Therapy, pp. 60–79. Birkhauser Boston,¨ 1994.

Xu, Y., Deng, M., Cheng, X., Tian, Y., Liu, Z., and Jaakkola, T. S. Restart sampling for improving generative processes. In Thirty-seventh Conference on Neural Information Processing Systems, 2023.

Yin, T., Gharbi, M., Zhang, R., Shechtman, E., Durand, F., Freeman, W. T., and Park, T. One-step diffusion with distribution matching distillation. arxiv, 2023.

Zheng, Q., Le, M., Shaul, N., Lipman, Y., Grover, A., and Chen, R. T. Guided flows for generative modeling and decision making. arXiv preprint arXiv:2311.13443, 2023.

## A. Method Details

Flow Matching with Cross-Entropy Loss For all t and $\mathbf { x } \in S _ { K }$ , at convergence our denoising classifier satisfies

$$
\hat {p} (\mathbf {x} _ {1} \mid \mathbf {x}) = \frac {p _ {t} (\mathbf {x} \mid \mathbf {x} _ {1}) p _ {\mathrm{data}} (\mathbf {x} _ {1})}{p _ {t} (\mathbf {x})}\tag{25}
$$

Thus, if we parameterize the vector field via Equation 10, then we are assured that

$$
\hat {v} (\mathbf {x}, t; \theta) = \sum_ {i = 1} ^ {K} u _ {t} (\mathbf {x} \mid \mathbf {x} _ {1} = \mathbf {e} _ {i}) \frac {p _ {t} (\mathbf {x} \mid \mathbf {x} _ {1}) p _ {\mathrm{data}} (\mathbf {x} _ {1})}{p _ {t} (\mathbf {x})} = v (\mathbf {x}, t; \theta)\tag{26}
$$

## Proof of Proposition 1

Proposition 1. Suppose that a flow matching model is trained with the linear flow map (Equation $I I ) .$ . Then, for all $k = 2 , \ldots K$ and $\mathbf { x } \sim p _ { t } ( \mathbf { x } )$ , the converged model posterior $p ( \mathbf { x } _ { 1 } \mid \mathbf { x } ) \propto p _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } ) p _ { d a t a } ( \mathbf { x } _ { 1 } )$ has support over at most $k - 1$ verticesfor times $t > 1 / k$

Proof. In linear flow matching, the explicit form of the conditional probability path is given by

$$
p _ {t} (\mathbf {x} \mid \mathbf {x} _ {1} = \mathbf {e} _ {i}) = \left\{ \begin{array}{l l} [ (1 - t) ^ {K - 1} \Gamma (K) ] ^ {- 1} & x _ {i} \geq t \\ 0 & x _ {i} <   t \end{array} \right.\tag{27}
$$

Suppose for sake of contradiction that $t > 1 / k$ but $p _ { t } ( \mathbf { x _ { \alpha } } \mid \mathbf { x } _ { 1 } ) p _ { \mathrm { d a t a } } ( \mathbf { x } _ { 1 } ) \neq 0$ for $k ^ { \prime } \geq k$ values of $\mathbf { x } _ { 1 }$ . Without loss of generality, suppose that $\mathbf { e } _ { 1 } , \ldots . . \mathbf { e } _ { k }$ are k of those values. Then, by Equation 27, we have $x _ { i } \geq t \mathrm { f o r } i = 1 , . . . k$ . Then

$$
\mathbf {1} ^ {T} \mathbf {x} = \sum_ {i = 1} ^ {K} x _ {i} \geq \sum_ {i = 1} ^ {k} x _ {i} \geq k t > k \cdot \frac {1}{k} = 1\tag{28}
$$

This contradicts the fact that x must lie on the simplex.

## A.1. Dirichlet Conditional Vector Field

As preliminaries, we recall the definition of the multivariate beta function:

$$
\mathcal {B} \left(\alpha_ {1}, \dots \alpha_ {K}\right) = \frac {\prod_ {i = 1} ^ {K} \Gamma \left(\alpha_ {i}\right)}{\Gamma \left(\sum_ {i = 1} ^ {K} \alpha_ {i}\right)}\tag{29}
$$

and that of the incomplete (two-argument) beta function:

$$
\mathcal {B} (x; a, b) = \int_ {0} ^ {x} t ^ {a - 1} (1 - t) ^ {b - 1} d t\tag{30}
$$

with the identity $\boldsymbol { B } ( a , b ) = \boldsymbol { B } ( 1 ; a , b )$

We wish to construct a conditional flow $u _ { t } ( \mathbf { x } \mid \mathbf { x } _ { 1 } = \mathbf { e } _ { i } )$ which generates the evolution of the conditional probability path

$$
p _ {t} (\mathbf {x} \mid \mathbf {x} _ {1} = \mathbf {e} _ {i}) = \operatorname{Dir} (\mathbf {x}; 1, \dots \alpha_ {i} = 1 + t, \dots 1) = \frac {\Gamma (t + K)}{\Gamma (t + 1)} x _ {i} ^ {t}\tag{31}
$$

We choose the following ansatz for the functional form of $u _ { t }$ :

$$
u _ {t} (\mathbf {x} \mid \mathbf {x} _ {1} = \mathbf {e} _ {i}) = C (x _ {i}, t) (\mathbf {e} _ {i} - \mathbf {x})\tag{32}
$$

i.e., (1) the flow points towards the target vertex $\mathbf { e } _ { i }$ and (2) the magnitude is scaled by a constant dependent only on $x _ { i }$ and t. Then consider the $\left( K - 2 \right)$ -dimensional hyperplane $A _ { b }$ of constant $x _ { i } = b$ which cuts through the simplex, separating it into two regions $S _ { 1 } , S _ { 2 } \ ( \mathrm { F i g u r e } 7 )$ . We make the following key observation:

![](images/f1d5551d99b4d37f2fed2ba085fc9e943e6a1d36e415673bd554a059081635ec.jpg)  
Figure 7. Conceptual derivation of the conditional vector field

The probability flux crossing the plane $A _ { b }$ is equal to the the rate of change of the total probability of region $S _ { 1 }$ .

Thus, we solve for the constant $C ( x _ { i } , t )$ in the ansatz by deriving these two quantities and setting them equal to each other.

## Q1: What is the probability mass of $S _ { 1 }$ and its rate of change?

The probability mass of $S _ { 1 }$ can be obtained by integrating the density over each hyperplane $A _ { c }$ (defined by $x _ { i } = c )$ for $c < b$ and then integrating over all such hyperplanes. Since the density is a constant proportional to $x _ { i } ^ { t } = c ^ { t }$ over each hyperplane, we obtain

$$
p _ {t} (S _ {1}) \propto \int_ {0} ^ {b} c ^ {t} \cdot \mathrm{Vol} (A _ {c}) d c\tag{33}
$$

where $\mathrm { V o l } ( A _ { c } )$ refers to the volume of the intersection between the hyperplane and the simplex. Since this region is defined by $x _ { i } = c _ { \mathrm { { \small i } } }$ the remaining entries of x must add up to $1 - c .$ Thus, $A _ { c }$ can be viewed as a nonstandard probability simplex over $K - 1$ variables. The volume of this $\left( K - 2 \right)$ -dimensional space is proportional to $( 1 - c ) ^ { K - 2 }$ , giving

$$
\rho (S _ {1}) \propto \int_ {0} ^ {b} c ^ {t} (1 - c) ^ {K - 2} d c = \mathcal {B} (b; t + 1, K - 1)\tag{34}
$$

Normalizing, we obtain

$$
p _ {t} (S _ {1}) = \frac {\int_ {0} ^ {b} c ^ {t} (1 - c) ^ {K - 2} d c}{\int_ {0} ^ {1} c ^ {t} (1 - c) ^ {K - 2} d c} = \frac {\mathcal {B} (b ; t + 1 , K - 1)}{\mathcal {B} (t + 1 , K - 1)} = I _ {b} (t + 1, K - 1)\tag{35}
$$

where $I$ is the so-called regularized incomplete betafunction and is well-known as the CDF of the Beta distribution. Its derivative with respect to the first parameter is not available in closed form, but we write it as

$$
\tilde {I} _ {x} (a, b) = \frac {\partial}{\partial a} I _ {x} (a, b) = \frac {\partial}{\partial a} \frac {\mathcal {B} (x ; a , b)}{\mathcal {B} (a , b)}\tag{36}
$$

and thus obtain the rate of change of $p _ { t } ( S _ { 1 } )$ as $\tilde { I } _ { b } ( t + 1 , K - 1 )$

Q2: What is the probability flux across the hyperplane $A _ { b } \mathbf { : }$ The probability flux across $A _ { b }$ (into $S _ { 2 } )$ is given by

$$
J = \iint_ {A _ {b}} u _ {t} p _ {t} \cdot \hat {\mathbf {n}} d A = \iint_ {A _ {b}} p _ {t} \cdot C (b, t) (\mathbf {e} _ {i} - \mathbf {x}) \cdot \frac {\mathbf {n}}{\| \mathbf {n} \|} d A\tag{37}
$$

The normal vector n points from the center of the face opposite $\mathbf { e } _ { i }$ , specified by $x _ { i } = 0$ and $x _ { j } = 1 / ( K - 1 ) , j \neq i ,$ , towards $\mathbf { e } _ { i }$ . Thus, the probability flux density is given by the dot product of

$$
\begin{array}{c} \mathbf {e} _ {i} - \mathbf {x} = (- x _ {1}, \ldots \mathbf {x} _ {i} = 1 - b, \ldots - x _ {K}) \\ \mathbf {n} = \left(- \frac {1}{K - 1}, \ldots \mathbf {x} _ {i} = 1, \ldots - \frac {1}{K - 1}\right) \end{array}\tag{38}
$$

Since $\begin{array} { r } { \sum _ { j \neq i } x _ { j } = 1 - b } \end{array}$ , this dot product is equal to $( 1 - b ) K / ( K - 1 )$ . We also see that $\| \mathbf { n } \| = \sqrt { K / ( K - 1 ) }$ . Importantly, the flux density is constant on the hyperplane A, so the total flux is given by a simple product:

$$
J = C (b, t) \cdot p _ {t} \cdot (1 - b) \sqrt {\frac {K}{K - 1}} \operatorname{Vol} (A _ {b})\tag{39}
$$

$$
= C (b, t) \cdot \left[ \frac {1}{\sqrt {K}} \frac {\Gamma (t + K)}{\Gamma (t + 1)} b ^ {t} \right] (1 - b) \sqrt {\frac {K}{K - 1}} \frac {\sqrt {K - 1}}{\Gamma (K - 1)} (1 - b) ^ {K - 2}\tag{40}
$$

$$
= C (b, t) \cdot \frac {(1 - b) ^ {K - 1} b ^ {t}}{\mathcal {B} (t + 1 , K - 1)}\tag{41}
$$

where (for this step only) we note that the volume of a simplex over K variables viewed as a subset of $\mathbb { R } ^ { K }$ is $\sqrt { K } / \Gamma ( K )$ giving the Dirichlet PDF an additional factor of $1 / \sqrt { K }$ . Now setting $J = - \partial _ { t } p _ { t } ( S _ { 1 } )$ ) from above, we obtain

$$
C (b, t) = - \tilde {I} _ {b} (t + 1, K - 1) \frac {\mathcal {B} (t + 1 , K - 1)}{(1 - b) ^ {K - 1} b ^ {t}}\tag{42}
$$

Checking the transport equation. We check that $\nabla \cdot \left( p _ { t } \boldsymbol { u } _ { t } \right) = - \partial p _ { t } / \partial t$

$$
\nabla \cdot (p _ {t} u _ {t}) = - \nabla \cdot \left[ \frac {\Gamma (t + K)}{\Gamma (t + 1)} x _ {i} ^ {t} \cdot \tilde {I} _ {x _ {i}} (t + 1, K - 1) \frac {\mathcal {B} (t + 1 , K - 1)}{(1 - x _ {i}) ^ {K - 1} x _ {i} ^ {t}} (\mathbf {e} _ {i} - \mathbf {x}) \right]\tag{43}
$$

$$
= - \Gamma (K - 1) \nabla \cdot \left[ \frac {\tilde {I} _ {x _ {i}} (t + 1 , K - 1)}{(1 - x _ {i}) ^ {K - 1}} (\mathbf {e} _ {i} - \mathbf {x}) \right]\tag{44}
$$

$$
= - \Gamma (K - 1) \left[ \frac {\tilde {I} _ {x _ {i}} (t + 1 , K - 1)}{(1 - x _ {i}) ^ {K - 1}} \nabla \cdot (\mathbf {e} _ {i} - \mathbf {x}) + (\mathbf {e} _ {i} - \mathbf {x}) \cdot \nabla \frac {\tilde {I} _ {x _ {i}} (t + 1 , K - 1)}{(1 - x _ {i}) ^ {K - 1}} \right]\tag{45}
$$

The divergence of x on the $( K - 1 )$ -dimensional space $S _ { K }$ is $K - 1$ . Also, the gradient of a function dependently only on $x _ { i }$ has nonzero component only in the $x _ { i }$ direction.

$$
= - \Gamma (K - 1) \left[ \frac {\tilde {I} _ {x _ {i}} (t + 1 , K - 1)}{(1 - x _ {i}) ^ {K - 1}} (1 - K) + (1 - x _ {i}) \frac {\partial}{\partial x _ {i}} \frac {\tilde {I} _ {x _ {i}} (t + 1 , K - 1)}{(1 - x _ {i}) ^ {K - 1}} \right]\tag{46}
$$

$$
= - \Gamma (K - 1) \left[ \frac {\tilde {I} _ {x _ {i}} (t + 1 , K - 1)}{(1 - x _ {i}) ^ {K - 1}} (1 - K) + (1 - x _ {i}) \left(\tilde {I} _ {x _ {i}} \frac {K - 1}{(1 - x _ {i}) ^ {K}} + \frac {1}{(1 - x _ {i}) ^ {K - 1}} \frac {\partial \tilde {I} _ {x _ {i}}}{\partial x _ {i}}\right) \right]\tag{47}
$$

The first and second terms now cancel.

$$
= - \Gamma (K - 1) \left[ \frac {1}{(1 - x _ {i}) ^ {K - 2}} \frac {\partial}{\partial x _ {i}} \tilde {I} _ {x _ {i}} (t + 1, K - 1) \right]\tag{48}
$$

Substituting Equation 36 and interchanging the order of derivatives,

$$
= - \Gamma (K - 1) \left[ \frac {1}{(1 - x _ {i}) ^ {K - 2}} \frac {\partial}{\partial t} \frac {1}{\mathcal {B} (t + 1 , K - 1)} \frac {\partial}{\partial x _ {i}} \mathcal {B} (x _ {i}; t + 1, K - 1) \right]\tag{49}
$$

$$
= - \frac {1}{(1 - x _ {i}) ^ {K - 2}} \frac {\partial}{\partial t} \frac {\Gamma (K - 1)}{\mathcal {B} (t + 1 , K - 1)} x _ {i} ^ {t} (1 - x _ {i}) ^ {K - 2}\tag{50}
$$

$$
= - \frac {\partial}{\partial t} \frac {\Gamma (t + K)}{\Gamma (t + 1)} x _ {i} ^ {t} = - \frac {\partial p _ {t}}{\partial t}\tag{51}
$$

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
B. Experimental details
B.1. Training and Inference

Algorithm 1 TRAINING.

Input: N training sequences of one-hot vectors  $\{\mathbf{x}^{(n)}\}$  for  $n \in \{1 \ldots N\}$ , neural network  $\phi$  that takes a sequence as input and predicts probabilities for each sequence position.
for all  $\mathbf{x}^{(n)}$  do
    Sample  $t \sim Exp(1)$ 
    for all sequence position  $l \leftarrow 0$  to L - 1 do
    Sample noisy  $\tilde{\mathbf{x}}_{l}^{(n)} \sim p_{t}(\tilde{\mathbf{x}}_{l}^{(n)} \mid \mathbf{x} = \mathbf{x}_{l}^{(n)})$  where  $p_{t}(\tilde{\mathbf{x}}_{l}^{(n)} \mid \mathbf{x} = \mathbf{x}_{l}^{(n)}) = \text{Dir}(\tilde{\mathbf{x}}_{l}^{(n)}; \boldsymbol{\alpha} = \mathbf{1} + t \cdot \mathbf{x}_{l}^{(n)})$ 
    end for
    Predict  $\hat{\mathbf{p}} \leftarrow \phi(\tilde{\mathbf{x}}^{(n)}, t)$ 
    Optimize loss  $L = \frac{1}{L} \sum_{l=0}^{L} CrossEntropy(\hat{\mathbf{p}}_{l}, \mathbf{x}_{l}^{(n)})$ 
end for

Algorithm 2 INFERENCE.
Input: Trained neural network  $\phi$ . Number of integration steps N. Sequence length L. Maximum integration time  $t_{max}$ . Sample  $x_{0}$  to be a sequence of L probability vectors with each probability vector  $x_{0,l}$  sampled as  $x_{0,l} \sim \text{Dir}(\mathbf{x}; \mathbf{1})$ 
Set  $x_{t} \leftarrow x_{0}$ 
for  $n \leftarrow 0$  to N - 1 do
    Let  $t \leftarrow t_{max} \cdot n/N$ 
    Predict  $\hat{\mathbf{p}} \leftarrow \phi(\mathbf{x}_{t}, t)$ 
    for sequence position  $l \leftarrow 0$  to L - 1 do
    With  $x_{t,l,k}$  being the k-th entry of the probability vector  $x_{t,l}$ :
    for simplex dimension  $k \leftarrow 0$  to K - 1 do
    Calculate conditional vector field  $u_{t}(\mathbf{x}_{t,l} \mid \mathbf{x}_{1} = \mathbf{e}_{k}) = -\tilde{I}_{\mathbf{x}_{t,l,k}}(t + 1, K - 1)\frac{\mathcal{B}(t+1,K-1)}{(1-\mathbf{x}_{t,l,k})^{K-1}\mathbf{x}_{t,l,k}}(\mathbf{e}_{k} - \mathbf{x}_{t,l})$ 
    end for
    Calculate marginal vector field  $u_{t}, (\mathbf{x}_{t,l}) = \sum_{k=0}^{K} \hat{\mathbf{p}}_{l,k} u_{t}(\mathbf{x}_{t,l} \mid \mathbf{x}_{1} = \mathbf{e}_{k})$ 
    Take step  $x_{t,l} \leftarrow x_{t,l} + \frac{t_{max}}{N} \cdot u_{t}(\mathbf{x}_{t,l})$ 
    end for
end for
return  $x_{t}$
</div>

We provide algorithms for training and inference in Algorithm 1, and Algorithm 2. These describe the procedures for generating discrete data on a single simplex. When generating a discrete data sequence, they are extended easily by performing the same procedure for a sequence of simplices. Code is at $\mathtt { h t t p s : / / g i }$ thub.com/HannesStark/ dirichlet-flow-matching.

Toy experiments. We train all models in Figure 4 for 450,000 steps with a batch size of 512 to ensure that they have all converged and then evaluate the KL of the final step.

Promoter Design. We follow the setup of Avdeyev et al. (2023) and train for 200 epochs with a learning rate of $5 \times 1 0 ^ { - 4 }$ and early stopping on the MSE on the validation set. We communicated with Avdeyev et al. (2023) to ensure that we have the same training and inference setup as them, and we build on their codebase to evaluate the generated sequences with the Sei regulatory activity prediction model (Chen et al., 2022). Thus, we use 100 inference steps for our Dirichlet FM instead of the 400 that they use in their code since they state that they used 100 integration steps for the results in the paper, which is also stated in the paper. Under this setup, we obtain the performance numbers for Linear FM and Dirichlet FM. We also ran the autoregressive language model in this setup (except for the number of inference steps which does not apply). Meanwhile, the numbers we report for Bit Diffusion, D3PM, and DDSM are taken from the DDSM paper (Avdeyev et al., 2023).

Enhancer Design. For both evaluations, on the human melanoma cell and the fly brain cell dataset, we train for 800 epochs (convergence of validation curves is reached after approximately 300 for both datasets). We use FBD for early stopping. For

![](images/141c09d677bb3b2fd938278283ef7d7d64601fa8fb11d70ff6ea1cf4b5346954.jpg)

![](images/89c8405c3881544b84734439620e272173a789d887bd33d33d1439efa723db22.jpg)  
Figure 8. Histograms of cell type classes for fly brain cell enhancer sequence data and human melanoma cell data.

inference, we use 100 integration steps.

Classifier-free Guidance. For classifier-free guidance, we train with a conditioning ratio (the fraction of times we train with a class label as input instead of the no-class token as input) of 0.7. During inference, the inference Algorithm 2 is changed in that two probability vectors pˆ are predicted, once with class conditioning and once without class conditioning, which we sum together according to Equation 22. Then, we project the resulting probabilities onto the simplex since negative values can arise for guidance factors γ > 1. For this purpose, we use the algorithm by Wang & Carreira-Perpinan´ (2013).

Classifier Guidance. The noisy classifier that we train for classifier guidance has the same architecture as our generative model, except that we sum the final representations and feed them into a 2-layer feed-forward network that serves as classification head. For training, we use early stopping on the accuracy and train for approximately 800 epochs. During inference, we use automatic differentiation to obtain the classifier’s gradients with respect to the input points on the simplices. To perform classifier guidance, we then convert the flow model output probabilities to scores as described in Section 3.4, obtain the guided score by adding the unconditional and the conditional scores via Equation 23, and convert the obtained scores back to probabilities. These we project to the simplex (Wang & Carreira-Perpinan´ , 2013) from which we obtain the vector field for integration.

Classifier for FBD calculation. This classifier’s architecture is similar to that of the noisy classifier for classifier guidance. However, it does not have any time conditioning and takes token embeddings as input instead of points on the simplex. For training, we use early stopping on the accuracy and train approximately 100 epochs.

The sequence embeddings that we use to calculate FBD are given by the hidden features after the first layer of the classification head. The 4 classes that we choose for the cell type specific enhancer generation are chosen as classes with a good tradeoff between the area under the receiver operator characteristic curve and the area under the precision-recall curve, and er chose the class PNG for which Taskiran et al. (2023) had data available.

Distillation. For distillation, we run inference with the teacher model for every training step of the student model to obtain pairs of noise and training targets. With this, we train the student model on approximately 6 billion sequences.

Computational requirements. We train on RTX A600 GPUs. Training in the enhancer generation setup for 200 epochs on sequences with length 500 takes 7 hours. Our largest model uses approximately 8GB of RAM during training.

Architecture The architecture that we use for the promoter design experiments is the same as in DDSM (Avdeyev et al., 2023). In our other experiments we replaced group norm with layer norm in their architecture. The model consists of 20 layers of 1D convolutions interleaved with time embedding layers (and class-type embedding layers for classifier-free guidance) and normalization layers. We also experimented with Transformer architectures, which led to worse performance. All models use this 20-layer architecture except for the classifier for the Fly Brain data, which has 5 layers.

![](images/94b4a8c1bb04f1a981e8bb55f8ad2ee57ae2cc332829f3e89812535ee1f59129.jpg)  
Figure 9. Evaluation for cell type specific enhancer design with classifier guidance. We condition Dirichlet FM to generate sequences that are only active in a class of cell type via classifier guidance with varying γ. Results are shown for 4 classes in the Fly Brain cell data. The left y-axis FBD is computed between the generated sequences and the data distribution conditioned on the target class. The right y-axis PROB. refers to the target class probability of a classifier for the generated sequences.

## B.2. Data

For the enhancer data of 104665 fly brain cell sequences (Janssens et al., 2022), we use the same split as Taskiran et al. (2023), resulting in an 83726/10505/10434 split for train/val/test. Meanwhile, for the human melanoma cell dataset of 88870 sequences (Atak et al., 2021), their split has 70892/8966/9012 sequences. It is noteworthy that these datasets contain ATAC-seq data (Buenrostro et al., 2013), which means that not all sequences are guaranteed to be enhancers and actually enhance transcription of a certain gene. ATAC-seq only measures the chromatin accessibility of the sequences in the cell types, which is a necessary but not sufficient requirement for a sequence to be an enhancer. In Figure 8, we show histograms for the class distributions of both datasets. For the melanoma dataset, there is little class imbalance.

## C. Additional Results

Analytical toy experiment for classifier guidance. As a toy experiment to demonstrate our classifier guidance procedure, we construct a distribution conditioned on a binary random variable. The conditional distribution is a categorical distribution over 20 classes. In this setup, the time-dependent class probabilities conditioned on a noisy point on the simplex can be computed analytically. Thus, we can use them to obtain the vector field for Dirichlet FM analytically. Furthermore, the class probabilities and the gradients of their logarithm (the score) can be computed analytically. Hence, we can simulate classifier guided Dirichlet FM analytically for this toy distribution.

The results in Figure 10 show a close match between the empirical distribution of the generated data and the ground truth probabilities. This empirically confirms the effectiveness of our classifier guidance procedure that relies on converting probabilities to scores and converting them back to probabilities by solving a linear system of equations.

![](images/e7db8eed364abd5dc29401764f144de5fd5d663df4041e11c4484b8755617dfc.jpg)  
Figure 10. Simulation results for classifier guidance on a conditional categorical distribution with an analytically tractable vector field. In blue, we show a histogram (with frequencies normalized to density) of the generated classes for each class on the x-axis. In orange, we show the true probabilities of the toy distribution conditioned on the same class that we use for classifier guidance.

![](images/aee3a94adfba9a2f64e32491e54393a54818ae837f133128a6c353a5085fde84.jpg)

![](images/8cb8a9c4d62ee5ab3e5f41901f700e5a9d741e0403f173a928da2b9b2dc2a128.jpg)  
Figure 11. Per class performance of the classifiers similar to those used for evaluation and FBD calculation without early stopping. Shown are scatter plots for each class of the fly brain data (left) and the human melanoma cell data (right) between the area under the curve of the receiver operator characteristic (x-axis) and the area under the precision-recall curve (y-axis). The scatter plots match the results of the classifiers of Atak et al. (2021) and Janssens et al. (2022) closely.