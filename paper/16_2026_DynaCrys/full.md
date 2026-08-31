# DYNACRYS: CRYSTAL GENERATION WITH DYNAMICSPACE-GROUP DIFFUSION

Zhuotao Jin <sup>1,2,3,4,†</sup>, Xiaoyun Wang <sup>1</sup>, Nicholas Brawand <sup>5</sup>, Roman Zubatyuk <sup>1</sup>, Atul Thakur <sup>1</sup>, Eric Qu <sup>1,6</sup>, Boris Kozinsky <sup>4,7</sup>, Justin Smith <sup>1,†</sup>

<sup>1</sup>NVIDIA

<sup>2</sup>Center for Computational Science and Engineering, Massachusetts Institute of Technology

<sup>3</sup>Department of Materials Science and Engineering, Massachusetts Institute of Technology

<sup>4</sup>John A. Paulson School of Engineering and Applied Sciences, Harvard University

<sup>5</sup>The MITRE Corporation

<sup>6</sup>University of California, Berkeley

<sup>7</sup>Robert Bosch Research and Technology Center

## ABSTRACT

The search for new crystalline materials spans an enormous compositional and structural space. Generating candidates in this space requires jointly modeling discrete crystallographic symmetry, elemental composition, and continuous geometry. We introduce DynaCrys, a generative model for crystals in which the space group co-evolves with Wyckoff occupations and elements through a coupled symbolic diffusion process. The structured space-group transitions follow crystallographic group–subgroup relations. As the space group changes, a shared, pretrained symmetry codebook provides both the legality-constrained stochastic decoder and the symmetry-constrained crystal-geometry model with a common representation of the corresponding Wyckoff vocabulary. Across large-scale evaluations using two independent relaxation-and-evaluation engines, DynaCrys achieves best-in-class performance in symmetry-aware discovery of stable, unique, and novel crystals, both overall and under the additional requirement of nontrivial post-relaxation symmetry. It also enables fast sampling while generating structures with consistently low relaxation-induced structural displacements.

## 1 INTRODUCTION

Discovering functional inorganic materials requires searching an enormous space for crystals that are both novel and thermodynamically promising. Deep generative models have emerged as a way to propose such candidates directly (Xie et al., 2022; Jiao et al., 2023; Miller et al., 2024; Zeni et al., 2025). Crystals, however, are not unconstrained point clouds: a space group G specifies the admissible Wyckoff positions, their multiplicities, and their coordinate degrees of freedom (Aroyo, 2016). A crystal generator must therefore couple a discrete symmetry description to the continuous geometry it constrains.

In the explicit-G generation procedures reviewed in Section 2, the space group is fixed before subsequent crystal variables are generated conditionally on it. Because G determines the admissible Wyckoff vocabulary and possible orbit decompositions (Aroyo, 2016), this conditioning keeps subsequent variables compatible with the initial G, but does not allow G itself to be revised as generation proceeds.

We introduce DynaCrys, a two-stage crystal generator that keeps G inside the evolving generative state. Its symbolic diffusion stage jointly updates the space group, Wyckoff occupations, and chemical elements along the reverse trajectory. Each occupation selects one space-group-specific Wyckoff row and an element, leaving the row’s remaining free coordinates to be generated during the geometry stage. The space-group corruption kernel incorporates crystallographic group–subgroup relations underlying Bärnighausen trees (Bärnighausen, 1980), while a pretrained symmetry codebook shared by the symbolic and geometry stages provides a common representation for the space-groupdependent Wyckoff vocabularies.

![](images/56c671285c77a6a72c28222c8b589fa266ecbb88fbad2b4849a19b1abe7d920f.jpg)  
Figure 1: Overview of DynaCrys. The symbolic stage jointly updates the space group, Wyckoff occupations, and elements through repeated set denoising, joint legal sampling, and re-noising. A symmetry-constrained geometry diffusion model then uses the final protostructure to generate a complete crystal consistent with the constraints imposed by the decoded space group. A shared symmetry codebook supplies the space-group and Wyckoff-row embeddings used by both stages.

The symbolic process alternates legality-constrained decoding with re-noising until it reaches a final clean protostructure. A separate symmetry-constrained geometry stage then uses this protostructure to generate the lattice and free Wyckoff coordinates while enforcing the symmetry constraints encoded by the decoded space group throughout sampling (Section 4; Figure 1).

To compare these methods on a common basis, we apply the same protocol for relaxation and analysis to approximately 10,000 candidates per method and independently repeat the complete evaluation with a second MLIP. This large candidate count reduces finite-sample variation, while consistent downstream settings limit differences caused by evaluation choices (Section 5.1).

## Our contributions are:

• Dynamic space-group diffusion. We introduce a coupled symbolic diffusion process that treats the space group itself as a diffusion variable that can be revised jointly with Wyckoff occupations and elements throughout the reverse process. The space-group corruption kernel incorporates crystallographic group–subgroup relations.

• A legal symbolic-to-geometric interface. We develop a crystal-specific legality-constrained decoder whose accepted samples follow the model distribution conditioned on crystallographic legality, without evaluating its global constrained normalizer. We then couple each decoded protostructure to a symmetry-constrained geometry diffusion model through the shared symmetry codebook.

• Empirical validation. Across two independent relaxation-and-evaluation engines and a same-machine timing comparison, DynaCrys shows consistently strong performance across discovery metrics, energetic stability, relaxation-induced structural displacement, and sampling efficiency.

## 2 RELATED WORK

Crystal generators without an explicit space-group variable. CDVAE, DiffCSP, FlowMM, and MatterGen (Xie et al., 2022; Jiao et al., 2023; Miller et al., 2024; Zeni et al., 2025) generate lattices, fractional coordinates, and compositions with no space-group variable in the generative state; crystallographic symmetry is therefore an a posteriori property of the generated coordinates rather than an explicit sampled state.

Symmetry-aware, static-G generators. A second family makes the space group explicit but fixes it before generating subsequent crystal variables (Levy et al., 2025; Ekström Kelvinius et al., 2025; Chang et al., 2025; Ruple et al., 2026; Chang et al., 2026; Kazeev et al., 2025; Jiao et al., 2024). Whether sampled or supplied externally, the group conditions the remainder of the generation process and is not revised thereafter. In DynaCrys, G is instead part of the diffusion state and can be revised jointly with Wyckoff occupations and elements throughout the reverse process.

Symmetry representations. SymmCD (Levy et al., 2025) encodes site symmetries as binary operation–axis descriptors, WyckoffDiff (Ekström Kelvinius et al., 2025) represents Wyckoff occupations with space-group-specific discrete variables, and SGEquiDiff (Chang et al., 2025) uses predefined crystallographic features for space groups and Wyckoff positions. DynaCrys instead learns a shared codebook of continuous embeddings from operation-based descriptors of space groups and Wyckoff rows. The row embeddings parameterize both the continuous corruption channel and space-group-conditional row prediction for the vocabulary associated with each $\hat { G } _ { t }$ (Section 4.2).

Constrained sampling in diffusion models. Existing approaches to constrained or conditional diffusion sampling include iterative projection (Christopher et al., 2024), discrete-state guidance (Nisonoff et al., 2025), and sequential Monte Carlo (Wu et al., 2023). DynaCrys instead enforces symbolic legality by rejection sampling over its finite symbolic state space. Conditional on acceptance, the decoder samples exactly from the denoiser’s factorized clean-state distribution conditioned on legality, without evaluating the global constrained normalizer (Section 4.3).

## 3 SPACE GROUPS AND WYCKOFF ORBITS

A periodic crystal consists of a lattice basis $L \in \mathbb { R } ^ { 3 \times 3 }$ and atoms in one unit cell, represented here by fractional coordinates $\mathbf { x } \in [ 0 , 1 ) ^ { 3 }$ . Rather than treating these atoms as independent points, a space group $G$ organizes them into symmetry orbits. There are 230 three-dimensional spacegroup types (Aroyo, 2016). Each operation $\boldsymbol { g } = ( R _ { g } , \mathbf { t } _ { g } )$ acts on fractional coordinates as $g \cdot { \bf x } =$ $\left( R _ { g } \mathbf { \bar { x } } + \mathbf { \bar { t } } _ { g } \right)$ mod 1. The orbit of a representative coordinate is the set of distinct symmetry-equivalent sites obtained by applying all operations in G.

A Wyckoff position, represented here by a row $r \in { \mathcal { R } } _ { G }$ of the space-group table, describes a family of such orbits. The row specifies an orbit multiplicity $\mu _ { G , r }$ and the number of coordinates $\operatorname { d o f } _ { G , \ell }$ left free by symmetry. Choosing those coordinates fixes one particular orbit from the family. In a label such as 4e, the numeral gives the orbit multiplicity, while the letter is a conventional identifier local to that space group and distinguishes Wyckoff positions (Aroyo, 2016). A symbolic orbit occupation selects a row and an element $Z$ but leaves the free coordinates unspecified; multiple occupations may use the same row. Once its coordinates are chosen, $Z$ is placed on all $\mu _ { G , r }$ sites of the resulting orbit. A collection of orbit occupations therefore determines the crystal’s symbolic symmetry and composition, while the lattice parameters and free coordinates remain to be generated as continuous geometry (Figure 2a).

The vocabulary $\mathcal { R } _ { G }$ is specific to the space group. Wyckoff letters are labels local to each space group, and changing $G$ changes the available rows, their multiplicities, and their free-coordinate parameterizations. Group–subgroup relations organize these changes (Figure 2c). A maximal relation connects two space groups with no intermediate space group. Every such step is either translationengleiche (t), which preserves the translation lattice while reducing point group symmetry, or klassengleiche (k), which retains the point group while reducing translational symmetry (Aroyo, 2016). Restricting G to a subgroup H can split one G-orbit into several independently parameterized H-orbits (Figure 2b). In the illustrated $P m  P 1$ example, the orbit occupying the $P m$ row 1b becomes one occupation of the P1 row 1a, while the orbit occupying the $\bar { P m }$ row 2c splits into two P1 1a occupations. Once the mirror constraint is removed, the three resulting representative coordinates may vary independently.

Consequently, revising the space group during symbolic generation does more than update a categorical label: it changes the admissible orbit representation and the continuous degrees of freedom available to the subsequent geometry stage. Section 4 therefore treats G, the orbit occupations, and their elements as coupled components of one evolving symbolic state.

## 4 DYNAMIC SPACE-GROUP CRYSTAL GENERATION

DynaCrys separates crystal generation into two stages. A symbolic diffusion model first samples a protostructure containing the space group, Wyckoff-row occupations, and their elements. Conditioned on this discrete state, a symmetry-constrained geometry model then generates the lattice and the free coordinates that instantiate the complete crystal.

![](images/f88e7d33d87be9c1fc7fa659845d41991a076d3bf6f3548ab83a07685255f80c.jpg)  
(a)

![](images/356de4d6d0416ce01eb52b3e71811be2462a7e4db280ac4b85fde3a235e7925e.jpg)  
(b)

![](images/6040149ff8474e14bce046c0b6f23eb2a38a1ff495204109379d23eef72752f2.jpg)  
(c)  
Figure 2: Wyckoff positions and crystallographic group–subgroup relations. (a) Selected positions in plane group p4mm (inspired by Jiao et al., 2024). Matching markers denote orbits; the highlighted point, lines, and shaded area show 0D, 1D, and 2D allowed regions of motion. In 4e, 4 is the orbit multiplicity and e an identifier local to that space group. (b) Removing the mirror constraint in the maximal t-subgroup step $P m  P 1$ maps the $P m$ 1b occupation to P1 1a and splits the Pm 2c orbit into two independent P1 1a occupations. Dashed circles mark pre-transition positions; arrows show independent motion. (c) The one-hop neighborhood of space group No. 225 in the undirected crystallographic group–subgroup graph. Solid and dashed edges denote maximal translationengleiche (t) and klassengleiche (k) relations, respectively; node labels give International space-group numbers.

## 4.1 PROTOSTRUCTURE STATE AND SHARED SYMMETRY REPRESENTATION

Let G denote the space-group vocabulary supported by the model. A protostructure P (Goodall et al., 2022) is

$$
P = \big (G, K, \{(Z _ {i}, r _ {i}) \} _ {i = 1} ^ {K} \big),\tag{1}
$$

where $G \in { \mathcal { G } }$ is the space group, K is the number of orbit occupations, $r _ { i } \in \mathcal { R } _ { G }$ is a Wyckoff row, and $Z _ { i }$ is the element assigned to that occupation. The occupations form an unordered multiset, the same row may occur more than once, and $P$ contains neither a lattice nor free coordinates.

The symbolic diffusion represents $P$ with a fixed-width padded clean state $x _ { 0 }$ . At noise level t, the corresponding state is

$$
x _ {t} = \big (G _ {t}, K _ {t}, \{(m _ {i, t}, Z _ {i, t}, y _ {i, t}) \} _ {i = 1} ^ {M} \big).\tag{2}
$$

Here $m _ { i , t }$ marks an active or padded slot, $Z _ { i , t }$ is the corresponding element or padding symbol, and $y _ { i , t } \in \mathbb { R } ^ { d }$ is a noisy Wyckoff-row vector. $\mathbf { A } \mathbf { t } t = 0$ , the active slots encode the occupations of $P$ and the remaining slots are padding. The noisy state $x _ { t }$ need not decode directly to a legal protostructure.

Because the row vocabulary $\mathcal { R } _ { G }$ depends on $G ,$ , DynaCrys represents space groups and Wyckoff rows with a shared symmetry codebook containing vectors $c _ { G }$ and $c _ { G , r }$ . The codebook is pretrained from crystallographic descriptors. Its row vectors serve as the clean centers of the continuous row channel and as the tied vectors of the space-group-conditional row head. The geometry model also receives the space-group and row codebook embeddings as conditioning features. At each diffusion step, $c _ { G _ { t } }$ represents the current noisy space group $\hat { G _ { t } }$ . The shared codebook therefore provides a common representation of space-group-specific Wyckoff vocabularies across the symbolic and geometry stages. Appendix C provides details of the codebook construction.

## 4.2 COUPLED SYMBOLIC DIFFUSION

Forward corruption. The symbolic forward process is a diffusion process defined by a family of marginal kernels $q _ { t } ( x _ { t } \mid x _ { 0 } )$ (Austin et al., 2021). Its space-group channel mixes a structured

transition with a reset to the training distribution:

$$
q _ {t} ^ {G} (G _ {t} \mid G _ {0}) = \lambda_ {t} R _ {t} (G _ {t} \mid G _ {0}) + (1 - \lambda_ {t}) \pi_ {G} (G _ {t}).\tag{3}
$$

The transition $R _ { t }$ diffuses over the undirected graph induced by maximal translationengleiche and klassengleiche group–subgroup relations on ${ \mathcal { G } } .$ . This graph supplies the transition geometry of the space-group corruption; the reset component makes the terminal distribution independent of $G _ { 0 }$

After drawing $G _ { t }$ , the forward process samples $K _ { t }$ and partitions the M slots into survivors, births, and padding. Survivors retain a corrupted signal from distinct clean occupations, whereas birth rows are drawn from the vocabulary of the current $G _ { t } ;$ ; the row vectors and elements are then corrupted conditionally on this partition. This construction accommodates a changing number of occupations and defines the same marginal kernel for training-time corruption and sampling-time re-noising. Further details on the channel distributions and noise schedules are provided in Appendix B.

Set denoising network. The denoiser represents $x _ { t }$ by one global token for $\left( \boldsymbol { G } _ { t } , \boldsymbol { K } _ { t } , t \right)$ and M orbit-slot tokens containing $( m _ { i , t } , Z _ { i , t } , y _ { i , t } )$ . A Transformer encoder (Vaswani et al., 2017) processes these tokens without slot positional encodings, making its slot outputs permutation equivariant. Global and slot-wise heads predict the clean state as

$$
p _ {\theta} (G _ {0} \mid x _ {t}), \qquad p _ {\theta} (K _ {0} \mid x _ {t}), \qquad \left\{p _ {i} ^ {\mathrm{act}} (\cdot \mid x _ {t}), p _ {i} (r \mid G, x _ {t}), p _ {i} (Z \mid G, r, x _ {t}) \right\} _ {i = 1} ^ {M}.\tag{4}
$$

Here $p _ { \theta } ( G _ { 0 } \mid x _ { t } )$ and $p _ { \theta } ( K _ { 0 } \mid x _ { t } )$ are the global predictions of the clean space group and orbit count. For slot $i , p _ { i } ^ { \mathrm { a c t } }$ is the binary active-state distribution: values 1 and 0 denote an occupied and padded slot, respectively. The row head $p _ { i } ( r \mid G , x _ { t } )$ assigns probability only to valid rows $r \in { \mathcal { R } } _ { G }$ and uses their shared-codebook vectors as classifier weights. The element head $p _ { i } ( Z \mid G , r , x _ { t } )$ predicts the element.

Training objective. The symbolic model predicts $x _ { 0 }$ with the set objective

$$
\begin{array}{c} \mathcal {L} _ {\text {sym}} = \mathcal {L} _ {G} + w _ {K} \mathcal {L} _ {K} + w _ {m} \mathcal {L} _ {\text {mask}} + w _ {r} \mathcal {L} _ {r} + w _ {Z} \mathcal {L} _ {Z} \\ \qquad + s _ {\text {aux}} \left(w _ {\text {cap}} \mathcal {L} _ {\text {cap}} + w _ {N} \mathcal {L} _ {N} + w _ {\text {comp}} \mathcal {L} _ {\text {comp}}\right). \end{array}\tag{5}
$$

Here $\mathcal { L } _ { G }$ and $\mathcal { L } _ { K }$ are cross-entropies for the global space-group and orbit-count predictions. We first use a Hungarian assignment (Carion et al., 2020) to match the M predicted slots to the $K _ { 0 }$ clean occupations and $M - K _ { 0 }$ padding targets. Writing $\pi ( j )$ for the predicted slot matched to target $j$ , and ${ \mathfrak { S } } _ { M }$ for the set of permutations of the M slots, the optimal assignment is

$$
\begin{array}{l} \pi^ {\star} = \arg \min _ {\pi \in \mathfrak {S} _ {M}} \left[ \sum_ {j = 1} ^ {K _ {0}} C _ {\mathrm{occ}} \big (\pi (j), j \big) + \sum_ {j = K _ {0} + 1} ^ {M} C _ {\mathrm{pad}} \big (\pi (j) \big) \right], \\ C _ {\mathrm{occ}} (i, j) = - w _ {m} \log p _ {i} ^ {\mathrm{act}} (1 \mid x _ {t}) - w _ {r} \log p _ {i} (r _ {j} \mid G _ {0}, x _ {t}) - w _ {Z} \log p _ {i} (Z _ {j} \mid G _ {0}, r _ {j}, x _ {t}), \\ C _ {\mathrm{pad}} (i) = - w _ {m} \log p _ {i} ^ {\mathrm{act}} (0 \mid x _ {t}). \end{array}\tag{6}
$$

Here $C _ { \mathrm { o c c } }$ is the cost of assigning a predicted slot to a clean occupation, whereas $C _ { \mathrm { p a d } }$ is the cost of assigning it to a padding target. After matching, $\mathcal { L } _ { \mathrm { m a s k } }$ is the active-state binary cross-entropy over all matched slots, while $\mathcal { L } _ { r }$ and $\mathcal { L } _ { Z }$ are the row and element negative log-likelihoods over the occupied matches. Among the auxiliary terms, $\mathcal { L } _ { \mathrm { c a p } }$ penalizes excess expected row occupancy, while $\mathcal { L } _ { N }$ and $\mathcal { L } _ { \mathrm { c o m p } }$ match the expected conventional-cell atom count and composition to the clean target. The sampler separately enforces row-capacity limits and the fixed atom-count cap. The row-conditioned element head is refined with an additional identity regularizer. Further details on the prediction heads, assignment costs, loss terms, and optimization settings are provided in Appendix D.

## 4.3 LEGALITY-CONSTRAINED REVERSE SAMPLING

The heads in Eq. (4) define a factorized clean-state distribution, but their independent predictions need not jointly satisfy the model’s symbolic legality constraints. Let $\mathcal { X } _ { \mathrm { l e g a l } }$ denote the corresponding legal set: G must lie in ${ \mathcal { G } } ,$ , exactly $\dot { K }$ slots must be active, every selected row must belong to ${ \mathcal { R } } _ { G }$ and the collection of occupations must satisfy the row-capacity and atom-count constraints. The stochastic decoder targets the factorized distribution conditioned on this set,

$$
\widetilde {p} _ {\theta} (x _ {0} \mid x _ {t}) \propto p _ {\theta} ^ {\mathrm{fac}} (x _ {0} \mid x _ {t}) \mathbf {1} [ x _ {0} \in \mathcal {X} _ {\mathrm{legal}} ].\tag{7}
$$

Here $p _ { \theta } ^ { \mathrm { f a c } }$ is the factorized distribution induced by the heads in Eq. (4), 1[·] is the legality indicator, and $\widetilde { p } _ { \theta }$ is the resulting distribution restricted to and renormalized over $\mathcal { X } _ { \mathrm { l e g a l } }$

Direct normalization of $\mathrm { E q . } ( 7 )$ over $\mathcal { X } _ { \mathrm { l e g a l } }$ would require summing over a combinatorial number of legal symbolic states. Instead, let $a _ { i }$ be the active logit of slot $i ,$ let $\omega _ { i } = \exp ( a _ { i } )$ , and define the elementary symmetric polynomial

$$
e_{K}(\boldsymbol {\omega}) = \sum_{\substack{A\subseteq \{1,\ldots ,M\} \\ |A| = K}}\prod_{i\in A}\omega_{i}.
$$

After drawing G, the decoder samples the orbit count K and active-slot set A according to

$$
\begin{array}{r l} & q _ {\mathrm{prop}} (K \mid x _ {t}) \propto p _ {\theta} (K _ {0} = K \mid x _ {t}) e _ {K} (\pmb {\omega}), \\ & q _ {\mathrm{prop}} (A \mid K, x _ {t}) = \frac {\prod_ {i \in A} \omega_ {i}}{e _ {K} (\pmb {\omega})} \qquad (| A | = K). \end{array}\tag{8}
$$

The $e _ { K }$ factors cancel when the two proposal distributions are multiplied. After sampling $G , K ,$ , the active set, and the selected rows, the decoder rejects skeletons that violate these constraints and draws their elements after acceptance.

Proposition 1. Conditional on acceptance, the stochastic decoder returns an exact draw from $\widetilde { p } _ { \theta } ( \cdot \mid x _ { t } )$ without evaluating its global normalizer.

Appendix E gives the derivation and complete sampling procedure. Reverse generation repeatedly predicts a legal clean state and then applies the same marginal forward kernel at the next lower noise level:

$$
\hat {x} _ {0} ^ {(t)} \sim \widetilde {p} _ {\theta} (\cdot | x _ {t}), \qquad x _ {t - 1} \sim q _ {t - 1} (\cdot | \hat {x} _ {0} ^ {(t)}) (t > 0).\tag{9}
$$

$\mathbf { A } \mathbf { t } t = 0$ , removing inactive slots from $\hat { x } _ { 0 } ^ { ( 0 ) }$ and disregarding slot order yields the final protostructure $P .$ The space group is thus resampled jointly with the other symbolic variables throughout the reverse trajectory rather than fixed in advance.

## 4.4 SYMMETRY-CONSTRAINED GEOMETRY GENERATION

The final protostructure P specifies the space group, Wyckoff occupations, and composition. The geometry stage generates a lattice compatible with the crystal family of $G$ and the free fractional coordinates of one representative point, or orbit anchor, per occupied orbit.

Geometry denoising. Building on the continuous diffusion framework of DiffCSP++ (Jiao et al., 2024), an atom-level message-passing network operates on the full conventional cell reconstructed from the occupied orbit anchors and is conditioned on P, the diffusion time, and the shared symmetry codebook. Let $b _ { t }$ denote the noisy lattice representation and $X _ { t }$ the noisy full-cell fractional coordinates. The two heads minimize

$$
\begin{array}{l} \mathcal {L} _ {\mathrm{lat}} = \mathbb {E} \Big [ \| \epsilon_ {G} - \widehat {\epsilon} _ {\theta} (b _ {t}, X _ {t}, P, t) \| _ {2} ^ {2} \Big ], \qquad \epsilon_ {G} = \Pi_ {G} ^ {\mathrm{lin}} \epsilon , \\ \mathcal {L} _ {\mathrm{coord}} = \mathbb {E} \Big [ \big \| \Pi_ {\mathcal {A} (P)} (\widehat {u} _ {\theta} (X _ {t}, b _ {t}, P, t) - u _ {\mathrm{wn}} ^ {*} (X _ {t}, X _ {0}; \sigma_ {t})) \big \| _ {2} ^ {2} \Big ]. \end{array}\tag{10}
$$

Here $\epsilon \sim \mathcal { N } ( 0 , I )$ is standard Gaussian lattice noise, $\epsilon _ { G } = \Pi _ { G } ^ { \mathrm { l i n } } \epsilon$ is its projection onto the crystalfamily subspace, and $\widehat { \epsilon } _ { \theta }$ is the lattice-noise prediction. The clean full-cell fractional coordinates are denoted by $X _ { 0 } , \sigma _ { t }$ is the coordinate-noise scale, and $u _ { \mathrm { w n } } ^ { * }$ is the wrapped-normal denoising target. The coordinate head predicts the denoising field $\widehat { u } _ { \theta }$ . Finally, $\Pi _ { \boldsymbol { A } ( \boldsymbol { P } ) }$ projects a full-cell coordinate field onto $\mathcal A ( P )$ , the free degrees of freedom of the orbit anchors specified by $P .$

Symmetry-constrained sampling. At every reverse step, the lattice representation is projected to the subspace compatible with the crystal family of G. The anchor coordinates are updated only along their allowed degrees of freedom and expanded through the corresponding Wyckoff operations into complete atomic orbits. By construction, every intermediate geometry is invariant under the operations of the decoded space group G. Further details on the lattice representation, geometry objectives, and reverse sampling procedure are provided in Appendix F.

## 5 EVALUATION

## 5.1 EVALUATION SETUP

We evaluate unconditional crystal generation on MP-20 (Xie et al., 2022). Its training partition is used to train DynaCrys and as the reference set for novelty. Each evaluated set contains approximately 10,000 candidates. Using relatively large and similar generation budgets reduces finite-sample variation.

Generated structures are relaxed and then evaluated for energy above the convex hull, novelty with respect to the training partition, uniqueness within the generated set, and post-relaxation space-group symmetry. We apply the same relaxation, hull, structure-matching, and symmetry-analysis settings to all available methods so that differences in these downstream choices do not obscure the comparison. CHGNet (Deng et al., 2023) provides the primary relaxation endpoint, and we independently repeat the complete relaxation and analysis pipeline using MACE-MP-0 (Batatia et al., 2025). The two engines are treated as separate evaluation rulers.

Following the criterion used by MatterGen (Zeni et al., 2025), we define the stable–unique–novel rate, SUN@τ, as the fraction of generated candidates that are stable at threshold $\tau \left( e _ { \mathrm { h u l l } } \le { \tau } \right)$ , unique, and novel. SSUN@τ additionally requires the relaxed structure to exhibit nontrivial (non-P1) spacegroup symmetry. We report the strict threshold $\tau = 0$ and the metastable threshold τ = 0.1 eV/atom. Space groups used for the main SSUN comparison are identified at symprec= 0.1 Å. Full metric definitions and denominator conventions are given in Appendix G.

We compare with DiffCSP (Jiao et al., 2023), MatterGen (Zeni et al., 2025), FlowMM (Miller et al., 2024), DiffCSP++ (Jiao et al., 2024), SymmCD (Levy et al., 2025), WyFormer (Kazeev et al., 2025), and SGEquiDiff (Chang et al., 2025). Publicly released samples are used when available; SGEquiDiff is sampled from its released checkpoint. All baseline values in this comparison are obtained under the common evaluation protocol.

For readability, Table 1 separates the evaluated generators by whether they explicitly represent crystallographic symmetry. Generators in the second block use a space group, Wyckoff description, or crystallographic template; those in the first do not.

## 5.2 STABLE, SYMMETRIC, AND NOVEL MATERIAL DISCOVERY

The core comparison reports SUN and SSUN at both stability thresholds together with the median relaxed $e _ { \mathrm { h u l l } }$ . Reporting both stability thresholds separates the strict-stability candidates from the broader metastable regime; the median $e _ { \mathrm { h u l l } }$ characterizes the typical energetic quality of the relaxed population. The canonical DynaCrys configuration is the reference model throughout the paper; DynaCrys-B and DynaCrys-C share its architecture and differ only in the row-capacity rule and symbolic training schedule specified in Appendix D.4.

Across both evaluation engines, all three DynaCrys configurations outperform every baseline on SUN@0 and SSUN@0, and occupy the top three positions in the explicit-symmetry block on SUN@0.1 and SSUN@0.1. All three configurations also have lower median $e _ { \mathrm { h u l l } }$ than every explicit symmetry baseline under both engines, while DynaCrys-C ranks first overall.

To test whether DynaCrys uses the evolving symbolic state when updating the space group, we replace the learned proposal for G at every reverse step with the empirical space-group marginal of the training set, leaving the rest of the sampler unchanged. For the canonical configuration, SUN@0 falls from 9.28% to 3.01% with the generation seed held fixed. This degradation supports conditioning the space-group proposal on the evolving symbolic state. Results across all three configurations are reported in Appendix K.

## 5.3 SAMPLE QUALITY AND RELAXED STABILITY

We complement the SUN and SSUN rates with standard crystal-generation proxy metrics (Xie et al., 2022): structural and compositional validity, coverage recall and precision, distributional distances for density and the number of distinct elements, the Template U.N. rate in crystallographic-template space, the effective number of generated space groups $\begin{array} { r } { \dot { N } _ { \mathrm { e f f } } ^ { G } = \exp ( - \sum _ { g } \dot { p } _ { g } \log \dot { p _ { g } } ) } \end{array}$ (Betala et al.,

Table 1: Stable, symmetric, and novel material discovery under two independent relaxation-andevaluation engines. SUN and SSUN are reported in percent; median $e _ { \mathrm { h u l l } }$ is in eV/atom. The two engine panels are separate rulers. DynaCrys models and SGEquiDiff report means over five sampling runs; the other rows are single evaluated sets. Within each symmetry-representation block, bold and underline denote the best and second-best result in each column, respectively.

<table><tr><td colspan="6">CHGNet endpoint</td></tr><tr><td>Method</td><td>SUN@0</td><td>SSUN@0</td><td>SUN@0.1</td><td>SSUN@0.1</td><td>Med.  $e_{hull}$ </td></tr><tr><td colspan="6">Without explicit symmetry representation</td></tr><tr><td>DiffCSP</td><td>8.53</td><td>7.10</td><td>48.48</td><td>36.45</td><td>0.0772</td></tr><tr><td>MatterGen</td><td>8.10</td><td>7.27</td><td>54.37</td><td>45.16</td><td>0.0710</td></tr><tr><td>FlowMM</td><td>7.20</td><td>5.95</td><td>43.83</td><td>31.65</td><td>0.0865</td></tr><tr><td colspan="6">With explicit symmetry representation</td></tr><tr><td>DiffCSP++</td><td>7.71</td><td>7.64</td><td>37.95</td><td>37.31</td><td>0.1069</td></tr><tr><td>SymmCD</td><td>7.34</td><td>7.18</td><td>33.11</td><td>32.02</td><td>0.1153</td></tr><tr><td>WyFormer</td><td>6.76</td><td>6.69</td><td>33.28</td><td>32.11</td><td>0.1302</td></tr><tr><td>SGEquiDiff</td><td>8.45</td><td>8.31</td><td>38.00</td><td>36.38</td><td>0.0819</td></tr><tr><td>DynaCrys</td><td>9.39</td><td>9.31</td><td>41.49</td><td>40.12</td><td>0.0719</td></tr><tr><td>DynaCrys-B</td><td>9.34</td><td>9.24</td><td>40.76</td><td>39.32</td><td>0.0729</td></tr><tr><td>DynaCrys-C</td><td>9.18</td><td>9.10</td><td>41.32</td><td>39.87</td><td>0.0599</td></tr><tr><td colspan="6">MACE-MP-0 endpoint</td></tr><tr><td>Method</td><td>SUN@0</td><td>SSUN@0</td><td>SUN@0.1</td><td>SSUN@0.1</td><td>Med.  $e_{hull}$ </td></tr><tr><td colspan="6">Without explicit symmetry representation</td></tr><tr><td>DiffCSP</td><td>8.56</td><td>7.15</td><td>43.89</td><td>34.24</td><td>0.0878</td></tr><tr><td>MatterGen</td><td>7.84</td><td>7.01</td><td>49.20</td><td>41.49</td><td>0.0796</td></tr><tr><td>FlowMM</td><td>7.22</td><td>6.05</td><td>38.65</td><td>29.63</td><td>0.0991</td></tr><tr><td colspan="6">With explicit symmetry representation</td></tr><tr><td>DiffCSP++</td><td>7.93</td><td>7.87</td><td>34.69</td><td>34.40</td><td>0.1218</td></tr><tr><td>SymmCD</td><td>7.88</td><td>7.79</td><td>30.04</td><td>29.69</td><td>0.1276</td></tr><tr><td>WyFormer</td><td>6.43</td><td>6.40</td><td>29.66</td><td>29.09</td><td>0.1527</td></tr><tr><td>SGEquiDiff</td><td>9.11</td><td>8.98</td><td>35.28</td><td>34.51</td><td>0.0883</td></tr><tr><td>DynaCrys</td><td>9.55</td><td>9.44</td><td>38.17</td><td>37.24</td><td>0.0796</td></tr><tr><td>DynaCrys-B</td><td>9.26</td><td>9.19</td><td>37.59</td><td>36.69</td><td>0.0803</td></tr><tr><td>DynaCrys-C</td><td>9.61</td><td>9.53</td><td>38.69</td><td>37.67</td><td>0.0616</td></tr></table>

2025), and relaxed stability. Together, these quantities check whether strong discovery performance is accompanied by chemically valid samples, broad coverage of the reference distribution, diverse crystallographic templates and space groups, and favorable relaxed energies.

Overall, the DynaCrys models combine strong sample quality with leading relaxed stability. Table 2 shows that structural validity and coverage are near saturation across the comparison. All three DynaCrys configurations exceed every baseline on strict relaxed stability, while DynaCrys-C ranks second overall at the metastable threshold. The canonical DynaCrys configuration attains a lower density-distribution distance than every baseline except DiffCSP++ (Jiao et al., 2024), which uses fixed crystallographic templates sampled from the training set, and a lower element-count distance than every baseline except WyFormer. DynaCrys-C attains the lowest element-count distance overall. The joint discovery gains in Table 1 are accompanied by high relaxed stability and near-saturated structural validity and coverage. The DynaCrys models also remain competitive in compositional validity, distributional agreement, and crystallographic-template discovery.

## 5.4 RELAXATION-INDUCED STRUCTURAL DISPLACEMENT

The preceding metrics characterize discovery and sample quality, but not how far a generated geometry moves during relaxation. We therefore compare each as-generated structure with its independently relaxed endpoint under both evaluation engines. This analysis characterizes the geometric response to relaxation and is kept separate from the discovery table so that energetic quality and structural displacement are not conflated.

Table 2: Sample quality and relaxed stability under the primary evaluation ruler. Compositional validity uses the CDVAE convention. $d _ { \rho }$ and $d _ { N _ { \mathrm { e l } } }$ are Wasserstein distances. U.N. is the templatelevel unique-and-novel rate. RelStab is the fraction of the generation budget below the indicated hull threshold before uniqueness and novelty are required. Eff. SGs denotes the effective number of generated space groups; for context, the MP-20 test reference has Eff. $\mathrm { S G s } = 4 8 . 5 9$ . The three DynaCrys models and SGEquiDiff report means over five sampling runs; the remaining methods are single evaluated sets. Within each symmetry-representation block, bold and underline mark the best and second-best.

<table><tr><td rowspan="2">Method</td><td colspan="2">Validity (%)</td><td colspan="2">Distribution</td><td colspan="2">Symmetry</td><td colspan="2">RelStab (%)</td><td colspan="2">Coverage (%)</td></tr><tr><td>Struct. ↑</td><td>Comp. ↑</td><td> $d_{\rho}$  ↓</td><td> $d_{N_{\text{el}}}$  ↓</td><td>U.N. (%) ↑</td><td>Eff. SGs</td><td>@0↑</td><td>@0.1↑</td><td>Cov.R ↑</td><td>Cov.P ↑</td></tr><tr><td colspan="11">Without explicit symmetry representation</td></tr><tr><td>DiffCSP</td><td>100.00</td><td>83.22</td><td>0.5726</td><td>0.3031</td><td>8.03</td><td>20.04</td><td>11.23</td><td>59.10</td><td>99.77</td><td>99.80</td></tr><tr><td>MatterGen</td><td>99.98</td><td>83.26</td><td>0.2464</td><td>0.1710</td><td>10.75</td><td>27.71</td><td>9.88</td><td>63.32</td><td>99.68</td><td>99.72</td></tr><tr><td>FlowMM</td><td>99.25</td><td>81.84</td><td>0.2303</td><td>0.1498</td><td>5.69</td><td>18.75</td><td>9.74</td><td>54.94</td><td>99.69</td><td>99.61</td></tr><tr><td colspan="11">With explicit symmetry representation</td></tr><tr><td>DiffCSP++</td><td>99.91</td><td>85.12</td><td>0.0877</td><td>0.3781</td><td>5.40</td><td>49.97</td><td>9.95</td><td>47.96</td><td>99.79</td><td>99.41</td></tr><tr><td>SymmCD</td><td>98.54</td><td>86.27</td><td>0.3168</td><td>0.3856</td><td>10.29</td><td>48.07</td><td>10.26</td><td>44.26</td><td>99.78</td><td>99.24</td></tr><tr><td>WyFormer</td><td>99.84</td><td>82.65</td><td>0.3272</td><td>0.0551</td><td>19.50</td><td>47.71</td><td>8.80</td><td>41.84</td><td>99.79</td><td>99.00</td></tr><tr><td>SGEquiDiff</td><td>99.50</td><td>86.13</td><td>0.2766</td><td>0.0983</td><td>14.02</td><td>49.25</td><td>12.39</td><td>54.65</td><td>99.76</td><td>99.14</td></tr><tr><td>DynaCrys</td><td>99.97</td><td>83.36</td><td>0.2102</td><td>0.0585</td><td>12.59</td><td>47.60</td><td>13.54</td><td>58.32</td><td>99.71</td><td>99.31</td></tr><tr><td>DynaCrys-B</td><td>99.97</td><td>82.77</td><td>0.2035</td><td>0.0581</td><td>13.19</td><td>46.86</td><td>13.59</td><td>57.82</td><td>99.70</td><td>99.32</td></tr><tr><td>DynaCrys-C</td><td>99.95</td><td>83.30</td><td>0.2462</td><td>0.0539</td><td>10.91</td><td>47.73</td><td>14.28</td><td>62.68</td><td>99.70</td><td>99.42</td></tr></table>

Table 3: Mean RMSD $( \mathring \mathrm { A } )$ between each as-generated structure and its geometry-relaxed endpoint, evaluated over structure pairs for which a structural correspondence is found. Matched is the percentage of evaluated pairs with such a correspondence. CHGNet and MACE-MP-0 define separate relaxation endpoints. Multi-run entries are means over five sampling runs; the remaining methods are single evaluated sets. Within each symmetry-representation block, bold and underline denote the best and second-best result in each column, respectively.

<table><tr><td rowspan="2">Method</td><td colspan="2">CHGNet</td><td colspan="2">MACE-MP-0</td></tr><tr><td>Mean RMSD ↓</td><td>Matched (%) ↑</td><td>Mean RMSD ↓</td><td>Matched (%) ↑</td></tr><tr><td colspan="5">Without explicit symmetry representation</td></tr><tr><td>DiffCSP</td><td>0.1955</td><td>98.38</td><td>0.2179</td><td>97.42</td></tr><tr><td>MatterGen</td><td>0.0956</td><td>99.50</td><td>0.1012</td><td>99.40</td></tr><tr><td>FlowMM</td><td>0.2293</td><td>96.46</td><td>0.2503</td><td>95.08</td></tr><tr><td colspan="5">With explicit symmetry representation</td></tr><tr><td>DiffCSP++</td><td>0.2061</td><td>95.29</td><td>0.2063</td><td>94.18</td></tr><tr><td>SymmCD</td><td>0.3772</td><td>85.27</td><td>0.3756</td><td>84.30</td></tr><tr><td>WyFormer</td><td>0.1911</td><td>95.54</td><td>0.1871</td><td>94.92</td></tr><tr><td>SGEquiDiff</td><td>0.1901</td><td>91.38</td><td>0.1916</td><td>90.22</td></tr><tr><td>DynaCrys</td><td>0.1717</td><td>96.18</td><td>0.1735</td><td>95.43</td></tr><tr><td>DynaCrys-B</td><td>0.1722</td><td>96.05</td><td>0.1739</td><td>95.34</td></tr><tr><td>DynaCrys-C</td><td>0.1641</td><td>96.65</td><td>0.1655</td><td>95.87</td></tr></table>

In Table 3, all three DynaCrys models achieve lower mean RMSD than every baseline except MatterGen while maintaining high matched-pair rates, indicating that their generated structures remain comparatively close to the relaxed endpoints.

## 5.5 QUALITY–EFFICIENCY TRADE-OFF

Same-machine sampling times are available for SGEquiDiff, SymmCD, WyFormer, DynaCrys, and DynaCrys-small. The canonical DynaCrys configuration serves as the quality reference, whereas

Table 4: Quality–efficiency comparison under the primary evaluation ruler for methods with samemachine timing. SUN and SSUN are percentages, median $e _ { \mathrm { h u l l } }$ is in eV/atom, and time is in seconds per structure for complete generation, before relaxation. Multi-run quality entries are means over five sampling runs; the others are single evaluated sets. Bold: best among the compared methods.

<table><tr><td>Method</td><td>SUN@0</td><td>SSUN@0</td><td>SUN@0.1</td><td>SSUN@0.1</td><td>Med.  $e_{hull}$ </td><td>Time</td></tr><tr><td>SGEquiDiff</td><td>8.45</td><td>8.31</td><td>38.00</td><td>36.38</td><td>0.0819</td><td>0.1670</td></tr><tr><td>SymmCD</td><td>7.34</td><td>7.18</td><td>33.11</td><td>32.02</td><td>0.1153</td><td>0.2380</td></tr><tr><td>WyFormer</td><td>6.76</td><td>6.69</td><td>33.28</td><td>32.11</td><td>0.1302</td><td>0.4760</td></tr><tr><td>DynaCrys</td><td>9.39</td><td>9.31</td><td>41.49</td><td>40.12</td><td>0.0719</td><td>0.2199</td></tr><tr><td>DynaCrys-small</td><td>9.23</td><td>9.16</td><td>40.89</td><td>39.54</td><td>0.0742</td><td>0.1383</td></tr></table>

DynaCrys-small uses a smaller hidden dimension and fewer layers in the crystal-geometry model while retaining the same symbolic generator.

Reducing the size of the crystal-geometry model makes DynaCrys-small 1.59× faster while retaining close SUN and SSUN values at both stability thresholds. DynaCrys-small exceeds every baseline in this comparison on all four SUN/SSUN columns while maintaining a low median $e _ { \mathrm { h u l l } }$

The sensitivity of the SUN rates to the number of geometry reverse steps is reported in Appendix J.

## 6 LIMITATIONS AND CONCLUSION

Limitations. As in prior computational crystal-generation work, our stability assessments rely on computational screening proxies. In our evaluation, hull distances are referenced to a finite snapshot of known structures. A low $e _ { \mathrm { h u l l } }$ does not by itself imply that a structure can be synthesized experimentally. The models in this comparison represent infinite, fully ordered crystals at zero temperature; defects, disorder, and finite-temperature effects lie outside the modeled scope.

Conclusion. DynaCrys makes the space group part of the evolving generative state, allowing it to be revised jointly with Wyckoff occupations and elements throughout symbolic generation. A legality-constrained stochastic decoder connects this state to a symmetry-constrained crystal-geometry model. Across both evaluation engines, the DynaCrys models lead symmetry-aware generators in stable–unique–novel discovery, both overall and under the additional requirement of nontrivial post relaxation symmetry. They also enable fast sampling while generating structures with consistently low relaxation-induced structural displacements. Together, these results demonstrate that dynamic space-group diffusion provides an effective foundation for symmetry-aware crystal generation.

## ACKNOWLEDGMENTS

Computational resources used in this work were provided by NVIDIA. We thank Kelvin Lee and Logan Ward for helpful discussions, and Dallas Foster for assistance with compute scheduling.

Large language models assisted with manuscript drafting and editing and research code development; the authors verified all results and claims and take full responsibility for the work.

## REFERENCES

M. I. Aroyo (ed.). International Tables for Crystallography: Space-group symmetry, volume A. International Union of Crystallography, Chester, England, 2nd edition, December 2016. ISBN 9780470974230. doi: 10.1107/97809553602060000114. URL https://it.iucr.org/Ac/.

Jacob Austin, Daniel D. Johnson, Jonathan Ho, Daniel Tarlow, and Rianne van den Berg. Structured denoising diffusion models in discrete state-spaces. In Advances in Neural Information Processing Systems, volume 34, 2021.

Hartmut Bärnighausen. Group-subgroup relations between space groups: a useful tool in crystal chemistry. MATCH Communications in Mathematical Chemistry, 9:139–175, 1980.

Ilyes Batatia, Philipp Benner, Yuan Chiang, Alin M. Elena, Dávid P. Kovács, Janosh Riebesell, Xavier R. Advincula, Mark Asta, Matthew Avaylon, William J. Baldwin, et al. A foundation model for atomistic materials chemistry. The Journal ofChemical Physics, 163(18):184110, 2025. doi: 10.1063/5.0297006.

Siddharth Betala, Samuel P. Gleason, Ali Ramlaoui, Andy Xu, Georgia Channing, Daniel Levy, Clémentine Fourrier, Nikita Kazeev, Chaitanya K. Joshi, Sékou-Oumar Kaba, Félix Therrien, Alex Hernandez-Garcia, Rocío Mercado, N. M. Anoop Krishnan, and Alexandre Duval. LeMat-GenBench: A unified evaluation framework for crystal generative models. arXiv preprint arXiv:2512.04562, 2025.

Nicolas Carion, Francisco Massa, Gabriel Synnaeve, Nicolas Usunier, Alexander Kirillov, and Sergey Zagoruyko. End-to-end object detection with transformers. In Computer Vision – ECCV 2020, volume 12346 of Lecture Notes in Computer Science, pp. 213–229. Springer, 2020. doi: 10.1007/978-3-030-58452-8\_13.

Rees Chang, Angela Pak, Alex Guerra, Ni Zhan, Nick Richardson, Elif Ertekin, and Ryan P. Adams. Space group equivariant crystal diffusion. In Advances in Neural Information Processing Systems, volume 38, 2025.

Rees Chang, Andrew Novick, Ryan P. Adams, and Elif Ertekin. SLayerGen: a crystal generative model for all space and layer groups. arXiv preprint arXiv:2605.08262, 2026.

Jacob K. Christopher, Stephen Baek, and Ferdinando Fioretto. Constrained synthesis with projected diffusion models. In Advances in Neural Information Processing Systems, volume 37, 2024.

Bowen Deng, Peichen Zhong, KyuJung Jun, Janosh Riebesell, Kevin Han, Christopher J. Bartel, and Gerbrand Ceder. CHGNet as a pretrained universal neural network potential for chargeinformed atomistic modelling. Nature Machine Intelligence, 5:1031–1041, 2023. doi: 10.1038/ s42256-023-00716-3.

Filip Ekström Kelvinius, Oskar B. Andersson, Abhijith S. Parackal, Dong Qian, Rickard Armiento, and Fredrik Lindsten. WyckoffDiff – a generative diffusion model for crystal symmetry. In Proceedings of the 42nd International Conference on Machine Learning (ICML), 2025.

Scott Fredericks, Kevin Parrish, Dean Sayre, and Qiang Zhu. PyXtal: A Python library for crystal structure generation and symmetry analysis. Computer Physics Communications, 261:107810, 2021. doi: 10.1016/j.cpc.2020.107810.

Rhys E. A. Goodall, Abhijith S. Parackal, Felix A. Faber, Rickard Armiento, and Alpha A. Lee. Rapid discovery of stable materials by coordinate-free coarse graining. Science Advances, 8(30): eabn4117, 2022. doi: 10.1126/sciadv.abn4117.

Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising diffusion probabilistic models. In Advances in Neural Information Processing Systems, volume 33, 2020.

Anubhav Jain, Shyue Ping Ong, Geoffroy Hautier, Wei Chen, William Davidson Richards, Stephen Dacek, Shreyas Cholia, Dan Gunter, David Skinner, Gerbrand Ceder, and Kristin A. Persson. Commentary: The Materials Project: A materials genome approach to accelerating materials innovation. APL Materials, 1(1):011002, 2013. doi: 10.1063/1.4812323.

Rui Jiao, Wenbing Huang, Peijia Lin, Jiaqi Han, Pin Chen, Yutong Lu, and Yang Liu. Crystal structure prediction by joint equivariant diffusion. In Advances in Neural Information Processing Systems, volume 36, 2023.

Rui Jiao, Wenbing Huang, Yu Liu, Deli Zhao, and Yang Liu. Space group constrained crystal generation. In International Conference on Learning Representations (ICLR), 2024.

Nikita Kazeev, Wei Nong, Ignat Romanov, Ruiming Zhu, Andrey E Ustyuzhanin, Shuya Yamazaki, and Kedar Hippalgaonkar. Wyckoff transformer: Generation of symmetric crystals. In Forty-second International Conference on Machine Learning, 2025. URL https://openreview.net/ forum?id=eFHfRQRjJo.

Daniel Levy, Siba Smarak Panigrahi, Sékou-Oumar Kaba, Qiang Zhu, Kin Long Kelvin Lee, Mikhail Galkin, Santiago Miret, and Siamak Ravanbakhsh. SymmCD: Symmetry-preserving crystal generation with diffusion models. In International Conference on Learning Representations (ICLR), 2025.

Ilya Loshchilov and Frank Hutter. Decoupled weight decay regularization. In International Conference on Learning Representations, 2019. URL https://openreview.net/forum?id= Bkg6RiCqY7.

Benjamin Kurt Miller, Ricky T. Q. Chen, Anuroop Sriram, and Brandon M. Wood. FlowMM: Generating materials with Riemannian flow matching. In Proceedings of the 41st International Conference on Machine Learning (ICML), 2024.

Hunter Nisonoff, Junhao Xiong, Stephan Allenspach, and Jennifer Listgarten. Unlocking guidance for discrete state-space diffusion and flow models. In International Conference on Learning Representations (ICLR), 2025.

Shyue Ping Ong, William Davidson Richards, Anubhav Jain, Geoffroy Hautier, Michael Kocher, Shreyas Cholia, Dan Gunter, Vincent L. Chevrier, Kristin A. Persson, and Gerbrand Ceder. Python Materials Genomics (pymatgen): A robust, open-source Python library for materials analysis. Computational Materials Science, 68:314–319, 2013. doi: 10.1016/j.commatsci.2012.10.028.

Ethan Perez, Florian Strub, Harm de Vries, Vincent Dumoulin, and Aaron Courville. FiLM: Visual reasoning with a general conditioning layer. In Proceedings of the AAAI Conference on Artificial Intelligence, 2018.

Laura Ruple, Luca Torresi, Henrik Schopmans, and Pascal Friederich. Symmetry-aware Bayesian flow networks for crystal generation. npj Computational Materials, 12:182, 2026. doi: 10.1038/ s41524-026-02140-8.

Atsushi Togo, Kohei Shinohara, and Isao Tanaka. Spglib: a software library for crystal symmetry search. Science and Technology of Advanced Materials: Methods, 4(1):2384822, 2024. doi: 10.1080/27660400.2024.2384822.

Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, and Illia Polosukhin. Attention is all you need. In Advances in Neural Information Processing Systems, volume 30, pp. 5998–6008, 2017.

Luhuan Wu, Brian L. Trippe, Christian A. Naesseth, David M. Blei, and John P. Cunningham. Practical and asymptotically exact conditional sampling in diffusion models. In Advances in Neural Information Processing Systems, volume 36, 2023.

Tian Xie, Xiang Fu, Octavian-Eugen Ganea, Regina Barzilay, and Tommi Jaakkola. Crystal diffusion variational autoencoder for periodic material generation. In International Conference on Learning Representations (ICLR), 2022.

Claudio Zeni, Robert Pinsler, Daniel Zügner, Andrew Fowler, Matthew Horton, Xiang Fu, Zilong Wang, Aliaksandra Shysheya, Jonathan Crabbé, Shoko Ueda, Roberto Sordillo, Lixin Sun, Jake Smith, Bichlien Nguyen, Hannes Schulz, Sarah Lewis, Chin-Wei Huang, Ziheng Lu, Yichi Zhou, Han Yang, Hongxia Hao, Jielan Li, Chunlei Yang, Wenjie Li, Ryota Tomioka, and Tian Xie. A generative model for inorganic materials design. Nature, 639:624–632, 2025. doi: 10.1038/s41586-025-08628-5.

Biao Zhang and Rico Sennrich. Root mean square layer normalization. In Advances in Neural Information Processing Systems, volume 32, 2019.

## A SYMBOLIC STATE SPACE AND LEGALITY

This appendix defines the finite state space of the symbolic model and the legal clean states used by the decoder.

## A.1 SYMBOLIC STATE SPACE

Let

$$
\mathcal {G} = \{G: n _ {G} ^ {\mathrm{train}} > 0 \}
$$

be the model vocabulary of 168 training-supported space groups. Using PyXtal’s space group and Wyckoff position tables (Fredericks et al., 2021), we construct the crystallographic row catalogue and associated symmetry operations for all 230 space groups, with $\mathcal { R } _ { G }$ denoting the valid Wyckoff rows of group G. Across this catalogue there are 1,731 valid $( G , r )$ pairs, and the row table for each space group is padded to width 27.

The symbolic state uses $M = 2 0$ orbit slots. A clean state has

$$
G \in \mathcal {G}, \qquad K \in \{1, \dots , M \}, \qquad \sum_ {i = 1} ^ {M} m _ {i} = K.
$$

Each active slot has $r _ { i } \in \mathcal { R } _ { G }$ and carries a categorical element label $Z _ { i } \in { \mathcal { Z } }$ , while inactive slots use separate PAD symbols. Noisy states replace the row index by the continuous row vector $y _ { i }$ defined in Appendix B.

## A.2 CRYSTALLOGRAPHIC TABLES

The symbolic and geometry stages share the following crystallographic metadata for each valid $( G , r ) { \dot { : } }$

<table><tr><td>Symbol</td><td>Meaning</td></tr><tr><td> $\mu_{G,r}$ </td><td>multiplicity in the conventional cell</td></tr><tr><td> $\text{dof}_{G,r}$ </td><td>number of free anchor coordinates</td></tr><tr><td> $s_{G,r}$ </td><td>site-symmetry label</td></tr><tr><td> $e_{G,r}$ </td><td>enumeration within  $(G, s_{G,r})$ </td></tr></table>

The valid-row mask restricts every space-group-conditional row distribution to $\mathcal { R } _ { G }$ . Multiplicity enters the atom-count constraint, while the remaining metadata parameterize the shared symmetry codebook and the geometry model. The configuration-specific capacity $u _ { G , r }$ is defined below.

## A.3 CAPACITY AND LEGAL CLEAN STATES

For the canonical DynaCrys configuration, let $q _ { 0 . 9 9 } ^ { \mathrm { t r a i n } } ( G , r )$ be the 99th percentile of the withinstructure repetition count of row $( G , r )$ , computed on the training partition. Let $b _ { G , r } = \lfloor N _ { \operatorname* { m a x } } / \mu _ { G , r } \rfloor$ be the largest occupation compatible with a cap of $N _ { \mathrm { m a x } } = 8 0$ atoms in the conventional cell. The resulting capacity is

$$
u _ {G, r} = \left\{ \begin{array}{l l} 0, & r \notin \mathcal {R} _ {G}, \\ 1, & \operatorname{dof} _ {G, r} = 0 \text {or} q _ {0. 9 9} ^ {\text {train}} (G, r) \text {is unavailable}, \\ \max \bigl \{1, \min \bigl (\lceil q _ {0. 9 9} ^ {\text {train}} (G, r) \rceil , b _ {G, r} \bigr) \bigr \}, & \text {otherwise}. \end{array} \right.\tag{11}
$$

The alternative reported configurations use the multiplicity-based capacity rule in Appendix D.4; Table 5 records the configuration differences.

Write a padded clean state as $x _ { 0 } = ( G , K , A , R , Z )$ , where $A \subseteq \{ 1 , \ldots , M \}$ is the active-slot set and $R = ( r _ { i } ) _ { i \in A } , Z = ( Z _ { i } ) _ { i \in A }$ . Define the number of active occupations assigned to row r by

$$
n _ {r} (A, R) = \sum_ {i \in A} \mathbf {1} [ r _ {i} = r ].
$$

For a chosen capacity table u, the legal clean-state set in Eq. (7) is

$$
\mathcal {X} _ {\text {legal}} \equiv \mathcal {X} _ {\text {legal}} (u) = \left\{ \begin{array}{l l} (G, K, A, R, Z): & G \in \mathcal {G}, \quad | A | = K, \\ (r _ {i}, Z _ {i}) \in \mathcal {R} _ {G} \times \mathcal {Z} & \forall i \in A, \\ n _ {r} (A, R) \leq u _ {G, r} & \forall r \in \mathcal {R} _ {G}, \\  \sum_ {i \in A} \mu_ {G, r _ {i}} \leq N _ {\max} \end{array} \right\}.\tag{12}
$$

## B FORWARD CORRUPTION KERNELS

The symbolic forward process is a family of marginal kernels $q _ { t } ( x _ { t } \mid x _ { 0 } )$ . At each noise level it samples

$$
G _ {t} \longrightarrow K _ {t} \longrightarrow \text { survivor - birth - PAD   partition } \longrightarrow \{(m _ {i, t}, Z _ {i, t}, y _ {i, t}) \} _ {i = 1} ^ {M}.
$$

The same family is used for training-time corruption and reverse-time re-noising.

## B.1 TRAINING PRIORS

All reset and birth distributions are estimated on the training partition. Writing $n _ { G } , n _ { G , r }$ , and $n _ { Z }$ for the corresponding counts,

$$
\pi_ {G} (G) = \frac {n _ {G}}{\sum_ {G ^ {\prime} \in \mathcal {G}} n _ {G ^ {\prime}}}, \qquad \pi_ {Z} (Z) = \frac {n _ {Z}}{\sum_ {Z ^ {\prime} \in \mathcal {Z}} n _ {Z ^ {\prime}}}.\tag{13}
$$

The row prior is smoothed within the valid vocabulary of each group:

$$
\pi_ {R} (r \mid G) = \frac {n _ {G , r} + 1}{\sum_ {r ^ {\prime} \in \mathcal {R} _ {G}} (n _ {G , r ^ {\prime}} + 1)}, \qquad r \in \mathcal {R} _ {G}.\tag{14}
$$

For the orbit count, let ${ \widehat { p } } _ { \mathrm { t r a i n } } ( K \mid G )$ and $\widehat { p } _ { \mathrm { t r a i n } } ( K )$ be the space-group-conditional and global empirical distributions. We use

$$
\pi_ {K} (K \mid G) = (1 - \rho_ {G}) \widehat {p} _ {\mathrm{train}} (K \mid G) + \rho_ {G} \widehat {p} _ {\mathrm{train}} (K), \qquad \rho_ {G} = \frac {\alpha_ {K}}{n _ {G} + \alpha_ {K}}, \quad \alpha_ {K} = 2 0.\tag{15}
$$

Here $\alpha _ { K } = 2 0$ is a smoothing pseudo-count controlling shrinkage toward the global orbit-count distribution.

## B.2 SPACE-GROUP GRAPH AND KERNEL

The graph on $\mathcal { G }$ contains the maximal translationengleiche and klassengleiche group–subgroup relations, with edge directions removed and self-relations omitted. Let A be its adjacency matrix, $\widetilde { A } = A + I , D = \mathrm { d i a g } ( \widetilde { A } \mathbf { 1 } )$ , and

$$
W _ {\mathcal {G}} = D ^ {- 1} \widetilde {A}, \qquad Q = W _ {\mathcal {G}} - I, \qquad R _ {s} = \exp (\beta_ {\max} s Q), \quad \beta_ {\max} = 4,\tag{16}
$$

where $s = t / T$ . The space-group channel is

$$
q _ {t} ^ {G} (G _ {t} \mid G _ {0}) = \lambda_ {G} (s) R _ {s} (G _ {t} \mid G _ {0}) + \left[ 1 - \lambda_ {G} (s) \right] \pi_ {G} (G _ {t}).\tag{17}
$$

## B.3 ORBIT-COUNT AND SLOT CHANNELS

Given the sampled group, the orbit count follows

$$
q _ {t} ^ {K} (K _ {t} \mid K _ {0}, G _ {t}) = \lambda_ {K} (s) \delta_ {K _ {0}} (K _ {t}) + \left[ 1 - \lambda_ {K} (s) \right] \pi_ {K} (K _ {t} \mid G _ {t}).\tag{18}
$$

The number of surviving clean occupations is

$$
S _ {t} \sim \operatorname{Binomial} (\min (K _ {0}, K _ {t}), \alpha_ {S} (s)).\tag{19}
$$

The $S _ { t }$ survivors are matched to distinct clean occupations sampled uniformly without replacement. Together with $K _ { t } - S _ { t }$ births, they are placed uniformly among the M slots; the remaining slots are PAD.

Let $c _ { G , r }$ and $c _ { \mathrm { p a d } }$ be the row and padding vectors of the shared codebook in Appendix C. For each slot,

$$
y _ {i, t} = \mu_ {i, t} + \sigma_ {y} (s) \epsilon_ {i}, \qquad \epsilon_ {i} \sim \mathcal {N} (0, I _ {d}),\tag{20}
$$

with

$$
\mu_ {i, t} = \left\{ \begin{array}{l l} \sqrt {\bar {\alpha} _ {y} (s)}   c _ {G _ {0}, r _ {i} ^ {0}}, & \text {surviv} \\ c _ {G _ {t}, r _ {i} ^ {\text {birth}}}, \quad r _ {i} ^ {\text {birth}} \sim \pi_ {R} (\cdot \mid G _ {t}), & \text {birth}, \\ c _ {\text {pad}}, & \text {PAD}. \end{array} \right.
$$

$$
r _ {i} ^ {0}\tag{21}
$$

At survivor slots, elements follow

$$
q _ {t} ^ {Z} (Z _ {i, t} \mid Z _ {i} ^ {0}) = \alpha_ {Z} (s) \delta_ {Z _ {i} ^ {0}} (Z _ {i, t}) + \big [ 1 - \alpha_ {Z} (s) \big ] \pi_ {Z} (Z _ {i, t}).\tag{22}
$$

Birth elements are drawn from $\pi _ { Z }$ , while PAD slots carry the element PAD symbol.

## B.4 SCHEDULES AND TERMINAL PRIOR

The discrete channels share a quadratic retention schedule, and the row channel uses a cosine signal schedule:

$$
\begin{array}{c} \lambda_ {G} (s) = \lambda_ {K} (s) = \alpha_ {S} (s) = \alpha_ {Z} (s) = (1 - s) ^ {2}, \\ \bar {\alpha} _ {y} (s) = \cos^ {2} \left(\frac {\pi s}{2}\right), \qquad \sigma_ {y} (s) = \sqrt {1 - \bar {\alpha} _ {y} (s)}. \end{array}\tag{23}
$$

Here $\bar { \alpha } _ { y } ( s )$ is the retained row-signal power and $\sigma _ { y } ( s )$ is the row-noise scale. The training horizon is $T = 1 0 0 0 \colon$ at generation time, the reverse sampler operates at 200 noise levels arranged in descending order along this schedule.

At s = 1, all clean-state retention terms vanish. The terminal state can therefore be sampled directly as

$$
\begin{array}{l l} G _ {T} \sim \pi_ {G}, \qquad K _ {T} \sim \pi_ {K} (\cdot \mid G _ {T}), & A _ {T} \sim \text {Unif} \{A \subseteq \{1, \ldots , M \}: | A | = K _ {T} \}, \\ r _ {i, T} \sim \pi_ {R} (\cdot \mid G _ {T}), \qquad Z _ {i, T} \sim \pi_ {Z}, & y _ {i, T} = c _ {G _ {T}, r _ {i, T}} + \epsilon_ {i} (i \in A _ {T}). \end{array}\tag{24}
$$

Here $m _ { i , T } = \mathbf { 1 } [ i \in A _ { T } ]$ ]. On PAD slots, $y _ { i , T } = c _ { \mathrm { p a d } } + \epsilon _ { i } ,$ , and $Z _ { i , T }$ is the element PAD symbol. This distribution contains no dependence on x and is the starting distribution of the reverse sampler.

## C SHARED SYMMETRY CODEBOOK

The codebook maps space groups and space-group-specific Wyckoff rows into a common vector space. It is constructed once, frozen, and shared by the symbolic and geometry stages.

## C.1 SPACE-GROUP AND ROW REPRESENTATIONS

For a symmetry operation $g = \left( R \mid \tau \right)$ in the fractional-coordinate basis, define

$$
\phi (g) = [ \operatorname{vec} (R), \tau \bmod 1, \det R, \operatorname{tr} R ] \in \mathbb {R} ^ {1 4}.\tag{25}
$$

A shared operation encoder $e _ { \phi }$ maps these features to $\mathbb { R } ^ { d }$ . Let $S _ { G }$ denote the operation set of space group G. A learned map $f _ { G }$ produces the space-group embedding from the pooled operation features:

$$
c _ {G} = f _ {G} [ \mathrm{mean} _ {g \in S _ {G}} e _ {\phi} (g) \parallel \max _ {g \in S _ {G}} e _ {\phi} (g) ].\tag{26}
$$

For row $r ,$ let $\mathcal { C } _ { G , : }$ <sub>r</sub> be its orbit-generating coset representatives and $\mathcal { H } _ { G , r }$ the stabilizer of its representative. A learned map $f _ { R }$ produces the row embedding from the space-group embedding, operation-derived features, and row metadata:

$$
\begin{array}{c} c _ {G, r} = f _ {R} \Big [ c _ {G}, \text {mean} _ {g \in \mathcal {C} _ {G, r}} e _ {\phi} (g), \text {mean} _ {g \in \mathcal {H} _ {G, r}} e _ {\phi} (g), \\ \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \\ \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qend{array}\tag{27}
$$

Here $e _ { G , r }$ enumerates rows within the same (G, site-symmetry) class. The codebook width is $d = 1 2 8$ , and each metadata embedding has width 16. A separately initialized $c _ { \mathrm { p a d } }$ represents padded rows.

## C.2 PRETRAINING AND FREEZING

Pretraining has two stages. The first fits deterministic crystallographic labels from operation-derived representations. From $c _ { G }$ , the model predicts the space-group type, crystal system, centering, and point group; an operation-only row representation predicts the number of free coordinates and the site-symmetry label. The sum of these cross-entropies is denoted by $\mathcal { L } _ { \mathrm { s t r u c t } }$

The second stage freezes the symmetry-operation encoder and the space-group encoder and refines the modules that construct the row embeddings. A row center is corrupted with the row-channel cosine schedule in Eq. (23),

$$
\widetilde {c} _ {G, r} = \sqrt {\bar {\alpha} _ {y} (s)} c _ {G, r} + \sqrt {1 - \bar {\alpha} _ {y} (s)} \epsilon , \qquad \epsilon \sim \mathcal {N} (0, I _ {d}),
$$

and retrieved among the valid rows of the same group with a cosine-softmax loss

$$
\mathcal {L} _ {\mathrm{retr}} = - \log \frac {\exp (\cos (\widetilde {c} _ {G , r} , c _ {G , r}) / \tau_ {\mathrm{retr}})}{\sum_ {r ^ {\prime} \in \mathcal {R} _ {G}} \exp (\cos (\widetilde {c} _ {G , r} , c _ {G , r ^ {\prime}}) / \tau_ {\mathrm{retr}})},
$$

where $\tau _ { \mathrm { r e t r } }$ is the retrieval temperature. Distinct rows within a group are separated by

$$
\mathcal{L}_{\mathrm{sep}} = \max_{\substack{G, r\neq r^{\prime}\\ r,r^{\prime}\in \mathcal{R}_{G}}}\big[\mathrm{ReLU}(\cos (c_{G,r},c_{G,r^{\prime}}) - m)\big]^{2}.\tag{28}
$$

The second-stage objective is

$$
\mathcal {L} _ {\mathrm{cb}} = \mathcal {L} _ {\mathrm{retr}} + \lambda_ {\mathrm{sep}} \mathcal {L} _ {\mathrm{sep}}.\tag{29}
$$

The shared training settings are summarized below.

<table><tr><td>Setting</td><td>Value</td></tr><tr><td>operation / codebook width</td><td>128 / 128</td></tr><tr><td>metadata width</td><td>16</td></tr><tr><td>steps per stage</td><td>3,000</td></tr><tr><td>optimizer</td><td>AdamW (Loshchilov &amp; Hutter, 2019) with cosine decay</td></tr><tr><td>learning rate</td><td> $3 \times 10^{-3}$ </td></tr><tr><td>stage-1 / stage-2 weight decay</td><td>0 / 0.01</td></tr><tr><td>retrieval temperature / noise draws</td><td>0.1 / 4</td></tr><tr><td>separation margin m / weight  $\lambda_{\text{sep}}$ </td><td>0.5 / 1</td></tr></table>

After training, every nonzero vector is normalized as

$$
c \leftarrow \sqrt {d} \frac {c}{\| c \| _ {2}},\tag{30}
$$

so each vector has unit root-mean-square coordinate magnitude. The resulting $c _ { G } , c _ { G , r }$ , and $c _ { \mathrm { p a d } }$ tables are frozen.

## C.3 USE IN DYNACRYS

The frozen $c _ { G _ { t } }$ represents the current noisy space group in the symbolic denoiser. The row vectors $c _ { G , r }$ serve both as centers of the continuous row channel and as the tied vectors of the space-groupconditional row head. The accepted $c _ { G }$ and $c _ { G , r }$ also condition the geometry model. The three reported DynaCrys configurations and their geometry stage use the same frozen codebook.

## D SYMBOLIC DENOISER AND TRAINING

This appendix specifies the set denoiser, its prediction heads, and the objective summarized in Section 4.2.

## D.1 PERMUTATION-EQUIVARIANT SET DENOISER

The noisy state is encoded as one global token and M orbit-slot tokens:

$$
h _ {\mathrm{global}} ^ {\mathrm{in}} = \mathrm{MLP} [ c _ {G _ {t}}, e _ {K _ {t}}, e _ {t} ], \qquad h _ {i} ^ {\mathrm{in}} = \mathrm{MLP} [ e _ {m _ {i}}, e _ {Z _ {i}}, y _ {i}, e _ {t}, c _ {G _ {t}} ].\tag{31}
$$

Here $e _ { t }$ is a sinusoidal time embedding passed through an MLP. A Transformer encoder processes the tokens without slot positional encodings. Its slot outputs are therefore equivariant to permutations of the orbit occupations, while the global output is invariant to those permutations.

Linear heads on the global output predict $G _ { 0 }$ and $K _ { 0 }$ . A slot-wise active head predicts whether each output corresponds to an occupied orbit or padding. The remaining slot heads predict its Wyckoff row and element.

## D.2 ROW AND ELEMENT HEADS

For a candidate space group G, the row head classifies only over $\mathcal { R } _ { G }$ . Its logits are tied to the shared codebook with RMS normalization (Zhang & Sennrich, 2019):

$$
\begin{array}{r l} & {\ell_ {i, r} ^ {(G)} = \frac {\widehat {q} _ {i} ^ {\top} \widehat {c} _ {G , r}}{\tau} + b _ {G, r},} \\ & {\widehat {q} _ {i} = \mathrm{normalize} (\mathrm{RMSNorm} (W _ {q} h _ {i}) + g _ {y} (t) \lambda_ {y} \mathrm{RMSNorm} (y _ {i}))  ,} \end{array}\tag{32}
$$

where $\widehat { c } _ { G , r } =$ normalize $( c _ { G , r } ) , \tau$ and $\lambda _ { y }$ are learned scalars, $b _ { G , r }$ is a row bias, $s = t / T$ , and $g _ { y } ( t ) = \sqrt { \bar { \alpha } _ { y } ( s ) }$ . The invalid-row logits are masked before the row-wise softmax. During training, the clean space group $G _ { 0 }$ determines the row vocabulary ${ \mathcal { R } } _ { G _ { 0 } } ;$ ; during sampling, the row head is evaluated over $\mathcal { R } _ { G }$ for each proposed clean space group G.

The element head conditions its logits on the selected $( G , r )$ through feature-wise linear modulation (FiLM) (Perez et al., 2018):

$$
\ell_ {i} ^ {Z} (G, r) = [ 1 + \gamma_ {\mathrm{raw}} (c _ {G, r}) ] \odot W _ {Z} h _ {i} + \beta (c _ {G, r}),\tag{33}
$$

where a shared MLP produces $\gamma _ { \mathrm { r a w } }$ and $\beta$ from the row code. The modulation is initialized at the identity. Its regularizer is

$$
\mathcal {L} _ {\mathrm{FiLM}} = \lambda_ {\mathrm{FiLM}} \frac {1}{| \mathcal {Z} |} \underset {(G, r) \text {valid}} {\text {mean}} \left(\| \gamma_ {\mathrm{raw}} (c _ {G, r}) \| _ {2} ^ {2} + \| \beta (c _ {G, r}) \| _ {2} ^ {2}\right).\tag{34}
$$

Here $| \mathcal { Z } |$ is the element vocabulary size.

## D.3 SET OBJECTIVE AND ASSIGNMENT

The clean-state prediction loss is

$$
\begin{array}{c} \mathcal {L} _ {\mathrm{sym}} = \mathcal {L} _ {G} + w _ {K} \mathcal {L} _ {K} + w _ {m} \mathcal {L} _ {\mathrm{mask}} + w _ {r} \mathcal {L} _ {r} + w _ {Z} \mathcal {L} _ {Z} \\ + s _ {\mathrm{aux}} \left(w _ {\mathrm{cap}} \mathcal {L} _ {\mathrm{cap}} + w _ {N} \mathcal {L} _ {N} + w _ {\mathrm{comp}} \mathcal {L} _ {\mathrm{comp}}\right). \end{array}\tag{35}
$$

The global losses are the clean-target cross-entropies $\mathcal { L } _ { G } ~ = ~ - \log p _ { \theta } ( G _ { 0 } ~ \vert ~ x _ { t } )$ and $\begin{array} { r l } { \mathcal { L } _ { K } } & { { } = } \end{array}$ − log p<sub>θ</sub>( $K _ { 0 } \ | \ x _ { t } )$ for the predicted space-group and orbit-count distributions, respectively. For the slot losses, a Hungarian assignment aligns the M predictions with the $K _ { 0 }$ clean occupations and $M - K _ { 0 }$ padding targets. The assignment cost is

$$
\begin{array}{l} C _ {\mathrm{occ}} (i, j) = - w _ {m} \log \sigma (a _ {i}) - w _ {r} \log p _ {i} (r _ {j} \mid G _ {0}) - w _ {Z} \log p _ {i} (Z _ {j} \mid G _ {0}, r _ {j}), \\ C _ {\mathrm{pad}} (i) = - w _ {m} \log (1 - \sigma (a _ {i})). \end{array}\tag{36}
$$

After assignment, $\mathcal { L } _ { \mathrm { m a s k } }$ is the binary cross-entropy between each slot’s active-state prediction and its matched target. The losses $\mathcal { L } _ { r }$ and $\mathcal { L } _ { Z }$ are cross-entropies between the predicted row and element distributions and their respective clean targets over the matched occupied slots.

Table 5: Differences among the three reported symbolic configurations. All other symbolic-model settings are shared.

<table><tr><td>Configuration</td><td>Capacity rule</td><td>Backbone steps</td><td>Element-head steps</td></tr><tr><td>DynaCrys</td><td>training-set 99th percentile</td><td>100,000</td><td>20,000</td></tr><tr><td>DynaCrys-B</td><td>multiplicity-based</td><td>100,000</td><td>20,000</td></tr><tr><td>DynaCrys-C</td><td>multiplicity-based</td><td>150,000</td><td>40,000</td></tr></table>

The auxiliary losses are computed from the expected row occupations $\begin{array} { r } { \widehat { n } _ { r } = \sum _ { i } p _ { i } ^ { \mathrm { a c t } } p _ { i } ( r \mid G _ { 0 } ) , } \end{array}$

$$
\begin{array}{l} \mathcal {L} _ {\mathrm{cap}} = \sum_ {r} \mathrm{ReLU} (\widehat {n} _ {r} - u _ {G _ {0}, r}) ^ {2}, \\ \mathcal {L} _ {N} = (\widehat {N} - N _ {\mathrm{sym}, 0}) ^ {2}, \\ \text {where} \quad \widehat {N} = \sum_ {i} p _ {i} ^ {\mathrm{act}} \sum_ {r} p _ {i} (r \mid G _ {0}) \mu_ {G _ {0}, r}. \\ \mathcal {L} _ {\mathrm{comp}} = \sum_ {a} (\widehat {C} _ {a} - C _ {0, a}) ^ {2}, \\ \text {where} \quad \widehat {C} _ {a} = \sum_ {i} p _ {i} ^ {\mathrm{act}} \sum_ {r} p _ {i} (r \mid G _ {0}) \mu_ {G _ {0}, r} p _ {i} (a \mid G _ {0}, r). \end{array}\tag{37}
$$

(38)

Here $u _ { G _ { 0 } , r }$ is the permitted occupation count, $\mu _ { G _ { 0 } , r }$ is the Wyckoff multiplicity, and $\widehat { N }$ and $N _ { \mathrm { s y m , 0 } }$ are the expected and clean conventional-cell atom counts, respectively. Likewise, $\widehat { C } _ { a }$ and $C _ { 0 , a }$ are the expected and clean multiplicity-weighted counts of element $a .$ The decoder in Appendix E separately enforces the row-capacity limits and its fixed atom-count cap.

## D.4 TRAINING SETTINGS

The symbolic denoiser is trained with Eq. (35). The row-conditioned element head is then refined while all other parameters are frozen, using

$$
\mathcal {L} _ {\mathrm{refine}} = \mathcal {L} _ {\mathrm{sym}} + \mathcal {L} _ {\mathrm{FiLM}}.\tag{39}
$$

The reported configurations differ only in their capacity rule and symbolic training schedule. Under the multiplicity-based rule, a valid row has capacity

$$
u _ {G, r} ^ {\text {mult}} = \left\{ \begin{array}{l l} 1, & \text {dof} _ {G, r} = 0, \\ \max \{1, \lfloor N _ {\text {max}} / \mu_ {G, r} \rfloor \}, & \text {dof} _ {G, r} > 0. \end{array} \right.
$$

Table 5 summarizes the differences.

Table 6 lists the architecture and optimization settings shared by all three configurations.

Table 6: Symbolic-denoiser architecture and optimization settings.

<table><tr><td>Architecture</td><td>Value</td><td>Optimization</td><td>Value</td></tr><tr><td>hidden width</td><td>512</td><td>optimizer</td><td>AdamW</td></tr><tr><td>layers / attention heads</td><td>8 / 8</td><td>peak learning rate</td><td> $3 \times 10^{-4}$ </td></tr><tr><td>FFN width / dropout</td><td> $4d_h/0$ </td><td>weight decay / grad. clip</td><td>0.01 / 1.0</td></tr><tr><td>time / K / mask / element emb.</td><td>128 / 32 / 16 / 64</td><td>batch size</td><td>256</td></tr><tr><td>orbit slots M</td><td>20</td><td>learning-rate schedule</td><td>2,000-step warmup; cosine to  $0.05 \times$  peak</td></tr><tr><td>FiLM hidden width</td><td>128</td><td></td><td></td></tr><tr><td>core loss weights</td><td> $w_K = w_m = w_r = w_Z = 1$ </td><td>auxiliary ramp</td><td>5,000 steps</td></tr><tr><td>auxiliary weights</td><td> $w_{cap} = 0.1, w_N = w_{comp} = 0.01$ </td><td> $\lambda_{\text{FiLM}}$ </td><td> $10^{-4}$ </td></tr></table>

## E LEGALITY-CONSTRAINED DECODING

## E.1 CONSTRAINED TARGET

Fix a noisy state $x _ { t } ,$ and abbreviate the denoiser outputs in Eq. (4) as $p _ { G } ( G ) , p _ { K } ( K )$ , active probabilities $\pi _ { i } ,$ , row distributions $p _ { i } ( r \mid G )$ , and element conditionals $p _ { i } ( Z \mid G , r )$ . For a clean symbolic state $x _ { 0 } = ( G , K , A , { \bf r } , { \bf Z } )$ with active-slot set $A \subseteq \{ 1 , \dots , M \}$ , the factorized joint distribution is

$$
p _ {\theta} ^ {\text { fac }} (x _ {0} \mid x _ {t}) = p _ {G} (G)   p _ {K} (K) \prod_ {i \in A} \pi_ {i}   p _ {i} (r _ {i} \mid G)   p _ {i} (Z _ {i} \mid G, r _ {i}) \prod_ {i \notin A} (1 - \pi_ {i}).\tag{40}
$$

Its joint score is $S _ { \theta } ( x _ { 0 } \mid x _ { t } ) = \log p _ { \theta } ^ { \mathrm { f a c } } ( x _ { 0 } \mid x _ { t } )$ . Given the legal set $\mathcal { X } _ { \mathrm { l e g a l } }$ from Section 4.3, the stochastic decoder targets the constrained distribution

$$
\widetilde {p} _ {\theta} (x _ {0} \mid x _ {t}) = \frac {p _ {\theta} ^ {\mathrm{fac}} (x _ {0} \mid x _ {t}) \mathbf {1} [ x _ {0} \in \mathcal {X} _ {\mathrm{legal}} ]}{\sum_ {x \in \mathcal {X} _ {\mathrm{legal}}} p _ {\theta} ^ {\mathrm{fac}} (x \mid x _ {t})}.\tag{41}
$$

For the decoder comparison, we use a constrained maximum a posteriori (MAP) comparator that retains the top five candidates under $p _ { G }$ and $p _ { K }$ , respectively, and performs deterministic constrained search over the resulting G–K pairs.

## E.2 ELEMENTARY-SYMMETRIC STOCHASTIC PROPOSAL

Write $\omega _ { i } = \pi _ { i } / ( 1 - \pi _ { i } ) = \exp ( a _ { i } )$ , where $a _ { i }$ is the active logit. The elementary symmetric polynomial

$$
e_{k}(\boldsymbol {\omega}) = \sum_{\substack{A\subseteq \{1,\ldots ,M\} \\ |A| = k}}\prod_{i\in A}\omega_{i}\tag{42}
$$

normalizes the distribution over size-k active sets. It is evaluated by the recursion

$$
F _ {i} (k) = F _ {i + 1} (k) + \omega_ {i} F _ {i + 1} (k - 1), \qquad F _ {M + 1} (0) = 1, \quad F _ {M + 1} (k > 0) = 0,\tag{43}
$$

for which $F _ { 1 } ( k ) = e _ { k } ( \omega )$ . The same table gives the conditional inclusion probability

$$
\operatorname * {P r} (i \in A \mid k \text {   active   slots   remain }) = \frac {\omega_ {i} F _ {i + 1} (k - 1)}{F _ {i} (k)}.\tag{44}
$$

The proposal draws $G \sim p _ { G }$ , draws K with probability proportional to $p _ { K } ( K ) e _ { K } ( \omega )$ , draws A from

$$
q (A \mid K) = \frac {\prod_ {i \in A} \omega_ {i}}{e _ {K} (\boldsymbol {\omega})} \quad \text { for } | A | = K,\tag{45}
$$

and then draws each $r _ { i } \sim p _ { i } ( \cdot \mid G )$

## E.3 EXACTNESS

We prove Proposition 1. Let $s = ( G , K , A , \mathbf { r } )$ denote the symbolic skeleton, and let $\boldsymbol { S } _ { \mathrm { l e g a l } }$ be the projection of $\mathcal { X } _ { \mathrm { l e g a l } }$ onto these variables. Because $\begin{array} { r } { \sum _ { Z \in \mathcal { Z } } p _ { i } \dot { ( \mathcal { Z } \mid G , r _ { i } ) } = 1 } \end{array}$ for every occupied slot, marginalizing Eq. (40) over Z gives

$$
p _ {\theta} ^ {\mathrm{skel}} (s \mid x _ {t}) = c _ {0} p _ {G} (G) p _ {K} (K) \prod_ {i \in A} \omega_ {i} p _ {i} (r _ {i} \mid G), \qquad c _ {0} = \prod_ {i = 1} ^ {M} (1 - \pi_ {i}).\tag{46}
$$

Let $\begin{array} { r } { Z _ { K } = \sum _ { k } p _ { K } ( k ) e _ { k } ( \omega ) } \end{array}$ . One proposal attempt has density

$$
\begin{array}{r l} & q (s) = p _ {G} (G) \frac {p _ {K} (K) e _ {K} (\pmb {\omega})}{Z _ {K}} \frac {\prod_ {i \in A} \omega_ {i}}{e _ {K} (\pmb {\omega})} \prod_ {i \in A} p _ {i} (r _ {i} \mid G) \\ & \qquad = \frac {p _ {\theta} ^ {\mathrm{skel}} (s \mid x _ {t})}{Z _ {K} c _ {0}}. \end{array}\tag{47}
$$

Table 7: Decoder comparison with both decoders using the same pre-refinement symbolic checkpoint and generation seed. The stochastic decoder samples the constrained target, whereas constrained MAP performs deterministic constrained search over top-ranked G and K candidates. U and N use the successfully realized, geometry-relaxed structures as their denominator; RelStab and SUN use the generation budget. Rates are percentages; higher is better except for median e<sub>hull</sub>.

<table><tr><td rowspan="2">Decoder</td><td rowspan="2">U (rel.) ↑</td><td rowspan="2">N (rel.) ↑</td><td colspan="2"> $e_{\text{hull}} \leq 0$ </td><td colspan="2"> $e_{\text{hull}} \leq 0.1$ </td><td rowspan="2">Med.  $e_{\text{hull}} \downarrow$ </td></tr><tr><td>RelStab ↑</td><td>SUN ↑</td><td>RelStab ↑</td><td>SUN ↑</td></tr><tr><td>Stochastic constrained</td><td>96.74</td><td>84.32</td><td>13.34</td><td>9.34</td><td>58.65</td><td>41.89</td><td>0.0706</td></tr><tr><td>Constrained MAP</td><td>84.71</td><td>76.02</td><td>16.57</td><td>8.02</td><td>62.90</td><td>33.48</td><td>0.0543</td></tr></table>

The elementary-symmetric factors therefore cancel, and the proposal is proportional to the unconstrained skeleton marginal. Conditioning an attempt on $s \in S _ { \mathrm { l e g a l } }$ cancels the remaining constant:

$$
\operatorname * {P r} (s \mid s \in \mathcal {S} _ {\mathrm{legal}}) = \frac {p _ {\theta} ^ {\mathrm{skel}} (s \mid x _ {t}) \mathbf {1} [ s \in \mathcal {S} _ {\mathrm{legal}} ]}{\sum_ {s ^ {\prime} \in \mathcal {S} _ {\mathrm{legal}}} p _ {\theta} ^ {\mathrm{skel}} (s ^ {\prime} \mid x _ {t})}.\tag{48}
$$

After acceptance, drawing each element from $p _ { i } ( \cdot \textit { | G , r _ { i } } )$ restores the full joint distribution in Eq. (41). Thus the accepted output is an exact sample from the constrained target without evaluating its global normalizer.

## E.4 SAMPLING PROCEDURE

For each reverse step, the elementary-symmetric table is computed once. For at most R attempts, the decoder draws $( G , { \bar { K } } , A , \mathbf { r } )$ from the proposal above and checks whether the resulting skeleton lies in $S _ { \mathrm { l e g a l } }$ . On acceptance, it draws Z from the element conditionals and returns the complete clean symbolic state; otherwise it redraws the entire skeleton. If none of the R attempts is accepted, the decoder reports a rejection to the reverse sampler.

## E.5 DECODER COMPARISON

Table 7 compares the two decoders using the same trained symbolic checkpoint. Stochastic constrained decoding gives higher uniqueness and novelty, as well as higher SUN rates at both stability thresholds. Constrained MAP instead gives higher RelStab at both thresholds and a lower median $e _ { \mathrm { h u l l } }$ . This pattern reflects a mode-seeking trade-off: constrained MAP concentrates outputs in a more stable region, whereas stochastic decoding retains higher uniqueness and novelty and yields higher SUN rates.

## F SYMMETRY-CONSTRAINED GEOMETRY GENERATION

The geometry model receives an accepted protostructure $P = ( G , K , \{ ( Z _ { i } , r _ { i } ) \} _ { i = 1 } ^ { K } )$ from the symbolic stage and generates a lattice together with the free fractional coordinates of its occupied Wyckoff orbits. Its symmetry-constrained diffusion of the lattice representation and orbit-anchor coordinates builds on DiffCSP++ (Jiao et al., 2024). Here G determines the lattice subspace, each $r _ { i }$ determines the orbit chart and expansion operators, and the denoiser receives the corresponding element and shared-codebook embeddings.

## F.1 GEOMETRY DENOISER

The denoiser is an atom-level message-passing network over the expanded unit cell. Periodicity enters through Fourier features of fractional-coordinate differences and the current lattice representation. The network also receives the diffusion time and protostructure conditioning. It produces a coordinate denoising field for every atom and a pooled lattice-noise prediction.

## F.2 LATTICE DIFFUSION UNDER CRYSTAL-FAMILY CONSTRAINTS

Let $b \in \mathbb { R } ^ { 6 }$ be the coordinates of log $\sqrt { L L ^ { \top } }$ in an orthonormal basis for symmetric matrices. This rotation-invariant representation is projected onto the crystal-family subspace associated with G by the affine map $\Pi _ { G } ( \dot { b } ) = \Pi _ { G } ^ { \mathrm { l i n } } b + d \dot { G }$ . The forward process is

$$
b _ {t} = \Pi_ {G} \bigl (\sqrt {\bar {\alpha} _ {t}}   b _ {0} + \sqrt {1 - \bar {\alpha} _ {t}}   \epsilon \bigr), \qquad \epsilon_ {G} = \Pi_ {G} ^ {\mathrm{lin}} \epsilon , \quad \epsilon \sim \mathcal {N} (0, I),\tag{49}
$$

and the lattice head minimizes

$$
\mathcal {L} _ {\mathrm{lat}} = \mathbb {E} \left[ \| \epsilon_ {G} - \widehat {\epsilon} _ {\theta} (b _ {t}, X _ {t}, P, t) \| _ {2} ^ {2} \right].\tag{50}
$$

Projection is applied after every noising and reverse update. With the usual DDPM notation (Ho et al., 2020), the reverse step is

$$
b _ {t - 1} = \Pi_ {G} \left[ \frac {1}{\sqrt {\alpha_ {t}}} \left(b _ {t} - \frac {1 - \alpha_ {t}}{\sqrt {1 - \bar {\alpha} _ {t}}} \widehat {\epsilon} _ {\theta}\right) + \sigma_ {t} z \right], \quad \sigma_ {t} ^ {2} = \beta_ {t} \frac {1 - \bar {\alpha} _ {t - 1}}{1 - \bar {\alpha} _ {t}}.\tag{51}
$$

## F.3 ANCHOR-COORDINATE SCORE MATCHING

Each occupied Wyckoff orbit is parameterized by one anchor coordinate. Its Wyckoff affine operators deterministically expand that anchor into the full orbit. During training, coordinate noise and denoising targets are projected onto the free anchor coordinates; during sampling, the predicted field is projected in the same way before the updated anchors are re-expanded.

Let $u _ { \mathrm { w n } } ^ { \ast } ( X _ { t } , X _ { 0 } ; \sigma _ { t } )$ denote the wrapped-normal denoising target on the fractional-coordinate torus under the adopted noise normalization, and let $\Pi _ { \boldsymbol { A } ( \boldsymbol { P } ) }$ project a full-cell field to the anchor chart defined by P. The coordinate objective is

$$
\mathcal {L} _ {\mathrm{coord}} = \mathbb {E} \left[ \left\| \Pi_ {\mathcal {A} (P)} \left(\widehat {u} _ {\theta} (X _ {t}, b _ {t}, P, t) - u _ {\mathrm{wn}} ^ {*} (X _ {t}, X _ {0}; \sigma_ {t})\right) \right\| _ {2} ^ {2} \right].\tag{52}
$$

The reverse process uses a coordinate corrector followed by a joint predictor step for the lattice and coordinates. After each update, orbit expansion reconstructs the complete unit cell, so every intermediate structure obeys the generated space group.

## F.4 ARCHITECTURE AND TRAINING SETTINGS

The geometry model is trained on the conventional-cell lattice and orbit anchors of each training structure. Table 8 lists the settings used by DynaCrys and its smaller size variant, DynaCrys-small.

Table 8: Geometry model architecture and training settings.

<table><tr><td>Architecture</td><td>Value</td><td>Optimization / diffusion</td><td>Value</td></tr><tr><td>DynaCrys width / layers</td><td>512 / 6</td><td>optimizer</td><td>AdamW</td></tr><tr><td rowspan="6">DynaCrys-small width / layers</td><td rowspan="6">256 / 4</td><td>learning rate / weight decay</td><td> $10^{-3}$  /  $10^{-2}$ </td></tr><tr><td>batch size / grad. clip</td><td>128 / 1.0</td></tr><tr><td>warmup / training-step budget</td><td>500 / 60,000</td></tr><tr><td>lattice schedule</td><td>cosine, 1,000 levels</td></tr><tr><td>coordinate noise range</td><td>[0.005, 0.5], 1,000 levels</td></tr><tr><td>corrector coefficient</td><td> $10^{-5}$ </td></tr></table>

## G EVALUATION PROTOCOL

This appendix specifies the common evaluation chain summarized in Section 5.1. All cross-method values are computed from generated structures.

## G.1 RELAXATION AND DOWNSTREAM ANALYSIS

Benchmark and generation budget. We evaluate crystal generation on MP-20 (Xie et al., 2022). The training partition is the novelty reference and the test partition is the coverage reference. Each method contributes approximately 10,000 candidates. The fixed generation budget is 10,000 per run except for WyFormer, whose released set contains 9,999 structures.

Relaxation and stability. Structures are relaxed without symmetry constraints. CHGNet (Deng et al., 2023) is the primary relaxation engine, and the same as-generated structures are independently re-relaxed and analyzed with MACE-MP-0 (Batatia et al., 2025). They define two separate evaluation rulers: values are compared across methods within an engine, not across engines. Energy above the convex hull is evaluated against a fixed, MP2020-corrected DFT hull snapshot from the Materials Project (Jain et al., 2013), dated 2023-02-07. We use thresholds $\tau \in \{ 0 , 0 . 1 \}$ eV/atom and summarize the relaxed population by median e<sub>hull</sub>.

Matching and symmetry. Structural novelty is evaluated against the MP-20 training partition and uniqueness within each generated set using pymatgen’s StructureMatcher (Ong et al., 2013) with ltol= 0.2, stol= 0.3, and angle\_tol= 5<sup>◦</sup>. Coverage uses the MP-20 test partition. Space groups are identified from the relaxed structures with spglib (Togo et al., 2024) through SpacegroupAnalyzer, using symprec= 0.1 Å and angle\_tolerance= 5<sup>◦</sup>. SSUN counts only structures successfully identified as non-P1.

## G.2 METRICS AND ACCOUNTING

For a threshold τ, RelStab@τ counts relaxed structures with $e _ { \mathrm { h u l l } } \le \tau , \mathrm { S U N } @ \tau$ additionally requires uniqueness and novelty, and SSUN@τ further requires a non- $. P 1$ space group.

For each geometry-relaxed structure, a template key comprises the re-identified space group and the multiset of occupied conventional Wyckoff rows; element labels are excluded. Template U.N. counts the distinct keys absent from the MP-20 training-template reference.

The RMSD analysis pairs each as-generated structure with its relaxed endpoint using the MatterGenstyle matching protocol (Zeni et al., 2025). The main-text mean RMSD is averaged over pairs for which a structural correspondence is found; the matched percentage uses all evaluated pairs as its denominator. The CHGNet and MACE-MP-0 endpoint pairs are formed and summarized independently.

## G.3 EVALUATION RUNS AND AGGREGATION

SGEquiDiff and each reported DynaCrys configuration are evaluated over five independent sampling runs and summarized by the arithmetic mean of the per-run metrics, without pooling structures across runs. When dispersion is reported, it is the sample standard deviation of those per-run values. The other baselines are single evaluated sets.

## G.4 TIMING

Sampling time covers each method’s complete generation procedure through the as-generated structure. For DynaCrys, this includes both symbolic generation and symmetry-constrained geometry generation. Time per structure is elapsed generation time divided by the number of requested structures. All timed methods are measured on the same machine with one NVIDIA H100 GPU and 32 physical CPU cores. The baseline timing runs contain 2,000 structures; comparisons are restricted to methods for which this same-machine measurement is available.

## G.5 SYMMETRY SENSITIVITY

Table 9 applies the SSUN symmetry gate with the spglib detection tolerance symprec set to 0.01, 0.05, or 0.1 Å, while angle\_tolerance remains fixed at $5 ^ { \circ }$ . Relaxed structures and their stability, uniqueness, and novelty labels remain fixed; only space-group re-identification changes. Across both evaluation rulers and stability thresholds, SSUN varies by less than one percentage point over this range, and the ordering of the three configurations is unchanged.

Table 9: SSUN (%) across three spglib symprec values. @0 and @0.1 denote the two e<sub>hull</sub> thresholds. Entries are means over five sampling runs; CHGNet and MACE-MP-0 are separate evaluation rulers.

<table><tr><td rowspan="2">Configuration</td><td colspan="3">SSUN@0</td><td colspan="3">SSUN@0.1</td></tr><tr><td>0.01</td><td>0.05</td><td>0.1</td><td>0.01</td><td>0.05</td><td>0.1</td></tr><tr><td colspan="7">CHGNet endpoint</td></tr><tr><td>DynaCrys</td><td>9.19</td><td>9.28</td><td>9.31</td><td>39.35</td><td>39.94</td><td>40.12</td></tr><tr><td>DynaCrys-B</td><td>9.15</td><td>9.22</td><td>9.24</td><td>38.60</td><td>39.10</td><td>39.32</td></tr><tr><td>DynaCrys-C</td><td>9.04</td><td>9.09</td><td>9.10</td><td>39.20</td><td>39.70</td><td>39.87</td></tr><tr><td colspan="7">MACE-MP-0 endpoint</td></tr><tr><td>DynaCrys</td><td>9.41</td><td>9.43</td><td>9.44</td><td>37.04</td><td>37.16</td><td>37.24</td></tr><tr><td>DynaCrys-B</td><td>9.17</td><td>9.18</td><td>9.19</td><td>36.52</td><td>36.62</td><td>36.69</td></tr><tr><td>DynaCrys-C</td><td>9.51</td><td>9.53</td><td>9.53</td><td>37.53</td><td>37.62</td><td>37.67</td></tr></table>

## H ADDITIONAL EVALUATION RESULTS

## H.1 ACROSS-RUN VARIABILITY

The main-text tables report means so that multi-run methods and single evaluated sets share the same presentation. Table 10 provides the corresponding sample standard deviations for methods evaluated over five sampling runs. Each panel uses the same metric definition and evaluation ruler as its main-text counterpart.

Table 10: Across-run mean ± sample standard deviation for the metrics reported in Tables 1, 2, 3, and 4. Rates, validity, coverage, and matched fractions are percentages; median $e _ { \mathrm { h u l l } }$ is in eV/atom, RMSD is in Å, and the two distribution distances retain the units of Table 2; Eff. SGs is an effective count. All entries are computed per run and then averaged without pooling.

<table><tr><td colspan="6">CHGNet discovery and energy</td></tr><tr><td>Method</td><td>SUN@0</td><td>SSUN@0</td><td>SUN@0.1</td><td>SSUN@0.1</td><td>Med.  $e_{hull}$ </td></tr><tr><td>SGEquiDiff</td><td> $8.45 \pm 0.34$ </td><td> $8.31 \pm 0.35$ </td><td> $38.00 \pm 0.32$ </td><td> $36.38 \pm 0.36$ </td><td> $0.0819 \pm 0.0011$ </td></tr><tr><td>DynaCrys</td><td> $9.39 \pm 0.14$ </td><td> $9.31 \pm 0.12$ </td><td> $41.49 \pm 0.34$ </td><td> $40.12 \pm 0.25$ </td><td> $0.0719 \pm 0.0013$ </td></tr><tr><td>DynaCrys-B</td><td> $9.34 \pm 0.32$ </td><td> $9.24 \pm 0.33$ </td><td> $40.76 \pm 0.46$ </td><td> $39.32 \pm 0.47$ </td><td> $0.0729 \pm 0.0006$ </td></tr><tr><td>DynaCrys-C</td><td> $9.18 \pm 0.30$ </td><td> $9.10 \pm 0.29$ </td><td> $41.32 \pm 0.51$ </td><td> $39.87 \pm 0.52$ </td><td> $0.0599 \pm 0.0027$ </td></tr><tr><td>DynaCrys-small</td><td> $9.23 \pm 0.14$ </td><td> $9.16 \pm 0.14$ </td><td> $40.89 \pm 0.11$ </td><td> $39.54 \pm 0.13$ </td><td> $0.0742 \pm 0.0019$ </td></tr></table>

$$
9. 1 1 \pm 0. 2 3
$$

$$
9. 5 5 \pm 0. 3 6
$$

$$
8. 9 8 \pm 0. 2 4
$$

$$
9. 4 4 \pm 0. 3 7
$$

$$
9. 2 6 \pm 0. 4 0
$$

$$
3 5. 2 8 \pm 0. 2 7
$$

$$
0. 0 8 8 3 \pm 0. 0 0 0 6
$$

$$
9. 1 9 \pm 0. 3 9
$$

$$
3 8. 1 7 \pm 0. 3 2
$$

$$
3 4. 5 1 \pm 0. 2 8
$$

$$
9. 6 1 \pm 0. 4 5
$$

$$
0. 0 7 9 6 \pm 0. 0 0 1 7
$$

$$
9. 5 3 \pm 0. 4 5
$$

$$
3 7. 5 9 \pm 0. 6 6
$$

$$
3 7. 2 4 \pm 0. 3 3
$$

$$
3 8. 6 9 \pm 0. 5 3
$$

$$
3 6. 6 9 \pm 0. 5 8
$$

$$
0. 0 8 0 3 \pm 0. 0 0 1 2
$$

$$
3 7. 6 7 \pm 0. 6 2
$$

$$
0. 0 6 1 6 \pm 0. 0 0 2 7
$$

<table><tr><td colspan="7">Primary-ruler validity, symmetry, templates, and coverage</td></tr><tr><td>Method</td><td>Struct.</td><td>Comp.</td><td>Template U.N.</td><td>Eff. SGs</td><td>Cov.R</td><td>Cov.P</td></tr><tr><td>SGEquiDiff</td><td>99.50 ± 0.10</td><td>86.13 ± 0.43</td><td>14.02 ± 0.12</td><td>49.25 ± 0.66</td><td>99.76 ± 0.04</td><td>99.14 ± 0.06</td></tr><tr><td>DynaCrys</td><td>99.97 ± 0.01</td><td>83.36 ± 0.19</td><td>12.59 ± 0.25</td><td>47.60 ± 0.51</td><td>99.71 ± 0.05</td><td>99.31 ± 0.10</td></tr><tr><td>DynaCrys-B</td><td>99.97 ± 0.01</td><td>82.77 ± 0.33</td><td>13.19 ± 0.33</td><td>46.86 ± 0.54</td><td>99.70 ± 0.05</td><td>99.32 ± 0.03</td></tr><tr><td>DynaCrys-C</td><td>99.95 ± 0.02</td><td>83.30 ± 0.54</td><td>10.91 ± 0.29</td><td>47.73 ± 0.24</td><td>99.70 ± 0.07</td><td>99.42 ± 0.07</td></tr></table>

<table><tr><td colspan="5">Primary-ruler distributions and relaxed stability</td></tr><tr><td>Method</td><td> $d_{\rho}$ </td><td> $d_{N_{\text{el}}}$ </td><td>RelStab@0</td><td>RelStab@0.1</td></tr><tr><td>SGEquiDiff</td><td>0.2766 ± 0.0182</td><td>0.0983 ± 0.0086</td><td>12.39 ± 0.29</td><td>54.65 ± 0.27</td></tr><tr><td>DynaCrys</td><td>0.2102 ± 0.0409</td><td>0.0585 ± 0.0093</td><td>13.54 ± 0.28</td><td>58.32 ± 0.50</td></tr><tr><td>DynaCrys-B</td><td>0.2035 ± 0.0493</td><td>0.0581 ± 0.0084</td><td>13.59 ± 0.50</td><td>57.82 ± 0.22</td></tr><tr><td>DynaCrys-C</td><td>0.2462 ± 0.0423</td><td>0.0539 ± 0.0075</td><td>14.28 ± 0.44</td><td>62.68 ± 0.96</td></tr></table>

<table><tr><td rowspan="2">Method</td><td colspan="2">CHGNet</td><td colspan="2">MACE-MP-0</td></tr><tr><td>Mean RMSD</td><td>Matched (%)</td><td>Mean RMSD</td><td>Matched (%)</td></tr><tr><td>SGEquiDiff</td><td> $0.1901 \pm 0.0019$ </td><td> $91.38 \pm 0.10$ </td><td> $0.1916 \pm 0.0021$ </td><td> $90.22 \pm 0.25$ </td></tr><tr><td>DynaCrys</td><td> $0.1717 \pm 0.0029$ </td><td> $96.18 \pm 0.21$ </td><td> $0.1735 \pm 0.0018$ </td><td> $95.43 \pm 0.22$ </td></tr><tr><td>DynaCrys-B</td><td> $0.1722 \pm 0.0033$ </td><td> $96.05 \pm 0.20$ </td><td> $0.1739 \pm 0.0030$ </td><td> $95.34 \pm 0.22$ </td></tr><tr><td>DynaCrys-C</td><td> $0.1641 \pm 0.0026$ </td><td> $96.65 \pm 0.25$ </td><td> $0.1655 \pm 0.0031$ </td><td> $95.87 \pm 0.30$ </td></tr></table>

## H.2 SPACE-GROUP DISTRIBUTION

Table 2 summarizes the breadth of the generated space-group distribution through Eff. SGs. Figure 3 shows the corresponding distribution for the canonical DynaCrys configuration, whose samples span a broad set of space groups.

![](images/cda6da4b331ca1cfa05644e0ce72dd4693423d5536d536b1f0379660b09369a7.jpg)  
Figure 3: Space-group distributions of as-generated DynaCrys structures and the MP-20 test reference. Each distribution is normalized independently; the DynaCrys curve is the mean of five normalized per-run distributions.

## I PENALTY-INCLUSIVE RMSD

Table 11 complements the matched-pair mean in Table 3. When the common matcher does not recover a correspondence, the penalty-inclusive mean assigns that pair the finite cap used by the common MatterGen-style evaluator before averaging. The resulting quantity retains every evaluated pair while using the same as-generated structures and relaxation endpoints as the main-text RMSD comparison.

Table 11: Penalty-inclusive mean RMSD $( \mathring \mathrm { A } )$ under the two relaxation engines. The engine columns are separate rulers. SGEquiDiff and the three DynaCrys configurations report mean ± sample standard deviation over five sampling runs; the remaining methods are single evaluated sets.

<table><tr><td>Method</td><td>CHGNet</td><td>MACE-MP-0</td></tr><tr><td colspan="3">Without explicit symmetry representation</td></tr><tr><td>DiffCSP</td><td>0.2140</td><td>0.2466</td></tr><tr><td>MatterGen</td><td>0.1017</td><td>0.1085</td></tr><tr><td>FlowMM</td><td>0.2685</td><td>0.3037</td></tr><tr><td colspan="3">With explicit symmetry representation</td></tr><tr><td>DiffCSP++</td><td>0.2550</td><td>0.2678</td></tr><tr><td>SymmCD</td><td>0.5034</td><td>0.5126</td></tr><tr><td>WyFormer</td><td>0.2363</td><td>0.2402</td></tr><tr><td>SGEquiDiff</td><td> $0.2824 \pm 0.0019$ </td><td> $0.2971 \pm 0.0009$ </td></tr><tr><td>DynaCrys</td><td> $0.2111 \pm 0.0031$ </td><td> $0.2213 \pm 0.0030$ </td></tr><tr><td>DynaCrys-B</td><td> $0.2131 \pm 0.0049$ </td><td> $0.2224 \pm 0.0049$ </td></tr><tr><td>DynaCrys-C</td><td> $0.1991 \pm 0.0044$ </td><td> $0.2092 \pm 0.0044$ </td></tr></table>

## J GEOMETRY-STEP SENSITIVITY

To isolate the geometry schedule, we reuse the canonical DynaCrys symbolic samples and geometry checkpoint while varying only the number of reverse steps.

![](images/c594f964f170f49a04f0c84f9486317cf76d92f087127765060512e5120fdebc.jpg)  
Figure 4: Sensitivity of canonical DynaCrys to the geometry reverse schedule. The four schedules use the same generation seed, symbolic samples, and geometry model.

The moderately shortened schedule remains close to the full schedule, whereas more aggressive reductions sharply reduce SUN rates at both stability thresholds. We therefore use the full geometry reverse schedule in the reported configurations.

## K DYNAMIC SPACE-GROUP COUPLING

At each reverse step, DynaCrys predicts the clean space-group factor $p _ { \theta } ( G _ { 0 } \mid x _ { t } )$ from the current symbolic state. Marginal-G replaces this state-dependent factor with the training-set marginal at every reverse step, while the legality constraints and the remaining generation process are unchanged:

$$
p _ {\theta} (G _ {0} \mid x _ {t}) \longrightarrow \pi_ {G} (G _ {0}).\tag{53}
$$

Table 12: Effect of Marginal-G across the three DynaCrys configurations. Each entry compares the standard and Marginal-G samplers using the same generation seed. SUN and RelStab are percentages; median $e _ { \mathrm { h u l l } }$ is in eV/atom.

<table><tr><td>Configuration</td><td>SUN@0 (%) ↑</td><td>SUN@0.1 (%) ↑</td><td>RelStab@0 (%) ↑</td><td>RelStab@0.1 (%) ↑</td><td>Med.  $e_{\text{hull}}$  ↓</td></tr><tr><td>DynaCrys</td><td>9.28 → 3.01</td><td>41.08 → 22.13</td><td>13.11 → 3.12</td><td>57.85 → 22.95</td><td>0.0726 → 0.2052</td></tr><tr><td>DynaCrys-B</td><td>9.79 → 3.68</td><td>41.35 → 21.34</td><td>13.95 → 3.80</td><td>58.08 → 22.24</td><td>0.0724 → 0.2233</td></tr><tr><td>DynaCrys-C</td><td>9.46 → 3.20</td><td>42.20 → 20.78</td><td>14.80 → 3.30</td><td>63.74 → 21.90</td><td>0.0573 → 0.2339</td></tr></table>

Marginal-G lowers SUN and RelStab at both thresholds and raises median $e _ { \mathrm { h u l l } }$ for all three configurations. This consistent degradation supports coupling the space-group update to the evolving symbolic state.