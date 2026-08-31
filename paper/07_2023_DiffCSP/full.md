# Crystal Structure Prediction by Joint Equivariant Diffusion

Rui Jiao<sup>1,2</sup> Wenbing Huang<sup>3,4∗</sup> Peijia Lin<sup>5</sup> Jiaqi Han<sup>6</sup> Pin Chen<sup>5</sup> Yutong Lu<sup>5</sup> Yang Liu<sup>1,2∗</sup> <sup>1</sup>Dept. of Comp. Sci. & Tech., Institute for AI, Tsinghua University <sup>2</sup>Institute for AIR, Tsinghua University

<sup>3</sup>Gaoling School of Artificial Intelligence, Renmin University of China <sup>4</sup> Beijing Key Laboratory of Big Data Management and Analysis Methods, Beijing, China <sup>5</sup> National Supercomputer Center in Guangzhou, School of Computer Science and Engineering, Sun Yat-sen University <sup>6</sup> Stanford University

## Abstract

Crystal Structure Prediction (CSP) is crucial in various scientific disciplines. While CSP can be addressed by employing currently-prevailing generative models (e.g. diffusion models), this task encounters unique challenges owing to the symmetric geometry of crystal structures—the invariance of translation, rotation, and periodicity. To incorporate the above symmetries, this paper proposes DiffCSP, a novel diffusion model to learn the structure distribution from stable crystals. To be specific, DiffCSP jointly generates the lattice and atom coordinates for each crystal by employing a periodic-E(3)-equivariant denoising model, to better model the crystal geometry. Notably, different from related equivariant generative approaches, DiffCSP leverages fractional coordinates other than Cartesian coordinates to represent crystals, remarkably promoting the diffusion and the generation process of atom positions. Extensive experiments verify that our DiffCSP significantly outperforms existing CSP methods, with a much lower computation cost in contrast to DFT-based methods. Moreover, the superiority of DiffCSP is also observed when it is extended for ab initio crystal generation. Code is available at https://github.com/jiaor17/DiffCSP.

## 1 Introduction

Crystal Structure Prediction (CSP), which returns the stable 3D structure of a compound based solely on its composition, has been a goal in physical sciences since the 1950s [1]. As crystals are the foundation of various materials, estimating their structures in 3D space determines the physical and chemical properties that greatly influence the application to various academic and industrial sciences, such as the design of drugs, batteries, and catalysts [2]. Conventional methods towards CSP mostly apply the Density Functional Theory (DFT) [3] to compute the energy at each iteration, guided by optimization algorithms (such as random search [4], Bayesian optimization [5], etc.) to iteratively search for the stable state corresponding to the local minima of the energy surface [6].

The DFT-based approaches are computationally-intensive. Recent attention has been paid to deep generative models, which directly learn the distribution from the training data consisting of stable structures [7, 8]. More recently, diffusion models, a special kind of deep generative models are employed for crystal generation [9], encouraged by their better physical interpretability and enhanced performance than other generative models. Intuitively, by conducting diffusion on stable structures, the denoising process in diffusion models acts like a force field that drives the atom coordinates towards the energy local minimum and thus is able to increase stability. Indeed, the success of diffusion models is observed in broad scientific domains, including molecular conformation generation [10], protein structure prediction [11] and protein docking [12].

However, designing diffusion models for CSP is challenging. From the perspective of physics, any E(3) transformation, including translation, rotation, and reflection, of the crystal coordinates does not change the physical law and thus keeps the crystal distribution invariant. In other words, the generation process we design should yield E(3) invariant samples. Moreover, in contrast to other types of structures such as small molecules [13] and proteins [14], CSP exhibits unique challenges, mainly incurred by the periodicity of the atom arrangement in crystals. Figure 1 displays a crystal where the atoms in a unit cell are repeated infinitely in space. We identify such unique symmetry, jointly consisting of E(3) invariance and periodicity, as periodic E(3) invariance in this paper. Generating such type of structures requires not only modeling the distribution of the atom coordinates within every cell, but also inferring how their bases (a.k.a. lattice vectors) are placed in 3D space. Interestingly, as we will show in § 4.1, such view offers a natural disentanglement for fulfilling the periodic E(3) invariance by separately enforcing constraints on fractional coordinates and lattice vectors, which permits a feasible implementation to encode the crystal symmetry.

In this work, we introduce DiffCSP, an equivariant diffusion method to address CSP. Considering the specificity of the crystal geometry, our DiffCSP jointly generates the lattice vectors and the fractional coordinates of all atoms, by employing a proposed denoising model that is theoretically proved to generate periodic-E(3)-invariant samples. A preferable characteristic of DiffCSP is that it leverages the fractional coordinate system (defined in § 3) other than the Cartesian system used in previous methods to represent crystals [9, 15], which encodes periodicity intrinsically. In particular, the fractional representation not only allows us to consider Wrapped Normal (WN) distribution [16] to better model the periodicity, but also facilitates the design of the denoising model via the Fourier transformation, compared to the traditional multi-graph encoder in crystal modeling [15].

CDVAE [9] is closely related with our paper. It adopts an equivariant Variational Auto-Encoder (VAE) based framework to learn the data distribution and then generates crystals in a score-matching based diffusion process. However, CDVAE focuses mainly on ab initio crystal generation where the composition is also randomly sampled, which is distinct from the CSP task in this paper. Moreover, while CDVAE first predicts the lattice and then updates the coordinates with the fixed lattice, we jointly update the lattice and coordinates to better model the crystal geometry. Besides, CDVAE represents crystals by Cartesian coordinates upon multi-graph modeling, whereas our DiffCSP applies fractional coordinates without multi-graph modeling as mentioned above.

To sum up, our contributions are as follows:

• To the best of our knowledge, we are the first to apply equivariant diffusion-based methods to address CSP. The proposed DiffCSP is more insightful than current learning-based approaches as the periodic E(3) invariance has been delicately considered.

• DiffCSP conducts joint diffusion on lattices and fractional coordinates, which is capable of capturing the crystal geometry as a whole. Besides, the usage of fractional coordinates in place of Cartesian coordinates used in previous methods (e.g. CDVAE [9]) remarkably promotes the diffusion and the generation process of atom positions.

• We verify the efficacy of DiffCSP on the CSP task against learning-based and DFT-based methods, and sufficiently ablate each proposed component in DiffCSP. We further extend DiffCSP into ab initio generation and show its effectiveness against related methods.

## 2 Related Works

Crystal Structure Prediction Traditional computation methods [4, 5, 17, 18] combine DFT [3] with optimization algorithms to search for local minima in the potential energy surface. However, DFT is computationally intensive, making it dilemmatic to balance efficiency and accuracy. With the improvement of crystal databases, machine-learning methods are applied as alternative energy predictors to DFT followed by optimization steps [19, 20, 21]. Apart from the predict-optimize paradigm, another line of approaches directly learns stable structures from data by deep generative models, which represents crystals by 3D voxels [7, 22, 23], distance matrices [8, 24, 25] or 3D coordinates [26, 27, 28]. Unfortunately, these methods are unaware of the full symmetries of the crystal structure. CDVAE [9] has taken the required symmetries into account. However, as mentioned above, the initial version of CDVAE is for different task and utilizes different generation process.

Equivariant Graph Neural Networks Geometrically equivariant Graph Neural Networks (GNNs) that ensure E(3) symmetry are powerful tools to represent physical objects [29, 30, 31, 32, 33], and have showcased the superiority in modeling 3D structures [34, 35]. To further model the periodic materials, Xie and Grossman [15] propose the multi-graph edge construction to capture the periodicity by connecting the edges between adjacent lattices. Yan et al. [36] further introduce periodic pattern encoding into a Transformer-based backbone. In this work, we achieve the periodic invariance by introducing the Fourier transform on fractional coordinates.

Diffusion Generative Models Motivated by the non-equilibrium thermodynamics [37], diffusion models connect the data distribution with the prior distribution via forward and backward Markov chains [38], and have made remarkable progress in the field of image generation [39, 40]. Equipped with equivariant GNNs, diffusion models are capable of generating samples from the invariant distribution, which is desirable in conformation generation [10, 13], ab initio molecule design [41], protein generation [42], and so on. Recent works extend the diffusion models onto Riemann manifolds [43, 44], and enable the generation of periodic features like torsion angles [12, 16].

## 3 Preliminaries

Representation of crystal structures A 3D crystal can be represented as the infinite periodic arrangement of atoms in 3D space, and the smallest repeating unit is called a unit cell, as shown in Figure 1. A unit cell can be defined by a triplet $\mathcal { M } \overset { \cdot } { = } \left( A , \overset { \cdot } { X } , L \right)$ , where $\pmb { A } = [ \pmb { a } _ { 1 } , \pmb { a } _ { 2 } , . . . , \pmb { a } _ { N } ] \in$ $\mathbb { R } ^ { k \times N }$ denotes the list of the one-hot representations of atom types, $\pmb { X } = [ \pmb { x } _ { 1 } , \pmb { x } _ { 2 } , . . . , \pmb { x } _ { N } ] \in \mathbb { R } ^ { 3 \times N }$ consists of Cartesian coordinates of the atoms, and $\pmb { L } = [ l _ { 1 } , \bar { l } _ { 2 } , l _ { 3 } ] \in \mathbb { R } ^ { 5 \times 3 }$ represents the lattice matrix containing three basic vectors to describe the periodicity of the crystal. The infinite periodic crystal structure is represented by

$$
\{(\boldsymbol {a} _ {i} ^ {\prime}, \boldsymbol {x} _ {i} ^ {\prime}) | \boldsymbol {a} _ {i} ^ {\prime} = \boldsymbol {a} _ {i}, \boldsymbol {x} _ {i} ^ {\prime} = \boldsymbol {x} _ {i} + \boldsymbol {L k}, \forall \boldsymbol {k} \in \mathbb {Z} ^ {3 \times 1} \},\tag{1}
$$

where the $j \cdot$ -th element of the integral vector k denotes the integral 3D translation in units of $l _ { j }$ .

Fractional coordinate system The Cartesian coordinate system X leverages three standard orthogonal bases as the coordinate axes. In crystallography, the fractional coordinate system is usually applied to reflect the periodicity of the crystal structure [26, 27, 28, 45], which utilizes the lattices $( l _ { 1 } , l _ { 2 } , l _ { 3 } )$ as the bases. In this way, a point represented by the fractional coordinate vector $\pmb { f } = [ f _ { 1 } , f _ { 2 } , f _ { 3 } ] ^ { \top } \in [ 0 , 1 ) ^ { 3 }$ corresponds to the Cartesian vector $\textstyle { \pmb { x } } = \sum _ { i = 1 } ^ { 3 } f _ { i } l _ { i }$ . This paper employs the fractional coordinate system, and denotes the crystal by $\mathcal { M } = ( \overline { { A } } , \overline { { F } } , \overline { { L } } )$ , where the fractional coordinates of all atoms in a cell compose the matrix $\pmb { F } \in [ 0 , 1 ) ^ { 3 \times N }$

Task definition CSP predicts for each unit cell the lattice matrix L and the fractional matrix F given its chemical composition A, namely, learning the conditional distribution $p ( \pmb { L } , \pmb { F } \mid \pmb { A } )$ .

## 4 The Proposed Method: DiffCSP

This section first presents the symmetries of the crystal geometry, and then introduces the joint equivaraint diffusion process on L and F, followed by the architecture of the denoising function.

## 4.1 Symmetries of Crystal Structure Distribution

While various generative models can be utilized to address CSP, this task encounters particular challenges, including constraints arising from symmetries of crystal structure distribution. Here, we consider the three types of symmetries in the distribution of $p ( { \pmb { L } } , { \pmb { F } } \mid { \pmb { A } } ) ;$ permutation invariance, O(3) invariance, and periodic translation invariance. Their detailed definitions are provided as follows.

Definition 1 (Permutation Invariance). For any permutation $P \in \mathrm { S } _ { N } , p ( L , F \mid A ) = p ( L , F P \mid$ AP ), i.e., changing the order of atoms will not change the distribution.

![](images/b23018da31924d20fa31563a44a89aadb4907a08e9e3c179b23add7eb38db7a6.jpg)  
Figure 2: Overview of DiffCSP. Given the composition A, we denote the crystal, its lattice and fractional coordinate matrix at time t as $\mathcal { M } _ { t } , \mathbf { \Delta } \mathbf { L } _ { t }$ and $\pmb { F } _ { t }$ , respectively. The terms $\epsilon _ { L }$ and $\epsilon _ { F }$ are Gaussian noises, $\hat { \epsilon } _ { L }$ and $\hat { \epsilon } _ { F }$ are predicted by the denoising model $\phi .$

Definition 2 (O(3) Invariance). For any orthogonal transformation $\pmb { Q } \in \mathbb { R } ^ { 3 \times 3 }$ satisfying $Q ^ { \top } Q = I ,$ $p ( Q L , F \mid A ) = p ( L , F \mid A )$ , namely, any rotation/reflection of L keeps the distribution unchanged.

Definition 3 (Periodic Translation Invariance). For any translation $\pmb { t } \in \mathbb { R } ^ { 3 \times 1 } , p ( \pmb { L } , \pmb { w } ( \pmb { F } + \pmb { t } \mathbf { 1 } ^ { \top } ) \ |$ $A ) = p ( L , F \mid A )$ , where the function $w ( F ) = F - \bar { | } F | \in [ 0 , 1 ) ^ { 3 \times N }$ returns the fractional part of each element in F, and $\mathbf { 1 } \in \mathbb { R } ^ { 3 \times 1 }$ is a vector with all elements set to one. It explains that any periodic translation ofF will not change the distribution<sup>2</sup>.

The permutation invariance is tractably encapsulated by using GNNs as the backbone for generation [47]. We mainly focus on the other two kinds of invariance (see Figure 1), since GNNs are our default choices. For simplicity, we compactly term the $O ( 3 )$ invariance and periodic translation invariance as periodic $E ( 3 )$ invariance henceforth. Previous approaches (e.g. [9, 36]) adopt Cartesian coordinates X other than fractional coordinates F, hence their derived forms of the symmetry are different. Particularly, in Definition 2, the orthogonal transformation additionally acts on $X ;$ in Definition 3, the periodic translation $w ( F + t \mathbf { 1 } ^ { \top } )$ becomes the translation along the lattice bases $X + L t 1 ^ { \top }$ ; besides, X should also maintain E(3) translation invariance, that is $p ( \pmb { L } , \pmb { X } + \pmb { t 1 } ^ { \top } | \pmb { A } ) = p ( \pmb { L } , \pmb { X } | \pmb { A } )$ . With the help of the fractional system, the periodic E(3) invariance is made tractable by fulfilling O(3) invariance w.r.t. the orthogonal transformations on L and periodic translation invariance w.r.t. the periodic translations on $F ,$ respectively. In this way, such approach, as detailed in the next section, facilitates the application of diffusion methods to the CSP task.

![](images/f08020a48628332507410e5e8ac42b378082fc69416ed8a3cd37b1235ca75cea.jpg)  
Figure 1: (a)→(b): The orthogonal transformation of the lattice vectors. (c)→(d): The periodic translation of the fractional coordinates. Both cases do not change the structure.

## 4.2 Joint Equivariant Diffusion

Our method DiffCSP addresses CSP by simultaneously diffusing the lattice L and the fractional coordinate matrix F. Given the atom composition $A , { \mathcal { M } } _ { t }$ denotes the intermediate state of L and F at time step $t \left( 0 \leq t \leq T \right)$ . DiffCSP defines two Markov processes: the forward diffusion process gradually adds noise to $\mathcal { M } _ { 0 }$ , and the backward generation process iteratively samples from the prior distribution $\mathcal { M } _ { T }$ to recover the origin data $\mathcal { M } _ { 0 }$

Joining the statements in $\ S \ 4 . 1$ , the recovered distribution from $\mathcal { M } _ { T }$ should meet periodic E(3) invariance. Such requirement is satisfied if the prior distribution $p ( { \mathcal { M } } _ { T } )$ is invariant and the Markov transition $p ( \mathcal { M } _ { t - 1 } \mid \mathcal { M } _ { t } )$ is equivariant, according to the diffusion-based generation literature [10]. Here, an equivariant transition is specified as $p ( g \cdot \mathcal { M } _ { t - 1 } \mid g \cdot \mathcal { M } _ { t } ) = p ( \mathcal { M } _ { t - 1 } \mid \mathcal { M } _ { t } )$ where $g \cdot { \mathcal { M } }$ refers to any orthogonal/translational transformation g acts on $\mathcal { M }$ in the way presented in Definitions 2-3. We separately explain the derivation details of L and F below. The detailed flowcharts are summarized in Algorithms 1 and 2 in Appendix B.3.

Diffusion on L Given that L is a continuous variable, we exploit Denoising Diffusion Probabilistic Model (DDPM) [38] to accomplish the generation. We define the forward process that progressively diffuses $\scriptstyle { L _ { 0 } }$ towards the Normal prior $p ( \mathbf { \bar { L } } _ { T } ) = \mathcal { N } ( 0 , I ) \mathrm { b y } q ( L _ { t } | L _ { t - 1 } )$ which can be devised as the probability conditional on the initial distribution:

$$
q (\boldsymbol {L} _ {t} | \boldsymbol {L} _ {0}) = \mathcal {N} \left(\boldsymbol {L} _ {t} | \sqrt {\bar {\alpha} _ {t}} \boldsymbol {L} _ {0}, (1 - \bar {\alpha} _ {t}) \boldsymbol {I}\right),\tag{2}
$$

where $\beta _ { t } \in ( 0 , 1 )$ controls the variance, and $\begin{array} { r } { \bar { \alpha } _ { t } = \prod _ { s = 1 } ^ { t } \alpha _ { t } = \prod _ { s = 1 } ^ { t } ( 1 - \beta _ { t } ) } \end{array}$ is valued in accordance to the cosine scheduler [48].

The backward generation process is given by:

$$
p (\pmb {L} _ {t - 1} | \mathcal {M} _ {t}) = \mathcal {N} (\pmb {L} _ {t - 1} | \mu (\mathcal {M} _ {t}), \sigma^ {2} (\mathcal {M} _ {t}) \pmb {I}),\tag{3}
$$

where $\begin{array} { r l r } { \mu ( \mathcal { M } _ { t } ) } & { = } & { \frac { 1 } { \sqrt { \alpha _ { t } } } \Big ( L _ { t } - \frac { \beta _ { t } } { \sqrt { 1 - \bar { \alpha } _ { t } } } \hat { \epsilon } _ { L } ( \mathcal { M } _ { t } , t ) \Big ) , \sigma ^ { 2 } ( \mathcal { M } _ { t } ) = ~ \beta _ { t } \frac { 1 - \bar { \alpha } _ { t - 1 } } { 1 - \bar { \alpha } _ { t } } } \end{array}$ . The denoising term $\hat { \epsilon } _ { L } ( \mathcal { M } _ { t } , t ) \in \mathbb { R } ^ { 3 \times 3 }$ is predicted by the model $\phi ( L _ { t } , F _ { t } , A , t )$

As the prior distribution $p ( L _ { T } ) = \mathcal { N } ( 0 , I )$ is already O(3)-invariant, we require the generation process in Eq. (3) to be O(3)-equivariant, which is formally stated below.

Proposition 1. The marginal distribution $p ( { \cal L } _ { 0 } )$ by Eq. (3) is $O ( 3 )$ -invariant $i f \hat { \epsilon } _ { L } ( \mathcal { M } _ { t } , t )$ is O(3)- equivariant, namely $\hat { \epsilon } _ { L } ( Q L _ { t } , F _ { t } , A , t ) = Q \hat { \epsilon } _ { L } ( L _ { t } , F _ { t } , A , t ) , \forall Q ^ { \top } Q = I ;$

To train the denoising model $\phi ,$ we first sample $\epsilon _ { L } \sim \mathcal { N } ( 0 , I )$ and reparameterize ${ \pmb { L } } _ { t } = \sqrt { \bar { \alpha } _ { t } } { \pmb { L } } _ { 0 } +$ $\sqrt { 1 - \bar { \alpha } _ { t } } \epsilon _ { L }$ based on Eq. (2). The training objective is defined as the $\ell _ { 2 }$ loss between $\epsilon _ { L }$ and $\hat { \epsilon } _ { L } \colon$

$$
\mathcal {L} _ {\boldsymbol {L}} = \mathbb {E} _ {\boldsymbol {\epsilon} _ {\boldsymbol {L}} \sim \mathcal {N} (0, \boldsymbol {I}), t \sim \mathcal {U} (1, T)} [ \| \boldsymbol {\epsilon} _ {\boldsymbol {L}} - \hat {\boldsymbol {\epsilon}} _ {\boldsymbol {L}} (\mathcal {M} _ {t}, t) \| _ {2} ^ {2} ].\tag{4}
$$

Diffusion on $\pmb { F }$ The domain of fractional coordinates $[ 0 , 1 ) ^ { 3 \times N }$ forms a quotient space $\mathbb { R } ^ { 3 \times N } / \mathbb { Z } ^ { 3 \times N }$ induced by the crystal periodicity. It is not suitable to apply the above DDPM fashion to generate $F _ { \mathrm { { ; } } }$ as the normal distribution used in DDPM is unable to model the cyclical and bounded domain of $\pmb { F }$ Instead, we leverage Score-Matching (SM) based framework [49, 50] along with Wrapped Normal (WN) distribution [43] to fit the specificity here. Note that WN distribution has been explored in generative models, such as molecular conformation generation [16].

During the forward process, we first sample each column of $\epsilon _ { F } \in \mathbb { R } ^ { 3 \times N }$ from $\mathcal { N } ( 0 , \pmb { I } )$ , and then acquire ${ \pmb F } _ { t } = w ( { \pmb F } _ { 0 } \bar { + } \sigma _ { t } { \pmb \epsilon } _ { F } )$ ) where the truncation function $w ( \cdot )$ is already defined in Definition 3. This truncated sampling implies the WN transition:

$$
q (\boldsymbol {F} _ {t} | \boldsymbol {F} _ {0}) \propto \sum_ {\boldsymbol {Z} \in \mathbb {Z} ^ {3 \times N}} \exp \Big (- \frac {\| \boldsymbol {F} _ {t} - \boldsymbol {F} _ {0} + \boldsymbol {Z} \| _ {F} ^ {2}}{2 \sigma_ {t} ^ {2}} \Big).\tag{5}
$$

Basically, this process ensures the probability distribution over $[ z , z + 1 ) ^ { 3 \times N }$ for any integer z to be the same to keep the crystal periodicity. Here, the noise scale $\sigma _ { t }$ obeys the exponential scheduler: $\sigma _ { 0 } = 0$ and $\begin{array} { r } { \sigma _ { t } = \sigma _ { 1 } \big ( \frac { \sigma _ { T } } { \sigma _ { 1 } } \big ) ^ { \frac { t - 1 } { T - 1 } } } \end{array}$ , if $t > 0$ . Desirably, $q ( F _ { t } | F _ { 0 } )$ is periodic translation equivariant, and approaches a uniform distribution $\mathcal { U } ( 0 , 1 )$ if $\sigma _ { T }$ is sufficiently large.

For the backward process, we first initialize ${ \pmb F } _ { T }$ from the uniform distribution $\mathcal { U } ( 0 , 1 )$ , which is periodic translation invariant. With the denoising term $\hat { \epsilon } _ { F }$ predicted by $\phi ( L _ { t } , F _ { t } , A , t )$ ), we combine the ancestral predictor [38, 50] with the Langevin corrector [49] to sample $\pmb { F } _ { 0 }$ . We immediately have:

Proposition 2. The marginal distribution $p ( F _ { 0 } )$ is periodic translation invariant $i f \hat { \epsilon } _ { F } ( \mathcal { M } _ { t } , t )$ is periodic translation invariant, namely $\hat { \epsilon } _ { F } ( \boldsymbol { L } _ { t } , F _ { t } , \boldsymbol { A } , t ) = \hat { \epsilon } _ { F } ( \boldsymbol { L } _ { t } , \boldsymbol { w } ( F _ { t } + t \mathbf { 1 } ^ { \top } ) , \boldsymbol { A } , t ) , \forall t \in \mathbb { R } ^ { 3 }$

The training objective for score matching is:

$$
\mathcal {L} _ {\boldsymbol {F}} = \mathbb {E} _ {\boldsymbol {F} _ {t} \sim q (\boldsymbol {F} _ {t} | \boldsymbol {F} _ {0}), t \sim \mathcal {U} (1, T)} \left[ \lambda_ {t} \| \nabla_ {\boldsymbol {F} _ {t}} \log q (\boldsymbol {F} _ {t} | \boldsymbol {F} _ {0}) - \hat {\epsilon} _ {\boldsymbol {F}} (\mathcal {M} _ {t}, t) \| _ {2} ^ {2} \right],
$$

where $\lambda _ { t } = \mathbb { E } _ { F _ { t } } ^ { - 1 } \big [ \| \nabla _ { F _ { t } } \log q ( F _ { t } | F _ { 0 } ) \| _ { 2 } ^ { 2 } \big ]$ is approximated via Monte-Carlo sampling. More details are deferred to Appendix B.1.

Extension to ab initio crystal generation Although our method is proposed to address CSP where the composition A is fixed, our method is able to be extended for the ab initio generation task by further generating A. We achieve this by additionally optimizing the one-hot representation A with a DDPM-based approach. We provide more details in Appendix G.

## 4.3 The Architecture of the Denoising Model

This subsection designs the denoising model $\phi ( { \cal L } , { \cal F } , { \cal A } , t )$ that outputs $\hat { \epsilon } _ { L }$ and $\hat { \epsilon } _ { F }$ satisfying the properties stated in Proposition 1 and 2.

Let $\pmb { H } ^ { ( s ) } = [ \pmb { h } _ { 1 } ^ { ( s ) } , \cdot \cdot \cdot , \pmb { h } _ { N } ^ { ( s ) } ]$ denote the node representations of the s-th layer. The input feature is given by ${ \pmb h } _ { i } ^ { ( 0 ) } = \rho ( f _ { \mathrm { a t o m } } ( { \pmb a } _ { i } ) , f _ { \mathrm { p o s } } ( t ) )$ , where $f _ { \mathrm { a t o m } }$ and $f _ { \mathrm { p o s } }$ are the atomic embedding and sinusoidal positional encoding [38, 51], respectively; ρ is a multi-layer perception (MLP).

Built upon EGNN [32], the s-th layer message-passing is unfolded as follows:

Here $\varphi _ { m }$ and $\varphi _ { h }$ are MLPs. The function $\dot { \psi } _ { \mathrm { F T } } : ( - \ddot { 1 , 1 } ) ^ { 3 }  [ - 1 , 1 ] ^ { 3 \times K }$ is Fourier Transformation of the relative fractional coordinate $f _ { j } - f _ { i }$ . Specifically, suppose the input to be $\textbf { \textit { f } } =$ $[ f _ { 1 } , \bar { f } _ { 2 } , f _ { 3 } ] ^ { \dagger }$ , then the c-th row and $k \mathrm { - }$ th column of the output is calculated by

$$
\boldsymbol {m} _ {i j} ^ {(s)} = \varphi_ {m} (\boldsymbol {h} _ {i} ^ {(s - 1)}, \boldsymbol {h} _ {j} ^ {(s - 1)}, \boldsymbol {L} ^ {\top} \boldsymbol {L}, \psi_ {\mathrm{FT}} (\boldsymbol {f} _ {j} - \boldsymbol {f} _ {i})),\tag{6}
$$

$$
\pmb {m} _ {i} ^ {(s)} = \sum_ {j = 1} ^ {N} \pmb {m} _ {i j} ^ {(s)},\tag{7}
$$

$$
\boldsymbol {h} _ {i} ^ {(s)} = \boldsymbol {h} _ {i} ^ {(s - 1)} + \varphi_ {h} (\boldsymbol {h} _ {i} ^ {(s - 1)}, \boldsymbol {m} _ {i} ^ {(s)}).\tag{8}
$$

$\psi _ { \mathrm { F T } } ( \pmb { f } ) [ c , k ] = \sin ( 2 \pi m f _ { c } )$ , if k = 2m (even); and $\psi _ { \mathrm { F T } } ( \pmb { f } ) [ c , k ] = \cos ( 2 \pi m f _ { c } )$ , if $k = 2 m + 1$ (odd). ψ extracts various frequencies of all relative fractional distances that are helpful for crystal structure modeling, and more importantly, ψ<sub>FT</sub> is periodic translation invariant, namely, $\dot { \psi _ { \mathrm { F T } } } ( w ( { f } _ { j } + t ) - w ( { f } _ { i } + \dot { t } ) ) = \psi _ { \mathrm { F T } } ( { f } _ { j } - \dot { \mathbf { f } } _ { i } )$ for any translation t, which is proved in Appendix A.3.

After S layers of message passing conducted on the fully connected graph, the lattice noise $\scriptstyle \hat { \epsilon } _ { L }$ is acquired by a linear combination of $L ,$ , with the weights given by the final layer:

$$
\hat {\epsilon} _ {L} = L \varphi_ {L} \Big (\frac {1}{N} \sum_ {i = 1} ^ {N} h _ {i} ^ {(S)} \Big),\tag{9}
$$

where $\varphi _ { L }$ is an MLP with output shape as $3 \times 3 .$ The fractional coordinate score $\hat { \epsilon } _ { F }$ is output by:

$$
\hat {\epsilon} _ {F} [:, i ] = \varphi_ {F} (\pmb {h} _ {i} ^ {(S)}),\tag{10}
$$

where $\hat { \epsilon } _ { F } [ : , i ]$ defines the i-th column of $\hat { \epsilon } _ { F }$ , and $\varphi _ { F }$ is an MLP on the final representation.

We apply the inner product term $L ^ { \top } L$ in Eq. (6) to achieve O(3)-invariance, as $( Q L ) ^ { \top } ( Q L ) = L ^ { \top } L$ for any orthogonal matrix $\boldsymbol { Q } \in \mathbb { R } ^ { 3 \times 3 }$ . This leads to the O(3)-invariance of $\varphi _ { L }$ in Eq. (10), and we further left-multiply L with $\varphi _ { L }$ to ensure the O(3)-equivariance of $\hat { \epsilon } _ { L }$ . Therefore, the above formulation of the denoising model $\phi ( { \cal L } , { \cal F } , { \cal A } , t )$ ensures the following property.

Proposition 3. The score $\hat { \epsilon } _ { L }$ by Eq. (9) is O(3)-equivariant, and the score $\hat { \epsilon } _ { F }$ from Eq. (10) is periodic translation invariant. Hence, the generated distribution by DiffCSP is periodic E(3) invariant.

Comparison with multi-graph representation Previous methods [9, 15, 29, 52] utilize Cartesian coordinates, and usually describe crystals with multi-graph representation to encode the periodic structures. They create multiple edges to connect each pair of nodes where different edges refer to different integral cell translations. Here, we no longer require multi-graph representation, since we employ fractional coordinates that naturally encode periodicity and the Fourier transform ψ<sub>FT</sub> in our message passing is already periodic translation invariant. We will ablate the benefit in Table 3.

Table 1: Results on stable structure prediction task.

<table><tr><td rowspan="2"></td><td rowspan="2"># of samples</td><td colspan="2">Perov-5</td><td colspan="2">Carbon-24</td><td colspan="2">MP-20</td><td colspan="2">MPTS-52</td></tr><tr><td>Match rate↑</td><td>RMSE↓</td><td>Match rate↑</td><td>RMSE↓</td><td>Match rate↑</td><td>RMSE↓</td><td>Match rate↑</td><td>RMSE↓</td></tr><tr><td rowspan="2">RS [21]</td><td>20</td><td>29.22</td><td>0.2924</td><td>14.63</td><td>0.4041</td><td>8.73</td><td>0.2501</td><td>2.05</td><td>0.3329</td></tr><tr><td>5,000</td><td>36.56</td><td>0.0886</td><td>14.63</td><td>0.4041</td><td>11.49</td><td>0.2822</td><td>2.68</td><td>0.3444</td></tr><tr><td rowspan="2">BO [21]</td><td>20</td><td>21.03</td><td>0.2830</td><td>0.44</td><td>0.3653</td><td>8.11</td><td>0.2402</td><td>2.05</td><td>0.3024</td></tr><tr><td>5,000</td><td>55.09</td><td>0.2037</td><td>12.17</td><td>0.4089</td><td>12.68</td><td>0.2816</td><td>6.69</td><td>0.3444</td></tr><tr><td rowspan="2">PSO [21]</td><td>20</td><td>20.90</td><td>0.0836</td><td>6.40</td><td>0.4204</td><td>4.05</td><td>0.1567</td><td>1.06</td><td>0.2339</td></tr><tr><td>5,000</td><td>21.88</td><td>0.0844</td><td>6.50</td><td>0.4211</td><td>4.35</td><td>0.1670</td><td>1.09</td><td>0.2390</td></tr><tr><td rowspan="2">P-cG-SchNet [53]</td><td>1</td><td>48.22</td><td>0.4179</td><td>17.29</td><td>0.3846</td><td>15.39</td><td>0.3762</td><td>3.67</td><td>0.4115</td></tr><tr><td>20</td><td>97.94</td><td>0.3463</td><td>55.91</td><td>0.3551</td><td>32.64</td><td>0.3018</td><td>12.96</td><td>0.3942</td></tr><tr><td rowspan="2">CDVAE [9]</td><td>1</td><td>45.31</td><td>0.1138</td><td>17.09</td><td>0.2969</td><td>33.90</td><td>0.1045</td><td>5.34</td><td>0.2106</td></tr><tr><td>20</td><td>88.51</td><td>0.0464</td><td>88.37</td><td>0.2286</td><td>66.95</td><td>0.1026</td><td>20.79</td><td>0.2085</td></tr><tr><td rowspan="2">DiffCSP</td><td>1</td><td>52.02</td><td>0.0760</td><td>17.54</td><td>0.2759</td><td>51.49</td><td>0.0631</td><td>12.19</td><td>0.1786</td></tr><tr><td>20</td><td>98.60</td><td>0.0128</td><td>88.47</td><td>0.2192</td><td>77.93</td><td>0.0492</td><td>34.02</td><td>0.1749</td></tr></table>

![](images/63dcc0d915ad476bd97f7a6f28b272ad4d3d421f940a7babe3f187edc8412baa.jpg)  
Figure 3: Visualization of the predicted structures from different methods. We select the structure of the lowest RMSE over 20 candidates. We translate the same predicted atom by all methods to the origin for better comparison. Our DiffCSP accurately delivers high quality structure predictions.

## 5 Experiments

In this section, we evaluate the efficacy of DiffCSP on a diverse range of tasks, by showing that it can generate high-quality structures of different crystals in § 5.1, with lower time cost comparing with DFT-based optimization method in § 5.2. Ablations in § 5.3 exhibit the necessity of each designed component. We further showcase the capability of DiffCSP in the ab initio generation task in § 5.4.

## 5.1 Stable Structure Prediction

Dataset We conduct experiments on four datasets with distinct levels of difficulty. Perov-5 [54, 55] contains 18,928 perovskite materials with similar structures. Each structure has 5 atoms in a unit cell. Carbon-24 [56] includes 10,153 carbon materials with 6∼24 atoms in a cell. MP-20 [57] selects 45,231 stable inorganic materials from Material Projects [57], which includes the majority of experimentally-generated materials with at most 20 atoms in a unit cell. MPTS-52 is a more challenging extension of MP-20, consisting of 40,476 structures up to 52 atoms per cell, sorted according to the earliest published year in literature. For Perov-5, Carbon-24 and MP-20, we apply the 60-20-20 split in line with Xie et al. [9]. For MPTS-52, we split 27,380/5,000/8,096 for training/validation/testing in chronological order.

Baselines We contrast two types of previous works. The first type follows the predict-optimize paradigm, which first trains a predictor of the target property and then utilizes certain optimization algorithms to search for optimal structures. Following Cheng et al. [21], we apply MEGNet [52] as the predictor of the formation energy. For the optimization algorithms, we choose Random Search (RS), Bayesian Optimization (BO), and Particle Swarm Optimization (PSO), all iterated over 5,000 steps. The second type is based on deep generative models. We follow the modification in Xie et al. [9], and leverage cG-SchNet [53] that utilizes SchNet [29] as the backbone and additionally considers the ground-truth lattice initialization for encoding periodicity, yielding a final model named P-cG-SchNet. Another baseline CDVAE [9] is a VAE-based framework for pure crystal generation, by first predicting the lattice and the initial composition and then optimizing the atom types and coordinates via annealed Langevin dynamics [49]. To adapt CDVAE into the CSP task, we replace the original normal prior for generation with a parametric prior conditional on the encoding of the given composition. More details are provided in Appendix B.2.

Evaluation metrics Following the common practice [9], we evaluate by matching the predicted candidates with the ground-truth structure. Specifically, for each structure in the test set, we first generate k samples of the same composition and then identify the matching if at least one of the samples matches the ground truth structure, under the metric by the StructureMatcher class in pymatgen [58] with thresholds stol=0.5, angle\_tol=10, ltol=0.3. The Match rate is the proportion of the matched structures over the test set. RMSE is calculated between the ground truth and the best matching candidate, normalized by $\sqrt [ 3 ] { V / N }$ where V is the volume of the lattice, and averaged over the matched structures. For optimization methods, we select 20 structures of the lowest energy of all 5,000 structures from all iterations during testing as candidates. For generative baselines and our DiffCSP, we let $k = 1$ and $k = 2 0$ for evaluation. We provide more details in Appendix B, C.1 and I.

Results Table 1 conveys the following observations. 1. The optimization methods encounter low Match rates, signifying the difficulty of locating the optimal structures within the vast search space. 2. In comparison to other generative methods that construct structures atom by atom or predict the lattice and atom coordinates in two stages, our method demonstrates superior performance, highlighting the effectiveness of jointly refining the lattice and coordinates during generation. 3. All methods struggle with performance degradation as the number of atoms per cell increases, on the datasets from Perov-5 to MPTS-52. For example, the Match rates of the optimization methods are less than 10% in MPTS-52. Even so, our method consistently outperforms all other methods.

Visualization Figure 3 provides qualitative comparisons.DiffCSP clearly makes the best predictions.

## 5.2 Comparison with DFT-based Methods

We further select 10 binary and 5 ternary compounds in MP-20 testing set and compare our model with USPEX [59], a DFT-based software equipped with the evolutionary algorithm to search for stable structures.

Table 2: Overall results over the 15 selected compounds.

<table><tr><td></td><td>Match rate (%)↑</td><td>Avg. RMSD↓</td><td>Avg. Time↓</td></tr><tr><td>USPEX [59]</td><td>53.33</td><td>0.0159</td><td>12.5h</td></tr><tr><td>DiffCSP</td><td>73.33</td><td>0.0172</td><td>10s</td></tr></table>

For our method, we sample 20 candidates for each compound following the setting in Table 1. We select the model trained on MP-20 for inference, with a training duration of 5.2 hours. For USPEX, we apply 20 generations, 20 populations for each compound, and select the best sample in each generation, leading to 20 candidates as well. We summarize the Match rate over the 15 compounds, the Averaged RMSD over the matched structures, and the Averaged Inference Time to generate 20 candidates for each compound in Table 10. The detailed results for each compound are listed in Appendix F. DiffCSP correctly predicts more structures with higher match rate, and more importantly, its time cost is much less than USPEX, allowing more potential for real applications.

## 5.3 Ablation Studies

We ablate each component of DiffCSP in Table 3, and probe the following aspects. 1. To verify the necessity of jointly updating the lattice L and fractional coordinates F, we construct two variants that separate the joint optimization into two stages, denoted as $L \to F$ and $F  L$ . Particularly, ${ \dot { \boldsymbol { L } } }  { \boldsymbol { F } }$ applies two networks to learn the reverse processes $p _ { \theta _ { 1 } } ( L _ { 0 : T - 1 } | A , F _ { T } , L _ { T } )$ and $p _ { \theta _ { 2 } } \dot { (} F _ { 0 : T - 1 } | A , \bar { F _ { T } } , L _ { 0 } )$ . During inference, we first sample $\mathbfcal { L } _ { T } , \mathbfcal { F } _ { T }$ from their prior distributions, acquiring $\scriptstyle { L _ { 0 } }$ via $p _ { \theta _ { 1 } }$ , and then $\pmb { F } _ { 0 }$ by $p _ { \theta _ { 2 } }$ based on $\pmb { L } _ { 0 } . \pmb { F }  \pmb { L }$ is similarly executed but with the gen eration order of $\scriptstyle { L _ { 0 } }$ and $\pmb { F } _ { 0 }$ exchanged. Results indicate that $L \to F$ performs better than the $F  L$ but both are inferior to the joint update in DiffCSP, which endorses our design. We conjecture that the joint diffusion fashion enables $\pmb { L }$ and F to update synergistically, which makes the generation process more tractable to learn and thus leads to better performance. 2. We explore the necessity of preserving the O(3) invariance when generating L, which is ensured by the inner product $\pmb { L } ^ { \top } \pmb { L }$ in Eq. (6).

When we replace it with L and change the final output as $\begin{array} { r } { \hat { \epsilon } _ { L } = \varphi _ { L } \big ( \frac { 1 } { N } \sum _ { i = 1 } ^ { N } h _ { i } ^ { ( S ) } \big ) } \end{array}$ in Eq. (9) to break the equivariance, the model suffers from extreme performance detriment. Only 1.66% structures are successfully matched, which obviously implies the importance of incorporating O(3) equivariance. Furthermore, we introduce the chirality into the denoising model by adding sign(|L|), the sign of the determinant of the lattice matrix, as an additional input in Eq. 6. The adapted model is SO(3)-invariant, but breaks the reflection symmetry and hence is NOT O(3)- invariant. There is no essential performance change, indicating the chirality is not quite crucial in distinguishing different crystal structures for the datasets used in this paper. 3. We further assess the importance of periodic translation invariance from two perspectives. For the generation process, we generate F via the score-based

Table 3: Ablation studies on MP-20. MG: Multi-Graph edge construction [15], FT: Fourier-Transformation.

<table><tr><td></td><td>Match rate (%) ↑</td><td>RMSE ↓</td></tr><tr><td>DiffCSP</td><td>51.49</td><td>0.0631</td></tr><tr><td colspan="3">w/o Joint Diffusion</td></tr><tr><td> $L \rightarrow F$ </td><td>50.03</td><td>0.0921</td></tr><tr><td> $F \rightarrow L$ </td><td>36.73</td><td>0.0838</td></tr><tr><td colspan="3">w/o O(3) Equivariance</td></tr><tr><td>w/o inner product</td><td>1.66</td><td>0.4002</td></tr><tr><td>w/ chirality</td><td>49.68</td><td>0.0637</td></tr><tr><td colspan="3">w/o Periodic Translation Invariance</td></tr><tr><td>w/o WN</td><td>34.09</td><td>0.2350</td></tr><tr><td>w/o FT</td><td>29.15</td><td>0.0926</td></tr><tr><td colspan="3">MG Edge Construction</td></tr><tr><td>MG w/ FT</td><td>25.85</td><td>0.1079</td></tr><tr><td>MG w/o FT</td><td>28.05</td><td>0.1314</td></tr></table>

model with the Wrapped Normal (WN) distribution. We replace this module with DDPM under standard Gaussian as $\bar { q } ( F _ { t } | \mathcal { M } _ { 0 } ) = \mathcal { N } \big ( F _ { t } | \sqrt { \bar { \alpha } _ { t } } F _ { 0 } , ( 1 - \bar { \alpha } _ { t } ) \bar { I } \big )$ similarly defined as Eq. (3). A lower match rate and higher RMSE are observed for this variant. For the model architecture, we adopt Fourier Transformation(FT) in Eq. (6) to capture periodicity. To investigate its effect, we replace ψ<sub>FT</sub> $( f _ { j } - f _ { i } )$ with $f _ { j } - f _ { i }$ , and the match rate drops from 51.49% to 29.15%. Both of the two observations verify the importance of retaining the periodic translation invariance. 4. We further change the fully-connected graph into the multi-graph approach adopted in Xie and Grossman [15]. The multi-graph approach decreases the match rate, since the multi-graphs constructed under different intermediate structures may differ vibrantly during generation, leading to substantially higher training difficulty and lower sampling stability. We will provide more discussions in Appendix E.

## 5.4 Ab Initio Crystal Generation

DiffCSP is extendable to ab initio crystal generation by further conducting discrete diffusion on atom types A. We contrast DiffCSP against five generative methods following [9]: FTCP [28], Cond-DFC-VAE [7], G-SchNet [60] and its periodic variant P-G-SchNet, and the orginal version of CDVAE [9]. Specifically for our DiffCSP, we gather the statistics of the atom numbers from the training set, then sample the number based on the pre-computed distribution similar to Hoogeboom et al. [41], which allows DiffCSP to generate structures of variable size. Following [9], we evaluate the generation performance in terms of there metrics: Validity, Coverage, and Property statistics, which respectively return the validity of the predicted crystals, the similarity between the test set and the generated samples, and the property calculation regarding density, formation energy, and the number of elements. The detalied definitions of the above metrics are provided in Appendix G.

Results Table 4 show that our method achieves comparable validity and coverage rate with previous methods, and significantly outperforms the baselines on the similarity of property statistics, which indicates the high reliability of the generated samples.

## 6 Discussions

Limitation 1. Composition generation. Our model yields slightly lower compositional validity in Table 4. We provide more discussion in Appendix G, and it is promising to propose more powerful generation methods on atom types. 2. Experimental evaluation. Further wet-lab experiments can better verify the effectiveness of the model in real applications.

Conclusion In this work, we present DiffCSP, a diffusion-based learning framework for crystal structure prediction, which is particularly curated with the vital symmetries existing in crystals. The diffusion is highly flexible by jointly optimizing the lattice and fractional coordinates, where

Table 4: Results on ab initio generation task. The results of baseline methods are from Xie et al. [9].

<table><tr><td rowspan="2">Data</td><td rowspan="2">Method</td><td colspan="2">Validity (%) ↑</td><td colspan="2">Coverage (%) ↑</td><td colspan="3">Property ↓</td></tr><tr><td>Struc.</td><td>Comp.</td><td>COV-R</td><td>COV-P</td><td> $d_{\rho}$ </td><td> $d_{E}$ </td><td> $d_{elem}$ </td></tr><tr><td rowspan="6">Perov-5</td><td>FTCP [28]</td><td>0.24</td><td>54.24</td><td>0.00</td><td>0.00</td><td>10.27</td><td>156.0</td><td>0.6297</td></tr><tr><td>Cond-DFC-VAE [7]</td><td>73.60</td><td>82.95</td><td>73.92</td><td>10.13</td><td>2.268</td><td>4.111</td><td>0.8373</td></tr><tr><td>G-SchNet [60]</td><td>99.92</td><td>98.79</td><td>0.18</td><td>0.23</td><td>1.625</td><td>4.746</td><td>0.0368</td></tr><tr><td>P-G-SchNet [60]</td><td>79.63</td><td>99.13</td><td>0.37</td><td>0.25</td><td>0.2755</td><td>1.388</td><td>0.4552</td></tr><tr><td>CDVAE [9]</td><td>100.0</td><td>98.59</td><td>99.45</td><td>98.46</td><td>0.1258</td><td>0.0264</td><td>0.0628</td></tr><tr><td>DiffCSP</td><td>100.0</td><td>98.85</td><td>99.74</td><td>98.27</td><td>0.1110</td><td>0.0263</td><td>0.0128</td></tr><tr><td rowspan="5">Carbon-243</td><td>FTCP [28]</td><td>0.08</td><td>-</td><td>0.00</td><td>0.00</td><td>5.206</td><td>19.05</td><td>-</td></tr><tr><td>G-SchNet [60]</td><td>99.94</td><td>-</td><td>0.00</td><td>0.00</td><td>0.9427</td><td>1.320</td><td>-</td></tr><tr><td>P-G-SchNet [60]</td><td>48.39</td><td>-</td><td>0.00</td><td>0.00</td><td>1.533</td><td>134.7</td><td>-</td></tr><tr><td>CDVAE [9]</td><td>100.0</td><td>-</td><td>99.80</td><td>83.08</td><td>0.1407</td><td>0.2850</td><td>-</td></tr><tr><td>DiffCSP</td><td>100.0</td><td>-</td><td>99.90</td><td>97.27</td><td>0.0805</td><td>0.0820</td><td>-</td></tr><tr><td rowspan="5">MP-20</td><td>FTCP [28]</td><td>1.55</td><td>48.37</td><td>4.72</td><td>0.09</td><td>23.71</td><td>160.9</td><td>0.7363</td></tr><tr><td>G-SchNet [60]</td><td>99.65</td><td>75.96</td><td>38.33</td><td>99.57</td><td>3.034</td><td>42.09</td><td>0.6411</td></tr><tr><td>P-G-SchNet [60]</td><td>77.51</td><td>76.40</td><td>41.93</td><td>99.74</td><td>4.04</td><td>2.448</td><td>0.6234</td></tr><tr><td>CDVAE [9]</td><td>100.0</td><td>86.70</td><td>99.15</td><td>99.49</td><td>0.6875</td><td>0.2778</td><td>1.432</td></tr><tr><td>DiffCSP</td><td>100.0</td><td>83.25</td><td>99.71</td><td>99.76</td><td>0.3502</td><td>0.1247</td><td>0.3398</td></tr></table>

the intermediate distributions are guaranteed to be invariant under necessary transformations. We demonstrate the efficacy of our approach on a wide range of crystal datasets, verifying the strong applicability of DiffCSP towards predicting high-quality crystal structures.

## 7 Acknowledgement

This work was jointly supported by the following projects: the National Natural Science Foundation of China (61925601 & 62006137); Beijing Nova Program (20230484278); the Fundamental Research Funds for the Central Universities, and the Research Funds of Renmin University of China (23XNKJ19); Alibaba Damo Research Fund; CCF-Ant Research Fund (CCF-AFSG RF20220204); National Key R&D Program of China (2022ZD0117805).

## References

[1] Gautam R Desiraju. Cryptic crystallography. Nature materials, 1(2):77–79, 2002.

[2] Keith T Butler, Daniel W Davies, Hugh Cartwright, Olexandr Isayev, and Aron Walsh. Machine learning for molecular and materials science. Nature, 559(7715):547–555, 2018.

[3] Walter Kohn and Lu Jeu Sham. Self-consistent equations including exchange and correlation effects. Physical review, 140(4A):A1133, 1965.

[4] Chris J Pickard and RJ Needs. Ab initio random structure searching. Journal of Physics: Condensed Matter, 23(5):053201, 2011.

[5] Tomoki Yamashita, Nobuya Sato, Hiori Kino, Takashi Miyake, Koji Tsuda, and Tamio Oguchi. Crystal structure prediction accelerated by bayesian optimization. Physical Review Materials, 2 (1):013803, 2018.

[6] Artem R Oganov, Chris J Pickard, Qiang Zhu, and Richard J Needs. Structure prediction drives materials discovery. Nature Reviews Materials, 4(5):331–348, 2019.

[7] Callum J Court, Batuhan Yildirim, Apoorv Jain, and Jacqueline M Cole. 3-d inorganic crystal structure generation and property prediction via representation learning. Journal ofchemical information and modeling, 60(10):4518–4535, 2020.

[8] Wenhui Yang, Edirisuriya M Dilanga Siriwardane, Rongzhi Dong, Yuxin Li, and Jianjun Hu. Crystal structure prediction of materials with high symmetry using differential evolution. Journal ofPhysics: Condensed Matter, 33(45):455902, 2021.

[9] Tian Xie, Xiang Fu, Octavian-Eugen Ganea, Regina Barzilay, and Tommi S Jaakkola. Crystal diffusion variational autoencoder for periodic material generation. In International Conference on Learning Representations, 2021.

[10] Minkai Xu, Lantao Yu, Yang Song, Chence Shi, Stefano Ermon, and Jian Tang. Geodiff: A geometric diffusion model for molecular conformation generation. In International Conference on Learning Representations, 2021.

[11] Brian L. Trippe, Jason Yim, Doug Tischer, David Baker, Tamara Broderick, Regina Barzilay, and Tommi S. Jaakkola. Diffusion probabilistic modeling of protein backbones in 3d for the motifscaffolding problem. In The Eleventh International Conference on Learning Representations, 2023.

[12] Gabriele Corso, Hannes Stärk, Bowen Jing, Regina Barzilay, and Tommi S. Jaakkola. Diffdock: Diffusion steps, twists, and turns for molecular docking. In The Eleventh International Conference on Learning Representations, 2023.

[13] Chence Shi, Shitong Luo, Minkai Xu, and Jian Tang. Learning gradient fields for molecular conformation generation. In International Conference on Machine Learning, pages 9558–9568. PMLR, 2021.

[14] John Jumper, Richard Evans, Alexander Pritzel, Tim Green, Michael Figurnov, Olaf Ronneberger, Kathryn Tunyasuvunakool, Russ Bates, Augustin Žídek, Anna Potapenko, Alex Bridgland, Clemens Meyer, Simon A A Kohl, Andrew J Ballard, Andrew Cowie, Bernardino Romera-Paredes, Stanislav Nikolov, Rishub Jain, Jonas Adler, Trevor Back, Stig Petersen, David Reiman, Ellen Clancy, Michal Zielinski, Martin Steinegger, Michalina Pacholska, Tamas Berghammer, Sebastian Bodenstein, David Silver, Oriol Vinyals, Andrew W Senior, Koray Kavukcuoglu, Pushmeet Kohli, and Demis Hassabis. Highly accurate protein structure prediction with AlphaFold. Nature, 596(7873):583–589, 2021. doi: 10.1038/s41586-021-03819-2.

[15] Tian Xie and Jeffrey C. Grossman. Crystal graph convolutional neural networks for an accurate and interpretable prediction of material properties. Phys. Rev. Lett., 120:145301, Apr 2018. doi: 10.1103/PhysRevLett.120.145301.

[16] Bowen Jing, Gabriele Corso, Jeffrey Chang, Regina Barzilay, and Tommi Jaakkola. Torsional diffusion for molecular conformer generation. arXiv preprint arXiv:2206.01729, 2022.

[17] Yanchao Wang, Jian Lv, Li Zhu, and Yanming Ma. Crystal structure prediction via particleswarm optimization. Physical Review B, 82(9):094116, 2010.

[18] Yunwei Zhang, Hui Wang, Yanchao Wang, Lijun Zhang, and Yanming Ma. Computer-assisted inverse design of inorganic electrides. Physical Review X, 7(1):011017, 2017.

[19] TL Jacobsen, MS Jørgensen, and B Hammer. On-the-fly machine learning of atomic potential in density functional theory structure optimization. Physical review letters, 120(2):026102, 2018.

[20] Evgeny V Podryabinkin, Evgeny V Tikhonov, Alexander V Shapeev, and Artem R Oganov. Accelerating crystal structure prediction by machine-learning interatomic potentials with active learning. Physical Review B, 99(6):064114, 2019.

[21] Guanjian Cheng, Xin-Gao Gong, and Wan-Jian Yin. Crystal structure prediction by combining graph network and optimization algorithm. Nature communications, 13(1):1–8, 2022.

[22] Jordan Hoffmann, Louis Maestrati, Yoshihide Sawada, Jian Tang, Jean Michel Sellier, and Yoshua Bengio. Data-driven approach to encoding and decoding 3-d crystal structures. arXiv preprint arXiv:1909.00949, 2019.

[23] Juhwan Noh, Jaehoon Kim, Helge S Stein, Benjamin Sanchez-Lengeling, John M Gregoire, Alan Aspuru-Guzik, and Yousung Jung. Inverse design of solid-state materials via a continuous representation. Matter, 1(5):1370–1384, 2019.

[24] Jianjun Hu, Wenhui Yang, and Edirisuriya M Dilanga Siriwardane. Distance matrix-based crystal structure prediction using evolutionary algorithms. The Journal ofPhysical Chemistry A, 124(51):10909–10919, 2020.

[25] Jianjun Hu, Wenhui Yang, Rongzhi Dong, Yuxin Li, Xiang Li, Shaobo Li, and Edirisuriya MD Siriwardane. Contact map based crystal structure prediction using global optimization. CrystEngComm, 23(8):1765–1776, 2021.

[26] Asma Nouira, Nataliya Sokolovska, and Jean-Claude Crivello. Crystalgan: learning to discover crystallographic structures with generative adversarial networks. arXiv preprint arXiv:1810.11203, 2018.

[27] Sungwon Kim, Juhwan Noh, Geun Ho Gu, Alan Aspuru-Guzik, and Yousung Jung. Generative adversarial networks for crystal structure prediction. ACS central science, 6(8):1412–1420, 2020.

[28] Zekun Ren, Siyu Isaac Parker Tian, Juhwan Noh, Felipe Oviedo, Guangzong Xing, Jiali Li, Qiaohao Liang, Ruiming Zhu, Armin G. Aberle, Shijing Sun, Xiaonan Wang, Yi Liu, Qianxiao Li, Senthilnath Jayavelu, Kedar Hippalgaonkar, Yousung Jung, and Tonio Buonassisi. An invertible crystallographic representation for general inverse design of inorganic crystals with targeted properties. Matter, 2021. ISSN 2590-2385. doi: https://doi.org/10.1016/j.matt.2021. 11.032.

[29] Kristof T Schütt, Huziel E Sauceda, P-J Kindermans, Alexandre Tkatchenko, and K-R Müller. Schnet–a deep learning architecture for molecules and materials. The Journal of Chemical Physics, 148(24):241722, 2018.

[30] Nathaniel Thomas, Tess Smidt, Steven Kearnes, Lusann Yang, Li Li, Kai Kohlhoff, and Patrick Riley. Tensor field networks: Rotation-and translation-equivariant neural networks for 3d point clouds. arXiv preprint arXiv:1802.08219, 2018.

[31] Fabian Fuchs, Daniel E. Worrall, Volker Fischer, and Max Welling. Se(3)-transformers: 3d roto translation equivariant attention networks. In Hugo Larochelle, Marc’Aurelio Ranzato, Raia Hadsell, Maria-Florina Balcan, and Hsuan-Tien Lin, editors, Advances in Neural Information Processing Systems 33: Annual Conference on Neural Information Processing Systems 2020, NeurIPS 2020, December 6-12, 2020, virtual, 2020.

[32] Vıctor Garcia Satorras, Emiel Hoogeboom, and Max Welling. E (n) equivariant graph neural networks. In International Conference on Machine Learning, pages 9323–9332. PMLR, 2021.

[33] Philipp Thölke and Gianni De Fabritiis. Equivariant transformers for neural network based molecular potentials. In International Conference on Learning Representations, 2021.

[34] Lowik Chanussot, Abhishek Das, Siddharth Goyal, Thibaut Lavril, Muhammed Shuaibi, Morgane Riviere, Kevin Tran, Javier Heras-Domingo, Caleb Ho, Weihua Hu, Aini Palizhati, Anuroop Sriram, Brandon Wood, Junwoong Yoon, Devi Parikh, C. Lawrence Zitnick, and Zachary Ulissi. Open catalyst 2020 (oc20) dataset and community challenges. ACS Catalysis, 2021. doi: 10.1021/acscatal.0c04525.

[35] Richard Tran, Janice Lan, Muhammed Shuaibi, Siddharth Goyal, Brandon M Wood, Abhishek Das, Javier Heras-Domingo, Adeesh Kolluru, Ammar Rizvi, Nima Shoghi, et al. The open catalyst 2022 (oc22) dataset and challenges for oxide electrocatalysis. arXiv preprint arXiv:2206.08917, 2022.

[36] Keqiang Yan, Yi Liu, Yuchao Lin, and Shuiwang Ji. Periodic graph transformers for crystal material property prediction. In The 36th Annual Conference on Neural Information Processing Systems, 2022.

[37] Jascha Sohl-Dickstein, Eric Weiss, Niru Maheswaranathan, and Surya Ganguli. Deep unsupervised learning using nonequilibrium thermodynamics. In International Conference on Machine Learning, pages 2256–2265. PMLR, 2015.

[38] Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising diffusion probabilistic models. Advances in Neural Information Processing Systems, 33:6840–6851, 2020.

[39] Robin Rombach, Andreas Blattmann, Dominik Lorenz, Patrick Esser, and Björn Ommer. High-resolution image synthesis with latent diffusion models, 2021.

[40] Aditya Ramesh, Prafulla Dhariwal, Alex Nichol, Casey Chu, and Mark Chen. Hierarchical text-conditional image generation with clip latents. arXiv preprint arXiv:2204.06125, 2022.

[41] Emiel Hoogeboom, Vıctor Garcia Satorras, Clément Vignac, and Max Welling. Equivariant diffusion for molecule generation in 3d. In International Conference on Machine Learning, pages 8867–8887. PMLR, 2022.

[42] Shitong Luo, Yufeng Su, Xingang Peng, Sheng Wang, Jian Peng, and Jianzhu Ma. Antigenspecific antibody design and optimization with diffusion-based generative models for protein structures. In Alice H. Oh, Alekh Agarwal, Danielle Belgrave, and Kyunghyun Cho, editors, Advances in Neural Information Processing Systems, 2022.

[43] Valentin De Bortoli, Emile Mathieu, Michael John Hutchinson, James Thornton, Yee Whye Teh, and Arnaud Doucet. Riemannian score-based generative modelling. In Alice H. Oh, Alekh Agarwal, Danielle Belgrave, and Kyunghyun Cho, editors, Advances in Neural Information Processing Systems, 2022.

[44] Chin-Wei Huang, Milad Aghajohari, Joey Bose, Prakash Panangaden, and Aaron Courville. Riemannian diffusion models. In Alice H. Oh, Alekh Agarwal, Danielle Belgrave, and Kyunghyun Cho, editors, Advances in Neural Information Processing Systems, 2022.

[45] Detlef WM Hofmann and Joannis Apostolakis. Crystal structure prediction by data mining. Journal ofMolecular Structure, 647(1-3):17–39, 2003.

[46] Ralf W Grosse-Kunstleve, Nicholas K Sauter, and Paul D Adams. Numerically stable algorithms for the computation of reduced unit cells. Acta Crystallographica Section A: Foundations of Crystallography, 60(1):1–6, 2004.

[47] Thomas N Kipf and Max Welling. Variational graph auto-encoders. arXiv preprint arXiv:1611.07308, 2016.

[48] Alexander Quinn Nichol and Prafulla Dhariwal. Improved denoising diffusion probabilistic models. In International Conference on Machine Learning, pages 8162–8171. PMLR, 2021.

[49] Yang Song and Stefano Ermon. Improved techniques for training score-based generative models. Advances in neural information processing systems, 33:12438–12448, 2020.

[50] Yang Song, Jascha Sohl-Dickstein, Diederik P Kingma, Abhishek Kumar, Stefano Ermon, and Ben Poole. Score-based generative modeling through stochastic differential equations. arXiv preprint arXiv:2011.13456, 2020.

[51] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, Łukasz Kaiser, and Illia Polosukhin. Attention is all you need. Advances in neural information processing systems, 30, 2017.

[52] Chi Chen, Weike Ye, Yunxing Zuo, Chen Zheng, and Shyue Ping Ong. Graph networks as a universal machine learning framework for molecules and crystals. Chemistry ofMaterials, 31 (9):3564–3572, 2019.

[53] Niklas WA Gebauer, Michael Gastegger, Stefaan SP Hessmann, Klaus-Robert Müller, and Kristof T Schütt. Inverse design of 3d molecular structures with conditional generative neural networks. Nature communications, 13(1):1–11, 2022.

[54] Ivano E Castelli, David D Landis, Kristian S Thygesen, Søren Dahl, Ib Chorkendorff, Thomas F Jaramillo, and Karsten W Jacobsen. New cubic perovskites for one-and two-photon water splitting using the computational materials repository. Energy & Environmental Science, 5(10): 9034–9043, 2012.

[55] Ivano E Castelli, Thomas Olsen, Soumendu Datta, David D Landis, Søren Dahl, Kristian S Thygesen, and Karsten W Jacobsen. Computational screening of perovskite metal oxides for optimal solar light capture. Energy & Environmental Science, 5(2):5814–5819, 2012.

[56] Chris J. Pickard. Airss data for carbon at 10gpa and the c+n+h+o system at 1gpa, 2020.

[57] Anubhav Jain, Shyue Ping Ong, Geoffroy Hautier, Wei Chen, William Davidson Richards, Stephen Dacek, Shreyas Cholia, Dan Gunter, David Skinner, Gerbrand Ceder, et al. Commentary: The materials project: A materials genome approach to accelerating materials innovation. APL materials, 1(1):011002, 2013.

[58] Shyue Ping Ong, William Davidson Richards, Anubhav Jain, Geoffroy Hautier, Michael Kocher, Shreyas Cholia, Dan Gunter, Vincent L Chevrier, Kristin A Persson, and Gerbrand Ceder. Python materials genomics (pymatgen): A robust, open-source python library for materials analysis. Computational Materials Science, 68:314–319, 2013.

[59] Colin W Glass, Artem R Oganov, and Nikolaus Hansen. Uspex—evolutionary crystal structure prediction. Computer physics communications, 175(11-12):713–720, 2006.

[60] Niklas Gebauer, Michael Gastegger, and Kristof Schütt. Symmetry-adapted generation of 3d point sets for the targeted discovery of molecules. In H. Wallach, H. Larochelle, A. Beygelzimer, F. d'Alché-Buc, E. Fox, and R. Garnett, editors, Advances in Neural Information Processing Systems 32, pages 7566–7578. Curran Associates, Inc., 2019.

[61] Gerhard Kurz, Igor Gilitschenski, and Uwe D Hanebeck. Efficient evaluation of the probability density function of a wrapped normal distribution. In 2014 Sensor Data Fusion: Trends, Solutions, Applications (SDF), pages 1–5. IEEE, 2014.

[62] James Bergstra, Daniel Yamins, and David Cox. Making a science of model search: Hyperparameter optimization in hundreds of dimensions for vision architectures. In International conference on machine learning, pages 115–123. PMLR, 2013.

[63] Johannes Gasteiger, Shankari Giri, Johannes T. Margraf, and Stephan Günnemann. Fast and uncertainty-aware directional message passing for non-equilibrium molecules. In Machine Learningfor Molecules Workshop, NeurIPS, 2020.

[64] Johannes Gasteiger, Florian Becker, and Stephan Günnemann. Gemnet: Universal directional graph neural networks for molecules. In Conference on Neural Information Processing Systems (NeurIPS), 2021.

[65] Nils ER Zimmermann and Anubhav Jain. Local structure order parameters and site fingerprints for quantification of coordination environment and crystal structure similarity. RSC advances, 10(10):6063–6081, 2020.

[66] Peter E Blöchl. Projector augmented-wave method. Physical review B, 50(24):17953, 1994.

[67] Georg Kresse and Jürgen Furthmüller. Efficiency of ab-initio total energy calculations for metals and semiconductors using a plane-wave basis set. Computational materials science, 6(1):15–50, 1996.

[68] John P Perdew, Kieron Burke, and Matthias Ernzerhof. Generalized gradient approximation made simple. Physical review letters, 77(18):3865, 1996.

[69] Emiel Hoogeboom, Didrik Nielsen, Priyank Jaini, Patrick Forré, and Max Welling. Argmax flows and multinomial diffusion: Learning categorical distributions. Advances in Neural Information Processing Systems, 34:12454–12465, 2021.

[70] Clement Vignac, Igor Krawczuk, Antoine Siraudin, Bohan Wang, Volkan Cevher, and Pascal Frossard. Digress: Discrete denoising diffusion for graph generation. In The Eleventh International Conference on Learning Representations, 2023.

[71] Daniel W Davies, Keith T Butler, Adam J Jackson, Jonathan M Skelton, Kazuki Morita, and Aron Walsh. Smact: Semiconducting materials by analogy and chemical theory. Journal of Open Source Software, 4(38):1361, 2019.

[72] Logan Ward, Ankit Agrawal, Alok Choudhary, and Christopher Wolverton. A general-purpose machine learning framework for predicting properties of inorganic materials. npj Computational Materials, 2(1):1–7, 2016.

[73] Min Zhao, Fan Bao, Chongxuan Li, and Jun Zhu. EGSDE: Unpaired image-to-image translation via energy-guided stochastic differential equations. In Alice H. Oh, Alekh Agarwal, Danielle Belgrave, and Kyunghyun Cho, editors, Advances in Neural Information Processing Systems, 2022.

[74] Fan Bao, Min Zhao, Zhongkai Hao, Peiyao Li, Chongxuan Li, and Jun Zhu. Equivariant energy-guided SDE for inverse molecular design. In The Eleventh International Conference on Learning Representations, 2023.

## Contents

1 Introduction 1
2 Related Works 2
3 Preliminaries 3
4 The Proposed Method: DiffCSP 3
4.1 Symmetries of Crystal Structure Distribution 3
4.2 Joint Equivariant Diffusion 4
4.3 The Architecture of the Denoising Model 6
5 Experiments 7
5.1 Stable Structure Prediction 7
5.2 Comparison with DFT-based Methods 8
5.3 Ablation Studies 8
5.4 Ab Initio Crystal Generation 9
6 Discussions 9
7 Acknowledgement 10
A Theoretical Analysis 17
A.1 Proof of Proposition 1 17
A.2 Proof of Proposition 2 18
A.3 Proof of Proposition 3 19
A.4 Discussion on Periodic Translation Invariance 20
B Implementation Details 21
B.1 Approximation of the Wrapped Normal Distribution 21
B.2 Adaptation of CDVAE 21
B.3 Algorithms for Training and Sampling 22
B.4 Hyper-parameters and Training Details 23
C Exploring the Effects of Sampling and Candidate Ranking 24
C.1 Impact of Sampling Numbers 24
C.2 Diversity 24
C.3 Ranking among Multiple Candidates 24
D Impact of Noise Schedulers 25
E Learning Curves of Different Variants 25
F Comparison with DFT-based Methods 25

F.1 Implementation Details 25  
F.2 Results 27  
G Extension to More General Tasks 27  
G.1 Overview 27  
G.2 Ab Initio Generation 27  
G.3 Property Optimization 29  
H Computational Cost for Inference 31  
I Error Bars 31  
J More Visualizations 31

## A Theoretical Analysis

## A.1 Proof of Proposition 1

We first introduce the following definition to describe the equivariance and invariance from the perspective of distributions.

Definition 4. We call a distribution $p ( x )$ is G-invariant iffor any transformation g in the group G, $p ( g \cdot x ) = p ( x )$ , and a conditional distribution $p ( x | c )$ is G-equivariant $i f p ( g \cdot x | g \cdot c ) = p ( x | c ) , \forall g \in$ G.

We then provide and prove the following lemma to capture the symmetry of the generation process.

Lemma 1 (Xu et al. [10]). Consider the generation Markov process $\begin{array} { r l } { p ( x _ { 0 } ) } & { { } = } \end{array}$ $\begin{array} { r l } { p ( x _ { T } ) \int p ( x _ { 0 : T - 1 } | x _ { t } ) d x _ { 1 : T } . } & { { } ~ I f } \end{array}$ the prior distribution $p ( x _ { T } )$ is G-invariant and the Markov transitions $p ( x _ { t - 1 } | x _ { t } ) , 0 < t \leq T$ are G-equivariant, the marginal distribution $p ( x _ { 0 } )$ is also G-invariant.

Proof. For any $g \in G$ , we have

$$
\begin{array}{l} p (g \cdot x _ {0}) = p (g \cdot x _ {T}) \int p (g \cdot x _ {0: T - 1} | g \cdot x _ {t}) d x _ {1: T} \\ \qquad = p (g \cdot x _ {T}) \int \prod_ {t = 1} ^ {T} p (g \cdot x _ {t - 1} | g \cdot x _ {t}) d x _ {1: T} \\ \qquad = p (x _ {T}) \int \prod_ {t = 1} ^ {T} p (g \cdot x _ {t - 1} | g \cdot x _ {t}) d x _ {1: T} \\ \qquad = p (x _ {T}) \int \prod_ {t = 1} ^ {T} p (x _ {t - 1} | x _ {t}) d x _ {1: T} \\ \qquad = p (x _ {T}) \int p (x _ {0: T - 1} | x _ {t}) d x _ {1: T} \\ \qquad = p (x _ {0}). \end{array}
$$

Hence, the marginal distribution $p ( x _ { 0 } )$ is G-invariant.

The proposition Proposition 1 is rewritten and proved as follows.

Proposition 1. The marginal distribution $p ( { \cal L } _ { 0 } )$ by $E q . \ ( 3 )$ is $O ( 3 )$ -invariant $i f \hat { \epsilon } _ { L } ( \mathcal { M } _ { t } , t )$ is O(3)- equivariant, namely $\hat { \epsilon } _ { L } ( Q L _ { t } , F _ { t } , A , t ) = Q \hat { \epsilon } _ { L } ( L _ { t } , F _ { t } , A , t ) , \forall Q ^ { \top } Q = I .$

Proof. Consider the transition probability in Eq. (3), we have

$$
p (\boldsymbol {L} _ {t - 1} | \boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}) = \mathcal {N} (\boldsymbol {L} _ {t - 1} | a _ {t} (\boldsymbol {L} _ {t} - b _ {t} \hat {\epsilon} _ {\boldsymbol {L}} (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}, t)), \sigma_ {t} ^ {2} \boldsymbol {I}),
$$

where $\begin{array} { r } { a _ { t } = \frac { 1 } { \sqrt { \alpha _ { t } } } , b _ { t } = \frac { \beta _ { t } } { \sqrt { 1 - \bar { \alpha } _ { t } } } , \sigma _ { t } ^ { 2 } = \beta _ { t } \cdot \frac { 1 - \bar { \alpha } _ { t - 1 } } { 1 - \bar { \alpha } _ { t } } } \end{array}$ for simplicity, and $\hat { \epsilon } _ { L } ( \mathcal { M } _ { t } , t )$ is completed as $\hat { \epsilon } _ { L } ( L _ { t } , F _ { t } , \dot { A , t } )$

As the denoising term $\hat { \epsilon } _ { L } ( L _ { t } , F _ { t } , A , t )$ is O(3)-equivariant, we have $\hat { \epsilon } _ { L } ( Q L _ { t } , F _ { t } , A , t ) =$ $Q \hat { \epsilon } _ { L } ( L _ { t } , F _ { t } , A , t )$ for any orthogonal transformation $\bar { \boldsymbol { Q } } \in \mathbb { R } ^ { 3 \times 3 } , \boldsymbol { Q } ^ { \top } \boldsymbol { Q } = \boldsymbol { I }$

For the variable ${ \pmb L } \sim \mathcal { N } ( \bar { \pmb L } , \sigma ^ { 2 } { \pmb I } )$ , we have $Q L \sim \mathcal { N } ( Q \bar { L } , Q ( \sigma ^ { 2 } I ) Q ^ { \top } ) = \mathcal { N } ( Q \bar { L } , \sigma ^ { 2 } I )$ . That is,

$$
\mathcal {N} (\boldsymbol {L} | \bar {\boldsymbol {L}}, \sigma^ {2} \boldsymbol {I}) = \mathcal {N} (\boldsymbol {Q L} | \boldsymbol {Q} \bar {\boldsymbol {L}}, \sigma^ {2} \boldsymbol {I}).\tag{11}
$$

For the transition probability $p ( L _ { t - 1 } | L _ { t } , F _ { t } , A )$ , we have

$$
\begin{array}{l} p (\boldsymbol {Q L} _ {t - 1} | \boldsymbol {Q L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}) = \mathcal {N} (\boldsymbol {Q L} _ {t - 1} | a _ {t} (\boldsymbol {Q L} _ {t} - b _ {t} \hat {\epsilon} _ {\boldsymbol {L}} (\boldsymbol {Q L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}, t)), \sigma_ {t} ^ {2} \boldsymbol {I}) \\ \qquad = \mathcal {N} (\boldsymbol {Q L} _ {t - 1} | a _ {t} (\boldsymbol {Q L} _ {t} - b _ {t} \boldsymbol {Q} \hat {\epsilon} _ {\boldsymbol {L}} (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}, t)), \sigma_ {t} ^ {2} \boldsymbol {I}) \\ \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \text {(O(3) - equivariant \hat {\epsilon} _{L})} \\ \qquad = \mathcal {N} (\boldsymbol {Q L} _ {t - 1} | \boldsymbol {Q} \Big (a _ {t} (\boldsymbol {L} _ {t} - b _ {t} \hat {\epsilon} _ {\boldsymbol {L}} (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}, t)) \Big), \sigma_ {t} ^ {2} \boldsymbol {I}) \\ \qquad = \mathcal {N} (\boldsymbol {L} _ {t - 1} | a _ {t} (\boldsymbol {L} _ {t} - b _ {t} \hat {\epsilon} _ {\boldsymbol {L}} (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}, t)), \sigma_ {t} ^ {2} \boldsymbol {I}) \\ \qquad = p (\boldsymbol {L} _ {t - 1} | \boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}). \end{array}
$$

As the transition is $O ( 3 )$ -equivariant and the prior distribution $\mathcal { N } ( 0 , \pmb { I } )$ is $O ( 3 )$ -invariant, we prove that the the marginal distribution $p ( { \cal L } _ { 0 } )$ is $O ( \bar { 3 } )$ -invariant based on lemma 1. □

## A.2 Proof of Proposition 2

Let $\mathcal { N } _ { w } ( \mu , \sigma ^ { 2 } I )$ denote the wrapped normal distribution with mean $\mu ,$ , variance $\sigma ^ { 2 }$ and period 1. We first provide the following lemma.

Lemma 3. Ifthe denoising term $\hat { \epsilon } _ { F } ( { \cal L } _ { t } , { \cal F } _ { t } , A , t )$ is periodic translation invariant, and the transition probabilty can be formulated as $p \dot { ( } F _ { t - 1 } | L _ { t } , \dot { F _ { t } } , \bar { A } ) = \mathcal { N } _ { w } ( F _ { t - 1 } | F _ { t } + u _ { t } \hat { \epsilon } _ { F } ( L _ { t } , F _ { t } , A , t ) , v _ { t } ^ { 2 } I )$ where $u _ { t } , v _ { t }$ arefunctions oft, the transition is periodic translation equivariant.

Proof. As the denoising term $\hat { \epsilon } _ { F } ( { \cal L } _ { t } , { \cal F } _ { t } , A , t )$ is periodic translation invariant (for short PTI), we have $\hat { \epsilon } _ { F } ( L _ { t } , w ( F _ { t } + t \mathbf { 1 } ^ { \top } ) , A , t ) = \hat { \epsilon } _ { F } ( L _ { t } , F _ { t } , A , t )$ , for any translation $\pm \in \mathbb { R } ^ { 3 }$

For the wrapping function $w ( \cdot )$ , we have

$$
w (a + b) = w (w (a) + b), \forall a, b \in \mathbb {R}.\tag{12}
$$

For wrapped normal distribution $\mathcal { N } _ { w } ( \mu , \sigma ^ { 2 } )$ with mean $\mu ,$ variance $\sigma ^ { 2 }$ and period 1, and for any $\boldsymbol { k } ^ { \prime } , \boldsymbol { k } ^ { \prime \prime } \in \bar { \mathbb { Z } }$ , we have

$$
\begin{array}{l} \mathcal {N} _ {w} (x + k ^ {\prime} | \mu + k ^ {\prime \prime}, \sigma^ {2}) = \frac {1}{\sqrt {2 \pi} \sigma} \sum_ {k = - \infty} ^ {\infty} \exp \Big (- \frac {(x + k ^ {\prime} - (\mu + k ^ {\prime \prime}) - k) ^ {2}}{2 \sigma^ {2}} \Big) \\ = \frac {1}{\sqrt {2 \pi} \sigma} \sum_ {m = - \infty} ^ {\infty} \exp \Big (- \frac {(x - \mu - m) ^ {2}}{2 \sigma^ {2}} \Big) \qquad (m = k - k ^ {\prime} + k ^ {\prime \prime}) \\ = \mathcal {N} _ {w} (x | \mu , \sigma^ {2}) \end{array}
$$

Let $k ^ { \prime } = 0 , k ^ { \prime \prime } = w ( \mu ) - \mu$ , we directly have

$$
\mathcal {N} _ {w} (x | w (\mu), \sigma^ {2}) = \mathcal {N} _ {w} (x | \mu , \sigma^ {2}).\tag{13}
$$

For any $t \in \mathbb { R }$ , we have

$$
\begin{array}{r l} & {\mathcal {N} _ {w} (x + t | \mu + t, \sigma^ {2}) = \frac {1}{\sqrt {2 \pi} \sigma} \sum_ {k = - \infty} ^ {\infty} \exp \Big (- \frac {(x + t - (\mu + t) - k) ^ {2}}{2 \sigma^ {2}} \Big)} \\ & {\qquad = \frac {1}{\sqrt {2 \pi} \sigma} \sum_ {k = - \infty} ^ {\infty} \exp \Big (- \frac {(x - \mu - k) ^ {2}}{2 \sigma^ {2}} \Big)} \\ & {\qquad = \mathcal {N} _ {w} (x | \mu , \sigma^ {2}).} \end{array}
$$

Let $k ^ { \prime } = w ( x + t ) - ( x + t ) , k ^ { \prime \prime } = w ( \mu + t ) - ( \mu + t )$ , we have

$$
\mathcal {N} _ {w} (w (x + t) | w (\mu + t), \sigma^ {2}) = \mathcal {N} _ {w} (x + t | \mu + t, \sigma^ {2}) = \mathcal {N} _ {w} (x | \mu , \sigma^ {2}).\tag{14}
$$

For the transition probability $p ( F _ { t - 1 } | L _ { t } , F _ { t } , A )$ , we have

$$
p (w (\boldsymbol {F} _ {t - 1} + \boldsymbol {t}) | \boldsymbol {L} _ {t}, w (\boldsymbol {F} _ {t} + \boldsymbol {t 1} ^ {\top}), \boldsymbol {A})
$$

$$
= \mathcal {N} _ {w} (w (\boldsymbol {F} _ {t - 1} + \boldsymbol {t 1} ^ {\top}) | w (\boldsymbol {F} _ {t} + \boldsymbol {t 1} ^ {\top}) + u _ {t} \hat {\epsilon} _ {\boldsymbol {F}} (\boldsymbol {L} _ {t}, w (\boldsymbol {F} _ {t} + \boldsymbol {t 1} ^ {\top}), \boldsymbol {A}, t), v _ {t} ^ {2} \boldsymbol {I})
$$

$$
= \mathcal {N} _ {w} (w (\pmb {F} _ {t - 1} + \pmb {t 1} ^ {\top}) | w (\pmb {F} _ {t} + \pmb {t 1} ^ {\top}) + u _ {t} \hat {\epsilon} _ {\pmb {F}} (\pmb {L} _ {t}, \pmb {F} _ {t}, \pmb {A}, t), v _ {t} ^ {2} \pmb {I})\tag{\((\mathrm{PTI}\hat{\epsilon}_{F})\}
$$

$$
= \mathcal {N} _ {w} (w (\pmb {F} _ {t - 1} + \pmb {t 1} ^ {\top}) | w \Big (w (\pmb {F} _ {t} + \pmb {t 1} ^ {\top}) + u _ {t} \hat {\epsilon} _ {\pmb {F}} (\pmb {L} _ {t}, \pmb {F} _ {t}, \pmb {A}, t) \Big), v _ {t} ^ {2} \pmb {I})\tag{Eq. (13)}
$$

$$
= \mathcal {N} _ {w} (w (\boldsymbol {F} _ {t - 1} + \boldsymbol {t 1} ^ {\top}) | w \Big (\boldsymbol {F} _ {t} + u _ {t} \hat {\epsilon} _ {\boldsymbol {F}} (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}, t) + \boldsymbol {t} \Big), v _ {t} ^ {2} \boldsymbol {I})\tag{Eq. (12)}
$$

$$
= \mathcal {N} _ {w} (\boldsymbol {F} _ {t - 1} | \boldsymbol {F} _ {t} + u _ {t} \hat {\epsilon} _ {\boldsymbol {F}} (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}, t), v _ {t} ^ {2} \boldsymbol {I})
$$

$$
= p \left(\boldsymbol {F} _ {t - 1} \mid \boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}\right).\tag{Eq. (14)}
$$

The transition probability of the fractional coordinates during the Predictor-Corrector sampling can be formulated as

$$
p (\boldsymbol {F} _ {t - 1} | \boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}) = p _ {P} (\boldsymbol {F} _ {t - \frac {1}{2}} | \boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}) p _ {C} (\boldsymbol {F} _ {t - 1} | \boldsymbol {L} _ {t - 1}, \boldsymbol {F} _ {t - \frac {1}{2}}, \boldsymbol {A}),
$$

$$
p _ {P} (\boldsymbol {F} _ {t - \frac {1}{2}} | \boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}) = \mathcal {N} _ {w} (\boldsymbol {F} _ {t - \frac {1}{2}} | \boldsymbol {F} _ {t} + (\sigma_ {t} ^ {2} - \sigma_ {t - 1} ^ {2}) \hat {\epsilon} _ {\boldsymbol {F}} (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A}, t), \frac {\sigma_ {t - 1} ^ {2} (\sigma_ {t} ^ {2} - \sigma_ {t - 1} ^ {2})}{\sigma_ {t} ^ {2}} \boldsymbol {I}),
$$

$$
p _ {C} (\boldsymbol {F} _ {t - 1} | \boldsymbol {L} _ {t - 1}, \boldsymbol {F} _ {t - \frac {1}{2}}, \boldsymbol {A}) = \mathcal {N} _ {w} (\boldsymbol {F} _ {t - \frac {1}{2}} | \boldsymbol {F} _ {t} + \gamma \frac {\sigma_ {t - 1}}{\sigma_ {1}} \hat {\epsilon} _ {\boldsymbol {F}} (\boldsymbol {L} _ {t - 1}, \boldsymbol {F} _ {t - \frac {1}{2}}, \boldsymbol {A}, t - 1), 2 \gamma \frac {\sigma_ {t - 1}}{\sigma_ {1}} \boldsymbol {I}),
$$

where $p _ { P } , p _ { C }$ are the transitions of the predictor and corrector. According to lemma 3, both of the transitions are periodic translation equivariant. Therefore, the transition $p ( F _ { t - 1 } | L _ { t } , F _ { t } , A )$ is periodic translation equivariant. As the prior distribution $\mathcal { U } ( 0 , 1 )$ is periodic translation invariant, we finally prove that the marginal distribution $p ( \pmb { F } _ { 0 } )$ is periodic translation invariant based on lemma 1.

## A.3 Proof of Proposition 3

We rewrite proposition 3 as follows.

Proposition 3. The score $\hat { \epsilon } _ { L }$ by Eq. (9) is O(3)-equivariant, and the score ϵˆ<sub>F</sub> from Eq. (10) is periodic translation invariant. Hence, the generated distribution by DiffCSP is periodic E(3) invariant.

Proof. We first prove the orthogonal invariance of the inner product term $\pmb { L } ^ { \top } \pmb { L }$ . For any orthogonal transformation $\mathbf { \bar { Q } } \in \mathbb { R } ^ { 3 \times 3 } , Q ^ { \top } \mathbf { \bar { Q } } = I$ , we have

$$
\left(\boldsymbol {Q} \boldsymbol {L}\right) ^ {\top} (\boldsymbol {Q} \boldsymbol {L}) = \boldsymbol {L} ^ {\top} \boldsymbol {Q} ^ {\top} \boldsymbol {Q} \boldsymbol {L} = \boldsymbol {L} ^ {\top} \boldsymbol {I} \boldsymbol {L} = \boldsymbol {L} ^ {\top} \boldsymbol {L}.
$$

For the Fourier Transformation, consider k is even, we have

$$
\begin{array}{l} \psi_ {\mathrm{FT}} (w (\boldsymbol {f} _ {j} + \boldsymbol {t}) - w (\boldsymbol {f} _ {i} + \boldsymbol {t})) [ c, k ] \\ = \sin \Big (2 \pi m \big (w (f _ {j, c} + t _ {c}) - w (f _ {i, c} + t _ {c}) \big) \Big) \\ = \sin \Bigg (2 \pi m (f _ {j, c} - f _ {i, c}) - 2 \pi m \Big ((f _ {j, c} - f _ {i, c}) - (w (f _ {j, c} + t _ {c}) - w (f _ {i, c} + t _ {c})) \Big) \Bigg) \\ = \sin (2 \pi m (f _ {j, c} - f _ {i, c})) \\ = \psi_ {\mathrm{FT}} (\boldsymbol {f} _ {j} - \boldsymbol {f} _ {i}) [ c, k ]. \end{array}
$$

Similar results can be acquired as k is odd. Therefore, we have ψ $\cdot ( w ( f _ { j } + t ) - w ( f _ { i } + t ) ) = \psi _ { \mathrm { F T } } ( f _ { j } -$ $\pmb { f } _ { i } ) , \forall t \in \mathbb { R } ^ { 3 } , i . e .$ , the Fourier Transformation ψ is periodic translation invariant. According to the above, the message passing layers defined in Eq. (6)- (8) is periodic E(3) invariant. Hence, we can directly prove that the coordinate denoising term $\hat { \epsilon } _ { F }$ is periodic translation invariant. Let $\begin{array} { r } { \hat { \epsilon } _ { l } ( L , F , A , t ) = \varphi _ { L } \big ( \frac { 1 } { N } \sum _ { i = 1 } ^ { N } \pmb { h } _ { i } ^ { ( S ) } \big ) } \end{array}$ . For the lattice denoising term $\hat { \epsilon } _ { L } = L \hat { \epsilon } _ { l }$ , we have

$$
\begin{array}{r l} & {\hat {\epsilon} _ {L} (Q L, F, A, t) = Q L \hat {\epsilon} _ {l} (Q L, F, A, t)} \\ & {\qquad = Q L \hat {\epsilon} _ {l} (L, F, A, t)} \\ & {\qquad = Q \hat {\epsilon} _ {L} (L, F, A, t), \forall Q \in \mathbb {R} ^ {3 \times 3}, Q ^ {\top} Q = I.} \end{array}
$$

![](images/e1ce0a005bd446283f0313697945bbcd399557be2075797cc0e050809d0946e2.jpg)  
Figure 4: An example of periodic translation invariance. From the view of a unit cell, the atoms translated across the right boundary will be brought back to the left side.

Above all, $\scriptstyle \hat { \epsilon } _ { L }$ is ${ \mathrm { O } } ( 3 )$ -equivariant, and $\hat { \epsilon } _ { F }$ is periodic translation invariant. According to proposition 1 and 2, the generated distribution by DiffCSP in Algorithm 2 is periodic E(3) invariant. □

## A.4 Discussion on Periodic Translation Invariance

In Definition 3, we define the periodic translation invariance as a combination of translation invariance and periodicity. To see this, we illustrate an additional example in Figure 4. From a global view, when we translate all atom coordinates from left to right, the crystal structure remains unchanged, which indicates translation invariance. At the same time, from the view of a unit cell, the atom translated across the right boundary will be brought back to the left side owing to periodicity. Therefore, for convenience, we define the joint effect of translation invariance and periodicity as periodic translation invariance.

Previous works [36] have shown that shifting the periodic boundaries will not change the crystal structure. In this section, we further show that such periodic boundary shifting is equivalent to the periodic translation defined in Definition 3.

Consider two origin points $p _ { 1 } , p _ { 2 } \in \mathbb { R } ^ { 3 \times 1 }$ and the lattice matrix $\scriptstyle { L , }$ the constructed unit cells by ${ \mathbf { \mathit { p } } } _ { 1 } , { \mathbf { \mathit { p } } } _ { 2 }$ can be represented as $\mathcal { M } _ { 1 } = ( A _ { 1 } , F _ { 1 } , L )$ and $\mathcal { M } _ { 2 } = ( A _ { 2 } , F _ { 2 } , L )$ , where $F _ { 1 } , F _ { 2 } \in \mathbb { R } ^ { 3 \times \check { N } }$ are fractional coordinates and

$$
\left\{\left(\boldsymbol {a} _ {1, i} ^ {\prime}, \boldsymbol {x} _ {1, i} ^ {\prime}\right) \mid \boldsymbol {a} _ {1, i} ^ {\prime} = \boldsymbol {a} _ {1, i}, \boldsymbol {x} _ {1, i} ^ {\prime} = \boldsymbol {p} _ {1} + \boldsymbol {L f} _ {1, i} + \boldsymbol {L k}, \forall \boldsymbol {k} \in \mathbb {Z} ^ {3 \times 1} \right\}\tag{15}
$$

$$
= \left\{\left(\boldsymbol {a} _ {1, j} ^ {\prime}, \boldsymbol {x} _ {1, j} ^ {\prime}\right) \mid \boldsymbol {a} _ {1, j} ^ {\prime} = \boldsymbol {a} _ {1, j}, \boldsymbol {x} _ {2, j} ^ {\prime} = \boldsymbol {p} _ {2} + \boldsymbol {L f} _ {2, j} + \boldsymbol {L k}, \forall \boldsymbol {k} \in \mathbb {Z} ^ {3 \times 1} \right\},\tag{16}
$$

which means that the unit cells formed by different origin points actually represent the same infinite crystal structures [36]. We further construct a bijection $\tau \colon \mathcal { M } _ { 1 } \to \mathcal { M } _ { 2 }$ mapping each atom in $\mathcal { M } _ { 1 }$ to the corresponding atom in unit cell $\mathcal { M } _ { 2 }$ . For the pair $( a _ { 1 , i } , f _ { 1 , i } ) \in \mathcal { M } _ { 1 } , \bar { ( } a _ { 2 , j } , f _ { 2 , j } ) \in \mathcal { M } _ { 2 }$ , we have $\mathcal { T } ( a _ { 1 , i } , f _ { 1 , i } ) = ( a _ { 2 , j } , f _ { 2 , j } )$ iff $\exists k _ { i } \in \mathbb { Z } ^ { 3 \times 1 }$ , s.t.

$$
\left\{ \begin{array}{l} \boldsymbol {a} _ {1, i} = \boldsymbol {a} _ {2, j}, \\ \boldsymbol {p} _ {1} + \boldsymbol {L} \boldsymbol {f} _ {1, i} + \boldsymbol {L} \boldsymbol {k} _ {i} = \boldsymbol {p} _ {2} + \boldsymbol {L} \boldsymbol {f} _ {2, j}. \end{array} \right.
$$

After proper transformation, we have

$$
\boldsymbol {f} _ {2, j} = \boldsymbol {f} _ {1, i} + \boldsymbol {L} ^ {- 1} (\boldsymbol {p} _ {1} - \boldsymbol {p} _ {2}) + \boldsymbol {k} _ {i}.\tag{17}
$$

As $\mathbf { \Delta } f _ { 1 , i } , f _ { 2 , i } \in [ 0 , 1 ) ^ { 3 \times 1 }$ , we have

$$
\left\{ \begin{array}{l} \boldsymbol {k} _ {i} = - \lfloor \boldsymbol {f} _ {1, i} + \boldsymbol {L} ^ {- 1} (\boldsymbol {p} _ {1} - \boldsymbol {p} _ {2}) \rfloor , \\ \boldsymbol {f} _ {2, j} = w \Big (\boldsymbol {f} _ {1, i} + \boldsymbol {L} ^ {- 1} (\boldsymbol {p} _ {1} - \boldsymbol {p} _ {2}) \Big), \end{array} \right.
$$

which means shifting the periodic boundaries by changing the origin point $\pmb { p } _ { 1 }$ into $\mathbf { \mathit { p } } _ { 2 }$ is equivalent to a periodic translation $\pmb { F } _ { 2 } = w \Big ( \pmb { F } _ { 1 } + \pmb { L } ^ { - 1 } ( \pmb { p } _ { 1 } - \pmb { p } _ { 2 } ) \pmb { 1 } ^ { \top } \Big )$

## B Implementation Details

## B.1 Approximation of the Wrapped Normal Distribution

The Probability Density Function (PDF) of the wrapped normal distribution $\mathcal { N } _ { w } ( 0 , \sigma _ { t } ^ { 2 } )$ is

$$
\mathcal {N} _ {w} (x | 0, \sigma_ {t} ^ {2}) = \frac {1}{\sqrt {2 \pi} \sigma_ {t}} \sum_ {k = - \infty} ^ {\infty} \exp \Big (- \frac {(x - k) ^ {2}}{2 \sigma_ {t} ^ {2}} \Big),
$$

where $x \in [ 0 , 1 )$ ). Because the above series is convergent, it is reasonable to approximate the infinite summation to a finite truncated summation [61] as

$$
f _ {w, n} (x; 0, \sigma_ {t} ^ {2}) = \frac {1}{\sqrt {2 \pi} \sigma_ {t}} \sum_ {k = - n} ^ {n} \exp \Big (- \frac {(x - k) ^ {2}}{2 \sigma_ {t} ^ {2}} \Big).
$$

And the logarithmic gradient of f can be formulated as

$$
\begin{array}{r l} & {\nabla_ {x} \log f _ {w, n} (x; 0, \sigma_ {t} ^ {2}) = \nabla_ {x} \log \left(\frac {1}{\sqrt {2 \pi} \sigma_ {t}} \sum_ {k = - n} ^ {n} \exp \left(- \frac {(x - k) ^ {2}}{2 \sigma_ {t} ^ {2}}\right)\right)} \\ & {\qquad = \nabla_ {x} \log \left(\sum_ {k = - n} ^ {n} \exp \left(- \frac {(x - k) ^ {2}}{2 \sigma_ {t} ^ {2}}\right)\right)} \\ & {\qquad = \frac {\sum_ {k = - n} ^ {n} (k - x) \exp \left(- \frac {(x - k) ^ {2}}{2 \sigma_ {t} ^ {2}}\right)}{\sigma_ {t} ^ {2} \sum_ {k = - n} ^ {n} \exp \left(- \frac {(x - k) ^ {2}}{2 \sigma_ {t} ^ {2}}\right)}} \end{array}
$$

To estimate $\lambda _ { t } = \mathbb { E } _ { x \sim \mathcal { N } _ { w } ( 0 , \sigma _ { t } ^ { 2 } ) } ^ { - 1 } \big [ \| \nabla _ { x } \log \mathcal { N } _ { w } ( x | 0 , \sigma _ { t } ^ { 2 } ) \| _ { 2 } ^ { 2 } \big ]$ , we first sample m points from $\mathcal { N } _ { w } ( 0 , \sigma _ { t } ^ { 2 } )$ and the expectation is approximated as

$$
\begin{array}{r l}&{\tilde {\lambda} _ {t} = \left[ \frac {1}{m} \sum_ {i = 1} ^ {m} \| \nabla_ {x} \log f _ {w, n} (x _ {i}; 0, \sigma_ {t} ^ {2}) \| _ {2} ^ {2} \right] ^ {- 1}}\\&{\qquad = \left[ \right. \frac {1}{m} \sum_ {i = 1} ^ {m} \left\| \right. \frac {\sum_ {k = - n} ^ {n} (k - x _ {i}) \exp \left(- \frac {(x _ {i} - k) ^ {2}}{2 \sigma_ {t} ^ {2}}\right)}{\sigma_ {t} ^ {2} \sum_ {k = - n} ^ {n} \exp \left(- \frac {(x _ {i} - k) ^ {2}}{2 \sigma_ {t} ^ {2}}\right)} \| _ {2} ^ {2} \left. \right] ^ {- 1}.}\end{array}
$$

For implementation, we select $n = 1 0$ and $m = 1 0 0 0 0$

## B.2 Adaptation of CDVAE

As illustrated in Figure 5, the original CDVAE [9] mainly consists of three parts: (1) a 3D encoder to encode the structure into the latent variable z<sub>3D</sub>, (2) a property predictor to predict the lattice L, the number of nodes in the unit cell N, and the proportion of each element in the composition $c , ( 3 ) { \mathrm { a } } 3 { \mathrm { D } }$ decoder to generate the structure from $z _ { 3 D } , { \cal L } , { \cal N } ,$ c via the Score Matching with Langevin Dynamics (SMLD, Song and Ermon [49]) method. The training objective is composed of the loss functions on the three parts, i.e. the KL divergence between the encoded distribution and the standard normal distribution $\mathcal { L } _ { K L }$ , the aggregated prediction loss $\mathcal { L } _ { A G G }$ and the denoising loss on the decoder $\mathcal { L } _ { D E C }$ Formally, we have

$$
\mathcal {L} _ {O R I} = \mathcal {L} _ {A G G} + \mathcal {L} _ {D E C} + \beta D _ {K L} \left(\mathcal {N} \left(\mu_ {3 D}, \sigma_ {3 D} ^ {2} \boldsymbol {I}\right) \| \mathcal {N} (0, \boldsymbol {I})\right).
$$

We formulate $\mathcal { L } _ { K L } = \beta D _ { K L } ( \mathcal { N } ( \mu _ { 3 D } , \sigma _ { 3 D } ^ { 2 } I ) | | \mathcal { N } ( 0 , I ) )$ for better comparison with the adapted method. β is the hyper-parameter to balance the scale of the KL divergence and other loss functions.

To adapt the CDVAE framework to the CSP task, we apply two main changes. Firstly, for the encoder side, to take the composition as the condition, we apply an additional 1D prior encoder to encode the composition set into a latent distribution $\mathcal { N } ( \mu _ { 1 D } , \bar { \sigma } _ { 1 D } ^ { 2 } \bar { I } )$ and minimize the KL divergence between the 3D and 1D distribution. The training objective is modified into

$$
\mathcal {L} _ {A D A} = \mathcal {L} _ {A G G} + \mathcal {L} _ {D E C} + \beta D _ {K L} \Big (\mathcal {N} (\mu_ {3 D}, \sigma_ {3 D} ^ {2} \boldsymbol {I}) \| \mathcal {N} (\mu_ {1 D}, \sigma_ {1 D} ^ {2} \boldsymbol {I}) \Big).
$$

![](images/6df08353611482f1bb7581eb640f0adc4ba1cab26fc1f8770309df47c05f834d.jpg)  
Figure 5: Overview of the original (a,b) and adapted $^ { ( \mathrm { c } , \mathrm { d } ) }$ CDVAE. The key adaptations lie in two points. (1) We introduce an additional 1D prior encoder to fit the latent distribution of the given composition. (2) We initialize the generation procedure of the 3D decoder with the ground truth composition and keep the atom types unchanged to ensure the generated structure conforms to the given composition.

During the inference procedure, as the composition is given, the latent variable $z _ { 1 D }$ is sampled from $\mathcal { N } ( \mu _ { 1 D } , \sigma _ { 1 D } ^ { 2 } I )$ . For implementation, we apply a Transformer [51] without positional encoding as the 1D encoder to ensure the permutation invariance. Secondly, for the generation procedure, we apply the ground truth composition for initialization and keep the atom types unchanged during the Langevin dynamics to ensure the generated structure conforms to the given composition.

## B.3 Algorithms for Training and Sampling

Algorithm 1 summarizes the forward diffusion process as well as the training of the denoising model ϕ, while Algorithm 2 illustrates the backward sampling process. They can maintain the symmetries if ϕ is delicately constructed. Notably, We apply the predictor-corrector sampler [50] to sample $F _ { 0 }$ . In Algorithm 2, Line 7 refers to the predictor while Lines 9-10 correspond to the corrector.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 Training Procedure of DiffCSP
1: Input: lattice matrix  $L_{0}$ , atom types A, fractional coordinates  $F_{0}$ , denoising model  $\phi$ , and the number of sampling steps T.
2: Sample  $\epsilon_{L} \sim \mathcal{N}(0, I), \epsilon_{F} \sim \mathcal{N}(0, I)$  and  $t \sim \mathcal{U}(1, T)$ .
3:  $L_{t} \leftarrow \sqrt{\bar{\alpha}_{t}} L_{0} + \sqrt{1 - \bar{\alpha}_{t}} \epsilon_{L}$ 
4:  $F_{t} \leftarrow w(F_{0} + \sigma_{t} \epsilon_{F})$ 
5:  $\hat{\epsilon}_{L}, \hat{\epsilon}_{F} \leftarrow \phi(L_{t}, F_{t}, A, t)$ 
6:  $L_{L} \leftarrow \|e_{L} - \hat{e}_{L}\|_{2}^{2}$ 
7:  $L_{F} \leftarrow \lambda_{t} \| \nabla_{F_{t}} \log q(F_{t} | F_{0}) - \hat{e}_{F} \|_{2}^{2}$ 
8: Minimize  $L_{L} + L_{F}$
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 Sampling Procedure of DiffCSP
1: Input: atom types A, denoising model  $\phi$ , number of sampling steps T, step size of Langevin dynamics  $\gamma$ .
2: Sample  $L_{T} \sim \mathcal{N}(0, I), F_{T} \sim \mathcal{U}(0, 1)$ .
3: for  $t \leftarrow T, \cdots, 1$  do
4:    Sample  $\epsilon_{L}, \epsilon_{F}, \epsilon_{F}^{\prime} \sim \mathcal{N}(0, I)$ 
5:    $\hat{\epsilon}_{L}, \hat{\epsilon}_{F} \leftarrow \phi(L_{t}, F_{t}, A, t)$ .
6:    $L_{t-1} \leftarrow \frac{1}{\sqrt{\alpha_{t}}} (L_{t} - \frac{\beta_{t}}{\sqrt{1-\bar{\alpha}_{t}}} \hat{\epsilon}_{L}) + \sqrt{\beta_{t} \cdot \frac{1-\bar{\alpha}_{t-1}}{1-\bar{\alpha}_{t}}} \epsilon_{L}.$ 
7:    $F_{t-\frac{1}{2}} \leftarrow w(F_t + (\sigma_t^2 - \sigma_{t-1}^2) \hat{\epsilon}_F + \frac{\sigma_{t-1} \sqrt{\sigma_t^2 - \sigma_{t-1}^2}}{\sigma_t} \epsilon_F)$ 
8:    $_-, \hat{\epsilon}_{F} \leftarrow \phi(L_{t-1}, F_{t-\frac{1}{2}}, A, t-1).$ 
9:    $d_t \leftarrow \gamma \sigma_{t-1}^2 / \sigma_1^2$ 
10:    $F_{t-1} \leftarrow w(F_{t-\frac{1}{2}} + d_t \hat{\epsilon}_F + \sqrt{2d_t} \epsilon_F')$ .
11: end for
12: Return  $L_{0}, F_{0}$ .
</div>

## B.4 Hyper-parameters and Training Details

We acquire the origin datasets from $\mathrm { C D V A E } \left[ 9 \right] ^ { 4 }$ and $\mathrm { M P T S } { - } 5 2 [ 5 7 ] ^ { 5 }$ . We utilize the codebases from GN-OA [21]<sup>6</sup>, cG-SchNet [53]<sup>7</sup> and CDVAE $[ 9 ] ^ { 8 }$ for baseline implementations.

For the optimization methods, we apply the MEGNet [52] with 3 layers, 32 hidden states as property predictor. The model is trained for 1000 epochs with an Adam optimizer with learning rate $1 \times \mathrm { { 1 0 ^ { - 3 } } }$ As for the optimization algorithms, we apply RS, PSO, and BO according to Cheng et al. [21]. For RS and BO, We employ random search and TPE-based BO as implemented in Hyperopt [62]<sup>9</sup>. Specifically, we choose observation quantile γ as 0.25 and the number of initial random points as 200 for BO. For PSO, we used scikit-opt<sup>10</sup> and choose the momentum parameter ω as 0.8, the cognitive as 0.5, the social parameters as 0.5 and the size of population as 20.

For P-cG-SchNet, we apply the SchNet [29] with 9 layers, 128 hidden states as the backbone model. The model is trained for 500 epochs on each dataset with an Adam optimizer with initial learning rate $1 \times 1 0 ^ { - 4 }$ and a Plateau scheduler with a decaying factor 0.5 and a patience of 10 epochs. We select the element proportion and the number of atoms in a unit cell as conditions for the CSP task. For CDVAE, we apply the DimeNet++ [63] with 4 layers, 256 hidden states as the encoder and the GemNet-T [64] with 3 layers, 128 hidden states as the decoder. We further apply a Transformer [51] model with 2 layers, 128 hidden states as the additional prior encoder as proposed in Appendix B.2. The model is trained for 3500, 4000, 1000, 1000 epochs for Perov-5, Carbon-24, MP-20 and MPTS-52 respectively with an Adam optimizer with initial learning rate $1 \times 1 0 ^ { - 3 }$ and a Plateau scheduler with a decaying factor 0.6 and a patience of 30 epochs. For our DiffCSP, we utilize the setting of 4 layer, 256 hidden states for Perov-5 and 6 layer, 512 hidden states for other datasets. The dimension of the Fourier embedding is set to $k = 2 5 6$ . We apply the cosine scheduler with $s = 0 . 0 0 8$ to control the variance of the DDPM process on $\mathbf { } _ { L _ { t } } .$ , and an exponential scheduler with $\sigma _ { 1 } = 0 . 0 0 5 , \sigma _ { T } = 0 . 5$ to control the noise scale of the score matching process on $\mathbf { } F _ { t }$ . The diffusion step is set to $T = 1 0 0 0 .$ . Our model is trained for 3500, 4000, 1000, 1000 epochs for Perov-5, Carbon-24, MP-20 and MPTS-52 with the same optimizer and learning rate scheduler as CDVAE. For the step size γ in Langevin dynamics for the structure prediction task, we apply $\gamma = 5 \times 1 0 ^ { - 7 }$ for Perov-5, $\mathrm { i ^ { \bar { \times } } 1 0 ^ { - \bar { 5 } } }$ for MP-20 and MPTS-52, and for Carbon-24, we apply $\gamma = 5 \times 1 0 ^ { - 6 }$ to predict one sample and $\gamma = 5 \times 1 0 ^ { - 7 }$ for multiple samples. For the ab initio generation and optimization task on Perov-5, Carbon-24 and MP-20, we apply $\gamma = 1 \times 1 0 ^ { - 6 } , 1 \times 1 \mathbf { \breve { 0 } } ^ { - 5 } , 5 \times 1 0 ^ { - 6 }$ , respectively. All models are trained on GeForce RTX 3090 GPU.

## C Exploring the Effects of Sampling and Candidate Ranking

## C.1 Impact of Sampling Numbers

Figure 6 illustrates the impact of sampling numbers on the match rate. The match rate of all methods increases when sampling more candidates, and DiffCSP outperforms the baselines methods under the arbitrary number of samples.

![](images/51ac1499e23669c289f01909443d569a652bbdf0a48e7f42d398397d47257a2e.jpg)

![](images/8591249478748d440fccd91c03e7cdb34f2e94be42061b4d61cdd0b6beda13c4.jpg)

![](images/b6b27a246d6039f78893fa15e40467f34489d0f68dc90180a6131229ab69f1a4.jpg)

![](images/e03b5f57668c095516b498a969b60a85cddb86dbbe0a1d22fb0bf1619a8e646f.jpg)  
Figure 6: Comparison on different number of samples.

## C.2 Diversity

We further evaluate the diversity by yielding the CrystalNN [65] fingerprint of each generated structure, calculating the L2- distances among all pairs in the 20 samples of each composition, collating the mean and max value of the distances, and finally averaging the results from all testing candi-

Table 5: Comparison on the diversity.

<table><tr><td></td><td colspan="2">Perov-5</td><td colspan="2">MP-20</td></tr><tr><td></td><td>Mean</td><td>Max</td><td>Mean</td><td>Max</td></tr><tr><td>CDVAE</td><td>0.3249</td><td>0.7316</td><td>0.3129</td><td>0.6979</td></tr><tr><td>DiffCSP</td><td>0.3860</td><td>0.8911</td><td>0.2030</td><td>0.5292</td></tr></table>

dates. We list the diversity of CDVAE and DiffCSP on Perov-5 and MP-20 in Table 5.

## C.3 Ranking among Multiple Candidates

In § 5.1, we match each candidate with the ground truth structure to pick up the best sample. However, in real CSP scenarios, the ground truth structure is not available, necessitating a confidence model to rank the generated candidates. To address this, we develop three types of confidence models to score each sample for ranking from different perspectives: Energy Predictor (EP). Since lower formation energy typically leads to more stable structures, we directly train a predictor using energy labels and apply the negative of the predicted

Table 6: Results on different confidence models. Oracle means applying the negative RMSD against the ground truth as the ranking score.

<table><tr><td></td><td>Match rate (%) ↑</td><td>RMSE ↓</td></tr><tr><td>EP</td><td>51.96</td><td>0.0589</td></tr><tr><td>MD (d=0.1)</td><td>60.30</td><td>0.0357</td></tr><tr><td>MD (d=0.3)</td><td>60.13</td><td>0.0382</td></tr><tr><td>MD (d=0.5)</td><td>59.20</td><td>0.0469</td></tr><tr><td>CS</td><td>58.81</td><td>0.0443</td></tr><tr><td>Oracle</td><td>77.93</td><td>0.0492</td></tr></table>

energy as the confidence score. Match Discriminator (MD). Inspired by Diffdock [12], we first generate five samples for each composition in the training/validation set using DiffCSP and calculate their RMSDs with the ground truth. We then train a binary classifier to predict whether the sample matches the ground truth with an RMSD below a threshold d. The predicted probability serves as the score. Contrastive Scorer (CS). Drawing inspiration from CLIP [? ], we train a contrastive model between a 1D and 3D model to align the corresponding compositions and structures. The inner product of the 1D and 3D models is used as the score. We select the Top-1 result among the 20 candidates ranked by each confidence model on the MP-20 dataset, as shown in Table 6. The results indicate that MD and CS perform relatively better, but there remains a gap between the heuristic ranking models and the oracle ranker. Designing powerful ranking models is an essential problem, which we leave for future research.

## D Impact of Noise Schedulers

We explore the noise schedulers from three perspectives and list the results in Table 7 and 8. 1. For lattices, we originally use the cosine scheduler with $s = 0 . 0 0 8 .$ , and we change it into the linear and sigmoid schedulers with $\beta _ { 1 } = 0 . 0 0 0 1 , \beta _ { T } = 0 . 0 2$ We find that the linear scheduler yields comparable results, while the sigmoid scheduler hinders the performance. 2. For fractional coordinates, we use the exponential scheduler with $\sigma _ { m i n } = 0 . 0 0 5 , \sigma _ { m a x } = 0 . 5 .$ and we change the value of $\sigma _ { m a x }$ into 0.1 and 1.0. Results show that the small $- \sigma _ { m a x }$ variant performs obviously worse, as only sufficiently large $\sigma _ { m a x }$ could approximate the prior uniform distribution. We visualize the PDF curves in Figure 7 for better understanding. 3. For atom types, we conduct similar experiments as lattices, and the results indicate that the original cosine scheduler performs better. In conclusion, we suggest applying the proposed noise schedulers.

Table 7: CSP results on different schedulers. DiffCSP utilizes cosine scheduler on L and $\sigma _ { m a x } = 0 . 5 \ : \mathrm { o n } \ : F .$

<table><tr><td></td><td>Match rate (%) ↑</td><td>RMSE ↓</td></tr><tr><td>DiffCSP</td><td>51.49</td><td>0.0631</td></tr><tr><td colspan="3">Schedulers of L</td></tr><tr><td>Linear</td><td>50.06</td><td>0.0590</td></tr><tr><td>Sigmoid</td><td>45.24</td><td>0.0664</td></tr><tr><td colspan="3">Schedulers of F</td></tr><tr><td> $\sigma_{max} = 0.1$ </td><td>32.56</td><td>0.0913</td></tr><tr><td> $\sigma_{max} = 1.0$ </td><td>47.89</td><td>0.0675</td></tr></table>

Table 8: Ab initio generation results on different type schedulers. DiffCSP utilizes cosine scheduler on A.

<table><tr><td></td><td colspan="2">Validity</td><td colspan="2">Coverage</td></tr><tr><td></td><td>Struct.(%)</td><td>Comp.(%)</td><td>Recall</td><td>Precision</td></tr><tr><td>DiffCSP</td><td>100.00</td><td>83.25</td><td>99.71</td><td>99.76</td></tr><tr><td>Linear</td><td>99.70</td><td>79.78</td><td>98.29</td><td>99.48</td></tr><tr><td>Sigmoid</td><td>99.88</td><td>81.59</td><td>99.33</td><td>99.55</td></tr></table>

## E Learning Curves of Different Variants

We plot the curves of training and validation loss of different variants proposed in § 5.3 in Figure 8 with the following observations. 1. The multi-graph methods struggle with higher training and validation loss, as the edges constructed under different disturbed lattices vary significantly, complicating the training procedure. 2. The Fourier transformation, expanding the relative coordinates and maintaining the periodic translation invariance, helps the model converge faster at the beginning of the training procedure. 3. The variant utilizing the fully connected graph without the Fourier transformation (named “DiffCSP w/o FT” in Figure 8) encounters obvious overfitting as the periodic translation invariance is violated, highlighting the necessity to leverage the desired invariance into the model.

## F Comparison with DFT-based Methods

## F.1 Implementation Details

We utilize USPEX [59], a DFT-based software equipped with the evolutionary algorithm to search for stable structures. We use 20 populations in each generation, and end up with 20 generations for each compound. We set 60% of the lowest-enthalpy structures allowed to produce the next generation through heredity (50%), lattice mutation (10%), and atomic permutation (20%). Moreover, two lowest-enthalpy structures are allowed to survive into the next generation. The structural relaxations are calculated by the frozen-core all-electron projector augmented wave (PAW) method [66] as implemented in the Vienna ab initio simulation package (VASP) [67]. Each sample’s calculation is performed using one node with 48 cores (Intel(R) Xeon(R) CPU E5-2692 v2 @ 2.20GHz), while the populations within the same generation are concurrently computed across 20 nodes in parallel. The exchange-correlation energy is treated within the generalized gradient approximation (GGA), using the Perdew-Burke-Ernzerhof (PBE) function [68].

![](images/8022c92e408dcca30ff5d25d379e56d08e7f4e5847be1cce878a9fd301ea62c7.jpg)  
Figure 7: PDF curves of the wrapped normal distribution with periodic as 1 and different noise scales. It can be find that $\sigma = 0 . 5$ is practically large enough to approximate the prior uniform distribution.

![](images/c4d37eb0ca4c980983bca40c6ced74d51c3d35d99d1336e06e3a665858a8deb0.jpg)

![](images/94607a170e4f0bbcd5231de2f20489ecb9239678a44aca3aec986777b0ea05fe.jpg)  
Figure 8: Learning curves of different variants proposed in § 5.3. MG and FT denote multi-graph edge construction and Fourier transformation, respectively.

## F.2 Results

We select 10 binary and 5 ternary compounds in MP-20 testing set and compare our model with USPEX. For our method, we sample 20 candidates for each compound following the setting in Table 1. For USPEX, we apply 20 generations, 20 populations for each compound, and select the best sample in each generation, leading to 20 candidates as well. We list the minimum RMSD of each compound in Table 9, and additionally summarize the match rate over the 15 compounds, the averaged RMSD over the matched structures, and the averaged inference time to generate 20 candidates for each compound in Table 10. The results show that DiffCSP correctly predicts more structures with higher match rate and significantly lower time cost.

Table 9: The minimum RMSD of 20 candidates of USPEX and DiffCSP, $" \mathrm { N } / \mathrm { A } "$ means none of the candidates match with the ground truth.

<table><tr><td>Binary</td><td> $Co_{2}Sb_{2}$ </td><td> $Sr_{2}O_{4}$ </td><td> $AlAg_{4}$ </td><td> $YMg_{3}$ </td><td> $Cr_{4}Si_{4}$ </td></tr><tr><td>USPEX</td><td>0.0008</td><td>0.0121</td><td>N/A</td><td>0.0000</td><td>N/A</td></tr><tr><td>DiffCSP</td><td>0.0005</td><td>0.0133</td><td>0.0229</td><td>0.0003</td><td>0.0066</td></tr><tr><td>Binary</td><td> $Sn_{4}Pd_{4}$ </td><td> $Ag_{6}O_{2}$ </td><td> $Co_{4}B_{2}$ </td><td> $Ba_{2}Cd_{6}$ </td><td> $Bi_{2}F_{8}$ </td></tr><tr><td>USPEX</td><td>0.0184</td><td>0.0079</td><td>0.0052</td><td>N/A</td><td>N/A</td></tr><tr><td>DiffCSP</td><td>0.0264</td><td>N/A</td><td>N/A</td><td>0.0028</td><td>N/A</td></tr><tr><td>Ternary</td><td> $KZnF_{3}$ </td><td> $Cr_{3}CuO_{8}$ </td><td> $Bi_{4}S_{4}Cl_{4}$ </td><td> $Si_{2}(CN_{2})_{4}$ </td><td> $Hg_{2}S_{2}O_{8}$ </td></tr><tr><td>USPEX</td><td>0.0123</td><td>N/A</td><td>N/A</td><td>N/A</td><td>0.0705</td></tr><tr><td>DiffCSP</td><td>0.0006</td><td>0.0482</td><td>0.0203</td><td>N/A</td><td>0.0473</td></tr></table>

Table 10: Overall results over the 15 selected compounds.

<table><tr><td></td><td>Match Rate (%)↑</td><td>Avg. RMSD↓</td><td>Avg. Time↓</td></tr><tr><td>USPEX</td><td>53.33</td><td>0.0159</td><td>12.5h</td></tr><tr><td>DiffCSP</td><td>73.33</td><td>0.0172</td><td>10s</td></tr></table>

## G Extension to More General Tasks

## G.1 Overview

Our method mainly focuses on CSP, aiming at predicting the stable structures from the fixed composition A. We first enable the generation on atom types and extend to ab initio generation task in § G.2, and then adopt the energy guidance for property optimization in § G.3. Figure 9 illustrated the differences and connections of CSP, ab initio generation, and property optimization. Besides, CDVAE [9] proposes a reconstruction task specific for VAE-based models, which first encodes the ground truth structure, and require the model to recover the input structure. As our method follows a diffusion-based framework instead of VAE, it is unsuitable to conduct the reconstruction task of our method.

## G.2 Ab Initio Generation

Apart from L and F, the ab initio generation task additionally requires the generation on A. As the atom types can be viewed as either N discrete variables in h classes, or the one-hot representation $\pmb { A } \in \tilde { \mathbb { R } ^ { h \times N } }$ in continuous space. We apply two lines of diffusion processes for the type generation, which are detailedly shown as follows.

Multinomial Diffusion for Discrete Generation Regarding the atom types as discrete features, we apply the multinomial diffusion with the following forward diffusion process [69, 42, 70],

$$
q (\boldsymbol {A} _ {t} | \boldsymbol {A} _ {0}) = \mathcal {C} (\boldsymbol {A} _ {t} | \bar {\alpha} _ {t} \boldsymbol {A} _ {0} + \frac {(1 - \bar {\alpha} _ {t})}{h} \mathbf {1} _ {h} \mathbf {1} _ {N} ^ {\top}),\tag{18}
$$

(d) Reconstruction

![](images/5e801379ae3aee50ef685f09d355b8062efdc53ca54fb37675159e17c32b46c6.jpg)

![](images/7245b43ee2019e7115ed45b00eae758fc7042a081c45b880b376732d0a5b21fb.jpg)  
(b) Ab Initio Generation

(a) Crystal Structure Prediction (CSP)  
![](images/9f6d186c94b88cc306ddee65b270c1c3706a8c687eda3fdb7ed6aa823d256e22.jpg)  
(c) Property Optimization

![](images/1591b1c5398a37e1d96f9627d28a6a748250196f9d313a857de74aba4a79e271.jpg)  
Figure 9: Different tasks for crystal generation. Our approach mainly focuses on the CSP task (a), and is capable to extend into the ab initio generation task (b) by further generating the composition, and the property optimization task (c) via introducing the guidance on the target property. The reconstruction task (d) in Xie et al. [9] is specific for VAE, which is unnecessary for our diffusion-based method.

where $\mathbf { 1 } _ { h } \in \mathbb { R } ^ { h \times 1 } , \mathbf { 1 } _ { N } \in \mathbb { R } ^ { N \times 1 }$ are vectors with all elements setting to one, $\pmb { A } _ { 0 }$ is the one-hot representation of the origin composition, and the function $\mathcal { C } ( \cdot )$ samples the multinomial distribution with the conditional probability and returns the one-hot representation of $\pmb { A } _ { t }$

The corresponding backward generation process is defined as

$$
p (\boldsymbol {A} _ {t - 1} | \mathcal {M} _ {t}) = \mathcal {C} (\boldsymbol {A} _ {t - 1} | \tilde {\theta} _ {t} / \sum_ {k = 1} ^ {h} \tilde {\theta} _ {t, k}),\tag{19}
$$

where

$$
\tilde {\theta} _ {t} = \left(\alpha_ {t} \boldsymbol {A} _ {t} + \frac {(1 - \alpha_ {t})}{h} \mathbf {1} _ {h} \mathbf {1} _ {N} ^ {\top}\right) \odot \left(\bar {\alpha} _ {t} \hat {\epsilon} _ {\boldsymbol {A}} (\mathcal {M} _ {t}, t) + \frac {(1 - \bar {\alpha} _ {t})}{h} \mathbf {1} _ {h} \mathbf {1} _ {N} ^ {\top}\right),\tag{20}
$$

and $\hat { \epsilon } _ { A } \in \mathbb { R } ^ { h \times N }$ is predicted by the denoising model. We further find that specific for $t = 1$ $A _ { 0 } = \mathrm { a r g m a x } ( \hat { \epsilon } _ { A } ( M _ { 1 } , 1 ) )$ works better.

The training objective for multinomial diffusion is

$$
\mathcal {L} _ {\boldsymbol {A}, \text {discrete}} = \mathbb {E} _ {\boldsymbol {A} _ {t} \sim q (\boldsymbol {A} _ {t} | \boldsymbol {A} _ {0}), t \sim \mathcal {U} (1, T)} \left[ \mathrm{KL} \big (q (\boldsymbol {A} _ {t - 1} | \boldsymbol {A} _ {t}) | | p (\boldsymbol {A} _ {t - 1} | \boldsymbol {A} _ {t}) \big) \right].\tag{21}
$$

One-hot Diffusion for Continuous Generation Another approach is to simply consider the composition A as a continuous variable in real space $\mathbb { R } ^ { h \times N }$ , which enables the application of standard DDPM-based method [41]. Similar to Eq. (2)-(4), the forward diffusion process is defined as

$$
q (\boldsymbol {A} _ {t} | \boldsymbol {A} _ {0}) = \mathcal {N} \left(\boldsymbol {L} _ {t} | \sqrt {\bar {\alpha} _ {t}} \boldsymbol {A} _ {0}, (1 - \bar {\alpha} _ {t}) \boldsymbol {I}\right).\tag{22}
$$

And the backward generation process is defined as

$$
p (\pmb {A} _ {t - 1} | \mathcal {M} _ {t}) = \mathcal {N} (\pmb {A} _ {t - 1} | \mu_ {\pmb {A}} (\mathcal {M} _ {t}), \sigma_ {\pmb {A}} ^ {2} (\mathcal {M} _ {t}) \pmb {I}),\tag{23}
$$

where $\begin{array} { r } { \mu _ { A } ( \mathcal { M } _ { t } ) = \frac { 1 } { \sqrt { \alpha _ { t } } } \Big ( A _ { t } - \frac { \beta _ { t } } { \sqrt { 1 - \bar { \alpha } _ { t } } } \hat { \epsilon } _ { A } ( \mathcal { M } _ { t } , t ) \Big ) , \sigma _ { A } ^ { 2 } ( \mathcal { M } _ { t } ) = \beta _ { t } \frac { 1 - \bar { \alpha } _ { t - 1 } } { 1 - \bar { \alpha } _ { t } } } \end{array}$ . The denoising term $\hat { \epsilon } _ { A } ( \mathcal { M } _ { t } , t ) \in \mathbb { R } ^ { h \times N }$ is predicted by the model.

The training objective for one-hot diffusion is

$$
\mathcal {L} _ {\boldsymbol {A}, \text { continuous }} = \mathbb {E} _ {\boldsymbol {\epsilon} _ {\boldsymbol {A}} \sim \mathcal {N} (0, \boldsymbol {I}), t \sim \mathcal {U} (1, T)} [ \| \boldsymbol {\epsilon} _ {\boldsymbol {A}} - \hat {\boldsymbol {\epsilon}} _ {\boldsymbol {A}} (\mathcal {M} _ {t}, t) \| _ {2} ^ {2} ].\tag{24}
$$

The entire objective for training the joint diffusion model on L, F, A is combined as

$$
\mathcal {L} _ {\mathcal {M}} = \lambda_ {L} \mathcal {L} _ {L} + \lambda_ {F} \mathcal {L} _ {F} + \lambda_ {A} \mathcal {L} _ {A}.\tag{25}
$$

We select $\lambda _ { L } = \lambda _ { F } = 1 , \lambda _ { A } = 0$ for the CSP task as A is fixed during the generation process, and $\lambda _ { L } = \lambda _ { F } = 1 , \lambda _ { A } = 2 0$ for the ab initio generation task to balance the scale of each loss component. Specifically, we do not optimize $\mathcal { L } _ { A }$ on the Carbon-24 dataset, as all atoms in this dataset are carbon.

Sample Structures with Arbitrary Numbers of Atoms As the number of atoms in a unit cell $( i . e .$ N) is unchanged during the generation process, we first sample N according to the distribution of N in the training set, which is similar to Hoogeboom et al. [41]. The sampled distribution $p ( \mathcal { M } )$ can be more concisely described as $p ( \mathcal { M } , N ) = p ( N ) p ( \mathcal { M } | N )$ . The former term $p ( N )$ is sampled from pre-computed data distribution, and the latter conditional distribution $p ( \mathcal { M } | N )$ is modeled by DiffCSP.

Evaulation Metrics The results are evaluated from three perspectives. Validity: We consider both the structural validity and the compositional validity. The structural valid rate is calculated as the percentage of the generated structures with all pairwise distances larger than $0 . 5 \mathring \mathrm { A }$ , and the generated composition is valid if the entire charge is neutral as determined by SMACT [71]. Coverage: It measures the structural and compositional similarity between the testing set $S _ { t }$ and the generated sam ples $S _ { g } .$ . Specifically, letting $d _ { S } \bar { ( } { \cal M } _ { 1 } , { \cal M } _ { 2 } ) , d _ { C } ( { \cal M } _ { 1 } , { \cal M } _ { 2 } )$ denote the $L 2$ distances of the CrystalNN structural fingerprints [65] and the normalized Magpie compositional fingerprints [72], the COVerage Recall (COV-R) is determined as $\begin{array} { r } { \mathrm { C O V - R } = \frac { \daleth ^ { * } } { | { \mathcal S } _ { t } | } | \{ { \mathcal M } _ { i } | { \bf \dot { \mathcal M } } _ { i } \in { \mathcal S } _ { t } , \exists \check { \mathcal M } _ { j } \stackrel { \cdot } { \in } { \mathcal S } _ { g } , \hat { d } _ { S } ( { \mathcal M } _ { i } , { \mathcal M } _ { j } ) < } \end{array}$ $\delta _ { S } , d _ { C } ( \mathcal { M } _ { i } , \mathcal { M } _ { j } ) < \delta _ { C } \}$ where $\delta _ { S } , \delta _ { C }$ are pre-defined thresholds. The COVerage Precision (COV-P) is defined similarly by swapping $s _ { g } , s _ { t }$ . Property statistics: We calculate three kinds of Wasserstein distances between the generated and testing structures, in terms of density, formation energy, and the number of elements [9], denoted as $d _ { \rho } , d _ { E }$ and $d _ { \mathrm { e l e m } } ,$ individually. The validity and coverage metrics are calculated on 10,000 generated samples, and the property metrics are evaluated on a subset with 1,000 samples passing the validity test.

Results We denote the abovementioned discrete and continuous generation methods as DiffCSP-D, DiffCSP-C, respectively. The results of the two variants and the strongest baseline CDVAE on MP-20 are provided in Table 11. We observe that DiffCSP-D yields slightly lower validity and coverage rates than DiffCSP-C. Moreover, DiffCSP-D tends to generate structures with more types of elements, which is far from the data distribution. Hence, we select DiffCSP-C for the other experiments in Table 4 (abbreviated as DiffCSP). We further find that DiffCSP-C supports the property optimization task in the next section. Besides, both variants have lower composition validity than CDVAE, implying that more powerful methods for composition generation are required. As our paper mainly focuses on the CSP task, we leave this for future studies.

## G.3 Property Optimization

On top of DiffCSP-C, we further equip our method with energy guidance [73, 74] for property optimization. Specifically, we train a time-dependent property predictor $E ( L _ { t } , F _ { t } , A _ { t } , t )$ with the same message passing blocks as Eq. (6)-(8). And the final prediction is acquired by the final layer as

$$
E = \varphi_ {E} (\frac {1}{N} \sum_ {i = 1} ^ {N} \boldsymbol {h} _ {i} ^ {(S)}).\tag{26}
$$

And the gradients w.r.t. L, F, A additionally guide the generation process. As the inner product term $\pmb { L } ^ { \top } \breve { \pmb { L } }$ is O(3) invariant, and the Fourier transformation term $\phi _ { \mathrm { F T } } ( { \bf \bar { f } } _ { j } - { \bf f } _ { i } )$ is periodic translation invariant, the predicted energy $E$ is periodic E(3) invariant. That is,

$$
E (\boldsymbol {Q} \boldsymbol {L} _ {t}, w (\boldsymbol {F} _ {t} + \boldsymbol {t 1} ^ {\top}, \boldsymbol {A} _ {t}, t) = E (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A} _ {t}, t).\tag{27}
$$

Table 11: Results on MP-20 ab initio generation task.

<table><tr><td rowspan="2">Data</td><td rowspan="2">Method</td><td colspan="2">Validity (%) ↑</td><td colspan="2">Coverage (%) ↑</td><td colspan="3">Property ↓</td></tr><tr><td>Struc.</td><td>Comp.</td><td>COV-R</td><td>COV-P</td><td> $d_{\rho}$ </td><td> $d_{E}$ </td><td> $d_{elem}$ </td></tr><tr><td rowspan="3">MP-20</td><td>CDVAE [9]</td><td>100.0</td><td>86.70</td><td>99.15</td><td>99.49</td><td>0.6875</td><td>0.2778</td><td>1.432</td></tr><tr><td>DiffCSP-D</td><td>99.70</td><td>83.11</td><td>99.68</td><td>99.53</td><td>0.1730</td><td>0.1366</td><td>0.9959</td></tr><tr><td>DiffCSP-C</td><td>100.0</td><td>83.25</td><td>99.71</td><td>99.76</td><td>0.3502</td><td>0.1247</td><td>0.3398</td></tr></table>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 3 Energy-Guided Sampling Procedure of DiffCSP(-C)

1: Input: denoising model $\phi$, energy predictor $E$, step size of Langevin dynamics $\gamma$, guidance magnitude $s$, input structure before optimization $\mathcal{M} = (\boldsymbol{L}, \boldsymbol{F}, \boldsymbol{A})$, number of sampling steps $T'$, maximum number of sampling steps $T$.

2: if T'=T then

3: Sample $\boldsymbol{L}_{T'} \sim \mathcal{N}(\boldsymbol{0}, \boldsymbol{I}), \boldsymbol{F}_{T'} \sim \mathcal{U}(0, 1)$, $\boldsymbol{A}_{T'} \sim \mathcal{N}(\boldsymbol{0}, \boldsymbol{I})$.

4: else

5: Sample $\boldsymbol{L}_{T'} \sim q(\boldsymbol{L}_{T'}|\boldsymbol{L}), \boldsymbol{F}_{T'} \sim q(\boldsymbol{F}_{T'}|\boldsymbol{F})$, $\boldsymbol{A}_{T'} \sim q(\boldsymbol{A}_{T'}|\boldsymbol{A})$ according to Eq. (2),(5) and (22).

6: end if

7: for $t \leftarrow T'$, $\cdots$, 1 do

8: Sample $\epsilon_{L}, \epsilon_{F}, \epsilon_{A}, \epsilon_{F}' \sim \mathcal{N}(\boldsymbol{0}, \boldsymbol{I})$

9: $\hat{\epsilon}_{L}, \hat{\epsilon}_{F}, \hat{\epsilon}_{A} \leftarrow \phi(\boldsymbol{L}_{t}, \boldsymbol{F}_{t}, \boldsymbol{A}_{t}, t)$.

10: Acquire $\nabla_{L}E, \nabla_{F}E, \nabla_{A}E$ from $E(\boldsymbol{L}_{t}, \boldsymbol{F}_{t}, \boldsymbol{A}_{t}, t)$.

11: $\boldsymbol{L}_{t-1} \leftarrow \frac{1}{\sqrt{\alpha_{t}}} (\boldsymbol{L}_{t} - \frac{\beta_{t}}{\sqrt{1-\bar{\alpha}_{t}}} \hat{\epsilon}_{L}) - s\beta_{t} \cdot \frac{1-\bar{\alpha}_{t-1}}{1-\bar{\alpha}_{t}} \nabla_{L}E + \sqrt{\beta_{t} \cdot \frac{1-\bar{\alpha}_{t-1}}{1-\bar{\alpha}_{t}}} \epsilon_{L}$.

12: $\boldsymbol{A}_{t-1} \leftarrow \frac{1}{\sqrt{\alpha_{t}}} (\boldsymbol{A}_{t} - \frac{\beta_{t}}{\sqrt{1-\bar{\alpha}_{t}}} \hat{\epsilon}_{A}) - s\beta_{t} \cdot \frac{1-\bar{\alpha}_{t-1}}{1-\bar{\alpha}_{t}} \nabla_{A}E + \sqrt{\beta_{t} \cdot \frac{1-\bar{\alpha}_{t-1}}{1-\bar{\alpha}_{t}}} \epsilon_{A}$.

13: $\boldsymbol{F}_{t-\frac{1}{2}} \leftarrow w(\boldsymbol{F}_{t} + (\sigma_{t}^{2} - \sigma_{t-1}^{2})\hat{\epsilon}_{F} - s\frac{\sigma_{t-1}^{2}(\sigma_{t}^{2}-\sigma_{t-1}^{2})}{\sigma_{t}^{2}}\nabla_{F}E + \frac{\sigma_{t-1}\sqrt{\sigma_{t}^{2}-\sigma_{t-1}^{2}}}{\sigma_{t}}\epsilon_{F})$

14: _, $\hat{\epsilon}_{F}$, _ ← φ($L_{t-1}, F_{t-\frac{1}{2}}, A_{t-1}, t-1$).

15: $d_{t} \leftarrow \gamma\sigma_{t-1}/\sigma_{1}$

16: $F_{t-1} \leftarrow w(F_{t-\frac{1}{2}} + d_{t}\hat{\epsilon}_{F} + \sqrt{2d_{t}}\epsilon_{F}')$.

17: end for

18: Return $L_{0}, F_{0}$, argmax($A_{0}$).
</div>

Table 12: Results on property optimization task. The results of baselines are from Xie et al. [9].

<table><tr><td rowspan="2">Method</td><td colspan="3">Perov-5</td><td colspan="3">Carbon-24</td><td colspan="3">MP-20</td></tr><tr><td>SR5</td><td>SR10</td><td>SR15</td><td>SR5</td><td>SR10</td><td>SR15</td><td>SR5</td><td>SR10</td><td>SR15</td></tr><tr><td>FTCP</td><td>0.06</td><td>0.11</td><td>0.16</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.02</td><td>0.04</td><td>0.05</td></tr><tr><td>Cond-DFC-VAE</td><td>0.55</td><td>0.64</td><td>0.69</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>CDVAE</td><td>0.52</td><td>0.65</td><td>0.79</td><td>0.00</td><td>0.06</td><td>0.06</td><td>0.78</td><td>0.86</td><td>0.90</td></tr><tr><td>DiffCSP</td><td>1.00</td><td>1.00</td><td>1.00</td><td>0.50</td><td>0.69</td><td>0.69</td><td>0.82</td><td>0.98</td><td>1.00</td></tr></table>

Taking gradient to both sides w.r.t. $L , F , A ,$ , respectively, we have

$$
\boldsymbol {Q} ^ {\top} \nabla_ {\boldsymbol {L} _ {t} ^ {\prime}} E (\boldsymbol {L} _ {t} ^ {\prime}, w (\boldsymbol {F} _ {t} + \boldsymbol {t 1} ^ {\top}, \boldsymbol {A} _ {t}, t) | _ {\boldsymbol {L} _ {t} ^ {\prime} = \boldsymbol {Q L} _ {t}} = \nabla_ {\boldsymbol {L} _ {t}} E (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A} _ {t}, t),\tag{28}
$$

$$
\nabla_ {\boldsymbol {F} _ {t} ^ {\prime}} E (\boldsymbol {Q L} _ {t}, \boldsymbol {F} _ {t} ^ {\prime}, \boldsymbol {A} _ {t}, t) | _ {\boldsymbol {F} _ {t} ^ {\prime} = w (\boldsymbol {F} _ {t} + \boldsymbol {t 1} ^ {\top})} = \nabla_ {\boldsymbol {F} _ {t}} E (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A} _ {t}, t),\tag{29}
$$

$$
\nabla_ {\boldsymbol {A} _ {t}} E (\boldsymbol {Q L} _ {t}, w (\boldsymbol {F} _ {t} + \boldsymbol {t 1} ^ {\top}, \boldsymbol {A} _ {t}, t) = \nabla_ {\boldsymbol {A} _ {t}} E (\boldsymbol {L} _ {t}, \boldsymbol {F} _ {t}, \boldsymbol {A} _ {t}, t),\tag{30}
$$

which implies that the gradient to $\scriptstyle { \mathbf { L } } _ { t }$ is ${ \mathrm { O } } ( 3 )$ equivariant, and the gradient to $\mathbf { } F _ { t }$ and $\pmb { A } _ { t }$ is periodic E(3) invariant. Such symmetries maintain that the introduction of energy guidance does not violate the periodic E(3) invariance of the marginal distribution.

The detailed algorithm for energy-guided sampling is provided in Algorithm 3. We find that $s = 5 0$ works well on the three datasets. We evaluate the performance of the energy-guided model with the same metrics as Xie et al. [9]. We sample 100 structures from the testing set for optimization. For each structure, we apply $T = 1 , 0 0 0$ and $T ^ { \prime } = 1 0 0 , 2 0 0 , \cdots , 1 , 0 0 0$ , leading to 10 optimized structures. We use the same independent property predictor as in Xie et al. [9] to select the best one from the 10 structures. We calculate the success rate (SR) as the percentage of the 100 optimized structures achieving 5, 10, and 15 percentiles of the property distribution. We select the formation energy per atom as the target property, and provide the results on Perov-5, Carbon-24 and MP-20 in Table 12, showcasing the notable superiority of DiffCSP over the baseline methods.

Aside from the Carbon-24 dataset, the composition is flexible in the above experiments. We also attempt to follow the CSP setting and optimize the crystal structures for lower energy based on the fixed composition. We visualize eight cases in Figure 10 and calculate the energies of the structures before and after optimization by VASP [67]. Results show that our method is capable to search novel structures with lower energies compared to existing ones.

![](images/ed9504b9210f6cf3d85a4ddff06d4f03e852e966f783644e114067a0c664eb84.jpg)  
Figure 10: Visualization of 8 pairs of structures before and after optimization.

Table 13: GPU hours for yielding 20 candidates over the testing set.  
Table 14: Results on MP-20 with different inference steps.

<table><tr><td></td><td>Perov-5</td><td>Carbon-24</td><td>MP-20</td><td>MPTS-52</td></tr><tr><td>P-cG-SchNet</td><td>2.1</td><td>3.0</td><td>10.0</td><td>22.5</td></tr><tr><td>CDVAE</td><td>21.9</td><td>9.8</td><td>95.2</td><td>178.0</td></tr><tr><td>DiffCSP</td><td>1.5</td><td>3.2</td><td>18.4</td><td>34.0</td></tr></table>

<table><tr><td></td><td>Steps</td><td>Match rate (%)↑</td><td>RMSD↓</td></tr><tr><td rowspan="2">DiffCSP</td><td>1,000</td><td>51.49</td><td>0.0631</td></tr><tr><td>5,000</td><td>52.95</td><td>0.0541</td></tr><tr><td rowspan="2">CDVAE</td><td>1,000</td><td>30.71</td><td>0.1288</td></tr><tr><td>5,000</td><td>33.90</td><td>0.1045</td></tr></table>

## H Computational Cost for Inference

We provide the GPU hours (GeForce RTX 3090) for different generative methods to predict 20 candidates on the 4 datasets. Table 13 demonstrates the diffusion-based models (CDVAE and our DiffCSP) are slower than P-cG-SchNet. Yet, the computation overhead of our method is still acceptable given its clearly better performance than P-cG-SchNet. Additionally, our DiffCSP is much faster than CDVAE across all datasets mainly due to the fewer generation steps. CDVAE requires 5,000 steps for each generation, whereas our approach only requires 1,000 steps. We further compare the performance of CDVAE and DiffCSP with 1,000 and 5,000 generation steps on MP-20 in Table 14. Our findings indicate that both models exhibit improved performance with an increased number of steps. Notably, DiffCSP with 1,000 steps outperforms CDVAE with 5,000 steps.

## I Error Bars

We provide a single run to generate 20 candidates in Table 1. We apply two more inferences of each generative method on Perov-5 and MP-20. Table 15 shows similar results as Table 1.

Table 15: Results on Perov-5 and MP-20 with error bars.

<table><tr><td rowspan="2"></td><td rowspan="2"># of samples</td><td colspan="2">Perov-5</td><td colspan="2">MP-20</td></tr><tr><td>Match rate (%)↑</td><td>RMSE↓</td><td>Match rate (%)↑</td><td>RMSE↓</td></tr><tr><td rowspan="2">P-cG-Schnet [53]</td><td>1</td><td>47.34±0.63</td><td>0.4170±0.0006</td><td>15.59±0.41</td><td>0.3747±0.0020</td></tr><tr><td>20</td><td>97.92±0.02</td><td>0.3464±0.0004</td><td>32.70±0.12</td><td>0.3020±0.0002</td></tr><tr><td rowspan="2">CDVAE [9]</td><td>1</td><td>45.31±0.49</td><td>0.1123±0.0026</td><td>33.93±0.15</td><td>0.1069±0.0018</td></tr><tr><td>20</td><td>88.20±0.26</td><td>0.0473±0.0007</td><td>67.20±0.23</td><td>0.1012±0.0016</td></tr><tr><td rowspan="2">DiffCSP</td><td>1</td><td>52.35±0.26</td><td>0.0778±0.0030</td><td>51.89±0.30</td><td>0.0611±0.0015</td></tr><tr><td>20</td><td>98.58±0.02</td><td>0.0129±0.0003</td><td>77.85±0.23</td><td>0.0493±0.0011</td></tr></table>

## J More Visualizations

In this section, we first present additional visualizations of the predicted structures from DiffCSP and other generative methods in Figure 11. In line with Figure 3, our DiffCSP provides more accurate predictions compared with the baseline methods. Figure 12 illustrates 16 generated structures on Perov-5, Carbon-24 and MP-20. The visualization shows the capability of DiffCSP to generate diverse

structures. We further visualize the generation process of 5 structures from MP-20 in Figure 13. We find that the generated structure $\bar { \mathcal { M } } _ { 0 }$ is periodically translated from the ground truth structure, indicating that the marginal distribution $p ( \mathcal { M } _ { 0 } )$ follows the desired periodic translation invariance. We provide the detailed generation process in the Supplementary Materials.  
![](images/09af34922eed16313ce3296864bef38c495e29b330033db3a28f46b195222b22.jpg)  
Figure 11: Additional visualizations of the predicted structures from different methods. We translate the same atom to the origin for better visualization and comparison.

![](images/b40dac649e425393182a283d63549417573a0c65b9edf8d6e8bc486b1beb51d9.jpg)  
Figure 12: Visualization of the generated structures by DiffCSP.

![](images/16d8ae70c36d9fc36433c9397fbf7941b94e61ea81d5fc324babd9b88a70487e.jpg)  
Figure 13: Visualization of the generation process on MP-20. The column “Translated” means translating the same atom in the generated structure $\mathcal { M } _ { 0 }$ to the origin as the ground truth for better comparison.