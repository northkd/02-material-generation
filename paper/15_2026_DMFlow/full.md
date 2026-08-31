# DMFLOW: DISORDERED MATERIALS GENERATION BY FLOW MATCHING

Liming Wu <sup>1</sup>, Rui Jiao <sup>2</sup>, Qi Li <sup>3</sup>, Mingze Li <sup>1</sup>, Songyou Li <sup>1</sup>, Shifeng Jin <sup>3</sup>, Wenbing Huang 1∗

<sup>1</sup> Gaoling School of Artificial Intelligence, Renmin University of China

<sup>2</sup> Department of Computer Science and Technology, Tsinghua University <sup>3</sup> Institution of Physics, University of the Chinese Academy of Sciences manliowu, hwenbing @ruc.edu.cn

## ABSTRACT

The design of materials with tailored properties is crucial for technological progress. However, most deep generative models focus exclusively on perfectly ordered crystals, neglecting the important class of disordered materials. To address this gap, we introduce DMFlow, a generative framework specifically designed for disordered crystals. Our approach introduces a unified representation for ordered, Substitutionally Disordered (SD), and Positionally Disordered (PD) crystals, and employs a flow matching model to jointly generate all structural components. A key innovation is a Riemannian flow matching framework with spherical reparameterization, which ensures physically valid disorder weights on the probability simplex. The vector field is learned by a novel Graph Neural Network (GNN) that incorporates physical symmetries and a specialized messagepassing scheme. Finally, a two-stage discretization procedure converts the continuous weights into multi-hot atomic assignments. To support research in this area, we release a benchmark containing SD, PD, and mixed structures curated from the Crystallography Open Database. Experiments on Crystal Structure Prediction (CSP) and De Novo Generation (DNG) tasks demonstrate that DMFlow significantly outperforms state-of-the-art baselines adapted from ordered crystal generation. We hope our work provides a foundation for the AI-driven discovery of disordered materials.

## 1 INTRODUCTION

The search for novel materials with tailored properties is a fundamental goal in technological advancement. In recent years, deep generative models (Xie et al., 2022; Jiao et al., 2023; Miller et al., 2024; Zeni et al., 2025; Wu et al., 2025b) have emerged as powerful tools to accelerate this process. Compared with traditional search algorithms (Laks et al., 1992; van de Walle et al., 2013), which are computationally expensive, deep generative models can not only discover novel and stable crystal structures with high efficiency but also integrate fundamental physical principles, such as the periodicity invariance that governs crystalline materials. Despite these advances, most existing approaches have focused almost exclusively on perfectly ordered crystals, overlooking the vast and technologically important class of materials that inherently exhibit disorder.

Disordered crystals, whose unique and valuable properties arise from their intrinsic lack of perfect periodicity, are foundation forms in high-entropy alloys, solid-state electrolytes, and superconductors (Seo et al., 2014; Maiti & Steurer, 2016; Botros & Janek, 2022). As illustrated in Fig. 1, two prevalent types of disorder are Substitutional Disorder (SD) and Positional Disorder (PD). Specifically, SD refers to chemical disorder, where distinct atomic species can probabilistically occupy the same site of different unit cells (Fig. 1(b)). This behavior is described by a substitutional vector, with entries indicating the probability of each species at that site. PD arises from structural deviations where atoms are deviated from their ideal positions (Fig. 1(c)). Such deviations are described by a positional vector, whose entries denote the probability of an atom residing at different possible location. For consistency, both SD and PD vectors are termed disorder weights, with their entries constrained to sum to one, forming a probability distribution.

The probabilistic nature of disordered crystals, however, introduces significant challenges that hinder a direct application of existing generative models. Current models for crystal generation are fundamentally built on the assumption of perfect periodicity, where atomic types and their precise coordinates are deterministically repeated throughout 3D space. Consequently, they lack a coherent and efficient representation for the probabilistic site occupancies for SD systems and position derivations for PD systems. A further difficulty lies in generating the disorder weights themselves: these vectors must satisfy the simplex constraint to constitute valid probability distributions (Nelder & Mead, 1965), whereas existing generative models typically operate in Euclidean space for continuous variables or a one-hot vector space for discrete variables. Finally, and likely due to the aforementioned difficulties, there is no established public benchmark for generative modeling of disordered crystals.

![](images/670a7588458d2676a4bbf4890777f58d17b826a079f1de8617f6f3f2e490ff7d.jpg)  
Figure 1: Ordered vs. Disordered crystals. Arrows show supercell reduction; BL/BR mark bottom-left/right.

To overcome these challenges, we introduce DMFlow, the first deep generative framework designed for disordered crystal generation. At the core of our approach is a unified representation that seamlessly accommodates ordered, SD, and PD crystals within a single framework, which not only simplifies the generation task but also enables mixed-data training. Building on this representation, DM-Flow adopts a holistic generative model based on flow matching (Lipman et al., 2023), which jointly generates the lattice, fractional coordinates, disorder weights, and PD displacement coordinates, thereby capturing the intricate inter-dependencies among all structural components. Particularly, to ensure physically valid disorder weights under the simplex constraint, DMFlow uses a Riemannian flow matching framework with spherical reparameterization. This avoids the numerical instabilities of a direct simplex implementation, ensuring a stable and well-conditioned flow matching process.

The vector field of the generation path is learned by a novel Graph Neural Network (GNN). This architecture is designed to ensure physical realism by enforcing key symmetries like periodic invariance, supporting continuous disorder weights beyond conventional one-hot vectors, and using a message-passing scheme tailored to the complex, multi-position interactions in PD systems. After generation, the continuous disorder weights must be converted into multi-hot vectors, reflecting discrete atomic assignments. To achieve this, we introduce a robust, two-stage discretization procedure comprising ordered site identification and ensemble voting for disordered sites.

Finally, to facilitate the research in this area, we construct and release the first public benchmark containing structures with SD, PD, and SPD (the mixture of SD and PD) curated from the Crystallography Open Database (COD) (Grazulis et al.ˇ , 2009). We investigate two key tasks on this new bechmark: Crystal Structure Prediction (CSP), which predicts a structure for a given composition, and De Novo Generation (DNG), which discovers novel materials from scratch.

In summary, our contributions are threefold: (1) We propose DMFlow, a unified generative model for representing and generating both SD and PD crystals. (2) We construct the first benchmark dedicated to evaluating generative models on disordered materials. (3) We implement and evaluate DMFlow on this benchmark, demonstrating its promising performance for both CSP and DNG tasks.

## 2 RELATED WORK

Deep Learning for Disordered Crystals. The study of disordered materials has long relied on computationally intensive simulation and search algorithms. Recently, deep learning on disordered systems has so far focused primarily on property prediction. For instance, GNNs have been trained on statistical ensembles of local atomic environments to predict properties of high-entropy alloys (Zhang et al., 2024), while Chen et al. (2024) explicitly encodes site occupancies to estimate the critical temperature of disordered superconductors. Although effective for prediction, these methods remain fundamentally discriminative rather than generative. A recent step toward generative modeling involved training a Variational Autoencoder (VAE) (Kingma & Welling, 2013) on Wyckoff positions to sample disordered candidates (Petersen et al., 2025), but its rigid representation and inability to capture PD significantly limit its applicability. In comparison, DMFlow introduces a feasible generative framework, enabling true generative discovery rather than mere prediction.

Generative Models for Ordered Crystals. In parallel, advances in deep generative models have revolutionized materials discovery, particularly for ordered crystals. VAEs adopt a two-stage strategy, first sampling lattices and then placing atoms (Xie et al., 2022; Luo et al., 2024a). Diffusion models unify these steps by jointly denoising lattices, coordinates, and compositions (Jiao et al., 2023; 2024; Lin et al., 2024; Zeni et al., 2025; Wu et al., 2025b). Flow-based models learn invertible mappings on the Riemannian manifolds of crystal structures, allowing exact likelihood estimation (Miller et al., 2024; Luo et al., 2024b). Most recently, Bayesian Flow Networks (BFNs) have emerged as a competitive framework, generating crystals through iterative Bayesian inference that continuously refines structural parameters under periodic and symmetric constraints (Wu et al., 2025a; Ruple et al., 2025). Despite their success, these methods are fundamentally constrained by the assumption of perfect periodicity and lack the mechanisms needed to represent disorder. DMFlow directly addresses this gap by extending generative modeling beyond ordered crystals, introducing a unified representation and architecture capable of capturing both SD and PD.

## 3 BACKGROUND

Flow matching learns a time-dependent velocity field $v _ { t } ( x )$ that transports samples from a prior $p _ { 0 } ( x )$ to a target distribution $p _ { 1 } ( x )$ Conditional Flow Matching (CFM) (Lipman et al., 2023) circumvents the intractability of the marginal vector field $u _ { t } ( x )$ by introducing conditional paths $p _ { t } ( x | x _ { 1 } )$ , yielding $\boldsymbol { u } _ { t } ( \boldsymbol { x } ) = \dot { \mathbb { E } } _ { \boldsymbol { x } _ { 1 } \sim p _ { 1 } } [ u _ { t } ( \boldsymbol { \check { x } } | \boldsymbol { \check { x } } _ { 1 } ) ]$ , so that training reduces to regressing $v _ { \theta } ( x _ { t } , t )$ onto the tractable conditional field. For physical systems such as crystals, distributions reside on a non-Euclidean manifold . Riemannian Flow Matching (Chen & Lipman, 2024) defines $v _ { t } ( x )$ in the tangent space $\mathcal { T } _ { x } \mathcal { M }$ , with trajectories parameterized by geodesics via $x _ { t } = \exp _ { x _ { 0 } } \bigl ( t \cdot \log _ { x _ { 0 } } ( x _ { 1 } ) \bigr )$ where exp and log are the exponential and logarithm maps linking and $\mathcal { T } _ { x } \mathcal { M }$ This ensures generated trajectories respect the underlying geometry. More details are given in Section B.1.

## 4 METHODOLOGY

## 4.1 A UNIFIED REPRESENTATION FOR DISORDERED CRYSTALS

A key challenge in generating disordered materials is developing a representation that can uniformly handle different types of disorder. Our approach is to represent crystals from the perspective of each crystallographic site, starting from the perfectly ordered case and generalizing to SD and PD cases. This provides an intuitive and comprehensive description of how disorder manifests.

For ordered case, each site i is deterministically occupied by a single atom, described by a pair $( a _ { i } , f _ { i } )$ , where $\pmb { a } _ { i } \in \{ 0 , 1 \} ^ { D }$ is a one-hot vector for the atomic type (with D being the total number of atom types considered) and $f _ { i } \in [ 0 , 1 ) ^ { 3 }$ is the fractional coordinate. To generalize this to disordered cases, we introduce probabilistic representations for atomic types and positions.

For SD, we replace the one-hot vector $\mathbf { a } _ { i }$ with an occupancy vector $\pmb { \mathscr { s } } _ { i } = \left[ \mathscr { s } _ { i , 0 } , \ldots , \mathscr { s } _ { i , D - 1 } \right] ^ { \top } \in$ $\Delta ^ { D - 1 }$ . This vector $\mathbf { \boldsymbol { s } } _ { i }$ resides on a $( D - 1 )$ -simplex, satisfying $\begin{array} { r } { \sum _ { k = 0 } ^ { D - 1 } s _ { i , k } = 1 } \end{array}$ and $s _ { i , k } \geq 0$ . Each component $s _ { i , k }$ represents the probability of assigning an atom of element type k at site i. The ordered case is a special instance when $\mathbf { \boldsymbol { s } } _ { i }$ is reduced to a one-hot vector.

Regarding PD, we introduce two new components to describe atoms deviating from their primary positions. Our formulation specifically addresses the binary case, where one site can occupy no more than two possible positions. This choice is motivated by our dataset from COD (Grazulisˇ et al., 2009), in which binary PD is prevalent. Therefore, we define a positional vector $\begin{array} { r l } { { \pmb w } _ { i } } & { { } = } \end{array}$ $[ w _ { i , 0 } , w _ { i , 1 } ] ^ { \top } \in \Delta ^ { 1 }$ to represent the occupancy probabilities of the two possible locations, alongside an additional fractional coordinate $\bar { f _ { i } ^ { \prime } } \in [ 0 , 1 ) ^ { 3 }$ for the secondary location, while the primary position remains $f _ { i }$ . Accordingly, $w _ { i , 0 }$ and $w _ { i , 1 }$ denote the probabilities of the atom appearing at positions $f _ { i }$ and $\pmb { f } _ { i } ^ { \prime }$ , respectively. A structure without PD becomes the case where $\mathbf { \boldsymbol { w } } _ { i } = [ 1 , 0 ] ^ { \top }$ and $f _ { i } ^ { \prime }$ is a zero vector. While cases involving higher-order PD (more than two positions) are less common in this dataset, our framework can be naturally extended to handle them (see Section E).

![](images/94d2691d1aed19edc5bc04eb0457673f88a068e490a73758c353671c9c4fe323.jpg)  
Figure 2: Overall framework of DMFlow. (a) The flow matching process, which transports samples from a prior distribution to the target data distribution; balls with a white segment indicate empty occupancy, corresponding to PD. (b) Geometric representations of the distinct manifolds underlying disordered crystals, on which our conditional flow matching operates. (c) The architecture of our GNN backbone used for velocity prediction.

Combining the above definitions, we can present a Unified Representation. Any crystallographic site i in a potentially disordered material is described by the tuple $( \pmb { s } _ { i } , \pmb { f } _ { i } , \pmb { w } _ { i } , \pmb { f } _ { i } ^ { \prime } )$ . The complete disordered crystal structure with N sites is then fully defined by:

$$
\mathcal {C} := (\boldsymbol {L}, \{(\boldsymbol {s} _ {i}, \boldsymbol {f} _ {i}, \boldsymbol {w} _ {i}, \boldsymbol {f} _ {i} ^ {\prime}) \} _ {i = 1} ^ {N}) = (\boldsymbol {L}, \boldsymbol {S}, \boldsymbol {F}, \boldsymbol {W}, \boldsymbol {F} ^ {\prime}),\tag{1}
$$

where $\pm \textbf { \em L } \in \mathbb { R } ^ { 3 \times 3 }$ denotes the lattice matrix, and S, F, W, F<sup>′</sup> are the corresponding matrix representations of the site-level features. This flexible and powerful representation can seamlessly describe ordered, SD and PD crystals, or materials exhibiting both types of disorder simultaneously.

## 4.2 GENERATIVE PATHWAY FOR DISORDERED CRYSTALS

We design our generative model by applying the CFM framework to the aforementioned unified representation, as illustrated in Fig. 2. A crucial aspect of this design is to define appropriate manifold, probability path, and vector field for each quantity describing the structure $\mathcal { C } : = \bar { (} L , S , F , W , F ^ { \prime } )$

Flow Matching on Lattice and Fractional Coordinates. Following FlowMM (Miller et al., 2024), we adopt its flow matching setup for both lattice parameters and fractional coordinates. For the lattice, let <sup>˜</sup>l denote the unconstrained representation of the Niggli-reduced parameters. Given interpolated samples $\tilde { l } _ { t }$ at interpolation time $t \in [ 0 , 1 ]$ , the training loss is

$$
\mathcal {L} _ {\tilde {\boldsymbol {i}}} = \mathbb {E} _ {t \in \mathcal {U} (0, 1), p (\tilde {\boldsymbol {l}} _ {1}), p (\tilde {\boldsymbol {l}} _ {t} | \tilde {\boldsymbol {l}} _ {1})} \left[ \frac {1}{6} \| v _ {\theta , \tilde {\boldsymbol {l}}} (\tilde {\boldsymbol {l}} _ {t}, t) - (\tilde {\boldsymbol {l}} _ {1} - \tilde {\boldsymbol {l}} _ {0}) \| _ {2} ^ {2} \right].\tag{2}
$$

For the fractional coordinates F of N atoms, with prior $F _ { 0 }$ and data ${ \bf { \cal F } } _ { 1 }$ , we define normalized displacements ${ \hat { \mathbf { s } } } ( F _ { 0 } , F _ { 1 } )$ ) and interpolated states $\mathbf { } F _ { t }$ . The corresponding loss is

$$
\mathcal {L} _ {\boldsymbol {F}} = \mathbb {E} _ {t \in \mathcal {U} (0, 1), p (\boldsymbol {F} _ {1}), p (\boldsymbol {F} _ {t} | \boldsymbol {F} _ {1})} \left[ \frac {1}{3 N} \big \| v _ {\theta , \boldsymbol {F}} (\boldsymbol {F} _ {t}, t) - \hat {\boldsymbol {s}} (\boldsymbol {F} _ {0}, \boldsymbol {F} _ {1}) \big \| _ {2} ^ {2} \right].\tag{3}
$$

For PD sites, the secondary coordinates ${ \pmb F } ^ { \prime }$ are modeled identically with the same objective. All details are provided in Section B.2.

Flow Matching on Disorder Weights. For simplicity, we denote the disorder weights as a categorical distribution $\pmb { \mu } = ( \mu _ { 1 } , \dots , \mu _ { D } )$ , corresponding to substitutional vector $s _ { i } \in \Delta ^ { \breve { D } - 1 }$ or positional vector $\boldsymbol { w } _ { i } \in \Delta ^ { 1 }$ . Notably, $\pmb { \mu }$ is constrained to lie on a simplex, where a natural Riemannian geometry is given by the Fisher-Rao metric (Atkinson & Mitchell, 1981; Rao, 1992):

$$
g _ {\boldsymbol {\mu}} ^ {\mathrm{FR}} (\boldsymbol {u}, \boldsymbol {v}) = \sum_ {k = 1} ^ {D} \frac {u _ {k} v _ {k}}{\mu_ {k}},\tag{4}
$$

for tangent vectors $u , v \in T _ { \pmb { \mu } } \Delta ^ { D - 1 }$ satisfying $\begin{array} { r } { \sum _ { k } u _ { k } = \sum _ { k } v _ { k } = 0 } \end{array}$ . And the Fisher-Rao geodesic distance of two categorical distribution $\mu , \nu$ follows the closed form as:

$$
\mathrm{d} _ {\mathrm{FR}} (\boldsymbol {\mu}, \boldsymbol {\nu}) = \inf _ {\gamma} \int_ {0} ^ {1} \sqrt {g _ {\gamma (t)} ^ {\mathrm{FR}} (\gamma^ {\prime} (t) , \gamma^ {\prime} (t))} \mathrm{d} t = 2 \arccos \left(\sum_ {k = 1} ^ {D} \sqrt {\mu_ {k} \nu_ {k}}\right),\tag{5}
$$

where $\gamma : [ 0 , 1 ]  \Delta ^ { D - 1 }$ is a smooth curve on the simplex with $\gamma ( 0 ) = \pmb { \mu } , \gamma ( 1 ) = \pmb { \nu }$ . However, Eq. (4) diverges at the boundaries where $\mu _ { k } \to 0$ , which makes direct flow matching on $\Delta ^ { D - 1 }$ numerically unstable. To obtain a well-conditioned geometry, we adopt the spherical reparameterization (Cheng et al., 2024). We define the mapping $\mathsf { \bar { \alpha } } ( \pmb { \mu } ) = \mathsf { \bar { \alpha } } \sqrt { \pmb { \mu } } \in \mathsf { \bar { \beta } } _ { + } ^ { D - 1 }$ , which sends $\pmb { \mu }$ to the positive orthant of the unit sphere. Under this transformation, the spherical distance serves as the geometric realization of the Fisher–Rao distance:

$$
d _ {\mathbb {S}} (\pi (\boldsymbol {\mu}), \pi (\boldsymbol {\nu})) = \arccos (\sum_ {k = 1} ^ {D} \sqrt {\mu_ {k} \nu_ {k}}) = \frac {1}{2} d _ {\mathrm{FR}} (\boldsymbol {\mu}, \boldsymbol {\nu}).\tag{6}
$$

Thus, flow matching on the simplex reduces to Riemannian flow matching on the sphere, where the closed-form expressions for exponential and logarithmic maps are available:

$$
\exp_ {\pi (\boldsymbol {\mu})} \boldsymbol {v} = \cos \| \boldsymbol {v} \| \pi (\boldsymbol {\mu}) + \operatorname{sinc} \| \boldsymbol {v} \| \boldsymbol {v},\tag{7}
$$

$$
\log_ {\pi (\pmb {\mu})} \pi (\pmb {\nu}) = \mathrm{sinc} ^ {- 1} d _ {\mathbb {S}} (\pi (\pmb {\mu}), \pi (\pmb {\nu})) (\pi (\pmb {\nu}) - \langle \pmb {\mu}, \pmb {\nu} \rangle^ {\frac {1}{2}} \pi (\pmb {\mu})),\tag{8}
$$

where sinc $\begin{array} { r } { ( x ) = \operatorname* { l i m } _ { x ^ { \prime }  x } \frac { \sin ( x ^ { \prime } ) } { x ^ { \prime } } } \end{array}$ . Formally, given a prior sample $\pmb { \mu } _ { 0 }$ and a data sample $\pmb { \mu } _ { 1 }$ , the geodesic interpolation path is:

$$
\pmb {\mu} _ {t} = \pi^ {- 1} (\exp_ {\pi (\pmb {\mu} _ {0})} (t \cdot \log_ {\pi (\pmb {\mu} _ {0})} (\pi (\pmb {\mu} _ {1})))), \quad t \in [ 0, 1 ],\tag{9}
$$

where $\pi ^ { - 1 }$ denotes the elementwise square operation.

For the prior distribution we choose the uniform distribution on the simplex, which corresponds to the normalized uniform distribution on $\mathbb { S } _ { + } ^ { D - 1 }$ after the mapping π. The training loss is defined as

$$
\mathcal {L} _ {\boldsymbol {\mu}} = \mathbb {E} _ {t \sim \mathcal {U} (0, 1), p (\boldsymbol {\mu} _ {1}), p (\boldsymbol {\mu} _ {t} | \boldsymbol {\mu} _ {1})} \left[ \frac {1}{N D} \left\| v _ {\theta , \boldsymbol {\mu}} (\boldsymbol {\mu} _ {t}, t) - \log_ {\pi (\boldsymbol {\mu} _ {0})} (\pi (\boldsymbol {\mu} _ {1})) \right\| _ {2} ^ {2} \right],\tag{10}
$$

where $\pmb { \mu }$ can be instantiated as the substitutional vectors $\mathbf { \boldsymbol { s } } _ { i }$ or the positional vectors ${ \pmb w } _ { i }$

Overall Training Objective. The overall training objective is formulated as a weighted loss function that aggregates the targets from all fields. Detailedly, we have

$$
\mathcal {L} _ {\mathrm{DMFlow}} = \lambda_ {\tilde {l}} \mathcal {L} _ {\tilde {l}} + \lambda_ {F} \mathcal {L} _ {F} + \lambda_ {F ^ {\prime}} \mathcal {L} _ {F ^ {\prime}} + \lambda_ {S} \mathcal {L} _ {S} + \lambda_ {W} \mathcal {L} _ {W}.\tag{11}
$$

Specifically for CSP task where the occupancies are already given, we set $S _ { t } = S _ { 0 } , W _ { t } = W _ { 0 }$ , and $\lambda _ { S } = \lambda _ { W } = 0$ . Moreover, the loss $\mathcal { L } _ { F ^ { \prime } }$ is computed only for PD sites.

## 4.3 VELOCITY PREDICTION NETWORK

The velocity field $v _ { \theta }$ is parameterized by a neural network that respects the physical symmetries of crystal structures. Prior works have successfully leveraged GNNs for this purpose (Jiao et al., 2023; Miller et al., 2024). However, these architectures are intrinsically restricted to perfectly ordered crystals, as they lack mechanisms to encode disorder weights, and model the complex interaction between different disordered sites.

To overcome these limitations, we introduce a novel GNN architecture (see Fig. 2(c)), which operates on both SD and PD sites. Specifically, each site i is associated with a substitutional vector $\textstyle { \boldsymbol { s } } _ { i }$ , fractional coordinates $f _ { i }$ and $f _ { i } ^ { \prime } ,$ and the corresponding positional vector $\pmb { w } _ { i } = ( w _ { i , 0 } , w _ { i , 1 } )$ that quantify the occupancy of the two PD states. For clarity, we denote the two fractional coordinates $\bar { \mathbf { \ b { f } } } _ { i } , \mathbf { \ b { f } } _ { i } ^ { \prime }$ as $f _ { i , 0 } , f _ { i , \cdot }$ <sub>1</sub> below. The initial feature of site i is obtained by projecting s<sub>i</sub> and the timestep t:

$$
\boldsymbol {h} _ {i} ^ {(0)} = \varphi_ {\text { init }} (\varphi_ {\text { prob }} (\boldsymbol {s} _ {i}), \varphi_ {\text { time }} (t)),\tag{12}
$$

where $\varphi _ { \mathrm { i n i t } } , \varphi _ { \mathrm { p r o b } } , \varphi _ { \mathrm { t i m e } }$ are three distinct MLPs. This design departs from conventional approaches, which typically rely on one-hot vectors for initialization.

Another key contribution of our backbone lies in the design of geometric edge embeddings. When constructing edge features for a pair of atoms $( i , j )$ , we consider all combinations of their PD states, $i . e . , ( a , b ) \in \{ 0 , 1 \} \times \{ 0 , 1 \}$ , where a indexes the state of atom i and b indexes the state of atom $j .$ Each interaction is then weighted by the joint occupancy probability $w _ { i , a } w _ { j , b } { \mathrm { : } }$

$$
\boldsymbol {e} _ {\text { dist }} ^ {i j} = \bigoplus_ {a, b \in \{0, 1 \}} \left(w _ {i, a} w _ {j, b} \cdot \text { SinusoidalEmb } \left(\log_ {\boldsymbol {f} _ {i, a}} (\boldsymbol {f} _ {j, b})\right)\right),\tag{13}
$$

$$
\boldsymbol {e} _ {\mathrm{dir}} ^ {i j} = \bigoplus_ {a, b \in \{0, 1 \}} \left(w _ {i, a} w _ {j, b} \cdot \frac {\boldsymbol {M} (\boldsymbol {l}) \left(\boldsymbol {f} _ {j , b} - \boldsymbol {f} _ {i , a}\right)}{\| \boldsymbol {M} (\boldsymbol {l}) \left(\boldsymbol {f} _ {j , b} - \boldsymbol {f} _ {i , a}\right) \|}\right),\tag{14}
$$

where $\oplus$ denotes concatenation, $e _ { \mathrm { d i s t } } ^ { i j }$ encodes the geodesic distance on the coordinate torus using a sinusoidal representation, while $e _ { \mathrm { d i r } } ^ { i j }$ concatenates the four normalized directional vectors. The transformation $M ( l ) = L ^ { \top } L$ , where $\pmb { L }$ is the lattice matrix parameterized by the lattice parameters $\mathbf { \xi } _  l , $ ensures that the directional information faithfully reflects the underlying crystal geometry. Notably, the geometric edge features are not limited to binary PD. The underlying computation generalizes easily to higher-order cases, as detailed in Section E.

With the initial node (site) features and geometric embeddings established, the network performs K layers of message passing and updates. At each layer k, a message $m _ { i j } ^ { ( k ) }$ (Eq. (15)) is constructed based on the node features of sites i and $j ,$ , unconstrained lattice parameters $\tilde { \iota } ,$ the edge embeddings, and a learnable embedding of the total atom count

$$
\boldsymbol {m} _ {i j} ^ {(k)} = \varphi_ {m} \left(\boldsymbol {h} _ {i} ^ {(k - 1)}, \boldsymbol {h} _ {j} ^ {(k - 1)}, \tilde {\boldsymbol {l}}, \boldsymbol {e} _ {\text { dist }} ^ {i j}, \boldsymbol {z} (N), \boldsymbol {e} _ {\text { dir }} ^ {i j}\right)\tag{15}
$$

$$
\pmb {m} _ {i} ^ {(k)} = \sum_ {j \neq i} \pmb {m} _ {i j} ^ {(k)},
$$

$$
\boldsymbol {h} _ {i} ^ {(k)} = \boldsymbol {h} _ {i} ^ {(k - 1)} + \varphi_ {h} (\boldsymbol {h} _ {i} ^ {(k - 1)}, \boldsymbol {m} _ {i} ^ {(k)}),\tag{16}
$$

$$
\dot {\zeta} _ {i} = \varphi_ {\zeta} (\boldsymbol {h} _ {i} ^ {(K)}), \quad \zeta \in \{\boldsymbol {f}, \boldsymbol {f} ^ {\prime}, \boldsymbol {s}, \boldsymbol {w} \},\tag{17}
$$

(18)

$$
\dot {\boldsymbol {l}} = \varphi_ {l} (\operatorname{Pool} (\{\boldsymbol {h} _ {i} ^ {(K)} \})).\tag{19}
$$

$z ( N )$ . After the message propagation (Eqs. (16) and (17)), the node features of the final layer are passed to a set of property-specific output heads to predict the velocity fields. The general formulation for node-level properties is shown in Eq. (18). For each property ζ (representing coordinates and disorder weights), a distinct MLP, denoted $\varphi _ { \zeta }$ , is used to predict its corresponding velocity. Concurrently, a graph-level feature, obtained by pooling the node embeddings, is used to predict the velocity for the lattice parameters (Eq. (19)).

## 4.4 DISCRETIZATION OF PROBABILISTIC REPRESENTATIONS

After generation, the model’s probabilistic outputs must be converted into concrete atomic assignments. For each site i, these outputs consist of disorder weights: a substitutional vector $s _ { i } ^ { \prime } \in \Delta ^ { D - 1 }$ and a positional vector ${ \pmb w } _ { i } ^ { \prime } \in \Delta ^ { 1 }$ . Since the procedure for both cases is the same, we only describe discretization process for SD as an example: $\bar { \mathbf { \Xi } } \bar { \mathbf { \Xi } } _ { \bar { \mathbf { \Lambda } } } ^ { \bar { \prime } }$ is transformed into a multi-hot vector specifying which elements occupy site i. The main challenge lies in deciding how many elements to include (i.e., the sparsity of the vector), which we address with a robust two-stage procedure as follows.

Stage I: Detecting Ordered Sites. The first stage identifies sites that are effectively ordered, meaning they are occupied by a single element type. We evaluate the sharpness of the predicted distribution by computing the ratio between the highest and the second-highest probability in $\mathbf { \boldsymbol { s } } _ { i } ^ { \prime }$ . If this ratio exceeds a threshold, the site is deemed sufficiently certain to be ordered, and we assign it a one-hot vector corresponding to the most probable element.

![](images/eb62d2fc456e342a573c170bf5c57024dc24f44b8bf5e225b83bd61e09f5be26.jpg)  
Figure 3: Ensemble voting.

Stage II: Ensemble Voting for Disordered Sites. Sites that do not meet the first-stage criterion are potentially treated as disordered, and their atomic assignments are inferred through an ensemble voting scheme (see Fig. 3). Specifically, we generate candidate multi-hot vectors using five complementary heuristics: a top-k rule that selects the k most probable elements, a fixed threshold rule that includes elements above a constant cutoff, a percentile-based rule that retains elements above a chosen quantile, an adaptive threshold rule that compares probabilities to a fraction of the maximum, and an entropy-based rule that decides between using argmax or adaptive top-k depending on the normalized entropy of $\mathbf { } _ { s _ { i } ^ { \prime } } ^ { \prime } .$ . The final assignment is obtained by majority voting across these candidates: an element is included in the multi-hot representation for site i if its vote count reaches a minimum threshold. Notably, this procedure may still yield a one-hot vector when all heuristics consistently favor a single element, ensuring that ordered cases can naturally recovered as well. This ensemble strategy provides robust and physically consistent predictions while mitigating the bias of any single heuristic. Further details are provided in Section C.

## 5 EXPERIMENTS

Benchmark Construction. A well-curated benchmark is crucial for evaluating generative models of disordered crystals. As no such benchmark exists, we construct one from COD (Grazulis et al.ˇ , 2009), parsing entries with disorder annotations. Given that the number of materials with only PD is relatively small, training a model exclusively on this subset is challenging. Therefore, we structure our benchmarks into two primary categories for evaluation: a set containing purely SD (COD-SD) and a comprehensive mixed set combining both SD and PD structures (COD-SPD). It is important to note that we only consider the binary PD cases, as explained in Section 4.1. We filter all structures to retain only those with 3 to 50 atoms per unit cell. Following the evaluation protocols in ordered crystal generation, we further partition our data by the number of atoms. Specifically, we create two subsets for structures with up to 20 atoms and 50 atoms. This results in the datasets COD-SD-20 and COD-SD-50, containing 5701 and 9096 structures respectively, as well as COD-SPD-20 and COD-SPD-50 with 6127 and 11746 structures. For each dataset, we use a standard 80%/10%/10% random split for training, validation, and testing. Section E presents higher-order PD datasets.

## 5.1 DISORDERED CRYSTAL STRUCTURE PREDICTION

Baselines. As our work introduces the first generative framework specifically designed for disordered materials, there is no direct baseline. To enable a rigorous comparison, we adapt three models originally developed for ordered crystal generation: DiffCSP (Jiao et al., 2023) and MatterGen (Zeni et al., 2025), two leading diffusion-based approaches, and FlowMM (Miller et al., 2024), a high-performance flow-matching model. For fairness, we adopt the non-pretrained MatterGen and scale its parameter size to be comparable to the remaining models. All methods are originally tailored to perfectly ordered crystals, and cannot straightly process probabilistic compositions or multiple fractional coordinates. We therefore introduce systematic adaptations to extend their applicability to our disordered datasets.

For SD, we design three variants to handle probabilistic composition vectors: (i) Sample, which stochastically samples an element from the distribution defined by $s _ { i } ;$ (ii) Max, which deterministically selects the element with the highest probability (i.e., argmax); and (iii) Prob, which directly feeds the continuous probability vector into the model. We denote these variants by suffixes (e.g., DiffCSP-Max). With regard to PD, where a single site corresponds to two fractional coordinates, we modify the input graphs by representing each position as an independent node. This ensures that positional information is preserved, albeit at the cost of increasing the number of nodes and potentially complicating the structural representation. Further adaptation details are provided in Section D.2.

Evaluation Metrics. We adopt two standard metrics. The Match Rate (MR) measures the fraction of generated structures that can be matched to the ground truth using the StructureMatcher tool in Pymatgen (Ong et al., 2013), with tolerance parameters following those used in DiffCSP (Jiao et al., 2023). The Root Mean Square Error (RMSE) of atomic positions quantifies structural accuracy and is computed only for matched structures.

Results. The results in Table 1 reveal three key findings. (1) Baseline hierarchy. Across three baselines, the Prob variant consistently outperforms Max and Sample, as it retains the full probability vector rather than discarding information through stochastic sampling or deterministic hard assignments. (2) DMFlow vs. baselines. On pure SD datasets, DMFlow yields identical results to FlowMM-Prob by design. While on mixed-disorder SPD datasets, DMFlow achieves clear improvements. For instance, on COD-SPD-50, it obtains a Match Rate of 45.87% with an RMSE of 0.0725, compared to FlowMM-Prob’s 44.00% and 0.0887. A similar advantage is observed on COD-SPD-20. These results underscore that DMFlow’s unified treatment of disorder provides a critical advantage once positional disorder is introduced. It is also worth noting that although MatterGen achieves a lower RMSE, it exhibits a significantly inferior MR. This trade-off is expected due to the selection bias in RMSE calculation: a higher MR implies capturing more “borderline” samples with larger deviations, naturally inflating the average error compared to methods that only match the easiest subset. Conventionally, a higher MR is favored as it signifies a higher success rate in recovering ground-truth structures. Conversely, a low RMSE derived from a truncated matched set is of limited practical utility, as it indicates the model fails to align a significant portion of the dataset. (3) SD vs. SPD difficulty. All models degrade when moving from SD to SPD datasets, reflecting the challenge of modeling both disorder types. Yet DMFlow drops less, such as 3.25 vs. 5.12 points for FlowMM-Prob on the 50-atom benchmark, underscoring the robustness of its unified framework over graph-splitting baselines.

Table 1: CSP performance on datasets containing up to 20 and 50 atoms, respectively. Note that on SD datasets, DMFlow and FlowMM-Prob achieve identical results, as positional disorder is absent and DMFlow reduces to the same formulation as FlowMM-Prob.

<table><tr><td rowspan="2">Model</td><td colspan="2">COD-SD-20</td><td colspan="2">COD-SPD-20</td><td colspan="2">COD-SD-50</td><td colspan="2">COD-SPD-50</td></tr><tr><td>MR (%) ↑</td><td>RMSE ↓</td><td>MR (%) ↑</td><td>RMSE ↓</td><td>MR (%) ↑</td><td>RMSE ↓</td><td>MR (%) ↑</td><td>RMSE ↓</td></tr><tr><td>DiffCSP-Sample</td><td>49.73</td><td>0.0569</td><td>45.43</td><td>0.0800</td><td>32.63</td><td>0.0886</td><td>24.59</td><td>0.0895</td></tr><tr><td>DiffCSP-Max</td><td>59.54</td><td>0.0680</td><td>51.90</td><td>0.0681</td><td>40.10</td><td>0.0739</td><td>30.72</td><td>0.0750</td></tr><tr><td>DiffCSP-Prob</td><td>63.92</td><td>0.0675</td><td>53.09</td><td>0.0548</td><td>45.05</td><td>0.0509</td><td>35.48</td><td>0.0631</td></tr><tr><td>MatterGen-Sample</td><td>37.65</td><td>0.0585</td><td>32.73</td><td>0.0801</td><td>23.73</td><td>0.0643</td><td>19.23</td><td>0.0612</td></tr><tr><td>MatterGen-Max</td><td>50.26</td><td>0.0420</td><td>49.83</td><td>0.0487</td><td>30.21</td><td>0.0456</td><td>20.85</td><td>0.0488</td></tr><tr><td>MatterGen-Prob</td><td>53.87</td><td>0.0434</td><td>51.36</td><td>0.0273</td><td>37.14</td><td>0.0434</td><td>26.97</td><td>0.0517</td></tr><tr><td>FlowMM-Sample</td><td>55.16</td><td>0.0753</td><td>53.90</td><td>0.0865</td><td>38.13</td><td>0.0903</td><td>33.92</td><td>0.0811</td></tr><tr><td>FlowMM-Max</td><td>60.42</td><td>0.0799</td><td>58.14</td><td>0.0710</td><td>45.16</td><td>0.0897</td><td>40.81</td><td>0.0757</td></tr><tr><td>FlowMM-Prob</td><td>70.57</td><td>0.0738</td><td>64.16</td><td>0.0724</td><td>49.12</td><td>0.0681</td><td>44.00</td><td>0.0887</td></tr><tr><td>DMFlow</td><td>70.57</td><td>0.0738</td><td>65.30</td><td>0.0533</td><td>49.12</td><td>0.0681</td><td>45.87</td><td>0.0725</td></tr></table>

## 5.2 DE NOVO GENERATION FOR DISORDERED CRYSTALS

Evaluation Metrics. We adopt a suite of metrics to jointly assess the quality and diversity of generated samples. Quality is measured by structural validity (without clashes) and compositional validity (electrical neutrality). Diversity is evaluated using recall and precision, along with Wasserstein distances between generated and reference distributions of key material properties, crystal density (ρ) and the number of element types $( N _ { e l } )$ . Several of these metrics, however, are not directly applicable to disordered systems with fractional occupancies. To overcome this, we generalize the metrics to account for probabilistic site assignments, as detailed in Section D.3.

Baselines. Unlike CSP, where ordered baselines can be adapted, existing models are unable to perform DNG in the disordered setting. They can only generate ordered crystals with one-hot element assignments and thus cannot generate multiple compositions. Consequently, our comparison focuses on ablations of DMFlow itself. We investigate two critical components: (i) Simplex constraints. To validate its necessity, we replace it with unconstrained flow matching in Euclidean space. The generated raw weights are then normalized to sum to one using either L1 normalization (dividing by the vector sum) or Softmax normalization, followed by the same ensemble voting discretization (shown in Section 4.4); (ii) Multiple interactions, which capture both distance and direction embeddings across all positional pairs (Eq. (13) and Eq. (14)). For ablation, we design a single-interaction variant: the two positional coordinates of each site are first averaged into a single coordinate using the positional weights ${ \pmb w } _ { i }$ , and edge features are then computed as usual.

Table 2: DNG performance of DMFlow across four datasets. Rows highlighted in gray correspond to our proposed model, and N/A indicates that the module is not applied to the given dataset.

<table><tr><td rowspan="2">Dataset</td><td colspan="2">Configurable Modules</td><td colspan="2">Validity (%) ↑</td><td colspan="2">Coverage (%) ↑</td><td colspan="2">Property ↓</td></tr><tr><td>Prob. Modeling</td><td>Multi-Interact.</td><td>Struc.</td><td>Comp.</td><td>Recall</td><td>Precision</td><td>Wdist (ρ)</td><td>Wdist ( $N_{el}$ )</td></tr><tr><td rowspan="3">COD-SD-20</td><td>L1-Norm</td><td>N/A</td><td>78.28</td><td>29.63</td><td>97.89</td><td>91.00</td><td>0.782</td><td>2.294</td></tr><tr><td>Softmax</td><td>N/A</td><td>78.94</td><td>22.69</td><td>97.54</td><td>63.07</td><td>2.588</td><td>1.260</td></tr><tr><td>Simplex</td><td>N/A</td><td>88.14</td><td>69.06</td><td>98.59</td><td>93.55</td><td>0.155</td><td>0.691</td></tr><tr><td rowspan="4">COD-SPD-20</td><td>L1-Norm</td><td>✓</td><td>69.62</td><td>54.99</td><td>96.41</td><td>90.56</td><td>0.695</td><td>1.687</td></tr><tr><td>Softmax</td><td>✓</td><td>69.57</td><td>56.34</td><td>96.09</td><td>89.54</td><td>1.236</td><td>1.990</td></tr><tr><td>Simplex</td><td>✘</td><td>72.54</td><td>69.32</td><td>96.09</td><td>94.12</td><td>0.284</td><td>0.776</td></tr><tr><td>Simplex</td><td>✓</td><td>87.30</td><td>69.99</td><td>99.18</td><td>94.31</td><td>0.259</td><td>0.825</td></tr><tr><td rowspan="3">COD-SD-50</td><td>L1-Norm</td><td>N/A</td><td>81.23</td><td>36.41</td><td>94.72</td><td>94.15</td><td>0.257</td><td>3.301</td></tr><tr><td>Softmax</td><td>N/A</td><td>81.57</td><td>20.98</td><td>97.25</td><td>68.62</td><td>2.618</td><td>2.354</td></tr><tr><td>Simplex</td><td>N/A</td><td>90.84</td><td>68.57</td><td>97.30</td><td>94.75</td><td>0.151</td><td>1.583</td></tr><tr><td rowspan="4">COD-SPD-50</td><td>L1-Norm</td><td>✓</td><td>53.73</td><td>52.72</td><td>94.63</td><td>92.56</td><td>1.232</td><td>1.762</td></tr><tr><td>Softmax</td><td>✓</td><td>52.98</td><td>53.54</td><td>94.12</td><td>91.98</td><td>1.075</td><td>1.853</td></tr><tr><td>Simplex</td><td>✘</td><td>76.93</td><td>64.48</td><td>97.19</td><td>93.54</td><td>0.240</td><td>1.343</td></tr><tr><td>Simplex</td><td>✓</td><td>86.02</td><td>68.15</td><td>97.87</td><td>96.10</td><td>0.233</td><td>1.531</td></tr></table>

Results. Table 2 highlights three main observations. First, the simplex constraint is crucial for compositional realism. Replacing the Riemannian flow on the simplex with unconstrained Euclidean modeling, followed by L1 or Softmax normalization, results in a sharp decline in performance. Specifically, on COD-SD-20, compositional validity drops from 69.06% (Simplex) to 29.63% (L1- Norm) and 22.69% (Softmax). Furthermore, these unconstrained baselines yield distributions with significant property mismatch, indicated by consistently larger Wasserstein distances across all datasets. Second, the design of geometric interactions also matters. The multiple-interaction formulation explicitly models all positional pairs, resulting in clear improvements. On COD-SPD-50, structural validity rises from 76.93% to 86.02% and precision from 93.54% to 96.10%, while both property distances decrease. Finally, when both modules are enabled, DMFlow achieves the best performance across all benchmarks. It combines high validity and coverage with relatively lower Wasserstein distances. Taken together, these findings confirm that simplex-constrained flow matching and multiple-interaction modeling play complementary roles, and that their integration is essential for accurate and robust disordered crystal generation.

## 5.3 MORE ANALYSES

Augmentation with Ordered Crystals. A significant challenge in modeling disordered materials is the relative scarcity of data compared to the vast databases of ordered crystals. Thanks to our unified representation, we can augment “COD-\*-20” with ordered samples from MP-20 (Jain et al., 2013) for training and validation (while keeping test sets fixed). For the

![](images/c6545fdf621591ceb878abfde7b6b2e99b472ef27376f1bd2deb77d205e0034a.jpg)

![](images/4952ff0f1b57369f3bc284a433be8d30a3a6fb1411e7b5f14f6c174075643e1d.jpg)  
Figure 4: CSP performance with data augmentation.

CSP task, adding ordered data yields clear benefits. As shown in Fig. 4, on COD-SD-20 the Match Rate rises from 70.57% to 77.40% while RMSE drops from 0.0738 to 0.0391, with a similar trend on COD-SPD-20. This setup evaluates ordered data augmentation, indicating that DMFlow unifies ordered and disordered structures and leverages ordered samples to improve reconstruction quality on disordered test sets. Additional performance gains on the DNG task are reported in Section D.5.

Visualization of Generated Structures. We present qualitative visualizations of generated crystal structures to illustrate how different models capture SD and PD in practice. Specifically, we compare DMFlow, FlowMM-Prob, and DiffCSP-Prob on the COD-SPD-20 dataset, using representative cases for both SD and PD scenarios (see Fig. 5). In the SD case, DMFlow almost perfectly reconstructs the ground-truth structure, achieving a very low RMSE of 0.054, whereas the baseline models show some mismatches in atomic positions. In the more challenging PD case, DMFlow’s RMSE increases slightly, yet the major atomic species (e.g., Y and Ge) are generated with reasonable accuracy. By contrast, baselines exhibit severe mismatches, failing to reproduce key local arrangements. These comparisons highlight the efficacy of DMFlow and demonstrate the advantage of our unified formulation over existing baselines. In Section D.4, we further visualize the flow-matching trajectory to provide insights into how DMFlow progressively generates disordered crystals.

![](images/d4e60f9d109b3c2596cf6694b2eafc4a09ee8b00eca46aed68ff44e854b9131b.jpg)  
Figure 5: Visualization comparison of DMFlow and baseline models on the CSP task, covering both SD and PD cases. Here, RMSE = None indicates a failed structure prediction.  
(a) Comparison of Different Discretization Strategies

![](images/5effa4a3072bb53f311317916959a6f561f94d397e1777582d862a3b03b9facc.jpg)  
(b) Influence of Discretization Hyperparameters

![](images/6bb8f83e6a5c33ca41998d4f3334da0b274ab79b71b0d46fd6bae81c62739bba.jpg)  
Figure 6: Analysis of the discretization strategy on COD-SD-20. (a) Comparison between the proposed ensemble voting and individual heuristics. (b) Sensitivity analysis under hyperparameter perturbations. Note: Since property metrics (Wdist) are lower-is-better while others are higher-isbetter, we visualize their reciprocal values to ensure that a larger span consistently represents better performance across all axes.

Ablation on Discretization. To validate the effectiveness of our discretization strategy, we compare the ensemble voting scheme against individual heuristics and analyze its sensitivity to hyperparameter settings. As shown in Fig. 6(a), individual heuristics exhibit distinct trade-offs; for instance, TopK selection suffers from poor density alignment (Wdist (ρ)) while Adaptive-Threshold and Entropy-Based selection yields inferior element count distributions (Wdist $( N _ { e l } ) )$ . In contrast, our ensemble approach mitigates these specific biases, achieving the highest compositional validity and delivering consistently balanced performance across all metrics. Meanwhile, the sensitivity analysis in Fig. 6(b) reveals that the scheme is highly robust to hyperparameter perturbations. Specifically, while varying thresholds induces slight fluctuations in property statistics (bottom axes), the structural validity and coverage metrics (top axes) remain essentially unchanged. This confirms that the voting mechanism is stable and insensitive to moderate parameter tuning.

## 6 CONCLUSION

In this work, we present DMFlow, the first generative framework for disordered crystal structures, addressing the limitations of prior methods confined to ordered cases. At its core is a unified formulation that jointly encodes substitutional disorder, positional disorder, and ordered structures, enabling consistent generation across crystal types. On top of this, we design a flow-matching framework that generates structures and disorder weights on Riemannian manifolds with periodicity and simplex constraints, aided by a graph neural network that processes continuous disorder input and models multiple positional interactions. We also propose a voting strategy to discretize disorder weights into valid atomic assignments. Experiments on our constructed benchmark of disordered crystals show that DMFlow delivers state-of-the-art performance on both crystal structure prediction and de novo generation, validating the effectiveness of our unified formulation and model design.

## ETHICS STATEMENT

The authors have read and complied with the ICLR Code of Ethics. Our work aims to advance the state of the art in machine learning by introducing a novel methodology. The study does not involve human subjects or sensitive personal data. We recognize our responsibility to consider the broader societal impacts of this research. While the intended applications are constructive, we acknowledge that powerful technologies may be susceptible to misuse or unintended consequences. To mitigate such risks, we have prioritized transparency and reproducibility in our experiments. We condemn any malicious use of our work and welcome feedback from the community on ethical aspects that may warrant further consideration.

## REPRODUCIBILITY STATEMENT

We are committed to ensuring the reproducibility of our research. To this end, we provide comprehensive details of our methodology, dataset construction, and experimental setup. A complete description of data preprocessing, evaluation metrics, and baselines can be found in Section 5. Additional implementation details, including all model hyperparameters and training configurations, are provided in Appendices C and D. Furthermore, we will release the source code publicly upon publication to facilitate replication and further research.

## REFERENCES

Colin Atkinson and Ann FS Mitchell. Rao’s distance measure. Sankhya: The Indian Journal of¯ Statistics, Series A, pp. 345–365, 1981.

Miriam Botros and Jurgen Janek. Embracing disorder in solid-state batteries.¨ Science, 378(6626): 1273–1274, 2022.

Pin Chen, Luoxuan Peng, Rui Jiao, Qing Mo, Zhen Wang, Wenbing Huang, Yang Liu, and Yutong Lu. Learning superconductivity from ordered and disordered material structures. Advances in Neural Information Processing Systems, 37:108902–108928, 2024.

Ricky T. Q. Chen and Yaron Lipman. Flow matching on general geometries. In The Twelfth International Conference on Learning Representations, 2024.

Chaoran Cheng, Jiahan Li, Jian Peng, and Ge Liu. Categorical flow matching on statistical manifolds. Advances in Neural Information Processing Systems, 37:54787–54819, 2024.

Saulius Grazulis, Daniel Chateigner, Robert T Downs, Alex FT Yokochi, Miguel Quirˇ os, Luca´ Lutterotti, Elena Manakova, Justas Butkus, Peter Moeck, and Armel Le Bail. Crystallography open database–an open-access collection of crystal structures. Applied Crystallography, 42(4): 726–729, 2009.

A Jain, SP Ong, G Hautier, W Chen, WD Richards, S Dacek, S Cholia, D Gunter, D Skinner, G Ceder, et al. The materials project: a materials genome approach to accelerating materials innovation. apl mater 1: 011002, 2013.

Rui Jiao, Wenbing Huang, Peijia Lin, Jiaqi Han, Pin Chen, Yutong Lu, and Yang Liu. Crystal structure prediction by joint equivariant diffusion. Advances in Neural Information Processing Systems, 36:17464–17497, 2023.

Rui Jiao, Wenbing Huang, Yu Liu, Deli Zhao, and Yang Liu. Space group constrained crystal generation. In The Twelfth International Conference on Learning Representations, 2024.

Diederik P Kingma and Max Welling. Auto-encoding variational bayes. arXiv preprint arXiv:1312.6114, 2013.

David B Laks, LG Ferreira, Sverre Froyen, and Alex Zunger. Efficient cluster expansion for substitutional systems. Physical Review B, 46(19):12587, 1992.

John M Lee. Introduction to Riemannian manifolds, volume 2. Springer, 2018.

Jianhua Lin. Divergence measures based on the shannon entropy. IEEE Transactions on Information theory, 37(1):145–151, 2002.

Peijia Lin, Pin Chen, Rui Jiao, Qing Mo, Cen Jianhuan, Wenbing Huang, Yang Liu, Dan Huang, and Yutong Lu. Equivariant diffusion for crystal structure prediction. In Forty-first International Conference on Machine Learning, 2024.

Yaron Lipman, Ricky T. Q. Chen, Heli Ben-Hamu, Maximilian Nickel, and Matthew Le. Flow matching for generative modeling. In The Eleventh International Conference on Learning Representations, 2023.

Xiaoshan Luo, Zhenyu Wang, Pengyue Gao, Jian Lv, Yanchao Wang, Changfeng Chen, and Yanming Ma. Deep learning generative model for crystal structure prediction. npj Computational Materials, 10(1):254, 2024a.

Xiaoshan Luo, Zhenyu Wang, Qingchang Wang, Jian Lv, Lei Wang, Yanchao Wang, and Yanming Ma. Crystalflow: A flow-based generative model for crystalline materials. arXiv preprint arXiv:2412.11693, 2024b.

Soumyadipta Maiti and Walter Steurer. Structural-disorder and its effect on mechanical properties in single-phase tanbhfzr high-entropy alloy. Acta Materialia, 106:87–97, 2016.

Benjamin Kurt Miller, Ricky TQ Chen, Anuroop Sriram, and Brandon M Wood. Flowmm: Generating materials with riemannian flow matching. In International Conference on Machine Learning, pp. 35664–35686. PMLR, 2024.

John A Nelder and Roger Mead. A simplex method for function minimization. The computer journal, 7(4):308–313, 1965.

Shyue Ping Ong, William Davidson Richards, Anubhav Jain, Geoffroy Hautier, Michael Kocher, Shreyas Cholia, Dan Gunter, Vincent L Chevrier, Kristin A Persson, and Gerbrand Ceder. Python materials genomics (pymatgen): A robust, open-source python library for materials analysis. Computational Materials Science, 68:314–319, 2013.

Martin Hoffmann Petersen, Ruiming Zhu, Haiwen Dai, Savyasanchi Aggarwal, Nong Wei, Andy Paul Chen, Arghya Bhowmik, Juan Maria Garcia Lastra, and Kedar Hippalgaonkar. Disgen: Disordered crystal structure generation. arXiv preprint arXiv:2507.18275, 2025.

C Radhakrishna Rao. Information and the accuracy attainable in the estimation of statistical parameters. In Breakthroughs in Statistics: Foundations and basic theory, pp. 235–247. Springer, 1992.

Laura Ruple, Luca Torresi, Henrik Schopmans, and Pascal Friederich. Symmetry-aware bayesian flow networks for crystal generation. arXiv preprint arXiv:2502.03146, 2025.

S Seo, Xin Lu, JX Zhu, RR Urbano, N Curro, ED Bauer, VA Sidorov, LD Pham, Tuson Park, Z Fisk, et al. Disorder in quantum critical superconductors. Nature physics, 10(2):120–125, 2014.

Axel van de Walle, Pratyush Tiwary, Maarten de Jong, David L Olmsted, Mark Asta, A Dick, Dongwon Shin, Yi Wang, L-Q Chen, and Z-K Liu. Efficient stochastic generation of special quasirandom structures. Calphad, 42:13–18, 2013.

Logan Ward, Alexander Dunn, Alireza Faghaninia, Nils ER Zimmermann, Saurabh Bajaj, Qi Wang, Joseph Montoya, Jiming Chen, Kyle Bystrom, Maxwell Dylla, et al. Matminer: An open source toolkit for materials data mining. Computational Materials Science, 152:60–69, 2018.

Hanlin Wu, Yuxuan Song, Jingjing Gong, Ziyao Cao, Yawen Ouyang, Jianbing Zhang, Hao Zhou, Wei-Ying Ma, and Jingjing Liu. A periodic bayesian flow for material generation. arXiv preprint arXiv:2502.02016, 2025a.

Liming Wu, Wenbing Huang, Rui Jiao, Jianxing Huang, Liwei Liu, Yipeng Zhou, Hao Sun, Yang Liu, Fuchun Sun, Yuxiang Ren, et al. Siamese foundation models for crystal structure prediction. arXiv preprint arXiv:2503.10471, 2025b.

Tian Xie, Xiang Fu, Octavian-Eugen Ganea, Regina Barzilay, and Tommi S. Jaakkola. Crystal diffusion variational autoencoder for periodic material generation. In International Conference on Learning Representations, 2022.

Claudio Zeni, Robert Pinsler, Daniel Zugner, Andrew Fowler, Matthew Horton, Xiang Fu, Zilong¨ Wang, Aliaksandra Shysheya, Jonathan Crabbe, Shoko Ueda, et al. A generative model for inor-´ ganic materials design. Nature, 639(8055):624–632, 2025.

Hengrui Zhang, Ruishu Huang, Jie Chen, James M Rondinelli, and Wei Chen. Do graph neural networks work for high entropy alloys? arXiv preprint arXiv:2408.16337, 2024.

## A THE USE OF LARGE LANGUAGE MODELS

Large Language Models (LLMs) were used solely for post-editing to enhance the language, clarity, and readability of this paper. The authors are responsible for all research ideas, content, and claims, as the LLM played no role in the scientific conception, data analysis, or interpretation. All text was thoroughly reviewed and approved by the authors.

## B PRELIMINARIES OF FLOW MATCHING

## B.1 GENERAL FLOW MATHCING

Conditional Flow Matching. Flow matching aims to learn a time-dependent velocity field $v _ { t } ( x )$ that transports samples from a simple prior distribution $p _ { 0 } ( x )$ (e.g., a standard Gaussian) to a complex target data distribution $p _ { 1 } ( x )$ . Ideally, one would train a neural network $v _ { \theta } ( x _ { t } , t )$ to match the true vector field $u _ { t } ( x _ { t } )$ of the marginal probability path $p _ { t } ( x _ { t } )$ connecting $p _ { 0 }$ and $p _ { 1 }$ . However, this marginal vector field $u _ { t } ( x _ { t } )$ is generally unknown and intractable to compute. Conditional Flow Matching (CFM) (Lipman et al., 2023) elegantly circumvents this issue. Instead of modeling the complex marginal path, CFM defines a simpler conditional probability path $p _ { t } ( x _ { t } | x _ { 1 } )$ that connects a prior sample $x _ { 0 } \sim p _ { 0 }$ to a single data sample $x _ { 1 } \sim p _ { 1 }$ . The key insight is that the marginal vector field is the expectation of the conditional vector field, $\boldsymbol { u } _ { t } ( \boldsymbol { x } ) = \mathrm { \bar { E } } _ { p _ { 1 } ( \boldsymbol { x } _ { 1 } ) } [ u _ { t } ( \boldsymbol { x } | \boldsymbol { x } _ { 1 } ) ]$ . Therefore, one can train the model by minimizing the tractable objective, which regresses the learned velocity field onto the easily computed conditional vector field $\boldsymbol { u } _ { t } ( \boldsymbol { x } _ { t } | \boldsymbol { x } _ { 1 } )$

Riemannian Flow Matching. Generating physical systems like molecules or crystals requires respecting their inherent symmetries. Crystal structures are not simple vectors in Euclidean space; their properties often reside on non-Euclidean manifold $\mathcal { M }$ . To properly handle these geometric constraints, we must formulate our model using the language of Riemannian geometry. At any point $x \in { \mathcal { M } } .$ , the manifold can be locally approximated by a vector space known as the tangent space, denoted $\mathcal { T } _ { x } \mathcal { M }$ . Our learned velocity field $v _ { t } ( x , t )$ is defined as a vector within this tangent space. The concept of a flow path on a manifold is generalized by the geodesic, which is the locally shortest path between two points. The connection between the manifold and its tangent spaces is established by two key operations: the exponential map $\exp _ { x } : { \mathcal { T } } _ { x } { \mathcal { M } } \to { \mathcal { M } }$ and its inverse, the logarithm map $\log _ { x } : \mathcal { M } \to \mathcal { T } _ { x } \mathcal { M }$ The exponential map takes a tangent vector $v \in \mathcal { T } _ { x } \mathcal { M }$ and maps it to a point on the manifold by traveling along the geodesic starting at x in the direction of v. Conversely, the logarithm map calculates the unique tangent vector at x that corresponds to the geodesic path to another point y. With these tools, we can define the geodesic path between $x _ { 0 }$ and $x _ { 1 }$ by $x _ { t } : = \exp _ { x _ { 0 } } ( t \cdot \log _ { x _ { 0 } } ( x _ { 1 } ) )$

## B.2 FLOWMM FORMULATION

In this section, we provide the full details of the flow matching setup for the lattice parameters L and fractional coordinates F (including ${ \pmb F } ^ { \prime }$ for positional disorder). These follow the design in FlowMM (Miller et al., 2024), but we include them here for completeness.

Flow Matching on Lattice Parameters. We parameterize the lattice matrix L via a rotationinvariant form, which is the Niggli-reduced lattice parameters $l = ( a , b , c , \alpha , \beta , \gamma )$ , where $( a , b , c ) \in$ $\mathbb { R } _ { + } ^ { 3 } , ( \alpha , \beta , \gamma ) ~ \in ~ [ 6 0 , 1 2 0 ] ^ { 3 }$ denote the lengths and angles of the parallelepiped. To initialize from plausible cells, the prior distribution is factorized as $p _ { 0 } ( l ) \ = \ p _ { 0 } ( a , b , c ) p _ { 0 } ( \alpha , \beta , \gamma )$ with $\begin{array} { r } { p _ { 0 } ( a , b , c ) : = \prod _ { \eta \in \{ \alpha , \beta , \gamma \} } } \end{array}$ LogNormal(η; loc<sub>η</sub>, scale<sub>η</sub>) and $p _ { 0 } ( \alpha , \beta , \gamma ) : = \mathcal { U } ( 6 0 , 1 2 0 )$ To avoid issues arised from the angular boundaries, each angle is further mapped into an unconstrained Euclidean space via $\begin{array} { r } { \varphi ( \eta ) \stackrel { - } { = } \mathrm { l o g i t } \big ( \frac { \eta - 6 0 } { 1 2 0 } \big ) , \varphi ^ { - 1 } ( \eta ^ { \prime } ) \stackrel { - } { = } 1 2 0 \cdot \sigma ( \eta ^ { \prime } ) + \bar { 6 } 0 } \end{array}$ , where $\sigma ( \cdot )$ is the sigmoid function. The resulting unconstrained representation is given by $\tilde { l } = ( a , b , c , \varphi ( \alpha ) , \varphi ( \beta ) , \varphi ( \gamma ) )$ Given the interpolated samples $\tilde { l } _ { t } = ( 1 - t ) \tilde { l } _ { 0 } + t \tilde { l _ { 1 } }$ , the training objective on lattice is defined as:

$$
\mathcal {L} _ {\tilde {\boldsymbol {l}}} = \mathbb {E} _ {t \in \mathcal {U} (0, 1), p (\tilde {\boldsymbol {l}} _ {1}), p (\tilde {\boldsymbol {l}} _ {t} | \tilde {\boldsymbol {l}} _ {1})} \left[ \frac {1}{6} \| v _ {\theta , \tilde {\boldsymbol {l}}} (\tilde {\boldsymbol {l}} _ {t}, t) - (\tilde {\boldsymbol {l}} _ {1} - \tilde {\boldsymbol {l}} _ {0}) \| _ {2} ^ {2} \right].\tag{20}
$$

Flow Matching on Fractional Coordinates. Let $F _ { 0 } \sim \mathcal { U } ( 0 , 1 )$ denote the sample from the uniform prior, the displacement from $\pmb { F } _ { 0 }$ to data ${ \pmb F } _ { 1 }$ is obtained by the wrapped logarithmic map:

$$
\boldsymbol {s} \left(\boldsymbol {F} _ {0}, \boldsymbol {F} _ {1}\right) = \log_ {\boldsymbol {F} _ {0}} \left(\boldsymbol {F} _ {1}\right) = \operatorname{wrap} \left(\boldsymbol {F} _ {1} - \boldsymbol {F} _ {0}\right),\tag{21}
$$

where $\mathrm { w r a p } ( z ) = ( z + 0 . 5 \mathrm { m o d } 1 ) - 0 . 5$ applies the shortest periodic shift to each component. The corresponding exponential map reconstructs ${ \pmb F } _ { 1 }$ from $F _ { 0 }$ and its displacement vector as:

$$
\exp_ {\boldsymbol {F} _ {0}} (\boldsymbol {s} (\boldsymbol {F} _ {0}, \boldsymbol {F} _ {1})) = (\boldsymbol {F} _ {0} + \boldsymbol {s} (\boldsymbol {F} _ {0}, \boldsymbol {F} _ {1})) \bmod 1.\tag{22}
$$

To remove the effect of the global translation, we subtract the mean displacement among all atoms and correct the logarithmic map as: $\begin{array} { r } { \hat { s } ( F _ { 0 } , F _ { 1 } ) = s ( F _ { 0 } , F _ { 1 } ) - \frac { 1 } { N } \sum _ { i = 1 } ^ { N } s _ { i } ( F _ { 0 } , F _ { 1 } ) } \end{array}$ . The geodesic interpolation between $\pmb { F } _ { 0 }$ and ${ \bf { \cal F } } _ { 1 }$ is then given by: $F _ { t } = \exp _ { F _ { 0 } } \big ( t { \cdot } \hat { s } ( F _ { 0 } , F _ { 1 } ) \big ) , t \in [ 0 , 1 ]$ . The training objective minimizes the error between the predicted velocity field and the normalized displacement:

$$
\mathcal {L} _ {\boldsymbol {F}} = \mathbb {E} _ {t \in \mathcal {U} (0, 1), p (\boldsymbol {F} _ {1}), p (\boldsymbol {F} _ {t} | \boldsymbol {F} _ {1})} \left[ \frac {1}{3 N} \big \| v _ {\theta , \boldsymbol {F}} (\boldsymbol {F} _ {t}, \boldsymbol {A}) - \hat {\boldsymbol {s}} (\boldsymbol {F} _ {0}, \boldsymbol {F} _ {1}) \big \| _ {2} ^ {2} \right].\tag{23}
$$

For sites with PD, the secondary coordinates ${ \pmb F } ^ { \prime }$ are modeled identically as $\pmb { F }$ with the same wrapped geodesics and training objective.

## C DETAILS ON THE DISCRETIZATION ALGORITHM

This section provides a detailed description of the two-stage discretization algorithm used to convert continuous substitutional disorder vectors $\mathbf { \boldsymbol { s } } _ { i }$ into multi-hot vectors representing discrete atomic compositions.

Stage I: Ordered Site Identification. For a given disorder vector $\mathbf { } _ { s _ { i } }$ , let

$$
\begin{array}{l l} j _ {1} = \underset {j} {\arg \max} s _ {i, j}, & p _ {1} = s _ {i, j _ {1}}, \\ j _ {2} = \underset {j \neq j _ {1}} {\arg \max} s _ {i, j}, & p _ {2} = s _ {i, j _ {2}}. \end{array}\tag{24}
$$

The site i is classified as ordered if $\begin{array} { r } { \frac { p _ { 1 } } { p _ { 2 } } > \tau _ { \mathrm { r a t i o } } . } \end{array}$ , where $\tau _ { \mathrm { r a t i o } }$ is set to 3.0 in our experiments. If the condition is satisfied, the final vector is given by the one-hot representation corresponding to index $j _ { 1 }$

Stage II: Ensemble Voting for Disordered Sites. If a site is classified as disordered, we generate five candidate multi-hot vectors, $\{ \pmb { v } _ { 1 } , \ldots , \pmb { v } _ { 5 } \}$ , using the following heuristic methods:

1. Top-k Selection: The multi-hot vector ${ \pmb v } _ { 1 }$ is formed by selecting the k elements with the highest probabilities in $\mathbf { \boldsymbol { s } } _ { i }$ . Here k is a fixed hyperparameter and we set it to 2.

2. Absolute Thresholding: An element $j$ is selected if its probability $s _ { i , j }$ exceeds a fixed threshold:

$$
\boldsymbol {v} _ {2, j} = \mathbb {I} (s _ {i, j} > \tau_ {\mathrm{abs}}), \quad \tau_ {\mathrm{abs}} = 0. 2.\tag{25}
$$

3. Percentile Thresholding: An element j is selected if s<sub>i,j</sub> lies within the top τ<sub>percentile</sub> $j$ $s _ { i , j }$ percentile of $s _ { i } \colon$

$$
\tau_ {\text { percentile }} = 9 5.\tag{26}
$$

4. Adaptive Thresholding: Select elements whose probabilities exceed a fraction of the maximum probability:

$$
\boldsymbol {v} _ {4, j} = \mathbb {I} (s _ {i, j} > \alpha \cdot p _ {1}), \quad \alpha = 0. 2.\tag{27}
$$

5. Entropy-Based Selection: The selection is based on the normalized Shannon entropy (Lin, 2002):

$$
H (\boldsymbol {s} _ {i}) = - \sum_ {j} s _ {i, j} \log s _ {i, j}, \quad \hat {H} = \frac {H (\boldsymbol {s} _ {i})}{\log d},\tag{28}
$$

where $d$ is the number of atomic categories. If $\hat { H } > \tau _ { \mathrm { e n t r o p y } } ~ ( \tau _ { \mathrm { e n t r o p y } } = 0 . 9 )$ , we conservatively select only the argmax element. Otherwise, we apply the adaptive rule with $\alpha = 0 . 2$

Final Voting. The five candidate vectors are aggregated into a vote count vector $\begin{array} { r l } { \pmb { v } ^ { ( c ) } } & { { } = } \end{array}$ $\textstyle \sum _ { m = 1 } ^ { 5 } v _ { m }$ . The final discrete multi-hot vector for site $i ,$ denoted $z _ { i } ,$ is then determined by applying a minimum vote threshold:

$$
z _ {i, j} = \mathbb {I} (v _ {j} ^ {(c)} \geq \tau_ {\text { vote }}),\tag{29}
$$

where $z _ { i , j }$ is the j-th component of the vector $z _ { i }$ , and $\tau _ { \mathrm { v o t e } }$ is a hyperparameter set to 4.

## D EXPERIMENTAL DETAILS

This section first describes the training setup and hyperparameters of DMFlow, followed by the implementation of baseline methods. We then introduce generalized evaluation metrics for disordered crystals and visualize flow-matching trajectories. Finally, we present ablation studies on loss weighting and examine the effect of ordered data augmentation on the DNG task.

## D.1 TRAINING AND MODEL HYPERPARAMETERS

The specific hyperparameter settings used in our experiments are summarized in Table 3. The terms $\tilde { \lambda } _ { \perp }$ indicate the relative weights assigned to different components of the loss function, which are normalized during training and denoted by $\lambda _ { \bigtriangledown }$

Table 3: Hyperparameter settings for model architecture, training, and sampling.

<table><tr><td>Hyperparameter</td><td>Value</td></tr><tr><td>Hidden Dimensions (hidden_dim)</td><td>512</td></tr><tr><td>Number of GNN Layers (num_layers)</td><td>6</td></tr><tr><td>Activation Function</td><td>SiLU</td></tr><tr><td>Optimizer</td><td>Adam</td></tr><tr><td>Learning Rate</td><td> $6 \times 10^{-4}$ </td></tr><tr><td>Epochs</td><td>2000</td></tr><tr><td>Batch Size</td><td>512 (300 for COD-SPD-50)</td></tr><tr><td>Loss Weights (CSP Task)</td><td> $\tilde{\lambda}_{F}$ : 400,  $\tilde{\lambda}_{\tilde{l}}$ : 1,  $\tilde{\lambda}_{F'}$ : 40</td></tr><tr><td>Loss Weights (DNG Task)</td><td> $\tilde{\lambda}_{S}$ : 2000,  $\tilde{\lambda}_{m}F$ : 400,  $\tilde{\lambda}_{\tilde{l}}$ : 1,  $\tilde{\lambda}_{W}$ : 40,  $\tilde{\lambda}_{F'}$ : 40</td></tr><tr><td>ODE Integration Steps</td><td>1000</td></tr><tr><td>Anti-Annealing Slope</td><td>20</td></tr></table>

## D.2 IMPLEMENTATION DETAILS FOR BASELINES

This section provides additional details on the specific modifications made to the baseline models, DiffCSP (Jiao et al., 2023), MatterGen (Zeni et al., 2025) and FlowMM (Miller et al., 2024), to adapt them for our disordered datasets. The adaptations can be categorized into two main areas: how the input data is processed and the modifications to the model architecture itself.

## D.2.1 ADAPTATIONS FOR INPUT DATA PROCESSING

A primary challenge was to create a unified input pipeline that could handle the various feature types required by our baseline variants.

Unified Input Layer. The original implementations of DiffCSP and MatterGen utilize an nn.Embedding layer, which is highly efficient for one-hot encoded element types. However, to accommodate our three adaptation variants (Sample, Max, and Prob) in a single framework, we replaced this layer in both baselines with a standard nn.Linear layer. An nn.Linear layer is more general: its behavior is equivalent to a lookup operation for one-hot inputs (Sample, Max) but, crucially, it can also naturally process the continuous vectors from the Prob variant.

Feature Construction for Positional Disorder. When adapting for PD structures, a site i with two positions $( f _ { i } , f _ { i } ^ { \prime } )$ and occupancies $\mathbf { \boldsymbol { w } } _ { i } = [ w _ { i , 0 } , w _ { i , 1 } ] ^ { \top }$ is split into two separate nodes. To preserve the occupancy information, we scale the site’s original D-dimensional substitutional disorder vector, $\textstyle { \boldsymbol { s } } _ { i }$ , to create the feature vectors for the new nodes:

• The first node (at position $\pmb { f } _ { i } )$ receives the feature vector $\pmb { \hat { s } } _ { i } = w _ { i , 0 } \cdot \pmb { s } _ { i }$

• The second node (at position $\pmb { f } _ { i } ^ { \prime } )$ receives the feature vector $\hat { \pmb { s } } _ { i } ^ { \prime } = w _ { i , 1 } \cdot \pmb { s } _ { i }$

It is important to note that these resulting feature vectors, $\hat { s } _ { i }$ and $\hat { s } _ { i : } ^ { \prime }$ , are no longer probability distributions residing on a simplex; their components sum to $w _ { i , 0 }$ and $w _ { i , 1 }$ <sub>1</sub>, respectively. This heuristic is necessary to encode the site weight information for the baseline models, which lack a native mechanism to handle positional disorder. These scaled vectors are then processed by the unified nn.Linear input layer described previously.

## D.2.2 ARCHITECTURAL MODIFICATIONS

The data adaptation for PD had a direct consequence on the model architecture that required a specific modification. Our strategy of splitting PD sites into independent nodes increases the total number of nodes (atoms) in the input graph. The official source code for FlowMM hardcodes a maximum limit of 100 atoms for its atom-count embedding. We found that several structures in our dataset exceeded this limit after splitting, which would cause a runtime error. To ensure all structures could be evaluated fairly, we modified the its architecture by increasing this upper limit to 150.

For MatterGen, we configure the hidden d $_ { - \ m } \mathrm { = } 3 8 4$ and num $. { \mathrm { l a y e r s } } = 2$ so that its parameter size remains comparable to the other models, yielding a 14.2M-parameter model. Moreover, we train MatterGen from scratch instead of using its pretrained checkpoints for fairness.

## D.3 GENERALIZED EVALUATION METRICS FOR DISORDERED STRUCTURES

As mentioned in Section 5.2, several standard metrics used in the evaluation of generative models for ordered crystals are not directly applicable to disordered structures with fractional occupancies. This section details the modifications we implemented to create a robust and fair evaluation protocol for the De Novo Generation (DNG) task.

Compositional Validity. The compositional validity metric typically checks if a generated chemical formula is charge-neutral. Standard implementations of this check are designed to operate on formulas with integer atom counts $\left( \mathrm { e . g . , F e _ { 2 } O _ { 3 } } \right)$ . To handle our generated structures, which have probabilistic compositions, we extended the validation algorithm to support fractional atomic counts. This allows it to correctly assess the charge neutrality of expected chemical formulas derived from disordered materials.

Wasserstein Distance of Element Types Distribution. This metric (wdist $( N _ { e l } ) )$ evaluates the Wasserstein distance between the distributions of the count of distinct element types per structure in the generated and reference sets. In an ordered crystal, this count is a simple integer obtained by identifying the unique elements. However, a single site in a disordered structure can be fractionally occupied by multiple different elements. Our adaptation involves a straightforward modification to the counting logic to correctly identify the complete set of unique element species present in a structure, accounting for all elements listed across all probabilistic site occupancies. As a result of this phenomenon, the values for $N _ { e l }$ are generally higher for disordered materials compared to their ordered counterparts, as a single site can contribute multiple elements to the total count.

Coverage Metrics (Recall and Precision). The coverage metrics rely on structural fingerprints to compare the similarity between generated and reference crystal structures. However, the underlying fingerprinting libraries $( \mathrm { e . g . }$ ., from Matminer (Ward et al., 2018)) can only process ordered structures and raise an error when encountering a disordered site with multiple, fractionally-occupied elements.

To overcome this limitation, we developed a stochastic fingerprinting protocol to compute a representative fingerprint for any given disordered structure. The procedure is as follows:

1. For a single disordered structure, we generate a discrete, ordered realization by sampling a specific element for each disordered site according to the probabilities in its occupancy vector.

![](images/d1739022d9edb0b8799c53c848d3159e01387e882829c4aa4e2dc6b87d31cb9b.jpg)  
Figure 7: Visualization of the flow-matching trajectory at different steps.

2. We repeat this stochastic sampling process 10 times, creating an ensemble of 10 distinct ordered structures, each representing a plausible snapshot of the disordered material.

3. The structural fingerprint is computed for each of these 10 ordered realizations.

4. Finally, we average the 10 resulting fingerprint vectors to produce a single, robust fingerprint that represents the expected structural features of the original disordered crystal.

This averaged fingerprint is then used in the standard way to calculate the recall and precision metrics, enabling a fair comparison of structural diversity and coverage for disordered systems.

## D.4 FLOW-MATCHING TRAJECTORY VISUALIZATION

As shown in Fig. 7, we visualize representative structures from COD-SPD at flow-matching steps 0, 250, 500, 750, and 1000 to illustrate the full generation dynamics. At the beginning (t = 0), the system is highly chaotic: atoms of many different element types are placed without clear order, and severe overlaps between atoms are observed due to the lack of spatial organization. After a few hundred steps (t = 250 and t = 500), the structure begins to organize. Substitutional disorder starts to settle into meaningful probabilistic patterns, and the atomic coordinates gradually spread out, alleviating the initial collisions. By t = 750, the generated structure already shows clear crystallographic order, with substitutional disorder reaching a stable state and positional disorder becoming distinguishable. At the final step (t = 1000), DMFlow produces a coherent crystal that faithfully combines both substitutional (SD) and positional disorder (PD): SD sites converge to realistic element distributions, while PD sites manifest as distinct alternative positions.

This progressive trajectory demonstrates how DMFlow resolves both compositional and positional uncertainty in a smooth and interpretable manner. Unlike baseline models unable to generate meaningfully disordered crystals from scratch, our method gradually transforms a random initialization into a valid disordered crystal. Such visualizations not only highlight the stability of the flowmatching process but also provide intuitive evidence that DMFlow can simultaneously capture the complexity of substitutional and positional disorder during generation.

## D.5 ORDERED DATA AUGMENTATION ON DNG

To evaluate whether ordered data can enhance the DNG performance of DMFlow, we compare the model trained with and without ordered augmentation on COD-SD-20 and COD-SPD-20. As shown in Fig. 8, the augmented model shows clear improvements in several aspects: for example, structural validity rises from 88.14% to 98.60% on COD-SD-20, and compositional validity increases similarly across both datasets. Coverage recall remains nearly perfect, while precision exhibits a moderate decrease, reflecting a broader exploration of candidate structures. For property alignment, the Wasserstein distance on element counts is notably reduced, whereas the distance on densities (ρ) increases, which may be attributed to distributional differences between the added ordered structures and the original disordered datasets. Overall, incorporating ordered structures enables DMFlow to generate more valid and compositionally consistent disordered crystals, at the cost of a modest shift in density distribution.

![](images/3fb060101bb49be5e3fd91d17793b7cc22307ac07a1492ec50e02e1a0e3b235a.jpg)  
Figure 8: DNG performance with ordered crystals augmentation.

![](images/36c21aa62d35402cfc36996257f918483b9bd4db0b90babd5d69b7b0d2fcdce0.jpg)

![](images/3c03fc272dc7d6bfb1897d12a96346f4817dd6922d4fe06663f8ffbcb9a4c681.jpg)

![](images/c61614c9225ec91f4da075cc4cdd0470b1db1ea82ef868536cc223dd5783360d.jpg)

![](images/dced3aa8e2181639864968e605565516f386ca5ff5f13923191dfb902544902e.jpg)

![](images/f84aa8bbeb99477eb1e5b1f25c3d96bb02bd8c55653ded76b8f234dc0d177878.jpg)

![](images/533f228fa47148e8eaa4a80871bcdf68bda026da9fad66448c00bf5a31529766.jpg)  
Figure 9: Ablation on the substitutional loss weight in the DNG task.

## D.6 ABLATION ON LOSS WEIGHTING

In the DNG task, we perform an ablation study on the loss weighting of the substitutional vector, denoted as cost type. This term controls the relative weight assigned to the loss for generating substitutional disorder, and we examine its effect on COD-SD-20 and COD-SPD-20. Specifically, we vary cost type across 40, 400, 1000, 1500, 2000 and report the resulting metrics in Fig. 9. It is observed that increasing the weight generally leads to improvements across all metrics, despite minor fluctuations. The overall trend suggests that stronger supervision on the substitutional vector facilitates more accurate generation. Accordingly, we adopt 2000 as the default setting in all reported experiments.

## E EXTENSION TO HIGHER-ORDER POSITIONAL DISORDER

In the main text, we focused on binary Positional Disorder (PD), where a site splits into at most two positions. This choice was motivated by the prevalence of binary cases in the COD dataset (Grazulisˇ et al., 2009). However, the unified framework of DMFlow is naturally extensible to higher-order PD, where a single crystallographic site can be probabilistically occupied by more than two split positions. In this section, we detail the generalization of our representation, network architecture, and dataset construction to handle such cases, and provide empirical evaluations.

## E.1 GENERALIZED REPRESENTATION AND FLOW MATCHING

To accommodate PD of arbitrary complexity, we define a maximum PD order, denoted as $\ell _ { \mathrm { m a x } } .$ The representation of a site i is generalized from the binary tuple to a multi-component set. The positional weights are now represented by a vector on a higher-dimensional simplex, $\hat { w } _ { i } \in \Delta ^ { \ell _ { \mathrm { m a x } } - 1 }$ such that $\begin{array} { r } { \sum _ { \ell = 0 } ^ { \ell _ { \mathrm { m a x } } - 1 } \hat { w } _ { i , \ell } = 1 } \end{array}$ . Correspondingly, the fractional coordinates are extended to a multichannel matrix $\hat { F } _ { i } \in [ 0 , 1 ) ^ { \ell _ { \mathrm { m a x } } \times 3 }$ , where the ℓ-th row corresponds to the coordinate of the ℓ-th split position. For sites with an actual PD order less than $\ell _ { \mathrm { m a x } }$ , we pad the unused weight entries and the coordinate entries with zeros (which do not affect the physics due to zero weights).

When performing flow matching, we flatten the coordinate matrix $\hat { F } _ { i }$ into a vector of dimension $3 \ell _ { \mathrm { m a x } } .$ . Theoretically, the manifold of $\ell _ { \mathrm { m a x } }$ split positions can be viewed as a product manifold $\mathcal { M } ^ { \ell _ { \mathrm { m a x } } } = \mathbb { T } ^ { 3 } \times \dots \times \mathbb { T } ^ { 3 } ( \ell _ { \mathrm { m a x } }$ times). For product manifolds equipped with a product metric, the geodesic distance decomposes into the sum of squared distances on the factor manifolds $( \mathrm { L e e } , 2 0 1 8 )$ Therefore, performing CFM on the flattened vector in $[ 0 , 1 ) ^ { 3 \ell _ { \mathrm { m a x } } }$ is mathematically equivalent to defining a joint flow on the product manifold. This allows us to utilize the same training objective as defined in Eq. (23), simply scaling the dimensions of the input and output heads.

## E.2 ARCHITECTURE MODIFICATION: WEIGHTED INTERACTION SUMMATION

The velocity prediction network described in Section 4.3 relies on edge embeddings that explicitly enumerate PD state combinations. In the binary case, we concatenated embeddings for all $2 \times 2 = 4$ pairs (Eqs. (13) and (14)). For higher-order PD, the number of pairs becomes $\ell _ { \mathrm { m a x } } ^ { \breve { 2 } } ,$ , which renders concatenation computationally prohibitive and effectively sparse (as many weights are zero).

To address this, we modify the edge embedding aggregation strategy from concatenation to weighted summation. We first compute the geometric features for all $\ell _ { \mathrm { m a x } } \times \ell _ { \mathrm { m a x } }$ pairwise combinations between site i and site $j ,$ , and then aggregate them weighted by their joint occupancy probabilities. The generalized formulas for distance and direction embeddings are:

$$
\hat {e} _ {\text {dist}} ^ {i j} = \sum_ {\ell_ {1} = 0} ^ {\ell_ {\max} - 1} \sum_ {\ell_ {2} = 0} ^ {\ell_ {\max} - 1} \left(\hat {w} _ {i, \ell_ {1}} \hat {w} _ {j, \ell_ {2}} \cdot \text {SinusoidalEmb} \left(\log_ {\hat {\boldsymbol {F}} _ {i} [ \ell_ {1},: ]} (\hat {\boldsymbol {F}} _ {j} [ \ell_ {2},: ])\right)\right),\tag{30}
$$

$$
\hat {e} _ {\mathrm{dir}} ^ {i j} = \sum_ {\ell_ {1} = 0} ^ {\ell_ {\max} - 1} \sum_ {\ell_ {2} = 0} ^ {\ell_ {\max} - 1} \left(\hat {w} _ {i, \ell_ {1}} \hat {w} _ {j, \ell_ {2}} \cdot \frac {M (l) (\hat {\boldsymbol {F}} _ {j} [ \ell_ {2} , : ] - \hat {\boldsymbol {F}} _ {i} [ \ell_ {1} , : ])}{\| M (l) (\hat {\boldsymbol {F}} _ {j} [ \ell_ {2} , : ] - \hat {\boldsymbol {F}} _ {i} [ \ell_ {1} , : ]) \|}\right).\tag{31}
$$

Here, $\hat { F } _ { i } [ \ell _ { 1 } , : ]$ takes the $\ell _ { 1 } { \mathrm { - r o w } }$ of the $\hat { F } _ { i }$ matrix. This formulation is permutation invariant with respect to the ordering of split positions and naturally handles variable PD orders; for non-existent positions, $\hat { w } _ { \cdot , \cdot } = 0$ , ensuring they contribute zero to the message passing.

## E.3 DATASET CONSTRUCTION: COD-SHPD

To evaluate the model on higher-order disorder, we constructed a new dataset, termed COD-SHPD (Substitutional and Higher-order Positional Disorder). We filtered the COD database for structures exhibiting PD with up to $\ell _ { \mathrm { m a x } } = 5$ split positions. To increase data diversity, we also relaxed the maximum atom count constraint from 50 to 80 atoms per unit cell. These higher-order PD structures were combined with the existing SD structures from COD-SD.

Table 4: DGN performance on the COD-SHPD dataset $( \ell _ { \mathrm { m a x } } = 5 )$ . “Without simplex” denotes using L1 Normalization.

<table><tr><td rowspan="2">Dataset</td><td colspan="2">Configurable Modules</td><td colspan="2">Validity (%) ↑</td><td colspan="2">Coverage (%) ↑</td><td colspan="2">Property ↓</td></tr><tr><td>Simplex</td><td>Multi-Interact.</td><td>Struc.</td><td>Comp.</td><td>Recall</td><td>Precision</td><td>Wdist (ρ)</td><td>Wdist ( $N_{el}$ )</td></tr><tr><td rowspan="3">COD-SHPD</td><td>X</td><td>√</td><td>25.61</td><td>32.99</td><td>68.85</td><td>76.44</td><td>1.939</td><td>0.898</td></tr><tr><td>√</td><td>X</td><td>22.80</td><td>63.10</td><td>67.96</td><td>95.95</td><td>0.452</td><td>0.713</td></tr><tr><td>√</td><td>√</td><td>48.16</td><td>63.46</td><td>97.13</td><td>97.10</td><td>0.731</td><td>1.146</td></tr></table>

The resulting dataset contains a total of 14,593 structures $^ { ( 5 , 4 9 7 }$ with higher-order PD). We applied a random split of 80%/10%/10%, resulting in 11,668 training samples, 1,461 validation samples, and 1,464 test samples.

## E.4 RESULTS AND ANALYSIS

We trained DMFlow with the generalized architecture on COD-SHPD and evaluated its performance on the De Novo Generation (DNG) task. The results are summarized in Table 4.

Performance Analysis. As expected, extending the generation task to higher-order PD $( \ell _ { \mathrm { m a x } } = 5 )$ and larger systems (80 atoms) introduces significant complexity, leading to a decrease in validity metrics compared to the binary cases reported in the main text. Nevertheless, DMFlow maintains a respectable performance, achieving 63.46% compositional validity and 48.16% structural validity. Notably, the model exhibits excellent coverage (> 97%), indicating it effectively captures the diversity of this complex data distribution. Property alignment remains reasonable, though the higher Wasserstein distances reflect the increased difficulty in matching the statistics of complex disordered structures.

## Ablation Studies. We revisited the ablation studies in this generalized setting:

• Impact of Simplex Constraint: Consistent with our main results, removing the simplex constraint leads to a drastic drop in compositional validity (from 63.46% to 32.99%) and structural validity. This confirms that the Riemannian flow matching on the simplex is crucial for learning valid disorder weights, regardless of the PD order.

• Impact of Multi-Interaction: Removing the explicit modeling of all position pairs hampers the structural validity (dropping to 22.80%). This validates our generalized weighted summation design (Eqs. (30) and (31)), proving that explicit modeling of interactions between all split positions is essential for generating geometrically valid crystals. Notably, this configuration improves property statistics, likely because neglecting local interactions makes it unable to satisfy geometric constraints (22.80% validity), redirecting model capacity toward fitting simpler global statistics rather than maintaining local physical realism.

In summary, these results demonstrate that DMFlow can be easily adapted to multi-component disordered systems with minimal architectural changes, and the primary challenge lies in the inherent complexity of the data distribution rather than the generative framework itself.