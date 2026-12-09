# Joint Flow Matching for Generator-Consistent Classification

Hayden McAlister School of Computing University of Otago Dunedin, New Zealand hayden.mcalister@otago.ac.nz

Lech Szymanski School of Computing University of Otago Dunedin, New Zealand lech.szymanski@otago.ac.nz

## Abstract

We introduce Joint Flow Matching (JFM), a training framework for continuous normalising flows over multiple variables. Standard flow matching transports variables from noise to data simultaneously, offering no natural mechanism for forward and reverse conditional inference from a shared joint model. JFM resolves this by assigning opposite roles to each variable at the temporal endpoints. We prove that JFM produces a consistent joint distribution where that forward or reverse integration are conditionals of the same joint. We explore this consistency in the context of joint classification and generation as the basis for interpretability in discriminative-generative models. We validate JFM on conditional datasets producing competitive accuracy with inherently well-calibrated confidence scores without post-hoc calibration, and classifier-consistent image generation.

## 1 Introduction

The goal of any generative model is to learn a mapping from a tractable noise distribution to a complex data distribution. Continuous normalising flows (CNFs) [Chen et al., 2018] accomplish this by learning a time-indexed velocity field that transports probability mass from noise at t = 0 to data at $t = 1$ . Flow Matching [Lipman et al., 2023] has emerged as a particularly effective training paradigm for CNFs, enabling scalable training by regressing on analytically tractable conditional vector fields rather than requiring simulation of the flow during training. Most generative models (including CNFs) treat generation as a one-directional process: noise sample are pushed forward to approximate a data distribution. When the data consists of paired variables $\left( X , Y \right) ( \mathrm { e . g }$ ., images and class labels), these models typically capture $p ( X | Y )$ . Sampling the conditional distribution $p ( Y | X )$ requires either a separate discriminative model or costly approximate inference. There is no guarantee of consistency between the generative and discriminative directions.

We propose Joint Flow Matching (JFM), a framework that addresses this asymmetry by assigning noise and data distributions to opposite temporal endpoints: $p _ { 0 } ( X , Y ) = \dot { p } _ { \mathrm { n o i s e } } ( \dot { X } ) \dot { p _ { \mathrm { d a t a } } } ( Y )$ and $p _ { 1 } ( X , Y ) = p _ { \mathrm { d a t a } } ( X ) p _ { \mathrm { n o i s e } } ( Y )$ . JFM allows for generating Y given a value of X and vice versa. By learning a single reversible flow between these endpoints, our model simultaneously supports:

• Generation $( t : 0  1 ) \colon$ sample label noise $y _ { 0 } \sim p _ { \mathrm { n o i s e } } ( Y )$ and integrate forward to obtain an image $x _ { 1 } \sim p _ { \mathrm { d a t a } } ( X )$

• Classification (t : 1 → 0): given an image $x _ { 1 } \sim p _ { \mathrm { d a t a } } ( X )$ , integrate backward to obtain a label sample $y _ { 0 }$ whose distribution approximates $p ( Y | X )$

• Consistency: generative and discriminative conditional distributions are automatically consistent by bijectivity of the flow.

![](images/f7037b9a8007de4046783f2fb3f84dab77593372f7c5c7d859f8157a55e628c5.jpg)

![](images/1f9c570ecea0d98621795b4afb20e08b587e6ef37bb8bd2ff810dca0f624eba5.jpg)  
(a) The label and data distributions.

![](images/a6cee7c007bbbf1c7b400c5fb2e7fc255c85978a0f6ffe2f6d5a8fb671f82cb4.jpg)

![](images/080a07ef7b99c8de9fb279e15093a6b95f9912e4ed9ab5f2764e325e8d5f0032.jpg)

![](images/f031b6561f475a68d3f6ab69d6630c24511087f0116432c60ea0d8a5cb55af3b.jpg)  
(b) Standard flow matching generation.

![](images/a295fc52a1ef027d3f1023e0f9dcf89a550cab3ab6aae5257b7a6704d25eef73.jpg)  
(c) Joint flow matching generation.  
Figure 1: Forward flow in FM and JFM trained to model $p ( x | y )$ and $p ( y | x )$ for the dataset shown in (a). Colour indicates the class conditioning, corresponding to the distinct arms of the spiral. In standard FM, consistent bidirectional conditioning requires y to flow directly to x; this works poorly for the spiral under linear interpolation path (b). JFM has no trouble recovering $p ( x | y )$ under the same transport (c). Reverse flow for the two models is shown in Appendix A.

A further consequence of this construction is the learned joint distribution p<sub>JFM</sub>(X, Y ), which captures the coupling between X at t = 1 and Y at $t = 0$ induced by the trained flow. Unlike the endpoint distributions, which are factored by design, p encodes the dependence between X and Y learned during training. This distribution can be used to investigate which features of X are associated with Y , and may provide a complementary form of model-internal interpretability that does not rely solely on post-hoc attribution methods. The consistency property is discussed further in Sections 2 and 5.

A consequence of this induced joint distribution is that JFM explicitly characterises the consistency between the generative and discriminative conditionals by a shared invertible flow. This consistency enables a classifier and generator to be analysed through the same model, providing a potential mechanism for model-consistent interpretation of classification decisions. In contrast, independently trained generative and discriminative models provide no guarantee that generated samples or counterfactual transformations correspond to the features used by the classifier.

We demonstrate the advantage of the JFM construction over standard FM for consistent generationclassification modelling using the spiral dataset (Figure 1). We also demonstrate the generative abilities of JFM on real datasets, showing that a single model achieves competitive performance on both generation and classification benchmarks. A full analysis of these results is given in Section 5.

## Contributions

1. We introduce Joint Flow Matching, a training framework for CNFs over paired variables (X, Y) that yields consistent generative and discriminative inference from a single model.

2. We show that the bijectivity of the flow guarantees consistency between $p _ { \mathrm { J F M } } ( X | Y )$ and $p _ { \mathrm { J F M } } ( Y | X )$ , without additional constraints or regularisation

3. We validate JFM empirically on small benchmark datasets, demonstrating some emerging implications of generator-consistent classification.

## 2 Theory

## 2.1 Setup and Endpoint Distributions

Consider a joint space $\mathcal { X } \times \mathcal { Y } = \mathbb { R } ^ { | \mathcal { X } | } \times \mathbb { R } ^ { | \mathcal { Y } | }$ with a temporal parameter $t \in [ 0 , 1 ]$ . Let $p _ { \mathrm { d a t a } } ( X )$ and $p _ { \mathrm { d a t a } } ( Y )$ denote the marginal data distributions, with tractable noise distributions $p _ { \mathrm { n o i s e } } ( X )$ and $p _ { \mathrm { n o i s e } } ( Y )$ defined over the same spaces. We define the endpoint distributions as:

![](images/99a3a20757bc4ae4158fe9b326c0c7ffdc7d64ad96ccf0d51710139056f70225.jpg)

![](images/5f42befa3b1b387e52535214b5bac4ed76d7641819d07fe56bc06ac8ce0c93ff.jpg)

![](images/14119602c9fae47f805585701dfc5233bcbe8f74e7077de1a8efa10fbeb2aa74.jpg)

![](images/9cda4cd05a5f1306e88c334d29e221f82a75213164efdbe1eaa2d3ac8e6d7bbd.jpg)  
Figure 2: Illustration of the consistency of JFM. A flow is trained on the marginal distributions along the X and Y axes. The central plot shows the true joint distribution of the two variables. The left and right plots show the generated joint when conditioning on the X or Y variables respectively. Note the shadows of in the upper right and lower left quadrants of the generated distributions; although not present in the true distribution they are consistent between the generated marginals – generated joints match. The bands in the joints are for visualisation purposes only to make it clear which axis has been sampled over.

$$
p _ {0} (x, y) = p _ {\text { noise }} (x)   p _ {\text { data }} (y), \quad p _ {1} (x, y) = p _ {\text { data }} (x)   p _ {\text { noise }} (y).\tag{1}
$$

Both are valid joint distributions: at each endpoint, the two factors are independent by construction, since the noise distribution is chosen independently of the data distribution. Unlike standard CNFs, in which noise and data are assigned uniformly across variables at $t = 0$ and $t = 1$ respectively, we assign them in opposite roles for both X and Y.

We learn a continuous normalising flow $\Phi _ { t } : \mathcal { X } \times \mathcal { Y }  \mathcal { X } \times \mathcal { Y }$ defined by a velocity field v:

$$
\frac {\mathrm{d}}{\mathrm{d} t} \Phi_ {t} (x, y) = v (t, \Phi_ {t} (x, y)), \quad \Phi_ {0} (x, y) = (x, y).\tag{2}
$$

Under regularity conditions on $v , \Phi _ { t }$ is a diffeomorphism for each t, and in particular $\Phi _ { 1 }$ is a bijection. The flow is trained so that $( \Phi _ { 1 } ) _ { * } p _ { 0 } = p _ { 1 } , \mathrm { i . e . } \ \Phi _ { 1 }$ pushes $p _ { 0 }$ forward to $p _ { 1 }$ . By the change of variables formula,

$$
p _ {1} (x _ {1}, y _ {1}) = p _ {0} \big (\Phi_ {1} ^ {- 1} (x _ {1}, y _ {1}) \big) \cdot \left| \det J _ {\Phi_ {1} ^ {- 1}} (x _ {1}, y _ {1}) \right|,\tag{3}
$$

where $J _ { \Phi _ { 1 } ^ { - 1 } }$ denotes the Jacobian of $\Phi _ { 1 } ^ { - 1 }$ . Concretely, the transported sample $( x _ { 1 } , y _ { 1 } ) = \Phi _ { 1 } ( x _ { 0 } , y _ { 0 } )$ is obtained by integrating the ODE from Equation 2:

$$
(x _ {1}, y _ {1}) = (x _ {0}, y _ {0}) + \int_ {0} ^ {1} v (t, x _ {t}, y _ {t}) d t.\tag{4}
$$

## 2.2 The Joint Distribution

Standard CNFs couple variables at a shared data endpoint $( t = 1 )$ , making the joint $p _ { 1 } ( x , y ) =$ $p _ { \mathrm { d a t a } } ( x , y )$ explicit. In JFM the endpoint distributions are factored by design, so the learned coupling between X and Y is not directly visible at either end. It is instead encoded in the joint $p _ { \mathrm { J F M } } ( X , Y )$ defined as the joint distribution of the pair $( x _ { 1 } , y _ { 0 } )$ : the X-output of the forward flow paired with the Y-input, or equivalently the Y-output of the reverse flow paired with the Y-input.

Formally, we define the map $\Psi : \mathcal { X } \times \mathcal { Y }  \mathcal { X } \times \mathcal { Y }$ by

$$
\Psi (x _ {0}, y _ {0}) = \bigl (\pi_ {x} (\Phi_ {1} (x _ {0}, y _ {0})), y _ {0} \bigr),\tag{5}
$$

where $\pi _ { x }$ denotes the projection onto X by discarding the Y variable. The joint distribution is the pushforward $p _ { \mathrm { J F M } } : = \Psi _ { * } p _ { 0 }$ . We assume that for almost every $y _ { 0 } \in \mathcal { V }$ the map $\dot { \pi } _ { x } \circ \Phi _ { 1 } ( \cdot , y _ { 0 } ) : \mathcal { X }  \mathcal { X }$ is a diffeomorphism. Under this assumption, Ψ is itself a diffeomorphism, so the change of variables formula applies. Since Ψ transforms $x _ { 0 } \mapsto x _ { \cdot }$ <sub>1</sub> while holding $y _ { 0 }$ fixed, its Jacobian is block-triangular:

$$
J _ {\Psi} (x _ {0}, y _ {0}) = \left( \begin{array}{c c} \partial x _ {1} / \partial x _ {0} & \partial x _ {1} / \partial y _ {0} \\ 0 & I \end{array} \right),
$$

so | det $J _ { \Psi } { \big | } = { \big | } \operatorname* { d e t } \partial x _ { 1 } / \partial x _ { 0 } { \big | }$ . Applying the change of variables formula:

$$
p _ {\mathrm{JFM}} (x _ {1}, y _ {0}) = p _ {0} (x _ {0}, y _ {0}) \left| \det \frac {\partial x _ {0}}{\partial x _ {1}} \right| _ {y _ {0}} = p _ {\text {noise}} (x _ {0}) p _ {\text {data}} (y _ {0}) \left| \det \frac {\partial x _ {0}}{\partial x _ {1}} \right| _ {y _ {0}},\tag{6}
$$

where $x _ { 0 } = \bigl ( \pi _ { x } \circ \Phi _ { 1 } ( \cdot , y _ { 0 } ) \bigr ) ^ { - 1 } ( x _ { 1 } )$ . The Jacobian factor is replaced by a partial Jacobian for fixed $y _ { 0 }$ The same derivation can be made using the reverse flow starting with fixed $x _ { 1 }$ and finding $y _ { 1 } \mapsto y _ { 0 }$

While $\Phi _ { 1 }$ is a diffeomorphism on the full product space $\mathcal { X } \times \mathcal { V }$ by the regularity of $v ,$ , this does not in general imply that the slice maps $\pi _ { x } \circ \Phi _ { 1 } ( \cdot , y _ { 0 } ) : \mathcal { X }  \mathcal { X }$ are diffeomorphisms. The slice diffeomorphism assumption is not derivable from the ODE regularity conditions alone, but it is consistent with the inductive bias of neural velocity fields: a violation would require two distinct noise inputs, at the same label $y _ { 0 } .$ , to produce the same data output $x _ { 1 }$ under the learned flow. However, we almost never (in the statistical sense) observe this in practical neural velocity fields.

## 2.3 Consistency of Generative and Discriminative Conditionals

The central claim of JFM is that forward and backward integration through the same trained flow yield samples from the two conditionals of a single joint distribution $p _ { \mathrm { J F M } }$ , guaranteeing consistency between generation and classification.

• Forward (generation): draw $x _ { 0 } \sim p _ { \mathrm { n o i s e } } ( X )$ and $y _ { 0 } \sim p _ { \mathrm { d a t a } } ( Y )$ , integrate forward to obtain $( x _ { 1 } , y _ { 1 } ) = \Phi _ { 1 } ( x _ { 0 } , y _ { 0 } )$ . The output $x _ { 1 }$ is a sample from $p _ { \mathrm { J F M } } ( x _ { 1 } | y _ { 0 } )$

• Backward (classification): given $x _ { 1 } \ \sim \ p _ { \mathrm { d a t a } } ( X )$ , draw $y _ { 1 } ~ \sim ~ p _ { \mathrm { n o i s e } } ( Y )$ and integrate backward to obtain $( x _ { 0 } , y _ { 0 } ) = \Phi _ { 1 } ^ { - 1 } ( x _ { 1 } , y _ { 1 } )$ . The output $y _ { 0 }$ is a sample from $p _ { \mathrm { J F M } } ( y _ { 0 } | x _ { 1 } )$

Both claims follow directly from the definition of $p _ { \mathrm { J F M } }$ as $\Psi _ { * } p _ { 0 }$ . In the forward direction, $x _ { 1 } =$ $\pi _ { x } ( \Phi _ { 1 } ( x _ { 0 } , y _ { 0 } ) )$ , so for fixed $y _ { 0 }$ the distribution of $x _ { 1 }$ is exactly $p _ { \mathrm { J F M } } ( x _ { 1 } | y _ { 0 } )$ . In the backward direction, fixing $x _ { 1 }$ and marginalising over $y _ { 1 } \sim p _ { \mathrm { n o i s e } } ( Y )$ via $\Phi _ { 1 } ^ { - 1 }$ recovers the same conditional $p _ { \mathrm { J F M } } ( y _ { 0 } | x _ { 1 } )$ by the bijectivity of $\Phi _ { 1 }$ . Bayes’ theorem then gives the consistency relation:

$$
p _ {\mathrm{JFM}} (x _ {1} | y _ {0}) p _ {\text { data }} (y _ {0}) = p _ {\mathrm{JFM}} (y _ {0} | x _ {1}) p _ {\text { data }} (x _ {1}).\tag{7}
$$

This relationship holds for any flow $\Phi _ { 1 }$ satisfying the endpoint conditions in Equation 1. In standard CNFs both variables are transported from noise to data simultaneously, and there is no analogous backward pass that isolates $p ( { \dot { Y } } | X )$ : fixing $x _ { 1 }$ and integrating backward recovers $x _ { 0 } \sim p _ { \mathrm { n o i s e } } ( X )$ but gives no information about $y$ . There is no way to decompose the combined data distribution, which JFM solves by isolating one variable at either end of the time domain.

One limitation of JFM is that while the joint distribution of a flow model is consistent under this framework, the resulting joint distribution may not approximate the true data distribution unless well trained. We see this in Figure 2 where the empirical joint distributions induced by the two JFM conditionals show artefacts that are absent in the true distribution. The artefacts are consistent between realisations of two conditional distributions.

## 2.4 Training Objective

Following standard Flow Matching [Lipman et al., 2023], we express the velocity field as a parametric model and train it by minimising a conditional flow matching loss. For each training pair $( x _ { 1 } , y _ { 0 } ) \sim$ $p _ { \mathrm { d a t a } } ( X , Y )$ we sample noise variables $x _ { 0 } \sim p _ { \mathrm { n o i s e } } ( X ) , y _ { 1 } \sim p _ { \mathrm { n o i s e } } ( Y )$ and time $t \sim \mathcal { U } ( 0 , 1 )$

We then form the linearly interpolated intermediate states and their corresponding conditional target velocities:

$$
\begin{array}{l l} x _ {t} = (1 - t) x _ {0} + t x _ {1}, & u _ {x} = x _ {1} - x _ {0}, \\ y _ {t} = (1 - t) y _ {0} + t y _ {1}, & u _ {y} = y _ {1} - y _ {0}. \end{array}
$$

Note that $u _ { x } = x _ { 1 } - x _ { 0 }$ is a positive-direction target velocity (noise to data), while $u _ { y } = y _ { 1 } - y _ { 0 }$ is a negative-direction target (data to noise). This is due to the reversed roles of the Y variable inherent to JFM. Using the conditional flow matching trick proposed by Lipman et al. [2023] and the optimal transport probability path to interpolate velocities across time we construct the training loss:

$$
\mathcal{L}(\theta) = \mathbb{E}_{\substack{t\sim \mathcal{U}[0,1]\\ (x_{1},y_{0})\sim p_{\text{data}}(X,Y)\\ x_{0}\sim p_{\text{noise}}(X),y_{1}\sim p_{\text{noise}}(Y)}}\| v_{x}^{\theta}(x_{t},y_{t},t) - u_{x}(x_{t})\|^{2} + \| v_{y}^{\theta}(x_{t},y_{t},t) - u_{y}(y_{t})\|^{2}.\tag{8}
$$

## 3 Related Work

There are many families of generative models. Generative adversarial networks [Goodfellow et al., 2014] train a generator and discriminator jointly via a minimax objective. While capable of highquality synthesis, training a GAN is often unstable [Srivastava et al., 2017, Thanh-Tung and Tran, 2020], the generator and discriminator are architecturally separate, and there is no mechanism for consistent conditional inference. Variational autoencoders [Kingma et al., 2014] introduce an encoder decoder pair trained by modelling the latent-space distribution, but are limited in both sample quality and density estimation accuracy. Diffusion models [Sohl-Dickstein et al., 2015, Ho et al., 2020, Song et al., 2021, Yang et al., 2023] achieve state-of-the-art sample quality by learning to reverse a fixed forward-noising process and have been extensively studied for their generalisation properties [Kadkhodaie et al., 2024, Niedoba et al., 2025, Vastola, 2025].

Discrete normalising flows [Tabak and Turner, 2013, Rezende and Mohamed, 2015, Dinh et al., 2017, Kingma et al., 2016] construct a bijection from a tractable base distribution to the data distribution using a physically inspired velocity field. The bijective nature of normalising flows gives rise to exact likelihood computation, although discrete normalising flows require expensive computation for training and inference. Continuous normalising flows (CNFs) [Chen et al., 2018, Grathwohl et al., 2019] generalise discrete normalising flows to a continuous-time setting, parameterising the dynamics of a probability density over time and using a neural ODE to model them. Maximum-likelihood training of CNFs requires expensive simulation of the ODE during each gradient step; Flow Matching [Lipman et al., 2023] resolves this by forming a tractable conditional velocity field with equivalent gradient once marginalised.

CNFs have been explored in a multitude of ways, particularly around improving training and inference efficiency. Rectified Flows [Liu et al., 2022] and Optimal Flow Matching [Kornilov et al., 2024] improve inference by straightening flow trajectories. Multisample Flow Matching [Pooladian et al., 2023] and minibatch optimal transport [Tong et al., 2023] reduce training variance and decrease training epochs. Flow matching has been extended to Riemannian manifolds [Chen and Lipman, 2024], enabling applications over non-Euclidean geometries. Our contributions are orthogonal to the efficiency improvements from the broader flow matching literature. These techniques can be applied directly to JFM for efficiency gains.

Applications of flow-based models span image synthesis [Gu et al., 2025a], video generation [Kumar et al., 2020, Gu et al., 2025b], and image restoration [Martin et al., 2025, Zhang et al., 2024]. Recent theoretical work has studied the exact structure of special classes of flow matching solutions [Bertrand et al., 2025] as well as the denoising of generated samples [Gagneux et al., 2025].

## 3.1 Generation-Classification Duality

Several lines of work have sought to unify generation and classification in a single model. Energybased models [Du and Mordatch, 2019, Song and Kingma, 2021] define a scalar energy $E ( x , y )$ from which both $p ( x )$ and $p ( y | x )$ can be derived. However, inference requires expensive MCMC methods and uses an intractable partition function, making exact likelihoods impossible. Joint energy-based models such as JEM [Grathwohl et al., 2020] reinterpret a discriminative classifier as an energybased generative model, but generation quality suffers compared to dedicated generative models and MCMC remains a bottleneck [although this was addressed in Grathwohl et al., 2021]. Classifier-free guidance [Ho and Salimans, 2021] steers diffusion samples toward a desired class at inference time but fails to produce a consistent joint model. To our knowledge, JFM is the first flow-based framework in which a single reversible model provides samples from both $p ( x | y )$ and $p ( y | x )$ with a provable consistency guarantee without requiring separate networks, MCMC, approximate inference, or additional regularisation.

[Li et al., 2023], building on the work of [Clark and Jaini, 2023], construct a classifier form a diffusion generator by comparing the quality of mutliple restorations of an image corrupted with noise, each time conditioning on a different candidate form a set of classification labels. Though re-purposing of the generator is a useful trick, it does not give actual consistency between generation and classification. CycleGAN Zhao et al. [2020] employs a similar training method to our FM setup in the spiral example in Figure 1, learning a direct mapping from one conditional to another. Their work can be used to map from images conditioned on one label to those conditioned on another. JFM can achieve this, as illustrated in Figure 3, in which we switch the conditional $y _ { 0 }$ while keeping the noise $x _ { 0 }$ derived from an image, producing new images that swap the the object retaining independent context. The consistency property of JFM means we use this visualisation to show what is correlated and what is not with the class membership of the model.

Classical saliency methods (e.g. Simonyan et al., 2014, Zeiler and Fergus, 2014, see Li et al., 2021, for a metastudy) compute input-gradient maps or feature activation visualisations for a fixed classifier, but these are separate from any generative model. GAN-based approaches [Goetschalckx et al., 2019] explore the latent geometry of the generator model but require a separately trained discriminator to assign meaning to generated images. Integrated gradients [Sundararajan et al., 2017] and Shapleyvalue methods [Lundberg and Lee, 2017] give semantic attributions to inputs for classifiers but are decoupled from any generative model. The joint distribution in JFM arises naturally from the coupling learned by the flow itself. The attributions are drawn from the same model that performs both generation and classification.

Concurrent to our work, Caetano et al. [2026] proposed Symmetrical Flow Matching (SFM), which also exploits opposite endpoint assignments in a flow model to enable both generative and discriminative inference. Both approaches share the observation that a single reversible flow can support generation and classification by assigning different endpoint roles to the image and label variables. While SFM primarily investigates this construction as a means to improve empirical performance across generation, segmentation, and classification tasks, our focus is on the theoretical and conceptual implications of the resulting consistency. SFM demonstrates the practical potential of symmetric flow constructions through strong task performance, while JFM focuses on formally characterising the consistency property and investigating its implications for understanding model behaviour.

## 4 Methodology

The JFM framework can be implemented using any parametric velocity model $v ( t , x _ { t } , y _ { t } )$ and trained using the flow matching objective set out in Equation 8. The exact form of the velocity model will almost certainly be determined by the application. For simple toy examples (see Section 5.1) we have employed a small multilayer-perceptron with X and Y concatenated for input and output. All trainings used AdamW optimiser with default weight decay of 0.01 and learning rate decayed with cosine annealing.

## 4.1 Image Generation-Classification

For image generation-classification we used an ADM-style U-Net backbone [Dhariwal and Nichol, 2021], following prior diffusion and flow-matching work, with the key addition of a classification head attached at the bottleneck for label velocity output.

The U-Net takes as input the image $\boldsymbol { x } _ { t } \in \mathbb { R } ^ { C \times H \times W }$ , label $\boldsymbol { y } _ { t } \in \mathbb { R } ^ { K }$ , and time $t \in [ 0 , 1 ]$ , and produces output velocities $( v _ { x } ( t ) , v _ { y } ( t ) ) = v ( x _ { t } , y _ { t } , t )$ . Image is fed end-to-end with standard encoder and decoder made up of attention and residual blocks [He et al., 2015]. Time t is sinusoidally embedded [Vaswani et al., 2017] and injected into the model along with the embedding of the label $y _ { t }$ in the standard way via scale-shift normalisation [Ioffe and Szegedy, 2015]. Image velocity $v _ { x } ( t )$ is taken at the output of the decoder network, which naturally has the same dimension as the input image.

We extract the label velocity $v _ { y } ( t )$ from the bottleneck of the U-Net after passing it through an MLP classifier head. The bottleneck encodes the most abstract, class-discriminative features of the image, making it the natural place to extract information about the label. This mirrors the intuition that classification relies on global, low-frequency image structure, which is most concentrated at the coarsest spatial scale. Thus, in our UNet, the encoder path is a feature extractor for both image generation and classification.

## 4.2 Training

We trained U-Net to model the objective described in Equation 7 using the loss defined in Equation 8 with initial learning rate of $3 \times 1 \bar { 0 } ^ { - 4 }$ . Images $x _ { 1 }$ were standardised to zero mean and unit variance, the labels $y _ { 0 }$ one-hot encoded. Although one-hot encoding represents a discrete label distribution rather than a continuous endpoint distribution, we found this formulation sufficient for applying the Flow Matching objective and achieving stable training in all experiments. Noise samples $x _ { 0 }$ and $y _ { 1 }$ were sampled from the standard multivariate Gaussian distribution, $x _ { 0 } \sim \mathcal { N } ( 0 , \sigma _ { x } I )$ and $y _ { 1 } \sim \mathcal { N } ( 0 , \sigma _ { y } I )$ , with $\sigma _ { x } = 1 . 0$ and $\sigma _ { y } = 0 . 1$

The best velocity model weights were selected based on validation classification accuracy, evaluated after each epoch using a single 5-step reverse-flow pass over validation data with fixed noise initialisation of $y _ { 1 } = \mathbf { 0 }$

## 4.3 Inference

Generation $( t : 0  1 )$ To generate an image conditioned on label $y _ { 0 }$ , we sample image noise $x _ { 0 } \sim p _ { \mathrm { n o i s e } } ( X )$ and numerically integrate the ODE from Equation 2 forward from $t = 0$ to $t = 1$ using the Euler method:

$$
x _ {t + \Delta t} = x _ {t} + \Delta t \cdot v _ {x} ^ {\theta} (x _ {t}, y _ {t}, t), \qquad y _ {t + \Delta t} = y _ {t} + \Delta t \cdot v _ {y} ^ {\theta} (x _ {t}, y _ {t}, t).
$$

The output $x _ { 1 }$ is the generated image; $y _ { 1 }$ is discarded. Conditioning is implicit on the label $y _ { 0 }$ which starts as a one-hot encoded class label.

Classification $( t : 1  0 )$ To classify an image $x _ { 1 }$ , we initialise $y _ { 1 } \sim p _ { \mathrm { n o i s e } } ( Y )$ and integrate the ODE backward from $t = 1$ to $t = 0$ by the same process as above with negated velocity:

$$
x _ {t - \Delta t} = x _ {t} - \Delta t \cdot v _ {x} ^ {\theta} (x _ {t}, y _ {t}, t), \qquad y _ {t - \Delta t} = y _ {t} - \Delta t \cdot v _ {y} ^ {\theta} (x _ {t}, y _ {t}, t).
$$

The output $y _ { 0 }$ is a real-valued score vector over the classes. The predicted class is taken to be $\hat { k } = \mathrm { a r g m a x } _ { k } ( y _ { 0 } ) _ { k }$ . We estimate classification confidence via Monte Carlo sampling, drawing multiple samples of $y _ { 1 }$ with the same $x _ { 1 }$ , flowing it to $y _ { 0 }$ and taking the most frequent predicted label; confidence is its empirical frequency.

## 5 Results

## 5.1 The Spiral

We generated this dataset from a bimodal distribution whose modes lie along two interleaving spiral curves. The labels correspond to the modes of the distribution one-hot encoded in $\mathbb { R } ^ { 2 }$ . With some added noise, these form $p _ { \mathrm { d a t a } } ( X )$ and $p _ { \mathrm { d a t a } } ( Y )$ respectively. Both standard flow matching and joint flow matching were trained with an MLP velocity model of four hidden layers of 128 SiLU units each. We trained over 200 epochs with the batch size of 1024 and the starting learning rate of $1 0 ^ { - 3 }$ . ODE integration uses the Euler method with 64 function evaluations. The results are shown in Figures 1 and 5.

FM. The flow is trained to transport labels $z _ { 0 } \sim p _ { \mathrm { d a t a } } ( Y )$ to data $z _ { 1 } \sim p _ { \mathrm { d a t a } } ( X )$ . For this, FM necessitates that both variables are embedded in the shared space and the labels are infused with some noise (as FM’s bijective flow would not able to map two point labels to more points on the spiral). Each class occupies a mode of a multimodal Gaussian at $t = 0$ , and the flow must scatter these clusters onto the correct spiral arm at $t = 1$ . However, the spiral arms are tightly intertwined: straight-line paths from a label cluster to its target arm inevitably pass through the opposite arm. This could be solved with a flow over appropriate manifold, but we assume no such prior knowledge, in which case straight-line paths are preferred by the optimal transport assumptions [Chen and Lipman, 2024]. As shown in Figure $^ { 1 \mathrm { b } , }$ the resulting samples populate both arms regardless of the conditioning label: $p _ { \mathrm { d a t a } } ( X )$ is recovered, but $p _ { \mathrm { d a t a } } ( X \mid \mathbf { \bar { \theta } } _ { Y } )$ is essentially uninformative.

JFM. Each data sample $x _ { 1 } \sim p _ { \mathrm { d a t a } } ( X )$ is paired with noise $x _ { 0 } \sim \mathcal { N } ( 0 , I )$ and label sample $y _ { 0 } \sim p _ { \mathrm { d a t a } } ( Y )$ with $y _ { 1 } \sim \mathcal { N } ( 0 , 0 . 1 \cdot I )$ for linear interpolation and trained jointly over $t \sim \mathcal { U } ( 0 , 1 )$ .

![](images/7cc2bec5fb2a19205572b1df01d6764e2bc7854d3df32e771a9deb22ca07a643.jpg)  
Figure 3: CIFAR-10 images JFM-generated from the noise $x _ { 0 }$ recovered via reverse flow from the original image from the class “cat" (left column) then forward flowed with different label conditioning in each following column.

Because the label and data variables occupy separate spaces, the label signal is never corrupted by proximity to the data manifold, and remains informative throughout integration even as it is transported toward noise. The flow (in the forward direction) simultaneously routes $x _ { 0 }$ to the correct spiral arm and transports $y _ { 0 } \mathrm { t o } p _ { \mathrm { n o i s e } } ( Y )$ , decoupling class conditioning from intra-class variability. As shown in Figure 1c, JFM achieves near-perfect conditioning fidelity: samples conditioned on two class flow to appropriate arms of the spiral. In Figure 5c, the backward pass recovers the correct class label from a data point, confirming that a single model simultaneously performs generation and classification.

## 5.2 Image Data

We evaluate JFM on the MNIST [LeCun et al., 1998] and CIFAR-10 datasets [Krizhevsky and Hinton, 2009]. We use the modified U-Net architecture described in Section 4. Our models were trained on an NVIDIA L40 GPU for 100 (MNIST) and 500 (CIFAR10) epochs, the latter with standard data augmentation. We perform classification via reverse ODE integration over 20 steps. Confidence is defined as empirical frequency of the modal prediction across 10 samples of label noise $y _ { 1 }$ , and calibration is evaluated using top-label Expected Calibration Error (ECE) with 10 equal-width bins.

We report a test accuracy of 0.996 and ECE of 0.003 on MNIST, and a test accuracy of 0.908 with ECE of 0.057 on CIFAR-10. For both datasets, ECE is low, indicating that calibration emerges naturally from the model.

Figure 3 shows conditional reconstruction akin to CycleGAN Zhao et al. [2020], which takes an explainability aspect in JFM. We take a test image from CIFAR10 dataset, and reverse flow it through JFM-trained U-Net (over 200 steps) to obtain the noise $x _ { 0 }$ that specifies the class-independent variation. We then flow forward (over 200 steps) using the same $x _ { 0 }$ while changing $y _ { 0 }$ to generate respective images of different classes. Inspecting what changes and what stays the same allows us to interpret the class-related and class-independent aspects of an image, as determined by the model. For example, in the second row, the hand is mostly left intact across images of different class, just as is the orange colour in the bottom row. The model clearly does not “see" these aspects as class-related. On the other hand, the switch from uniform to horizon separated background in bottom row indicates that the “ship" and "truck" classification is strongly correlated with background . Consistency of generation and classification in JFM provides natural means of interpreting model’s decision-making without post-hoc methods.

![](images/097407cd39f7ee38f384f0fdb78a532a62f1eabf20b84cfc88b4fdcb4f82d1d7.jpg)  
(a) Class: car.

![](images/cbc08223ca0081d0acf1fdf18912c55b857212482cc1126bf53c58d1a29f9a3e.jpg)

![](images/5030fd584b73554ac5a1095e228b7f18148206f10d4f28450cc50e39f7abd77b.jpg)

![](images/38027b4220fb4a9c4c4a6f4a7576f5f3bcc1d8b1861fc80ec58d7798b28792cc.jpg)  
(b) Class: cat.

![](images/1e71b0f2a8cb6ffdfe618fd731119c9587e0b85beab09ab8ab07039e64efde4b.jpg)

![](images/58b71ed635b705e079a336fe3fb4e46b147a3076cb66a4c80c48a130236568f6.jpg)  
(c) Class: plane.  
Figure 4: Generated examples for select CIFAR10 classes grouped by confidence of the reverse-flow classification. Columns group images by confidence interval (shown above the column), determined by the proportion of correct classifications when starting from random class noise seeds. That is, the left-most column of each class contains the images the model is most confident in for that class. Due to the consistency property, we can use these confidences to make inferences about the typical generations of the flow model.

Figure 4 illustrates another potential interpretability avenue for JFM-trained models. We generated a set of images conditioned on a class label by sampling $x _ { 0 }$ and forward flowing through JFM (over 100 steps). We then reverse flowed and classified those images 20 times sampling different $y _ { 1 }$ to obtain the confidence of classification. Binning the generated images into confidence intervals, we may then inspect common properties that lead to high or low confidence, which reveals the features driving the classifier predictions. If specific image subjects are common in only high confidence examples for a class we can infer that subject is representative of the internal representation of that class, hence the generator would likely create images with that subject. This is meaningful because of the consistency between the generator and classifier in JFM-trained model. Notably, the internal representation need not align with the semantics of the class label, but generated images may reveal biases that test data might not be testing for. For more confidence examples of generated images see Appendix C.

## 6 Conclusion

We introduced Joint Flow Matching (JFM), a training framework for continuous normalising flows that yields consistent generative and discriminative inference from a single reversible model. By assigning X and $Y$ to opposite temporal endpoints, the endpoint distributions factorise exactly, and the learned flow implicitly defines a joint distribution $p _ { \mathrm { J F M } } ( X , Y )$ . No additional constraints, regularisation, or auxiliary networks are required to enforce this consistency.

We formalised the joint distribution (Equation 6) and proved that forward and backward integration through the same flow yield samples from $p _ { \mathrm { J F M } } ( X | \bar { Y } )$ and $p _ { \mathrm { J F M } } ( Y | X )$ respectively, with the consistency relation in Equation 7 holding for any well trained flow satisfying the endpoint conditions. The consistency property is perhaps the most important contribution of this manuscript. We believe that consistency will be a coveted property of future generative and discriminative models with meaningful interpretability methods.

This work has limitations. Though we demonstrated JMF’s competitive performance on both generation and classification with MNIST and CIFAR10, as with all CNFs, the learned joint distribution p is not necessarily equal the true data joint $p _ { \mathrm { d a t a } } ( X , Y )$ ). JFM guarantees internal consistency be tween generation and classification, not correctness relative to any external ground truth. Well-tuned hyperparameters, representative training data, and sufficient training are all still required to produce a useful model under JFM. The slice-diffeomorphism assumption required for Equation 6 may be violated by pathological datasets. The framework extends naturally to continuous $\bar { Y }$ variables (e.g. regression targets or structured outputs), but the behaviour of the reversed conditional $p _ { \mathrm { J F M } } ( Y | X )$ in such settings have not been characterised. Lastly, the training of a joint generative-discriminative model may be computationally more taxing than doing either separately.

We acknowledge that our work may contribute to the ongoing societal impacts of generative modelling. Advances in the field lower the barrier to creating convincing synthetic media, which may be exploited for the creation of disinformation or harmful material. The interpretability afforded by the consistency property could also be misused to identify and exploit sensitive correlations in data. On the positive side, the consistency property has the potential to reduce a class of bias that arises in standard generative pipelines.

Several extensions naturally follow from the JFM framework. The consistency guarantee holds for any choice of velocity model and noise distribution, so rectification [Liu et al., 2022], optimal-transport couplings [Tong et al., 2023], and Riemannian generalisations [Chen and Lipman, 2024] can all be applied directly. The joint distribution also offers a principled basis for model-internal interpretability: visualising $p _ { \mathrm { J F M } } ( X | y _ { 0 } )$ across different label values reveals which regions of the image distribution are associated with each class without post-hoc attribution methods.

Code availability. The implementation accompanying this work is publicly available at: https://github.com/4c4a394f/anon-4c4a394f.

## Acknowledgments and Disclosure of Funding

This work was supported by a University of Otago University Research Grant (UORG).

## References

Ricky T. Q. Chen, Yulia Rubanova, Jesse Bettencourt, and David K Duvenaud. Neural Ordinary Differential Equations. In Advances in Neural Information Processing Systems, volume 31. Curran Associates, Inc., 2018.

Yaron Lipman, Ricky T. Q. Chen, Heli Ben-Hamu, Maximilian Nickel, and Matt Le. Flow Matching for Generative Modeling. In International Conference on Learning Representations, 2023.

Ian J. Goodfellow, Jean Pouget-Abadie, Mehdi Mirza, Bing Xu, David Warde-Farley, Sherjil Ozair, Aaron Courville, and Yoshua Bengio. Generative Adversarial Nets. In Advances in Neural Information Processing Systems, volume 27. Curran Associates, Inc., 2014.

Akash Srivastava, Lazar Valkov, Chris Russell, Michael U. Gutmann, and Charles Sutton. VEEGAN: Reducing Mode Collapse in GANs using Implicit Variational Learning. In Advances in Neural Information Processing Systems, volume 30. Curran Associates, Inc., 2017.

Hoang Thanh-Tung and Truyen Tran. Catastrophic forgetting and mode collapse in GANs. In International Joint Conference on Neural Networks, 2020.

Diederik P. Kingma, Danilo J. Rezende, Shakir Mohamed, and Max Welling. Semi-supervised Learning with Deep Generative Models. In Advances in Neural Information Processing Systems, volume 27. Curran Associates, Inc., 2014.

Jascha Sohl-Dickstein, Eric Weiss, Niru Maheswaranathan, and Surya Ganguli. Deep Unsupervised Learning using Nonequilibrium Thermodynamics. In International Conference on Machine Learning, pages 2256–2265. PMLR, 2015.

Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising Diffusion Probabilistic Models. In Advances in Neural Information Processing Systems, volume 33. Curran Associates, Inc., 2020.

Yang Song, Jascha Sohl-Dickstein, Diederik P. Kingma, Abhishek Kumar, Stefano Ermon, and Ben Poole. Score-Based Generative Modeling through Stochastic Differential Equations. In International Conference on Learning Representations, 2021.

Ling Yang, Zhilong Zhang, Yang Song, Shenda Hong, Runsheng Xu, Yue Zhao, Wentao Zhang, Bin Cui, and Ming-Hsuan Yang. Diffusion Models: A Comprehensive Survey of Methods and Applications. ACM Computing Surveys, 56(4), 2023.

Zahra Kadkhodaie, Florentin Guth, Eero P. Simoncelli, and Stéphane Mallat. Generalization in diffusion models arises from geometry-adaptive harmonic representations. In International Conference on Learning Representations, 2024.

Matthew Niedoba, Berend Zwartsenberg, Kevin Murphy, and Frank Wood. Towards a Mechanistic Explanation of Diffusion Model Generalization. In International Conference on Machine Learning, 2025.

John J. Vastola. Generalization through variance: How noise shapes inductive biases in diffusion models. In The Thirteenth International Conference on Learning Representations, 2025.

E. G. Tabak and Cristina V. Turner. A Family of Nonparametric Density Estimation Algorithms. Communications on Pure and Applied Mathematics, 66(2):145–164, 2013.

Danilo Jimenez Rezende and Shakir Mohamed. Variational Inference with Normalizing Flows. In International Conference on Machine Learning, volume 37, pages 1530–1538. PMLR, 2015.

Laurent Dinh, Jascha Sohl-Dickstein, and Samy Bengio. Density estimation using Real NVP. In International Conference on Learning Representations, 2017.

Diederik P. Kingma, Tim Salimans, Rafal Jozefowicz, Xi Chen, Ilya Sutskever, and Max Welling. Improving Variational Inference with Inverse Autoregressive Flow. In Advances in Neural Information Processing Systems, volume 29. Curran Associates, Inc., 2016.

Will Grathwohl, Ricky T. Q. Chen, Jesse Bettencourt, Ilya Sutskever, and David Duvenaud. FFJORD: Free-form Continuous Dynamics for Scalable Reversible Generative Models. In International Conference on Learning Representations, 2019.

Xingchao Liu, Chengyue Gong, and Qiang Liu. Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow. In International Conferenceon Learning Representations, 2022.

Nikita Maksimovich Kornilov, Petr Mokrov, Alexander Gasnikov, and Alexander Korotin. Optimal Flow Matching: Learning Straight Trajectories in Just One Step. In Neural Information Processing Systems, 2024.

Aram-Alexandre Pooladian, Heli Ben-Hamu, Carles Domingo-Enrich, Brandon Amos, Yaron Lipman, and Ricky T. Q. Chen. Multisample Flow Matching: Straightening Flows with Minibatch Couplings. In International Conference on Machine Learning, volume 202, pages 28100–28128. PMLR, 2023.

Alexander Tong, Kilian Fatras, Nikolay Malkin, Guillaume Huguet, Yanlei Zhang, Jarrid Rector-Brooks, Guy Wolf, and Yoshua Bengio. Improving and generalizing flow-based generative models with minibatch optimal transport. Transactions on Machine Learning Research, 2023.

Ricky T. Q. Chen and Yaron Lipman. Flow Matching on General Geometries. In International Conference on Learning Representations, 2024.

Jiatao Gu, Tianrong Chen, David Berthelot, Huangjie Zheng, Yuyang Wang, Ruixiang Zhang, Laurent Dinh, Miguel Angel Bautista, Josh Susskind, and Shuangfei Zhai. STARFlow: Scaling Latent Normalizing Flows for High-resolution Image Synthesis. In Neural Information Processing Systems, 2025a.

Manoj Kumar, Mohammad Babaeizadeh, Dumitru Erhan, Chelsea Finn, Sergey Levine, Laurent Dinh, and Durk Kingma. VideoFlow: A Conditional Flow-Based Model for Stochastic Video Generation. In International Conference on Learning Representations, 2020.

Jiatao Gu, Ying Shen, Tianrong Chen, Laurent Dinh, Yuyang Wang, Miguel Angel Bautista, David Berthelot, Josh Susskind, and Shuangfei Zhai. STARFlow-V: End-to-End Video Generative Modeling with Normalizing Flows. arXiv preprint arXiv:2511.20462, 2025b.

Ségolène Martin, Anne Gagneux, Paul Hagemann, and Gabriele Steidl. PnP-Flow: Plug-and-Play Image Restoration with Flow Matching. In International Conference on Learning Representations, 2025.

Yasi Zhang, Peiyu Yu, Yaxuan Zhu, Yingshan Chang, Feng Gao, Ying Nian Wu, and Oscar Leong. Flow Priors for Linear Inverse Problems via Iterative Corrupted Trajectory Matching. In Advances in Neural Information Processing Systems, volume 37, pages 57389–57417. Curran Associates, Inc., 2024.

Quentin Bertrand, Anne Gagneux, Mathurin Massias, and Rémi Emonet. On the Closed-Form of Flow Matching: Generalization Does Not Arise from Target Stochasticity. In Neural Information Processing Systems, 2025.

Anne Gagneux, Ségolène Martin, Rémi Gribonval, and Mathurin Massias. The Generation Phases of Flow Matching: A Denoising Perspective. arXiv preprint arXiv:s2510.24830, 2025.

Yilun Du and Igor Mordatch. Implicit Generation and Modeling with Energy Based Models. In Advances in Neural Information Processing Systems, volume 32. Curran Associates, Inc., 2019.

Yang Song and Diederik P. Kingma. How to Train Your Energy-Based Models. arXiv preprint arXiv:2101.03288, 2021.

Will Grathwohl, Kuan-Chieh Wang, Joern-Henrik Jacobsen, David Duvenaud, and Richard Zemel. Learning the Stein Discrepancy for Training and Evaluating Energy-Based Models without Sampling. In International Conference Machine Learning, pages 3732–3747. PMLR, 2020.

Will Grathwohl, Jacob Kelly, Milad Hashemi, Mohammad Norouzi, Kevin Swersky, and David Duvenaud. No MCMC for me: Amortized sampling for fast and stable training of energy-based models. In International Conference on Learning Representations, 2021.

Jonathan Ho and Tim Salimans. Classifier-Free Diffusion Guidance. In NeurIPS Workshop on Deep Generative Models and Downstream Applications, 2021.

Alexander C. Li, Mihir Prabhudesai, Shivam Duggal, Ellis Brown, and Deepak Pathak. Your diffusion model is secretly a zero-shot classifier. In Proceedings of the IEEE/CVF International Conference on Computer Vision, pages 2206–2217, 2023.

Kevin Clark and Priyank Jaini. Text-to-image diffusion models are zero shot classifiers. In Advances in Neural Information Processing Systems, volume 36, pages 58921–58937. Curran Associates, Inc., 2023.

Yihao Zhao, Ruihai Wu, and Hao Dong. Unpaired image-to-image translation using adversarial consistency loss. In Proceedings ofthe European Conference on Computer Vision, page 800–815, Berlin, Heidelberg, 2020. Springer-Verlag.

Karen Simonyan, Andrea Vedaldi, and Andrew Zisserman. Deep Inside Convolutional Networks: Visualising Image Classification Models and Saliency Maps. arXiv preprint arXiv:1312.6034, 2014.

Matthew D. Zeiler and Rob Fergus. Visualizing and Understanding Convolutional Networks. In David Fleet, Tomas Pajdla, Bernt Schiele, and Tinne Tuytelaars, editors, Computer Vision – ECCV 2014, pages 818–833, Cham, 2014. Springer International Publishing.

Xiao-Hui Li, Yuhan Shi, Haoyang Li, Wei Bai, Caleb Chen Cao, and Lei Chen. An Experimental Study of Quantitative Evaluations on Saliency Methods. In Proceedings of the ACM SIGKDD Conference on Knowledge Discovery & Data Mining, pages 3200–3208, New York, NY, USA, 2021. Association for Computing Machinery.

Lore Goetschalckx, Alex Andonian, Aude Oliva, and Phillip Isola. GANalyze: Toward Visual Definitions of Cognitive Image Properties. In Proceedings of the IEEE/CVF International Conference on Computer Vision, pages 5744–5753, 2019.

Mukund Sundararajan, Ankur Taly, and Qiqi Yan. Axiomatic Attribution for Deep Networks. In Proceedings of the International Conference on Machine Learning, pages 3319–3328. PMLR, 2017.

Scott M Lundberg and Su-In Lee. A Unified Approach to Interpreting Model Predictions. In Advances in Neural Information Processing Systems, volume 30. Curran Associates, Inc., 2017.

Francisco Caetano, Christiaan Viviers, Peter H.N. De With, and Fons van der Sommen. Symmetrical flow matching: unified image generation, segmentation, and classification with score-based generative models. In Proceedings of the AAAI Conference on Artificial Intelligence. AAAI Press, 2026.

Prafulla Dhariwal and Alexander Nichol. Diffusion models beat gans on image synthesis. In Advances in Neural Information Processing Systems, volume 34, pages 8780–8794. Curran Associates, Inc., 2021.

Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep Residual Learning for Image Recognition. In Proceedings ofConference on Computer Vision and Pattern Recognition, pages 770–778. IEEE, 2015.

Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, Łukasz Kaiser, and Illia Polosukhin. Attention is All you Need. In Advances in Neural Information Processing Systems, volume 30. Curran Associates, Inc., 2017.

Sergey Ioffe and Christian Szegedy. Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift. In International Conference on Machine Learning, volume 37, pages 448–456. PMLR, 2015.

Yann LeCun, Corrina Cortes, and Christopher Burges. MNIST handwritten digit database, 1998.

Alex Krizhevsky and Geoffrey Hinton. Learning Multiple Layers of Features from Tiny Images. University of Toronto, ON, Canada, 2009.

![](images/0d0d95bd327d12e68cd4ee092fec768b1ce5188f18571f9b17f1895a4bde9f79.jpg)

## A Reverse flow in the Spiral Example

Figure 1 showed the forward/generative flow, from labels $y _ { \mathrm { { d a t a } } }$ to the spiral $x _ { \mathrm { d a t a } }$ of the trained FM and JFM. Figure 5 shows the reverse/discriminative flow from the spiral to the labels. Classification would be determined by which cluster a given point ends up at.

![](images/7042fddf5b28820a0690babe20e74fec2595faf0249337a5efdde0967723e230.jpg)

![](images/9e6417e8125dc860e5a8989ccaa3f187eaa0b0f155f0a1cd3a95913e676e4fc7.jpg)  
(a) The label and data distributions.

(b) Standard flow matching classification.  
![](images/edb594253596d3a6651293b965b200e467eb1d8da0799632648de5d64ca1c6e7.jpg)  
(c) Joint flow matching classification.  
Figure 5: Reverse flow in FM and JFM trained to model p(x|y) and $p ( y | x )$ for the dataset shown in (a). Colour indicates the class conditioning, corresponding to the distinct arms of the spiral. In standard FM, consistent bidirectional conditioning requires x to reverse flow directly to y; this works poorly for the spiral under linear interpolation path (b). JFM has no trouble recovering the correct $p ( y | x )$ under the same transport (c).

![](images/cf593e04f0fdeff220d6053a174a29842bf594f30e33134e6ca5da55dde6ea8b.jpg)  
Figure 6: Classification decisions and confidence of the JFM trained on MNIST data evaluated on test (left size) and generated (rigth side) data. The colour of the label is colourmaped to green for high and red for low confidence. Note the odd look of the only small confidence generated sample.

![](images/04b41e1473afb122eb13ca724c6cf9201c093301368e0a82bada319b2e9d3946.jpg)  
Figure 7: Classification decisions and confidence of the JFM trained on CIFAR10 data evaluated on test (left size) and generated (right side) data. The colour of the label is colour-maped to green for high and red for low confidence.

## B MNIST Results

Figure 6 provides a visualisation of generator-consistent classification on MNIST. The left side shows classification decisions and confidence on a sample of test data by the model that achieved 0.996 accuracy. The right-hand side shows classification decisions and confidence on a sample of data generated and classified via the forward and reverse flow of the JFM model. Note that JFM allows only to control the class of the generated sample. The confidence can be only assigned by classification of the generated image.

## C CIFAR10 Results

Figure 7 provides a visualisation of generator-consistent classification on CIFAR10. The left side shows classification decisions and confidence on a sample of test data by the model that achieved 0.908 test accuracy. The right-hand side shows classification decisions and confidence on a sample of data generated and classified via the forward and reverse flow of the JFM model.

Figure 8 shows the results of the classification confidence evaluation on the generated images from CIFAR10-trained JFM of the remaining classes from Figure 4.

![](images/296e07ca2b00294f7a7f72ce66f6fe8f261a0918e65f39d8ff40ae7505c8af7e.jpg)  
(e) Class: ship  
(f) Class: truck  
Figure 8: Generated examples for remaining CIFAR10 classes (continued from Figure 4) grouped by confidence of the reverse-flow classification. Columns group images by confidence interval (shown above the column), determined by the proportion of correct classifications when starting from random class noise seeds. That is, the left-most column of each class contains the images the model is most confident in for that class.