# POINTWISE DISTANCE DISTRIBUTIONS FOR DETECTING NEAR-DUPLICATES IN LARGE MATERIALS DATABASES

DANIEL E. WIDDOWSON<sup>†</sup> AND VITALIY A. KURLIN<sup>‡</sup>

Abstract. Many real objects are modeled as discrete sets of points, such as corners or other salient features. For our main applications in chemistry, points represent atomic centers in a molecule or a solid material. We study the problem of classifying discrete (finite and periodic) sets of unordered points under isometry, which is any transformation preserving distances in a metric space.

Experimental noise motivates the new practical requirement to make such invariants Lipschitz continuous so that perturbing every point in its ε-neighborhood changes the invariant up to a constant multiple of ε in a suitable distance satisfying all metric axioms. Since the given points are unordered, the key challenge is to compute all invariants and metrics in a near-linear time of the input size.

We define the Pointwise Distance Distribution (PDD) for any discrete set and prove, in addition to the properties above, the completeness of PDD for all periodic sets in general position. The PDD can compare nearly 2 million crystals from the world’s five largest databases within 2 hours on a modest desktop computer. The impact is upholding data integrity in crystallography because the PDD will not allow anyone to claim a ‘new’ material as a noisy disguise of a known crystal.

Key words. isometry classification, complete invariant, continuous metric, periodic crysta

MSC codes. 74E15, 68U05, 51N20

1. Introduction: motivations, problem statement, and contributions. This paper is a substantial extension of the 10-page conference version at NeurIPS 2022 [74]. The original paper introduced the Pointwise Distance Distribution (PDD) as an isometry invariant of a periodic set of points in any Euclidean space $\mathbb { R } ^ { n }$ , and claimed the key properties (Lipschitz continuity, near-linear time computability, and generic completeness) in the fully periodic case, where proofs in the appendices of [74] were not expected to be reviewed. This extended version defines PDD for any discrete set in a metric space and rigorously proves the properties above in finite and l-periodic cases for all $l \leq n$ . We adapt the invariants to a more convenient form, speed up the original implementation almost by two orders of magnitude, and report new experiments revealing duplicates in the world’s largest materials databases.

The continuous and generically complete invariants are motivated by the previously unresolved ambiguity of digital representations of molecules and crystals in terms of atomic coordinates or lattice bases. Fig. 1 (middle) shows that the same periodic set can be obtained by periodically repeating diferent motifs of points.

![](images/ccd216ee68ad053aaf0c2146b5eafdc748045445647559538e569e2e995d7d52.jpg)  
Fig. 1. Left: a lattice can be defined by many primitive bases. Middle: a periodic set can be defined by diferent pairs (basis, motif). Right: a hierarchy of discrete sets, which model periodic crystals and amorphous solids with points at atomic centers, see Definitions 1.1, 1.2, 1.5, and 3.4.

The crucial question “same or diferent?” was explicitly raised for crystals [64] and makes sense for many other real objects. For a cloud of unordered points in computer vision or chemistry applications, a list of atomic coordinates depends on a given coordinate system and an order of atoms. The independence of coordinate representations is important for identifying rigid structures and rigid conformations of flexible molecules such as proteins whose properties depend on a rigid shape.

Noisy measurements imply that any real objects are at least slightly diferent. Hence the next practical question is “how much diferent?” If noise is ignored up to any positive threshold, noisy perturbations of atomic centers can be continued suficiently long to make any given sets identical. This sorites paradox [39] can be resolved by quantifying even tiny diferences through a continuous distance metric.

Definition 1.1 (a discrete set S in a metric space X with a metric $d _ { X } )$ A metric space is any set X of objects (called points) with a distance metric d : $X \times X \to$ R satisfying the metric axioms: (1) coincidence $d _ { X } ( a , b ) = 0$ if and only $i f a = b ,$ $( { \mathcal { Q } } )$ symmetry $d _ { X } ( a , b ) = d _ { X } ( b , a )$ , and (3) triangle inequality $d _ { X } ( a , b ) + d _ { X } ( b , a ) \geq$ $d _ { X } ( a , c )$ for any points a, $b , c \in X$ . A set $S \subset X$ is called discrete if there is a constant $\varepsilon > 0$ such that all points of S are ε-separated, so $d _ { X } ( a , b ) \geq \varepsilon$ for any $a , b \in S$

An example of a discrete set S is a finite set in $\mathbb { R } ^ { n }$ with the Euclidean metric denoted by $| \vec { p } - \vec { q } |$ for any points $p , q \in \mathbb { R } ^ { n }$ . Here $\vec { p }$ denotes the vector from the origin $0 \in \mathbb { R } ^ { n }$ to p. The positivity $d _ { X } ( a , b ) \geq 0$ follows from other axioms: $2 d _ { X } ( a , b ) =$ $d _ { X } ( a , b ) + d _ { X } ( b , a ) \geq d _ { X } ( a , a ) = 0$ . Without the first axiom, d is called a pseudometric and can be the zero function: $d _ { X } ( a , b ) = 0$ for all $a , b .$ . If the triangle inequality is allowed to fail with any additive error $\varepsilon > 0$ , the results of clustering such as k-means and DBSCAN can be predetermined and hence may not be trustworthy [61].

Definition 1.2 (lattice, unit cell, motif, l-periodic set). Vectors $\vec { v } _ { 1 } , \dotsc , \vec { v } _ { n } \in \mathbb { R } ^ { n }$ form a basis if any vector in $\mathbb { R } ^ { n }$ can be written as ${ \vec { v } } = \sum _ { i = 1 } ^ { n } x _ { i } { \vec { v } } _ { i }$ for unique $x _ { 1 } , \ldots , x _ { n } \in$ R. For $1 \leq l \leq n$ , the vectors $\vec { v } _ { 1 } , \dotsc , \vec { v } _ { l }$ define the lattice $\Lambda = \{ \sum _ { i = 1 } ^ { l } c _ { i } \vec { v } _ { i } \mid c _ { 1 } , \dots , c _ { l } \in \mathbb { Z } \}$ and the unit cell $U = \{ \sum _ { i = 1 } ^ { n } x _ { i } { \vec { v _ { i } } } \mid x _ { 1 } , \ldots , x _ { l } \in [ 0 , 1 ) , x _ { l + 1 } , \ldots , x _ { n } \in \mathbb { R } \} \subset \mathbb { R } ^ { n } . \ H \ = n ,$ then U is an n-dimensional parallelepiped. $I f l < n$ , then U is an infinite slab over an l-dimensional parallelepiped on $\vec { v } _ { 1 } , \dotsc , \vec { v } _ { l }$ . For any finite set of points (called a motif) $M \subset U$ , the sum $S = M + \Lambda = \{ \vec { p } + \vec { v } \mid p \in M , v \in \Lambda \}$ is an l-periodic point set.

Any unit cell U includes only a partial boundary: we exclude the points with any coeficient $t _ { i } = 1 , i = 1 , \ldots , l .$ , for convenience. Then $\mathbb { R } ^ { n }$ for $l = n$ is tiled by the shifted cells $\{ U + { \vec { v } } \mid { \vec { v } } \in \Lambda \}$ without overlaps. Any lattice is an example of a periodic set with one point in a motif. Any periodic point set $S = M + \Lambda$ can be considered a finite union $\textstyle \bigcup _ { p \in M } ( { \vec { p } } + \Lambda )$ of lattices whose origins are shifted to all $p \in M = S \cap U$

If we double a unit cell in one direction, e.g. by taking the basis $2 \vec { v } _ { 1 } , \vec { v } _ { 2 } , \ldots , \vec { v } _ { n }$ the doubled motif $M \cup ( M + { \vec { v } } _ { 1 } )$ with the sublattice on the new basis defines the original periodic point set $S = M + \Lambda$ . A basis and its cell U of S are called primitive if $S \cap U$ has the smallest size among all unit cells U of S. Fig. 1 (left) shows a square lattice in $\mathbb { R } ^ { 2 }$ , which (as any lattice) can be generated by infinitely many primitive bases. Even if we fix a basis, Fig. 1 (middle) shows that diferent motifs in the same primitive cell U define equivalent periodic sets, which difer only by translation.

Finite and periodic point sets represent molecules and periodic crystals at the atomic scale by considering zero-sized points at all atomic centers. Chemical bonds can be modelled by straight-line edges between atomic centers. However, even the strongest covalent bonds within a molecule depend on various thresholds for distances and angles. So these bonds are not real sticks and only abstractly represent interatomic interactions, while atomic nuclei are real objects. We model all materials at the fundamental level of atoms, which will sufice for all real materials. Since any object can be defined in many diferent ways, Definition 1.3 formalizes an equivalence.

Definition 1.3 (equivalence relation). An equivalence is a binary relation (denoted by ∼) on any kind of objects satisfying the following axioms: $( 1 )$ reflexivity: any objects S is equivalent to itself, so $S \sim S ; ( 2 )$ symmetry: $i f S \sim Q ,$ , then $Q \sim S ; ( \mathcal { 3 } )$ transitivity: if $S \sim Q$ and $Q \sim T$ , then $S \sim T$ . Any object S defines its equivalence class $[ S ] = \{ Q \mid Q \sim S \}$ as the full collection of all objects Q equivalent to S.

The transitivity axiom justifies that all equivalence classes are disjoint: if [S] and [T] share a common object $Q ,$ then $[ S ] = [ T ]$ . Any well-defined classification should be based on an equivalence, whose practical examples are considered below.

Definition 1.4 (isometry, rigid motion in $\mathbb { R } ^ { n } )$ . In a metric space X, an isometry is any map $f : X \to X$ that preserves inter-point distances, i.e. $d ( f ( p ) , f ( q ) ) =$ $d ( p , q )$ for all $p , q \in X$ . In $\mathbb { R } ^ { n }$ , any isometry decomposes into translations, rotations, and reflections, which generate the Euclidean group $\operatorname { E } ( n )$ . If reflections are excluded, orientation-preserving isometries are also called rigid motions and form group $\operatorname { S E } ( n )$

Rigid motion (denoted by $\cong$ is the strongest equivalence for many objects in practice because translations and rotations of a molecule or solid material keep all their properties at least under the same ambient conditions such as temperature and pressure. The isometry (denoted by ≃) is only slightly weaker by allowing reflections. Taking compositions with a uniform scaling in $\mathbb { R } ^ { n }$ or including $( \operatorname { s a y } )$ afine transformations gives weaker equivalences that define smaller spaces of classes.

This paper focuses on isometry as a more general equivalence defined in any metric space. Our main problem will be to continuously parametrize equivalence classes of (various kinds of) discrete sets under isometry. Delone sets were introduced by B. Delone [26] as $( r , R )$ -systems in $\mathbb { R } ^ { n }$ and make sense in any metric space X. Let ${ \bar { B } } ( p ; r ) = \{ q \in X \mid d ( p , q ) \leq r \}$ be the closed ball with a center $p \in X$ and a radius r.

Definition 1.5 (Delone sets and m-regular sets). In a metric space X, a Delone set S is any subset of X satisfying the following conditions:

(a) packing: there is a radius $r > 0$ such that the closed balls $\bar { B } ( p ; r )$ for all points $p \in S$ are disjoint or, equivalently, all distances between points of S are at least 2r;

(b) covering: there is a radius $R > 0$ such that $\bar { B } ( p ; R )$ for all $p \in S$ cover X, i.e. $\bigcup \ { \bar { B } } ( p ; R ) = X$ , or, equivalently, $\bar { B } ( p ; R )$ for any $p \in X$ has at least one point of S. p∈S

A Delone set is called m-regular $i f S$ splits into m classes under the global isometry equivalence: $p \sim q$ if there is an isometry $f : X \to X$ such that $f ( S ) = S , f ( p ) = q$

The packing condition implies that S is a discrete set in X by specifying a minimum inter-point distance $\varepsilon = 2 r$ and is well-motivated by the fact that real atoms strongly repel each other at very short distances [32]. The covering condition says that X has no unbounded ‘empty’ balls without any points of S and is also motivated by the absence of infinite round pores in solid materials, liquids, and dense gases.

All m-regular sets for $m > 1$ are also called multi-regular, while 1-regular sets are often called regular. Any lattice $\Lambda \subset \mathbb { R } ^ { n }$ is regular because the required isometry $f : \Lambda \to \Lambda$ mapping a point $p \in \Lambda$ to another $q \in \Lambda$ is the translation by the vector ${ \vec { q } } - { \vec { p } } .$ Similarly, any periodic point set S is m-regular, where m is upper bounded by the size of a motif M of S. A honeycomb periodic set in $\mathbb { R } ^ { 2 }$ modeling graphene is regular, but not a lattice because there are two points in a primitive unit cell. The regularity means that S looks the same when viewed from any point of S. Fig. 1 (middle) shows a 2-regular set whose points split into red and blue classes under the global isometry equivalence. [27, Theorem 1.3] proved that any multi-regular Delone set is periodic.

A finite set in $\mathbb { R } ^ { n }$ is not a Delone set but any finite subset of a finite metric space is Delone. The latter special case is indicated by cyan and magenta regions slightly touching each other in Fig. 1 (middle). All other inclusions are strict, not to scale.

The key tool in classifying under an equivalence is an invariant that is a function I taking the same value on all equivalent objects. For a finite set $S \subset \mathbb { R } ^ { n }$ , the number m of points is an isometry invariant, but the geometric average $\frac { 1 } { m } \sum _ { p \in S } \vec { p }$ is not.

We state the mapping problem for any discrete sets under isometry, though the same conditions make sense for many other objects, e.g. graphs and polygonal meshes, and equivalences, e.g. rigid motions, afine or projective transformations in $\mathbb { R } ^ { n }$

Problem 1.6 (geo-mapping problem for any discrete sets under isometry). For a metric space X with a metric $d _ { X }$ , find a map I : {discrete sets of unordered points in $X \} \to a$ metric space with a metric d satisfying the following conditions.

(a) Completeness: any sets $S \simeq Q$ are isometric in X if and only if $I ( S ) = I ( Q )$

(b) Realizability: the image $\{ I ( S ) \mid S \subset X \}$ is parametrized so that taking any value of I from this image allows us to reconstruct $S \subset X$ uniquely under isometry of X.

(c) Lipschitz continuity: there is a constant λ such that if Q is obtained by perturbing each point of S up to any ε in the metric $d _ { X }$ , then $d ( I ( S ) , I ( Q ) ) \leq \lambda \varepsilon .$

(d) Computability: the invariant I, the metric d, and the reconstruction of $S \subset X$ from I(S) can be computed in a time that depends polynomially on the input sizes.

For any finite set $S \subset X$ , its input size is the number m of points. For any periodic point set $S \subset \mathbb { R } ^ { n }$ , its input size is the number m of points in a motif M from Definition 1.2 because a Crystallographic Information File (CIF) specifying a basis and atomic coordinates in this basis has a linear length $O ( m )$ in the motif size m. Some infinite Delone sets can described in a finite form, e.g. certain aperiodic crystals [67] can be obtained as projections of periodic crystals in higher dimensions.

We leave these general cases for future work and focus on finite and periodic point sets, which already cover many applications where Problem 1.6 was widely open.

![](images/96e2d9e5841a0b671afb02db5318194fbb0f0d748a8a5dc0218e1bb4712282d6.jpg)  
Fig. 2. Left: the symmetry group and a reduced cell discontinuously change under tiny noise. Middle: the space of 3 points under isometry is parametrized by inter-point distances $0 \textless a \textless$ $b \leq c \leq a + b$ . Right: energy landscapes of crystals show optimized structures as isolated peaks of $h e i g h t = - e n e r g y$ . To see beyond the ${ \bf \cdot } { \bf \bar { \it f o g } } ^ { \prime } ,$ we need a map parametrized by invariants in Problem 1.6.

The completeness in (1.6a) implies that the invariant I is a descriptor with no false negatives and no false positives for all discrete sets, and hence can be considered a DNA-style code that uniquely identifies any isometry class. The realizability in (1.6b) is even stronger and enables us to sample the space of realizable invariants and reconstruct the resulting set S, while a real DNA code is insuficient to grow a living organism. The Lipschitz continuity in (1.6c) is motivated by ever-present thermal vibrations and experimental noise. Fig. 2 (left) shows that almost any perturbation of points can arbitrarily scale up a primitive cell. This inherent discontinuity of traditional cell-based representations remained a practical loophole in crystallography at least since 1965 [51] and allowed disguising known materials by a slight perturbation changing the space group and even the primitive cell volume, and also by replacing some chemical elements to avoid detection by chemical composition [8, section 6].

Fig. 2 (middle) shows a solution of Problem 1.6 for $m = 3$ points saying that any triangle is determined under isometry by 3 ordered inter-point distances. Real or simulated crystals are local optima (mountain peaks) in Fig. 2 (right) on a continuous space of (isometry classes of) periodic point sets, whose ‘geography’ was unknown.

Contributions. We introduce the Pointwise Distance Distribution for any discrete set in a metric space. This generality is of broad interest to experts in computational geometry and applications to physical objects from molecules to solid or even liquid materials. The previously unpublished aspects are the asymptotic for l-periodic sets, rigorous proofs of the Lipschitz continuity (also for adjusted and normalized invariants), near-linear time computability, and generic completeness in the finite and periodic case. The linear-time algorithms and the hierarchical nature of PDD computations have become extremely important for big databases, especially in the last years when millions of artificial structures were claimed ‘new’ without checking for duplication with known crystals. The decisive advance is closing this discontinuity loophole in crystallography, which is demonstrated for the world’s largest databases.

2. Review of rigorous approaches to mapping spaces of discrete sets. This section reviews progress in solving Problem 1.6 for finite and periodic point sets by proof-based methods, not by experimental studies, which are reviewed in [74, 78]. Finite sets have two subcases: ordered points (easy) and unordered (much harder).

Ordered finite sets. Kendall’s shape theory [44] studies ordered points $p _ { 1 } , \dotsc , p _ { m } \in$ R<sup>n</sup> whose complete isometry invariant is the matrix of distances [66] or scalar products $\vec { p _ { i } } \cdot \vec { p _ { j } }$ [73, chapter 2.9], see a linear-time invariant in [3, 79]. A brute-force extension to m unordered points requires m! permutations of points, ruled out by (1.6d).

Unordered finite sets (point clouds). Extending the case of $m \ : = \ : 3$ points in Fig. 2 (middle), Boutin and Kemper proved in 2004 that the unordered distribution of distances between m points uniquely determines a generic m-point cloud $C \subset \mathbb { R } ^ { n }$ under isometry [13]. The genericity condition allows almost all clouds apart from a measure 0 subspace among all clouds. For any cloud C of m unordered points in a metric space X, the vector $\operatorname { S P D } ( C )$ consists of $\frac { m ( m - 1 ) } { 2 }$ Sorted Pairwise Distances written in increasing order and computable in time $O ( \breve { m } ^ { 2 } \log m )$ . The space of 4-point clouds in $\mathbb { R } ^ { 2 }$ has dimension 5 because 6 inter-point distances satisfy one polynomial equation saying that the tetrahedron on these points has volume 0. Fig. 3 shows a 4-parameter family of pairs of non-isometric clouds with the same vector SPD.

Problem 1.6 expands the question ‘Can we hear the shape of a drum?’ [42] which has the negative answer in terms of 2D polygons that are indistinguishable by spectral invariants [35, 36, 62, 25, 54]. Problem 1.6 looks for stronger invariants that can completely ‘sense’ as in (1.6b), not only ‘hear’, the rigid shape of any cloud.

Computational geometry studied weaker versions of Problem 1.6 by developing canonical representations of point clouds [2, 14], which can be considered complete invariants, and also metrics between isometry classes of clouds. For example, any metric between fixed clouds extends to their isometry classes [21] by minimization over infinitely many transformations from the group $\operatorname { E } ( n )$ . This extension of the Hausdorf distance [38] for m-point clouds in $\mathbb { R } ^ { 2 }$ has time $O ( m ^ { 5 } \log m )$ , see [34]. The Gromov-Wasserstein metrics [56, 57] are defined for any metric-measure spaces also by minimizing over infinitely many correspondences between points, but cannot be approximated with a factor less than 3 in polynomial time unless $\mathrm { P = N P }$ , see Corollary 3.8 in [65] and polynomial algorithms for partial cases in [1, 53].

![](images/991b69797e2ab7acd545dfdc718ca33cea081c9fb6c16840188335532a101c48.jpg)  
Fig. 3. Non-isometric clouds of 4 points with the same 6 pairwise distances. Left: the trapezoid T has points (±1, 1), (±2, 0). The kite K has points (3, 0), (−1, 0), (0, ±1). Right: the infinite family of non-isometric clouds ${ \cal C } ^ { + } \not \simeq { \cal C } ^ { - }$ sharing p<sub>1</sub>, p<sub>2</sub>, p<sub>3</sub> and depending on parameters $a , b , c , d > 0 \ / 1 8 \jmath$

Computing a metric between isometry classes of clouds is only a small part of Problem 1.6. Indeed, to eficiently navigate on Earth, in addition to distances between cities, we need a satellite-type view of the full planet and hence a realizable continuous invariant I, which can be used as the latitude and longitude coordinates.

Geometric Data Science[7, 9] gradually solved simpler versions of Problem 1.6 since 2020 when the continuity was first stated for lattices [58] and then for general periodic sets [5, 29]. The case of 2D lattices was finished in [47] with a weaker H¨older continuity for a stronger relation under rigid motion, because the Lipschitz continuity is impossible for perturbations of a lattice basis. See continuous chiral distances and geographic-style maps in [17, 16], and complete invariants of 3D lattices in [46, 15].

The Pointwise Distance Distribution (PDD) solved Problem 1.6 for finite unordered sets with distinct distances in $\mathbb { R } ^ { n }$ [74, Theorem 16]. This PDD appeared as a local distribution of distances in the finite case [56] and was extended to higher order invariants in the periodic case [76]. For all finite sets in R<sup>n</sup>, [78, 48] developed complete invariants under rigid motion with Lipschitz continuous metrics. For periodic sets, the complete isoset [6] has only an approximate algorithm for a continuous metric [4, 55]. For generic 1-periodic sets, [49] defined an exact and continuous metric.

3. The Pointwise Distance Distribution and other isometry invariants. This section introduces the Pointwise Distance Distribution (PDD) for any discrete set S with a specified finite subset M in a metric space X. If S is finite, we set $M = S$ If S is periodic, M is a motif of S, but PDD will depend only on S, not on M.

Definition 3.1 (PDD and AMD invariants). Let $M = \{ p _ { 1 } , \dots , p _ { m } \}$ be a finite subset of a discrete set S in a metric space X. Fix an integer $k \geq 1$ . For every point $p \in M$ , let $d _ { 1 } ( p ) \leq \dots \leq d _ { k } ( p )$ be the distances from p to its k nearest neighbors within the full set S (not restricted to $M )$ . The matrix $D ( S , M ; k )$ has m rows consisting of the distances $d _ { 1 } ( p _ { i } ) , \ldots , d _ { k } ( p _ { i } )$ for $i = 1 , \ldots , m$ . If any $l \geq 2$ rows coincide, we collapse them into a single row with the weight $l / m$ . The resulting unordered set (written as a matrix) of maximum m rows and k + 1 columns, including the extra column of weights, is the Pointwise Distance Distribution $\mathrm { P D D } ( S , M ; k )$ . The Average Minimum Distance $\mathrm { A M D } _ { i }$ is the weighted average of the i-th column in $\mathrm { P D D } ( S , M ; k )$ for each $i = 1 , \ldots , k$ . Let $\mathrm { A M D } ( S , M ; k )$ denote the vector $( { \mathrm { A M D } } _ { 1 } , \dots , { \mathrm { A M D } } _ { k } )$

Definition 3.1 introduced the isometry invariant $\mathrm { P D D } ( S , M ; k )$ of a pair $( S , M )$ for a finite subset M in any Delone set S. For any l-periodic point set $S \subset \mathbb { R } ^ { n }$ Theorem 3.3 will prove that PDD is independent of a motif $M \subset S$ . We use the simpler notations PDD(S; k), AMD(S; k) in the finite $( S = M )$ and periodic cases.

Example 3.2 (4-point clouds T, K in Fig. 3 (left)). Table 1 shows the $4 \times 3$ matrices $D ( S ; 3 )$ from Definition 3.1. The matrix $D ( T ; 3 )$ in Table 1 has two pairs of identical rows, so the matrix PDD(T; 3) consists of two rows of $w e i g h t \ \frac { 1 } { 2 }$ below. The matrix $D ( K ; 3 )$ in Table 1 has only one pair of identical rows, so $\mathrm { P D D } ( \bar { K } ; 3 )$ has three rows of weights $\textstyle { \frac { 1 } { 2 } } , \ { \frac { 1 } { 4 } } , \ { \frac { 1 } { 4 } }$ . Then T, K are distinguished by PDDs even $f o r k = 1$

Table 1  
Each point of T, $K \subset \mathbb { R } ^ { 2 }$ in Figure 3 (left) has distances to other points in increasing order. After keeping only distances (not neighbors), the resulting PDDs distinguish $T \not \simeq K$ , see Example 3.2.

<table><tr><td>points of T</td><td>dist. to neighbor 1</td><td>dist. to neighbor 2</td><td>dist. to neighbor 3</td></tr><tr><td>(-2,0)</td><td> $\sqrt{2}$  to (-1,+1)</td><td> $\sqrt{10}$  to (+1,+1)</td><td>4 to (+2,0)</td></tr><tr><td>(+2,0)</td><td> $\sqrt{2}$  to (+1,+1)</td><td> $\sqrt{10}$  to (-1,+1)</td><td>4 to (-2,0)</td></tr><tr><td>(-1,+1)</td><td> $\sqrt{2}$  to (-2,0)</td><td>2 to (+1,+1)</td><td> $\sqrt{10}$  to (+2,0)</td></tr><tr><td>(+1,+1)</td><td> $\sqrt{2}$  to (+2,0)</td><td>2 to (-1,+1)</td><td> $\sqrt{10}$  to (-2,0)</td></tr><tr><td>points of K</td><td>dist. to neighbor 1</td><td>dist. to neighbor 2</td><td>dist. to neighbor 3</td></tr><tr><td>(-1,0)</td><td> $\sqrt{2}$  to (0,-1)</td><td> $\sqrt{2}$  to (0,+1)</td><td>4 to (3,0)</td></tr><tr><td>(+3,0)</td><td> $\sqrt{10}$  to (0,-1)</td><td> $\sqrt{10}$  to (0,+1)</td><td>4 to (-1,0)</td></tr><tr><td>(0,-1)</td><td> $\sqrt{2}$  to (-1,0)</td><td>2 to (0,+1)</td><td> $\sqrt{10}$  to (3,0)</td></tr><tr><td>(0,+1)</td><td> $\sqrt{2}$  to (-1,0)</td><td>2 to (0,-1)</td><td> $\sqrt{10}$  to (3,0)</td></tr><tr><td colspan="4">PDD(T)=  $\left(\begin{array}{c|ccc}1/2 & \sqrt{2} & 2 & \sqrt{10}\\1/2 & \sqrt{2} & \sqrt{10} & 4\end{array}\right)\neq\text{PDD}(K)=\left(\begin{array}{c|ccc}1/4 & \sqrt{2} & \sqrt{2} & 4\\1/2 & \sqrt{2} & 2 & \sqrt{10}\\1/4 & \sqrt{10} & \sqrt{10} & 4\end{array}\right).$ </td></tr></table>

Theorem 3.3 extends [74, Theorem 3.2, proved in appendix C] from n-periodic sets to all finite sets, l-periodic sets, and arbitrary pairs (S, M) from Definition 3.1.

Theorem 3.3 (invariance). (a) For any isometry $S  Q$ of discrete sets that maps a finite subset $M \subset S o f$ m points to $N \subset Q$ , we have $\mathrm { P D D } ( S , M ; k ) =$ $\mathrm { P D D } ( Q , N ; k )$ and AMD $( S , M ; k ) = \mathrm { A M D } ( Q , N ; k )$ for $1 \leq k < m$ . Hence, $i f S = M$ is discrete, then $\mathrm { P D D } ( S ; k )$ and $\operatorname { A M D } ( S ; k )$ are isometry invariants of S.

(b) For any l-periodic point set $S \subset \mathbb { R } ^ { n }$ , where $1 \leq l \leq n , \operatorname { P D D } ( S ; k )$ and $\operatorname { A M D } ( S ; k )$ are invariants of S (independent of a motif $M \subset S )$ under isometry of $\mathbb { R } ^ { n }$ for $k \geq 1$

Proof. (a) For any sets $M \subset S$ and their isometric images $N \subset Q$ , the invariance follows from the fact that any isometry preserves all inter-point distances.

(b) For any l-periodic point set $S = \Lambda + M \subset \mathbb { R } ^ { n }$ , we first show that scaling up a cell U and hence the motif $M = S \cap U$ of m points keeps PDD invariant. For any integer $b \geq 1$ , a matrix $B \in \mathrm { G L } ( l ; \mathbb { Z } )$ with | det $| B | = b$ acts on the first l vectors $\vec { v } _ { 1 } , \dotsc , \vec { v } _ { l }$ that generate the l-dimensional base parallelepiped P of U in Definition 1.2.

Let $B ( U ) \subset \mathbb { R } ^ { n }$ denote the cell obtained from U by applying B to P and keeping all other basis vectors $v _ { l + 1 } , \ldots , v _ { n }$ fixed. Then $D ( S , S \cap B ( U ) ; k )$ from Definition 3.1 has the larger size bm $\times \ k$ but (due to periodicity of S) splits into m blocks, each corresponding to b points of the scaled motif $S \cap B ( U )$ that are obtained from a single point $p \in M$ by translations by vectors of Λ. Since translations preserve distances, each of m blocks has b identical rows of distances to k neighbors in S, the same as in $D ( S , M ; k )$ . Then PDD $( S , S \cap B ( U ) ; k ) = \mathrm { P D D } ( S , M ; k )$ due to collapsing of identical rows in Definition 3.1. So PDD(S; k) is independent of any motif $M = S \cap U$

Now we prove that $\mathrm { P D D } ( S ; k )$ is preserved by any isometry f of R<sup>n</sup>. Any primitive cell U of S is bijectively mapped by f to the unit cell $f ( U )$ of $Q = f ( S )$ , which should be also primitive. Indeed, if Q is preserved by a translation along a vector v that doesn’t have all integer coeficients in the basis of $f ( U )$ , then $S = f ^ { - 1 } ( Q )$ is preserved by the translation along $f ^ { - 1 } ( v )$ , which doesn’t have all integer coeficients in the basis of U, so U was non-primitive. Since U and $f ( U )$ have the same number of points from S and $Q = f ( S )$ , the isometry f gives a bijection between the motifs of $S , Q$

For any periodic sets $S , Q$ , because f maintains distances, every list of ordered distances from $p _ { i } \in S \cap U$ to its first k nearest neighbors in S coincides with the list of the ordered distances from $f ( \boldsymbol { p } _ { i } )$ to its first k neighbors in Q. These coincidences of distance lists give $\mathrm { P D D } ( S ; k ) = \mathrm { P D D } ( Q ; k )$ after collapsing identical rows. □

If we increase k, more columns with larger values are added to $\mathrm { P D D } ( S ; k )$ but all previous distances remain the same. Definition 3.4 will help describe the asymptotic of $\mathrm { P D D } ( S ; k )$ as $k  + \infty$ in Theorem 3.7, which uses Lemma 3.5 extending [77, Lemma 11] to l-periodic sets $S \subset \mathbb { R } ^ { n }$ for any $1 \leq l \leq n$ , see all skipped proofs in appendix C

Definition 3.4 (Point Packing Coeficient PPC of a cell-periodic set S). For $1 \leq l \leq n$ and a basis $\vec { v } _ { 1 } , \dotsc , \vec { v } _ { n } \in \mathbb { R } ^ { n }$ , consider the lattice $\Lambda = \{ \sum _ { i = 1 } ^ { l } c _ { i } \vec { v } _ { i } \mid c _ { 1 } , \dots , c _ { l } \in$ Z} and the unit cell $U = \{ \sum _ { i = 1 } ^ { n } x _ { i } { \vec { v } } _ { i } \mid x _ { 1 } , \ldots , x _ { l } \in [ 0 , 1 ) , x _ { l + 1 } , \ldots , x _ { n } \in \mathbb { R } \}$ . A discrete set $S \subset \mathbb { R } ^ { n }$ is cell-periodic if S has a fixed number m points in every shifted cell $U + \vec { v }$ for all $\vec { v } \in \Lambda$ . If $l < n$ , let $R ^ { l } \subset \mathbb { R } ^ { n }$ be the subspace spanned by $\vec { v } _ { 1 } , \dotsc , \vec { v } _ { l }$ , then U is an infinite slab based on the l-dimensional parallelepiped of volume vol $[ U \cap R ^ { l } ]$ The volume of the unit ball in $\mathbb { R } ^ { l }$ is $V _ { l } = \frac { \pi ^ { l / 2 } } { \Gamma ( \frac { l } { 2 } + 1 ) }$ , where Euler’s Gamma function is $\Gamma ( m ) = ( m - 1 ) !$ and $\Gamma ( \textstyle { \frac { m } { 2 } } + 1 ) = \sqrt { \pi } ( m - \textstyle { \frac { \bf { \bar { 1 } } } { 2 } } ) ( m - \textstyle { \frac { 3 } { 2 } } ) \cdot \cdot \cdot \frac { 1 } { 2 }$ for any integer $m \geq 1$ Define the Point Packing Coeficient of S as $\mathrm { P P C } ( S ) = \sqrt [ \imath ] { \frac { \mathrm { v o l } [ U \cap R ^ { l } ] } { m V _ { l } } }$

Any l-periodic set is cell-periodic, but all cell-periodic sets form a wider collection of Delone sets and model disordered solid materials that can have an underlying lattice with atoms at diferent positions in periodically translated cells $U + { \vec { v } } ,$ see Fig. 1.

Lemma 3.5 (bounds on points within a cylinder). For any $1 \leq l \leq n$ and a basis $\vec { v } _ { 1 } , \dotsc , \vec { v } _ { n } \in \mathbb { R } ^ { n }$ , let $S \subset \mathbb { R } ^ { n }$ be a cell-periodic set with a unit cell U based on the l-dimensional parallelepiped $U \cap R ^ { l }$ , where $R ^ { l } \subset \mathbb { R } ^ { n }$ is spanned by $\vec { v } _ { 1 } , \dotsc , \vec { v } _ { l }$ . Define the width w of U as $\operatorname* { s u p } _ { u , v \in U \cap R ^ { l } } | \Vec { u } - \Vec { v } |$ . For any point $p \in S \cap U$ and a radius r, consider the cylinder $C ( p ; r ) = \{ \sum _ { i = 1 } ^ { n } x _ { i } { \vec { v } } _ { i }$ such that $x _ { 1 } , \ldots , x _ { n } \in \mathbb { R }$ and $\vert p - \sum _ { i = 1 } ^ { l } x _ { i } \vec { v } _ { i } \vert \leq r \} \subset \mathbb { R } ^ { n }$ the lower union $U ^ { - } ( p ; r ) = \bigcup \{ ( U + \Vec { v } )$ such that $\vec { \mathfrak { z } } \in \Lambda , ( U + \vec { v } ) \subset C ( p ; r ) \} \subset \mathbb { R } ^ { n }$ the upper union $U ^ { + } ( p ; r ) = \bigcup \{ ( U + \vec { v } )$ such that $\vec { v } \in \Lambda , ( U + \vec { v } ) \cap C ( p ; r ) \neq \emptyset \}$

Let the unions ${ \cal U } ^ { \pm } ( p ; r )$ contain $\scriptstyle { m ^ { \pm } ( p ; r ) }$ shifted cells of $U + { \vec { v } }$ for some $\vec { v } \in \Lambda$ . Let S have $m = | S \cap U |$ points in U. Then the number of points from S in $C ( p ; r )$ satisfies

$$
\left(\frac {r - w}{\operatorname{PPC} (S)}\right) ^ {l} \leq m ^ {-} (p; r) m \leq | S \cap C (p; r) | \leq m ^ {+} (p; r) m \leq \left(\frac {r + w}{\operatorname{PPC} (S)}\right) ^ {l}.
$$

Lemma 3.6 (distance bounds). In the notations of Lemma 3.5, let the subspace $R ^ { n - l }$ be orthogonal to $R ^ { l }$ , which is spanned by the first l basis vectors of a cell U. Let the height h of a cell-periodic set $S \subset \mathbb { R } ^ { n }$ with the cell U be the maximum distance between points in the orthogonal projection of S to $R ^ { n - l }$ , so if $l = n$ , then $h = 0$ . For any point $p \in S \cap U$ , let $d _ { k } ( S ; p )$ be the distance from p to its k-th nearest neighbor in the full set S. Then $\mathrm { P P C } ( S ) \sqrt [ \imath ] { k } - w < d _ { k } ( S ; p ) \leq \sqrt { ( \mathrm { P P C } ( S ) \sqrt [ \imath ] { k } + w ) ^ { 2 } + h ^ { 2 } , k \geq 1 }$

Theorem 3.7 (asymptotic of $\mathrm { P D D } ( S ; k )$ as $k \to + \infty )$ . For any point p in a cellperiodic set $S \subset \mathbb { R } ^ { n }$ , let $d _ { k } ( S ; p )$ be the distance from p to its $k { - } t h$ nearest neighbor in S. Then $\operatorname * { l i m } _ { k \to + \infty } \frac { d _ { k } ( S ; p ) } { \sqrt [ \ i ] { k } } = \mathrm { P P C } ( S )$ and hence $\operatorname* { l i m } _ { k  + \infty } { \frac { \mathrm { \bar { A } M D } _ { k } ( S ) } { \sqrt [ { \acute { k } } ] { k } } } = \mathrm { P P C } ( S )$

Proof of Theorem 3.7. Lemma 3.6 gives the following bounds for $\delta _ { k } = \frac { d _ { k } ( S ; p ) } { \sqrt [ \ i ] { k } } -$ PPC(S). The lower bound is $\delta _ { k } > - u _ { k }$ , where $u _ { k } = \frac { w } { \sqrt [ \ i ] { k } }  0$ as $k  + \infty$ because w is fixed. The upper bound is $\delta _ { k } \leq { \sqrt { ( \operatorname { P P C } ( S ) + u _ { k } ) ^ { 2 } + ( h / { \sqrt [ { k } ] { } } ) ^ { 2 } - \operatorname { P P C } ( S ) } } \to 0$ as $k \to + \infty$ , because h is fixed. Hence $\delta _ { k } = \frac { d _ { k } ( S ; p ) } { \sqrt [ \ i ] { k } } - \mathrm { P P C } ( S )  0 \ \mathrm { a s } \ k  + \infty$ □

By Theorem 3.7, $\mathrm { A M D } _ { k } ( S )$ and all distances in the last column of $\mathrm { P D D } ( S ; k )$ asymptotically approach $\mathrm { P P C } ( \boldsymbol { \overbar { S } } ) \sqrt [ \imath$ as $k  + \infty$ and hence are mainly determined by PPC(S) for large k. That is why the most descriptive information is contained in PDD(S; k) for smaller values of $k , { \mathrm { ~ e . g . } }$ . we use $k = 1 0 0$ atomic neighbors in most experiments on crystals. To neutralize the asymptotic growth, we subtract and also normalize by the term $\mathrm { P P C } ( S ) \sqrt [ \imath ] { k }$ to get simpler invariants under uniform scaling.

Definition 3.8 (simplified invariants ADA, PDA, AND, PND). Let $S \subset \mathbb { R } ^ { n }$ be any l-periodic set with an underlying lattice generated by l vectors. The Average Deviation from Asymptotic is $\mathrm { A D A } _ { k } ( S ) = \mathrm { A M D } _ { k } ( S ) - \mathrm { P P C } ( S ) \sqrt [ \sqrt ] { k }$ for $k \geq 1$ . The Pointwise Deviation from Asymptotic $\mathrm { P D A } ( S ; k )$ is obtained from the matrix PDD(S; k) by subtracting $\mathrm { P P C } ( S ) \sqrt [ \imath ] { j }$ from any distance in a row i and a column j for $i \geq 1 \leq j \leq k$ The Average Normalized Deviation is $\mathrm { A N D } _ { k } ( S ) = \mathrm { A D A } _ { k } ( S ) / ( \mathrm { P P C } ( S ) \sqrt [ \sqrt [ \sqrt ] { k } ) , k \geq 1$ The Pointwise Normalized Deviation $\mathrm { P N D } ( S ; k )$ obtained from $\mathrm { P D A } ( S ; k )$ by dividing every element in a row i and a column j by $\mathrm { P P C } ( S ) \sqrt [ \imath ] { j }$ for $i \geq 1 \leq j \leq k$

Corollary 3.9 (invariance of AND, PND under uniform scaling). For any lperiodic set $S \subset \mathbb { R } ^ { n } , \operatorname { A N D } _ { k } ( S )$ and $\mathrm { P N D } ( S ; k )$ in Definition 3.8 are invariant under isometry and uniform scaling for any $k \geq 1$ . Moreover, $\mathrm { A N D } _ { k } ( S ) \to 0$ as $k \to + \infty$

Proof. By Theorem 3.3, $\mathrm { P D D } ( S ; k )$ and hence all deviations in Definition 3.8 are invariant under isometry. Under uniform scaling $p \mapsto c p$ for a real constant $c \neq 0$ any inter-point distance and $\mathrm { P P C } ( S ) = \sqrt [ \imath ] { \frac { \mathrm { v o l } [ U \cap R ^ { l } ] } { m V _ { l } } }$ is multiplied by c because vol $[ U \cap R ^ { l } ]$ is scaled by the factor $c ^ { l }$ . Hence $\mathrm { A N D } _ { k } ( S )$ and $\mathrm { P N D } ( S ; k )$ are invariant under both isometry and uniform scaling. To prove that $\mathrm { A N D } _ { k } ( S ) \to 0 { \mathrm { ~ a s ~ } } k \to + \infty$ 2

$$
\text { use   Theorem   3.7: } \mathrm{AND} _ {k} (S) = \frac {\mathrm{ADA} _ {k} (S)}{\mathrm{PPC} (S) \sqrt [ l ]{k}} = \frac {\mathrm{AMD} _ {k} (S)}{\mathrm{PPC} (S) \sqrt [ l ]{k}} - 1 \to \frac {\mathrm{PPC} (S)}{\mathrm{PPC} (S)} - 1 = 0.
$$

We conjecture that $\mathrm { A D A } _ { k } ( S ) \to 0 { \mathrm { ~ a s ~ } } k \to + \infty$ without the extra division by $\sqrt [ \imath ] { k }$ for $l \geq 2$ , which is confirmed by experiments on crystals and holds for $S = \mathbb { Z } ^ { n }$ by Example C.1.

The key input sizes for computing $\mathrm { P D D } ( S ; k )$ of any l-periodic point set $S \subset \mathbb { R } ^ { n }$ are the number m of points in a unit cell U and the number k of neighbors. The full input consists of $k ,$ a basis of U and a motif of m points with coordinates in this basis as described in Definition 1.2. For a fixed dimension n and other parameters, the asymptotic complexity of $\mathrm { P D D } ( S ; k )$ will depend near linearly on both k, m.

The output $\mathrm { P D D } ( S ; k )$ is a matrix with at most m rows and exactly $k { \mathrel { + { 1 } } }$ columns, where m is the number of motif points. The first column contains the weights of rows, which sum to 1 and are proportional to the number of appearances of each row before collapsing in Definition 3.1, see Python code in appendix B. A diferent early version of Theorem 3.10 had a 5-line proof in [74, Theorem 5.1, appendix C].

Theorem 3.10 (PDD complexity). Let $S \subset \mathbb { R } ^ { n }$ be any l-periodic set with a minimum inter-point distance $d _ { \mathrm { m i n } }$ and a unit cell $U = P \times R ^ { n - l }$ , where P is a parallelepiped in the l-dimensional subspace $R ^ { l }$ with the orthogonal subspace $R ^ { n - l }$ in $\mathbb { R } ^ { n }$ . Consider the width $w = \operatorname* { s u p } _ { u , v \in P } | { \vec { u } } - { \vec { v } } |$ and the height h equal to the maximum

distance between points in the orthogonal projection of S to $R ^ { n - l }$ . If the motif $M =$ $S \cap U$ consists of m points, then $\mathrm { P D D } ( S ; k )$ can be computed for any $k \geq 1$ in time

$$
O (k m (2 ^ {4 n} \log k + \log m) + 2 ^ {1 2 n} m \log^ {2} k + (2 ^ {8 n} / l) k \log k + 2 ^ {8 n} a ^ {l} b k),
$$

where $a = 1 + \frac { 2 . 5 w + 2 h } { \mathrm { P P C } ( S ) }$ and $b = \log ( 2 \mathrm { P P C } ( S ) + 3 w + 5 h ) - \log d _ { \operatorname* { m i n } }$ . The complexity of $\operatorname { A M D } ( S ; k )$ and invariants $\mathrm { P D A } ( S ; k ) , \mathrm { P N D } ( S ; k )$ from Definition 3.8 is the same as for $\mathrm { P D D } ( S ; k )$ , because the extra computations can be done in time $O ( k m )$

Proof of Theorem 3.10. In the notations of Lemma 3.5, we have integers $1 \ \leq$ $l \leq n$ and a basis $\vec { v } _ { 1 } , \dotsc , \vec { v } _ { n }$ of $\mathbb { R } ^ { n }$ . The first l basis vectors $\vec { v } _ { 1 } , \dotsc , \vec { v } _ { l }$ generate the subspace $\mathbb { R } ^ { l } \subset \mathbb { R } ^ { n }$ and the lattice $\Lambda \subset \mathbb { R } ^ { l }$ . Fix the origin $0 \in \mathbb { R } ^ { n }$ at the center of the parallelepiped $U \cap R ^ { l }$ . Then any point $p \in M = S \cap U$ is covered by the closed ball $\bar { B } ( 0 ; r )$ for the radius $r = \sqrt { ( 0 . 5 w ) ^ { 2 } + h ^ { 2 } } \leq 0 . 5 w + h$ . By Lemma 3.6, all k neighbors of p are covered by the closed cylinder $C ( 0 ; R )$ of the radius $R =$ $r + \sqrt { ( \mathrm { P P C } ( S ) \sqrt { k } + w ) ^ { 2 } + h ^ { 2 } \le \mathrm { P P C } ( S ) \sqrt { k } + 1 . 5 w + 2 h }$ . To generate all Λ-translates of M within $C ( 0 ; R )$ , we gradually extend U in cylindrical layers by adding more shifted cells $U + \vec { v }$ for vectors $v \in \Lambda$ until we get the upper union ${ \cal U } ^ { + } ( 0 ; R )$ covering the cylinder $C ( 0 ; R )$ . The upper union ${ \cal U } ^ { + } ( 0 ; R )$ includes k neighbors of each motif point and has the size $\nu = | S \cap U ^ { + } ( 0 ; R ) | = m ^ { + } ( 0 ; R )$ m estimated by Lemma 3.5:

$$
\begin{array}{l} \nu \leq \left(\frac {R + w}{\mathrm{PPC} (S)}\right) ^ {l} \leq \left(\frac {\mathrm{PPC} (S) \sqrt [ l ]{k} + 2 . 5 w + 2 h}{\mathrm{PPC} (S)}\right) ^ {l} = \left(\sqrt [ l ]{k} + \frac {2 . 5 w + 2 h}{\mathrm{PPC} (S)}\right) ^ {l} = \\ = k \left(1 + \frac {2 . 5 w + 2 h}{\mathrm{PPC} (S) \sqrt [ l ]{k}}\right) ^ {l} \leq k \left(1 + \frac {2 . 5 w + 2 h}{\mathrm{PPC} (S)}\right) ^ {l} = a ^ {l} k, \text {where} a = 1 + \frac {2 . 5 w + 2 h}{\mathrm{PPC} (S)}. \end{array}
$$

For the nearest neighbor search [30], we can build a compressed cover tree on ν points of $T = S \cap U ^ { + } ( 0 ; R )$ in time $\begin{array} { r } { O ( \nu c _ { \mathrm { m i n } } ^ { 8 } \log \frac { 2 R + h } { d _ { \mathrm { m i n } } } ) } \end{array}$ by [31, Theorem 3.7], where $c _ { \operatorname* { m i n } } \leq 2 ^ { n }$ is the minimized expansion constant of $T _ { \cdot }$ , and $\frac { 2 R + h } { d _ { \operatorname* { m i n } } }$ is the upper bound for the ratio of max/min inter-point distances. Then $R \leq \mathrm { P P C } ( S ) \sqrt [ \ i ] { k } + 1 . 5 w + 2 h$ gives

$$
\begin{array}{l} \log (2 R + h) \leq \log (\sqrt [ l ]{k} (2 \mathrm{PPC} (S) + 3 w + 5 h)) = \log (2 \mathrm{PPC} (S) + 3 w + 5 h) + (\log k) / l, \\ \text {so} \log \frac {2 R + h}{d _ {\min}} \leq b + \frac {1}{l} \log k, \text {where} b = \log (2 \mathrm{PPC} (S) + 3 w + 5 h) - \log d _ {\min}. \end{array}
$$

Using a compressed cover tree on $T$ by [31, Theorem 4.9], we can find k neighbors of m points from $S \cap U$ among ν points of $T$ in time $O \big ( m c ^ { 2 } ( \log k ) ( c _ { \operatorname* { m i n } } ^ { 1 0 } \log \nu + c k ) \big )$ where $c _ { \operatorname* { m i n } } \leq c \leq 2 ^ { n }$ are expansion constants of T. Since log $\nu \leq \log k + l \log a ,$ , we compute distances from each of m points to their k nearest neighbors in $T$ in time

$$
\begin{array}{l} O \big (\nu c _ {\min} ^ {8} (b + (\log k) / l) \big) + O \big (m c ^ {2} \log k (c _ {\min} ^ {1 0} \log \nu + c k) \big) \leq \\ O \big (a ^ {l} k 2 ^ {8 n} (b + (\log k) / l) \big) + O \big (m 2 ^ {2 n} \log k (2 ^ {1 0 n} (\log k + l \log a) + 2 ^ {2 n} k) \big) \leq \\ O \big (2 ^ {8 n} a ^ {l} b k + (2 ^ {8 n} / l) k \log k \big) + O \big (2 ^ {4 n} m (k \log k + 2 ^ {8 n} (\log^ {2} k + l (\log a) \log k)) \leq \\ O \big (2 ^ {4 n} (m + 2 ^ {4 n} / l) k \log k + 2 ^ {1 2 n} m \log^ {2} k + 2 ^ {8 n} a ^ {l} b k \big), \text {we used} l \log a \leq O (\log k). \end{array}
$$

The ordered lists of distances from points $p \in S \cap U$ to their k nearest neighbors in $T$ are the rows of the matrix $D ( S ; k )$ . If convenient, we can lexicographically sort m lists of k ordered distances, which needs time $O ( k m \log m )$ , because a comparison of ordered lists of the length k takes $O ( k )$ time. The total time for $\mathrm { P D D } ( S ; k )$ is

$$
\begin{array}{l} O (2 ^ {4 n} (m + 2 ^ {4 n} / l) k \log k + 2 ^ {1 2 n} m \log^ {2} k + 2 ^ {8 n} a ^ {l} b k) + O (k m \log m) = \\ O (k m (2 ^ {4 n} \log k + \log m) + 2 ^ {1 2 n} m \log^ {2} k + (2 ^ {8 n} / l) k \log k + 2 ^ {8 n} a ^ {l} b k). \end{array}
$$

The worst-case estimate in Theorem 3.10 is conservative due to the upper bound $2 ^ { n }$ for the expansion constants $c _ { \operatorname* { m i n } } , c$ from [31, Definition 1.4]. We conjecture that this upper bound can be reduced to $2 ^ { l }$ for any l-periodic point set $S \subset \mathbb { R } ^ { n }$

For any fixed dimensions $l \leq n$ , if we ignore the parameters $a , b , d _ { \operatorname* { m i n } }$ , and $\mathrm { P P C } ( S )$ then the complexity in Theorem 3.10 becomes $O ( k m ( \log k + \log m ) )$ , which is nearlinear in both k, m. For the most practical dimensions $l = n = 3$ , experiments in section 6 will report running times in minutes on a modest desktop computer.

4. Lipschitz continuous Earth Mover’s Distance on invariants. This section proves the continuity of the vectorial invariants AMD, ADA, AND, matrix invariants PDD, PDA, PND, and their averages. We will use the Earth Mover’s Distance (EMD) [63], which is well-defined for any weighted distributions of diferent sizes.

Definition 4.1 of EMD makes sense for any matrix invariant I(S) that is an unordered collection of row vectors $\vec { R } _ { i } ( S )$ with weights $w _ { i } ( S ) ~ \in ~ ( 0 , 1 ]$ satisfying m(S) $\sum _ { i = 1 } ^ { \setminus } w _ { i } ( S ) = 1$ . Each row $\vec { R } _ { i } ( S )$ should have a size independent of i, e.g. the number k of neighbors in PDD(S; k). For any $\vec { R _ { i } } = ( r _ { i 1 } , \dots , r _ { i k } )$ and $\vec { R } _ { j } = ( r _ { j 1 } , \ldots , r _ { j k } )$ , the Minkowski distance is $L _ { q } ( \vec { R } _ { i } , \vec { R } _ { j } ) = \bigl ( \sum _ { l = 1 } ^ { \kappa } | r _ { i l } - r _ { j l } | ^ { q } \bigr ) ^ { 1 / q } , L _ { \infty } ( \vec { R } _ { i } , \vec { R } _ { j } ) = \operatorname* { m a x } _ { l = 1 , \ldots , k } | r _ { i l } - r _ { j l } |$ We illustrate EMD for perturbations that scale up a unit cell, as in $\mathrm { F i g . 2 \ ( l e f t ) }$ . The integer sequence Z has $\mathrm { P D D } ( \mathbb { Z } ; 2 ) = ( 1 ; 1 , 1 )$ , a single row of weight 1 and unit distances to 2 neighbors. The periodic sequence $\mathbb { Z } _ { \varepsilon } = \{ 0 , 1 + \varepsilon , 2 - \varepsilon \} + 3 \mathbb { Z }$ is obtained from Z by ε-perturbations of points 1, 2 and all their translates with period 3. Then

PDD $\begin{array} { r } { \mathfrak { ( } \mathbb { Z } _ { \varepsilon } ; 2 ) = \left( \begin{array} { l } { 1 / 3 } \\ { 2 / 3 } \end{array} \middle | \begin{array} { l l } { 1 + \varepsilon } & { 1 + \varepsilon } \\ { 1 - 2 \varepsilon } & { 1 + \varepsilon } \end{array} \right) } \end{array}$ , where the 2nd row represents the shifted points $1 + \varepsilon , 2 - \varepsilon$ . After splitting $\mathrm { P } \mathrm { \hat { D } D } ( \mathbb { Z } ; 2 ) = ( 1 ; 1 , 1 )$ into two identical rows of weights ${ \frac { 1 } { 3 } } , { \frac { 2 } { 3 } }$ and using $L _ { \infty }$ on vectors of two distances, a diference between PDDs can be defined as the weighted average $\begin{array} { r } { \frac { 1 } { 3 } \varepsilon + \frac { 2 } { 3 } 2 \varepsilon = \frac { 5 } { 3 } \varepsilon . } \end{array}$ , which is generalized below.

Definition 4.1 (Earth Mover’s Distance $\mathrm { E M D } _ { q } )$ . Let discrete sets $S , Q$ in a metric space have weighted distributions $I ( S ) , I ( Q )$ as above. For any real $q \geq 1$ , m(S) m(Q) the Earth Mover’s Distance $\mathrm { E M D } _ { q } ( I ( S ) , I ( Q ) ) = \sum _ { i = 1 } ^ { m \times \nu } \sum _ { j = 1 } ^ { m \times \infty } f _ { i j } L _ { q } ( \vec { R } _ { i } ( S ) , \vec { R } _ { j } ( Q ) )$ is minimized over variable parameters $f _ { i j } \in [ 0 , 1 ]$ subject to the conditions $\sum _ { j = 1 } ^ { m ( Q ) } f _ { i j } =$ $w _ { i } ( S ) ~ f o r ~ i = 1 , \ldots , m ( S ) ~ a n d ~ \sum _ { i = 1 } ^ { m ( S ) } f _ { i j } = w _ { j } ( Q ) ~ f o r ~ j = 1 , \ldots , m ( Q ) .$

The first condition $\sum _ { j = 1 } ^ { m ( Q ) } f _ { i j } \leq w _ { i } ( S )$ means that not more than the weight $w _ { i } ( S )$ of the vector $\vec { R } _ { i } ( S )$ ‘flows’ into all vectors $\vec { R } _ { j } ( Q )$ via optimized parameters $f _ { i j } \in [ 0 , 1 ]$ m(S) for $j = 1 , \ldots , m ( Q )$ . The second condition $\sum _ { i = 1 } ^ { \setminus } \ f _ { i j } = w _ { j } ( Q )$ means that all ‘flows $f _ { i j }$ from $\vec { R } _ { i } ( S )$ for $i = 1 , \ldots , m ( S )$ ‘flow’ into $\vec { R } _ { j } ( Q )$ up to the maximum weight $w _ { j } ( Q )$

The EMD satisfies all metric axioms [63, appendix], needs $O ( m ^ { 3 } \log m )$ time for distributions of a maximum size m, and can be approximated in $O ( m )$ time [68].

The Lipschitz continuity of invariants in EMD will use bounded perturbations of points up to ε in the metric $d _ { X }$ of an ambient space X. Since atoms are not outliers or noise, such perturbations can be formalized as the bottleneck distance $d _ { B } ( S , Q ) =$ $\operatorname* { i n f } _ { g : S \to Q } \ \operatorname* { s u p } _ { p \in S } d _ { X } ( g ( p ) , p )$ minimized over all bijections $g : S  Q$ between (possibly infinite) sets. This definition is computationally intractable even for finite sets due to exponentially many m! bijections between sets of m points. [74, Example 2.1] shows that the 1-dimensional lattices Z and $( 1 + \delta ) \mathbb { Z }$ have $d _ { B } = + \infty$ for any $\delta > 0$

If S, Q are lattices of equal density (equal unit cell volume), they have a finite bottleneck distance $d _ { B }$ by [28, Theorem 1(iii)]. If we consider only periodic point sets $S , Q \subset \mathbb { R } ^ { n }$ with the same density (or unit cells of the same volume), $d _ { B } ( S , Q )$ becomes a well-defined wobbling distance [19], which is still discontinuous under perturbations by [74, Example 2.2], see related results for non-periodic sets in [50].

Recall that the packing radius $r ( S )$ is the minimum half-distance between any points of S, or $r ( S )$ is the maximum radius r to have disjoint open balls of radius r centered at all points of S. Theorem 4.2 extends [74, Theorem 4.3, proved in appendix C] to finite and l-periodic sets, and distances based on any Minkowski metric $L _ { q }$

Theorem 4.2 (Lipschitz continuity). Let M be a finite subset of a discrete set S in a space X with a metric $d _ { X }$ . Let Q and its finite subset T be obtained from S and M, respectively, by perturbing every point of S up to ε in the metric $d _ { X }$ . Fix any real $q \in [ 1 , + \infty ]$ and an integer $k \geq 1$ . Interpret <sup>q</sup> k as 1 in the limit case $q = + \infty$ $( a ) \ T h e n \ E \mathrm { M D } _ { q } ( \mathrm { P D D } ( S , M ; k ) , \mathrm { P D D } ( Q , T ; k ) ) \leq 2 \varepsilon \sqrt [ q ] { k } .$

(b) If S, Q are l-periodic and min $\{ r ( S ) , r ( Q ) \} > \varepsilon$ , then $\mathrm { P P C } ( S ) = \mathrm { P P C } ( Q )$ , and $\mathrm { E M D } _ { q } ( \mathrm { P D A } ( S ; k ) , \mathrm { P D A } ( Q ; k ) ) \leq 2 \varepsilon \sqrt [ q ] { k } , \mathrm { E M D } _ { q } ( \mathrm { P N D } ( S ; k ) , \mathrm { P N D } ( Q ; k ) ) \leq \frac { 2 \varepsilon \sqrt [ q ] { k } } { \mathrm { P P C } ( S ) } .$

Theorem 4.2 is proved in appendix C similar to [77, Lemma 8] for $q = + \infty$ . All columns of PDD, PDA, PND are ordered by the index k of neighbors. Though their rows are unordered (as points of a motif M), all such matrices even with diferent numbers of rows can be compared by Earth Mover’s Distance, or by any other metrics on weighted distributions, see Definition 4.1. We can simplify any PDD into a fixedsize matrix, which can be flattened into a vector, while keeping the continuity and almost all invariant data. Any distribution of m unordered values can be reconstructed from its m moments below. When all weights $w _ { i }$ are rational as in our case, the distribution can be expanded to equal-weighted values $a _ { 1 } , \ldots , a _ { m }$ . The m moments can recover all $a _ { 1 } , \ldots , a _ { m }$ as roots of a degree m polynomial whose coeficients are expressed via the m moments [52], e.g. any $a , b \in \mathbb { R }$ can be found from $a + b , a ^ { 2 } + b ^ { 2 }$ as the roots of $x ^ { 2 } - ( a + b ) x + a b$ , where ab $= { \textstyle { \frac { 1 } { 2 } } } ( ( a + b ) ^ { 2 } - ( a ^ { 2 } + b ^ { 2 } ) )$

Let A be any unordered set of real numbers $a _ { 1 } , \ldots , a _ { m }$ with weights $w _ { 1 } , \ldots , w _ { m }$ respectively, such that $\sum _ { i = 1 } ^ { m } w _ { i } = 1$ . For any integer $t \geq 1$ , the t-th moment [43,

section 2.7] is $\mu _ { t } ( A ) = \sqrt [ t ] { m ^ { 1 - t } \sum _ { i = 1 } ^ { m } w _ { i } a _ { i } ^ { t } , \mathrm { s o } \mu _ { 1 } ( A ) = \sum _ { i = 1 } ^ { m } w _ { i } a _ { i } }$ is the usual average.

For any integer $t \geq 2$ , we avoid subtracting $\mu _ { 1 }$ from the numbers $a _ { 1 } , \ldots , a _ { m }$ which would convert $\mu _ { 2 }$ into the standard deviation $\sigma _ { \mathrm { { i } } }$ , and normalize by the factor $m ^ { ( 1 / t ) - 1 }$ to guarantee the continuity of moments with the Lipschitz constant $\lambda = 2$

Definition 4.3 (t-moments matrix $\mu ^ { ( t ) } )$ . Fix any integer $t \geq 1$ . Let $I ( S )$ be a matrix invariant of a cell-periodic set S. For every column A of I(S), consisting of unordered numbers with weights, write the column $( \mu _ { 1 } ( A ) , \ldots , \mu _ { t } ( A ) )$ . All new columns form the t-moments matrix $\mu ^ { ( t ) } [ I ( S ) ]$ ], which has t canonically ordered rows.

For $t = 1$ , the 1×k matrix $\mu ^ { ( 1 ) } [ \mathrm { P D D } ( S ; k ) ]$ appeared in Definition 3.1 as the vector $\operatorname { A M D } ( S ; k ) = ( \operatorname { A M D } _ { 1 } , \dots , \operatorname { A M D } _ { k } )$ . All rows and columns of the matrix $\mu ^ { ( t ) } [ I ( S ) ]$ are ordered, but this matrix is a bit weaker than $I ( S )$ because each column can be reconstructed from its moments (for a large enough t) only up to permutation. However, we can flatten any matrix $\mu ^ { ( t ) } [ I ( S ) ]$ to a vector for machine learning [10, 11].

Theorem 4.4 extends [74, Theorem 4.2, proved in appendix C] to the new invariants PDA, PND of any finite and l-periodic sets for a Minkowski metric $L _ { q } , q \ge 1$

Theorem 4.4 (lower bounds of EMD). For finite or l-periodic sets $S , Q \subset \mathbb { R } ^ { n }$

$$
\operatorname{EMD} _ {q} (\operatorname{PDD} (S; k), \operatorname{PDD} (Q; k)) \geq L _ {q} (\operatorname{AMD} (S; k), \operatorname{AMD} (Q; k)),
$$

(b) $\mathrm { E M D } _ { q } ( \mathrm { P D A } ( S ; k ) , \mathrm { P D A } ( Q ; k ) ) \ge L _ { q } ( \mathrm { A D A } ( S ; k ) , \mathrm { A D A } ( Q ; k ) ) .$ ;

(c) $\mathrm { E M D } _ { q } ( \mathrm { P N D } ( S ; k ) , \mathrm { P N D } ( Q ; k ) ) \ge L _ { q } ( \mathrm { A N D } ( S ; k ) , \mathrm { A N D } ( Q ; k ) )$ for any $q , k \geq 1$

5. Generic completeness of Pointwise Distance Distributions. We prove the generic completeness in both finite (easy) and periodic (much harder) cases.

Theorem 5.1. Any cloud $C \subset \mathbb { R } ^ { n }$ of m unordered points with distinct inter-point distances can be reconstructed from $\mathrm { P D D } ( C ; m - 1 )$ , uniquely under isometry.

Proof of Theorem 5.1. Since all inter-point distances are distinct, every such distance $| p - q |$ between points $p , q \in C$ appears twice in $\mathrm { P D D } ( C ; m - 1 )$ : once in the row of $p$ and once in the row of q. After choosing an arbitrary order of points, $\operatorname { P D D } ( C ; m - 1 )$ sufices to reconstruct the classical distance matrix on ordered points. This distance matrix determines $C \subset \mathbb { R } ^ { n }$ uniquely under isometry [45]. □

Conjecture 5.2 (completeness of PDD in $\mathbb { R } ^ { 2 } )$ . Any cloud $C \subset \mathbb { R } ^ { 2 }$ of m unordered points can be reconstructed from ${ \mathrm { P D D } } ( C ; m - 1 )$ uniquely under isometry.

Theorem 5.3 (completeness of PDD for $m \leq 4 ~ \mathrm { p o i n t s } )$ ${ \mathrm { P D D } } ( C ; m - 1 )$ is a complete isometry invariant of all clouds $C \subset \mathbb { R } ^ { n }$ for any $m \leq 4$ unordered points.

For a periodic point set $S \subset \mathbb { R } ^ { n }$ , the generic completeness of PDD is much harder because infinitely many distances between points of S are repeated due to periodicity. We introduce a few auxiliary concepts to define distance-generic periodic sets later.

For any point p in a lattice $\Lambda \subset \mathbb { R } ^ { n }$ , the open Voronoi domain $V ( \Lambda ; p ) = \{ q \in$ $\mathbb { R } ^ { n }$ such that $| q - p | < | q - p ^ { \prime } |$ for any $p ^ { \prime } \in \Lambda - p \}$ is the neighborhood of all points $q \in \mathbb { R } ^ { n }$ that are strictly closer to p than to all other points $p ^ { \prime }$ of the lattice Λ [69].

The Voronoi domains $V ( \Lambda ; p )$ of diferent points $p \in \Lambda$ are disjoint translation copies of each other and their closures tile R<sup>n</sup>, so $\cup _ { p \in \Lambda } { \bar { V } } ( \Lambda ; p ) = \mathbb { R } ^ { n }$ . For example, for a generic lattice $\Lambda \subset \mathbb { R } ^ { 2 }$ , the domain $V ( \Lambda ; p )$ is a centrally symmetric hexagon.

Points $p , p ^ { \prime } \in \Lambda$ are Voronoi neighbors if their Voronoi domains share a boundary point, so $\bar { V } ( \Lambda ; p ) \cap \bar { V } ( \Lambda , p ^ { \prime } ) \neq \emptyset$ . Below we always assume that any lattice Λ is shifted to contain the origin 0, also any periodic point set $S = \Lambda + M$ has a point at 0.

Definition 5.4 (neighbor set $N ( \Lambda )$ and basis distances). For any lattice $\Lambda \subset$ $\mathbb { R } ^ { n }$ , the neighbor set of the origin 0 is $N ( \Lambda ) = \Lambda \cap \bar { B } ( 0 ; r ) \setminus \{ 0 \}$ for a minimum radius r such that $N ( \Lambda )$ is not contained in any afine $( n - 1 )$ -dimensional subspace of $\mathbb { R } ^ { n }$ and $N ( \Lambda )$ includes all $n + 1$ nearest neighbors (within Λ) of any point $q \in V ( \Lambda ; 0 )$

Consider all sets of unordered points $p _ { 1 } , \dotsc , p _ { n } \in N ( \Lambda )$ that are linearly independent, i.e. the vectors $\vec { p _ { 1 } } , \dotsc , \vec { p _ { n } }$ form a linear basis $o f \mathbb { R } ^ { n }$ . For any point $q \in V ( \Lambda ; 0 )$ a lexicographically smallest list of distances $d _ { 1 } ( q ) \leq \dots \leq d _ { n } ( q )$ from q to a set of linearly independent points $p _ { 1 } , \dotsc , p _ { n } \in N ( \Lambda )$ is called the list of basis distances $o f q$

The linear independence of vectors $\vec { p _ { 1 } } , \dots , \vec { p _ { n } }$ in Definition 5.4 guarantees that any point q is uniquely determined in $\mathbb { R } ^ { n }$ by its distances $| q | , d _ { 1 } ( q ) , \dots , d _ { n } ( q )$ to $n + 1$ neighbors $0 , p _ { 1 } , \ldots , p _ { n }$ , which are not in the same (n − 1)-dimensional subspace.

Let Λ be generated by $( 2 , 0 ) , ( 0 , 1 )$ . The Voronoi domain $V ( \Lambda ; 0 )$ is the rectangle $( - 1 , 1 ) \times ( - 0 . 5 , 0 , 5 )$ . The neighbor set $N ( \Lambda ) \subset \Lambda$ includes the 3rd neighbors $( 0 , \pm 2 )$ of the points $( 0 , \pm 0 . 4 ) \in V ( \Lambda ; 0 )$ . Indeed, if in Definition 5.4 Λ has a radius $r \textless 2$ then $\Lambda \cap \bar { B } ( 0 ; r ) \setminus \{ 0 \} = \{ ( 0 , \pm 1 ) \}$ is in the 1-dimensional subspace $( y { \mathrm { - a x i s } } )$ of $\mathbb { R } ^ { 2 }$ . For $q = ( 0 , 0 . 4 )$ , considering all pairs $( \vec { p } _ { 1 } , \vec { p } _ { 2 } )$ that generate $\mathbb { R } ^ { 2 }$ among the four possibilities $( ( 0 , \pm 1 ) , ( \pm 2 , 0 ) )$ , we find the basis distances $d _ { 1 } ( q ) = 0 . 6 < d _ { 2 } ( q ) = \sqrt { 0 . 4 ^ { 2 } + 2 ^ { 2 } } \approx 2 . 0 4$ for the 2nd and 3rd lattice neighbors $p _ { 1 } = ( 0 , 1 )$ and $p _ { 2 } = ( \pm 2 , 0 )$ of q, respectively.

Lemma 5.5. The neighbor set $N ( \Lambda )$ of any lattice Λ is covered by $\bar { B } ( 0 ; 2 R ( \Lambda ) )$ where the covering radius $R ( \Lambda )$ is the minimum $R > 0$ such that $\cup _ { p \in \Lambda } \bar { B } ( p ; R ) = \mathbb { R } ^ { n }$

Proof of Lemma 5.5. Any point p in the closure $\bar { V } ( \Lambda ; 0 )$ of the Voronoi domain has $n + 1$ lattice neighbors (within Λ) among them the origin $0 \in \Lambda$ and at least $2 ( 2 ^ { n } - 1 )$ Voronoi neighbors of 0 [24]. In $\mathbb { R } ^ { n }$ , any vertex of the boundary of $V ( \Lambda ; 0 )$ is equidistant to at least $n + 1$ points of Λ (the origin 0 and its n Voronoi neighbors). The longest of these distances to Voronoi neighbors is the covering radius $R ( \Lambda )$ . The ball $\bar { B } ( 0 ; 2 R ( \Lambda ) )$ covers all Voronoi neighbors of 0 and hence the neighbor set $N ( \Lambda ) . \perp$

Definition 5.6 (a distance-generic set). A periodic point set $S = M + \Lambda \subset \mathbb { R } ^ { n }$ with the origin $0 \in \Lambda \subset S$ is called distance-generic if the following conditions hold. $\left( 5 . 6 a \right)$ For any points $p , q \in S \cap V ( \Lambda ; 0 )$ , the vectors ${ \vec { p , q } }$ are not orthogonal.

(5.6b) For vectors ${ \vec { u } } , { \vec { v } }$ between any two pairs of points in $S , \ i f \left| { \vec { u } } \right| = l | { \vec { v } } | \leq 2 R ( \Lambda )$ for $l = 1 , 2$ , then ${ \vec { u } } = \pm l { \vec { v } }$ and $\vec { v } \in \Lambda$

(5.6c) For any point $q \ \in \ S \cap V ( \Lambda ; 0 )$ , let $d _ { 0 } \ = \ | q |$ be its distance to the closest neighbor $p _ { 0 } = 0$ in Λ. Take any linearly independent points $p _ { 1 } , \dotsc , p _ { n } \in N ( \Lambda )$ and any distances $d _ { 1 } \leq \cdots \leq d _ { n }$ from q to some points in $S \cap { \bar { B } } ( 0 ; 2 R ( \Lambda ) )$ The $n + 1$ spheres $\partial B ( p _ { i } ; d _ { i } )$ can meet at a single point of $S \cap V ( \Lambda ; 0 )$ only if $d _ { 1 } \leq \cdots \leq d _ { n }$ are the basis distances of q and only for two tuples $p _ { 1 } , \dotsc , p _ { n } \in N ( \Lambda )$ related $b y \vec { v } \mapsto - \vec { v }$

Condition (5.6b) means that all inter-point distances are distinct apart from necessary exceptions due to periodicity. Since any periodic set $S = M + \Lambda \subset \mathbb { R } ^ { n }$ is invariant under translations along all vectors of $\Lambda ,$ , condition (5.6b) for $| \vec { v } | \le 2 R ( \Lambda )$ can be checked only for vectors from all points of S in the original Voronoi domain $V ( \Lambda ; 0 )$ to all points in the domain $3 V ( \Lambda ; 0 )$ extended by factor 3. Condition (5.6b) implies that S has no points on the boundary $\partial V ( \Lambda ; 0 )$ , because any such point is equidistant to points $0 , v \in \Lambda$ and hence should belong to Λ. Let a lattice distance be the Euclidean distance from any $p \in M = S \cap V ( \Lambda ; 0 )$ to its lattice translate $p + \vec { v }$ for all $\vec { v } \in \Lambda$ . Condition (5.6a) guarantees that only a lattice distance d appears together with 2d (and possibly with higher multiples) in a row of $\mathrm { P D D } ( S ; k )$ . Any such d and its multiples are repeated twice in every row, because Λ is centrally symmetric.

Lemma 5.7 (almost any periodic set is distance-generic). Let $S = M + \Lambda \subset \mathbb { R } ^ { n }$ be any periodic point set. For any $\varepsilon > 0$ , one can perturb coordinates of a basis of Λ and of points from M up $t o \ \varepsilon$ such that the resulting perturbation $S ^ { \prime }$ of S is a distance-generic periodic point set in the sense of Definition 5.6.

Proof. We can assume that the motif M of S is a subset of the open Voronoi domain $V ( \Lambda ; 0 )$ and include the origin 0. We show below that conditions $\mathrm { ( 5 . 6 a , b ) }$ define a codimension 1 discriminant (singular subspace) in the space of all parameters P that are coordinates of points of M and of basis vectors of $\Lambda$ . In condition (5.6a), for any points $p , q \in V ( \Lambda ; 0 )$ , the orthogonality is expressed as $f _ { a } ( p , q ) = \vec { p } \cdot \vec { q } =$ $\sum _ { i = 1 } ^ { n } p _ { i } q _ { i } = 0$ . In condition (5.6b), for any vectors ${ \vec { u } } , { \vec { v } }$ that join points of $S _ { ; }$ , have a maximum length $2 R ( \Lambda )$ , and satisfy $u \neq \pm l \vec { v }$ for $l = 1 , 2$ , the equality $| \vec { u } | = l | \vec { v } |$ can be written as $f _ { b } ( u , v ) = \sum _ { i = 1 } ^ { n } u _ { i } ^ { 2 } - l ^ { 2 } \sum _ { i = 1 } ^ { n } v _ { i } ^ { 2 } = 0$ . So condition (5.6a) forbids a codimension 1 subspace defined by finitely many equations $f _ { b } ( u , v ) = 0$ for all u, v above.

Similarly, condition (5.6c) can be written via polynomial equations in point coordinates. For any fixed radii $d _ { 0 } , \ldots , d _ { n } .$ , almost all $n + 1$ spheres in $\mathbb { R } ^ { n }$ , whose centers are not in any $( n - 1 )$ )-dimensional afine subspace, have no common points. Hence condition (5.6c) also forbids a codimension 1 subspace. All involved functions in equations above are continuous in the coordinates of points and basis vectors. Then a motif $M = S \cap V ( \Lambda ; 0 )$ and a basis of Λ can be slightly perturbed to move $S$ to $S ^ { \prime }$ outside the union of all finitely many codimension 1 subspaces above. Hence any periodic point set S can be made distance-generic by a small enough perturbation.

The size m of a motif M is an isometry invariant because any isometry maps N to another hose motif of the same size. In dimensions $n = 2 , 3$ , any lattice Λ can be reconstructed from its complete isometry invariants [47, 46]. Theorem 5.8 reconstructs a periodic point set $S = M + \Lambda \subset \mathbb { R } ^ { n }$ in any dimension $n \geq 2$ from the invariant $I ( S )$ consisting of $m , \operatorname { P D D } ( S ; k )$ , and (complete invariants of) a lattice Λ to satisfy completeness (1.6a) for distance-generic periodic sets $S \subset \mathbb { R } ^ { n }$ . New Lemma 5.7 and the arguments below clarify the early unreviewed proof in [74, appendix C].

Theorem 5.8 (generic completeness of PDD). Let $S = M + \Lambda \subset \mathbb { R } ^ { n }$ be any distance-generic periodic set whose motif M has m points. Let $R ( \Lambda )$ be the smallest radius R such that all closed balls with centers $p \in \Lambda$ and radius R cover $\mathbb { R } ^ { n }$ . For any $k$ such that all distances in the last column of $\mathrm { P D D } ( S ; k )$ are larger than $2 R ( \Lambda )$ ), S can be reconstructed from m, Λ, and $\mathrm { P D D } ( S ; k )$ , uniquely under isometry in $\mathbb { R } ^ { n }$

Proof. The given number m of points in a unit cell U of Λ is a common multiple of all denominators in rational weights of the rows in the given matrix $\mathrm { P D D } ( S ; k )$ Enlarge $\mathrm { P D D } ( S ; k )$ by replacing every row of a weight w with the integer number mw of identical rows having the same weight $\frac { 1 } { m }$ . One can assume that the origin $0 \in \Lambda$ belongs to the motif M of S and is represented by the first row of $\mathrm { P D D } ( S ; k )$

If $\mathrm { P D D } ( S ; k )$ has $m \geq 2$ rows, we will reconstruct all other $m - 1$ points of the periodic point set S within the open Voronoi domain $V ( \Lambda ; 0 )$ . No points of $S$ can be on the boundary of $V ( \Lambda ; 0 )$ due to condition (5.6b) on distinct distances.

Remove from each row of $\mathrm { P D D } ( S ; k )$ all lattice distances between any points of Λ. Then every remaining distance is between only points $p , q \in S$ such that ${ \vec { p } } - { \vec { q } } \notin \Lambda$ Take a unique point $q \in S \cap V ( \Lambda ; 0 ) \setminus \{ 0 \}$ that has the smallest distance $d _ { 0 } = | q |$ to the origin and hence uniquely determined in the row of $q$ in $\mathrm { P D D } ( S ; k )$ . Then we will look for $n$ basis distances $d _ { 1 } < \cdots < d _ { n }$ from $q$ to its further n lattice neighbors $p _ { 1 } , \dotsc , p _ { n } \in N ( \Lambda ) \subset \Lambda - 0$ such that $\vec { p _ { 1 } } , \dotsc , \vec { p _ { n } }$ form a linear basis of $\mathbb { R } ^ { n }$ . All basis distances $d _ { 0 } , \ldots , d _ { n }$ are distinct due to (5.6b). By Lemma 5.5 they appear once in both rows of the points $0 , q \in S$ in $\mathrm { P D D } ( S ; k )$ after the shortest distance $d _ { 0 } = | q |$

Though the basis distances of $q$ may not be the n smallest values appearing after $d _ { 0 } \ = \ | q |$ in the first and second rows of $\mathrm { P D D } ( S ; k )$ , we will try all subsequences $d _ { 1 } < \cdots < d _ { n }$ of distinct distances shared by both rows. Similarly, we cannot be sure that n closest neighbors of $q$ in $S \setminus \{ 0 \}$ define linearly independent vectors of Λ.

Hence we try all linearly independent points $p _ { 1 } , \dotsc , p _ { n } \in N ( \Lambda )$ . For all finitely many choices, we check if the $n + 1$ spheres $\partial B ( p _ { i } ; d _ { i } )$ meet at a single point in $V ( \Lambda ; 0 )$ , which will be the required point q. These $( n - 1 )$ )-dimensional spheres are 1D circles for $n = 2$ and 2D spheres for $n = 3$ . Condition (5.6c) will guarantee below a reconstruction of $q$ as a single intersection of these $n + 1$ spheres of dimension $n - 1$

The basis distances $d _ { 1 } < \cdots < d _ { n }$ of q should form the lexicographically smallest list among all lists of distances from q to points $p _ { 1 } , \dotsc , p _ { n } \in N ( \Lambda )$ . This smallest list emerges for at most two tuples of linearly independent points $p _ { 1 } , \dotsc , p _ { n } \in N ( \Lambda )$ related by the isometry ${ \vec { v } } \mapsto - { \vec { v } } ,$ which preserves Λ. For a first reconstruction outside $\Lambda .$ , we choose any of these tuples and find the intersection point $q = \cap _ { i = 0 } ^ { n } \partial B ( p _ { i } ; d _ { i } )$

Any other point $p \in ( S \setminus \{ 0 , q \} ) \cap V ( \Lambda ; 0 )$ is uniquely determined similarly to the point $q$ above by using its basis distances $d _ { 0 } ( p ) < d _ { 1 } ( p ) < \dots < d _ { n } ( p )$ to points $0 = p _ { 0 } , p _ { 1 } , \dotsc , p _ { n } \in N ( \Lambda )$ . At the end of reconstruction, we have a final choice between $\pm p$ symmetric with respect to the origin 0. Since the second point $q$ is already fixed, the third point $p$ is also restricted by the distance $| p - q |$ appearing once only in the second and third rows of $\mathrm { P D D } ( S ; k )$ . The distance $| p - q |$ doesn’t help to resolve the ambiguity between $\pm p$ only if $q$ belongs to the bisector of points equidistant to $\pm p$ In this case, $p , 0 , q$ form a right-angle triangle, which is forbidden by condition (5.6a). Hence $p$ is uniquely determined by the already fixed point $q$ and lattice Λ. □

6. Detecting near-duplicates in the world’s largest databases. This section reports thousands of previously unknown (near-)duplicates in the world’s largest databases [70, 37, 80, 41]. The sizes in Table 2 below are the numbers of all periodic crystals (with no disorder and full geometric data) in September 2024 (total number is 1,847,462, see Table SM6 and all experimental details in appendix A.

Table 2  
Links and versions of the world’s largest materials databases, see their sizes in Table SM6.

<table><tr><td>database and web address</td><td>version</td></tr><tr><td>CSD: Cambridge Structural Database, http://ccdc.cam.ac.uk</td><td>version 6.00</td></tr><tr><td>COD: Crystallography Open Database, crystallography.net/cod</td><td>July 30, 2024</td></tr><tr><td>ICSD: Inorganic Crystal Structures, icsd.products.fiz-karlsruhe.de</td><td>Feb 25, 2025</td></tr><tr><td>MP: Materials Project, http://next-gen.materialsproject.org</td><td>v2023.11.1</td></tr><tr><td>GNoME: github.com/google-deepmind/materials_discovery</td><td>Nov 29, 2023</td></tr></table>

We first used the vector ADA(S; 100) to find nearest neighbors across all databases by k-d trees [33] up to $L _ { \infty }  \leq 0 . 0 1 \mathring \mathrm { A }$ . Since the smallest inter-atomic distances are about $1 \mathrm { \AA } = \mathrm { 1 0 ^ { - 1 0 } m }$ , atomic displacements up to 0.01<sup>˚</sup>A are considered experimental noise. For the closest pairs found by ADA(S; 100), the stronger PDA(S; 100) can have only equal or larger $\mathrm { E M D } \geq L _ { \infty }$ by Theorem 4.4. The CSD, COD, ICSD should contain experimental structures. MP is obtained from ICSD by extra optimization.

Table 3 shows that the well-curated 60-year-old CSD has 0.9% near-duplicate crystals, while more than a third of the ICSD consists of near-duplicates that are geometrically almost identical so that all atoms can be matched by an average perturbation up to 0.01<sup>˚</sup>A. Table 1 in [8, section 6] reported many thousands of exact duplicates, where chemical elements were replaced while keeping all coordinates fixed. These replacements are physically impossible without more substantial perturbations. Five journals are investigating integrity [20], see details in appendix A.

The bold numbers in Table 3 count near-duplicates and their percentages within each database, which should be filtered out, else the ground truth data becomes skewed. Table 4 confirms that cell-based comparisons miss near-duplicates as in Fig. 2.

Table 3  
Count and percentage of all ideal periodic crystals in each database (left) found to have a nearduplicate in other databases (top) by the distance $\mathrm { E M D } \leq 0 . 0 1 \mathring \mathrm { A }$ on matrices PDA(S; 100).

<table><tr><td rowspan="2">duplicates in databases</td><td colspan="2">CSD</td><td colspan="2">COD</td><td colspan="2">ICSD</td><td colspan="2">MP</td><td colspan="2">GNoME</td></tr><tr><td>count</td><td>%</td><td>count</td><td>%</td><td>count</td><td>%</td><td>count</td><td>%</td><td>count</td><td>%</td></tr><tr><td>CSD</td><td>8343</td><td>0.92</td><td>283000</td><td>31.19</td><td>26506</td><td>2.92</td><td>33</td><td>0.00</td><td>1</td><td>0.00</td></tr><tr><td>COD</td><td>286663</td><td>80.18</td><td>19568</td><td>5.47</td><td>47065</td><td>13.16</td><td>5231</td><td>1.46</td><td>2705</td><td>0.76</td></tr><tr><td>ICSD</td><td>26853</td><td>15.78</td><td>69948</td><td>41.10</td><td>51085</td><td>30.01</td><td>27194</td><td>15.98</td><td>15449</td><td>9.08</td></tr><tr><td>MP</td><td>73</td><td>0.05</td><td>11986</td><td>7.82</td><td>15188</td><td>9.91</td><td>19177</td><td>12.51</td><td>10681</td><td>6.97</td></tr><tr><td>GNoME</td><td>2</td><td>0.00</td><td>1800</td><td>0.47</td><td>2614</td><td>0.68</td><td>3401</td><td>0.88</td><td>82859</td><td>21.53</td></tr></table>

In the past, the (near-)duplicates were impossible to detect at scale, because the traditional comparison through iterative alignment of 15 (by default) molecules by the COMPACK algorithm [22] is too slow for all-vs-all comparisons. Tables 5 and SM6 compare the running times: minutes of PDA(S; 100) vs years of RMSD, extrapolated for the same machine from the median time 117 milliseconds (582 ms on average) for 500 random pairs in the CSD. On the same 500 pairs, PDA(S; 100) for two crystals and EMD together took only 7.48 ms on average. All experiments were done on a typical desktop computer (AMD Ryzen 5 5600X 6-core, 32GB RAM).

Table 4  
Near-duplicates from Table 3 whose unit cells difer by at least the same threshold of 0.01<sup>˚</sup>A. Unit cells are compared by $L _ { \infty }$ between vectors of corresponding lengths of 3 edges and 3 face diagonals.

<table><tr><td rowspan="2">duplicates in databases</td><td colspan="2">CSD</td><td colspan="2">COD</td><td colspan="2">ICSD</td><td colspan="2">MP</td><td colspan="2">GNoME</td></tr><tr><td>count</td><td>%</td><td>count</td><td>%</td><td>count</td><td>%</td><td>count</td><td>%</td><td>count</td><td>%</td></tr><tr><td>CSD</td><td>776</td><td>0.09</td><td>419</td><td>0.05</td><td>210</td><td>0.02</td><td>29</td><td>0.00</td><td>1</td><td>0.00</td></tr><tr><td>COD</td><td>472</td><td>0.13</td><td>7263</td><td>2.03</td><td>8629</td><td>2.41</td><td>5059</td><td>1.42</td><td>2684</td><td>0.75</td></tr><tr><td>ICSD</td><td>462</td><td>0.27</td><td>28863</td><td>16.96</td><td>42946</td><td>25.23</td><td>26554</td><td>15.60</td><td>15360</td><td>9.02</td></tr><tr><td>MP</td><td>70</td><td>0.05</td><td>11790</td><td>7.69</td><td>14915</td><td>9.73</td><td>18582</td><td>12.13</td><td>10608</td><td>6.92</td></tr><tr><td>GNoME</td><td>2</td><td>0.00</td><td>1786</td><td>0.46</td><td>2590</td><td>0.67</td><td>3346</td><td>0.87</td><td>60248</td><td>15.65</td></tr></table>

Table 5

Running times to compute PDA(S; 100) and find all near-duplicates in Table 3 with EMD ≤ 0.01<sup>˚</sup>A across all major databases (seconds in the last 4 columns), compare with years in Table SM6.

<table><tr><td>database</td><td>PDA, min:sec</td><td>EMD, min:sec</td><td>CSD</td><td>COD</td><td>ICSD</td><td>MP</td><td>GNoME</td></tr><tr><td>CSD</td><td>60:44</td><td>12:21</td><td>125.5</td><td>498.1</td><td>77.0</td><td>19.1</td><td>20.6</td></tr><tr><td>COD</td><td>30:16</td><td>16:29</td><td>524.5</td><td>122.0</td><td>235.1</td><td>79.6</td><td>27.0</td></tr><tr><td>ICSD</td><td>5:57</td><td>22:04</td><td>80.5</td><td>239.3</td><td>515.8</td><td>414.9</td><td>73.5</td></tr><tr><td>MP</td><td>1:40</td><td>13:31</td><td>28.2</td><td>82.9</td><td>413.8</td><td>222.8</td><td>63.0</td></tr><tr><td>GNoME</td><td>4:07</td><td>18:59</td><td>29.0</td><td>26.7</td><td>74.5</td><td>64.5</td><td>943.7</td></tr></table>

7. Discussion. For hundreds of years, crystals were classified almost exclusively by discrete tools such as space groups or by using reduced cells, which are unique in theory. Fig. 2 (left) showed that any known crystal can be disguised by changing a unit cell, shifting atoms a bit, changing chemical elements, then claimed as ‘new’, see appendix A. Such artificially generated structures threaten the integrity of experimental databases [20], which are skewed by previously undetectable near-duplicates. These challenges motivated the stronger questions “how much diferent?” and “can we get a structure from its code?”, which were formalized in Problem 1.6 aiming for a continuous parametrization of the space of crystals. One limitation is that PDD is not proved to be complete and a random PDD may not be realizable by a crystal because inter-atomic distances cannot be arbitrary, which we plan to improve in future work for a full solution of Problem 1.6 in the periodic case. However, these invariants already parametrize the ‘universe’ containing all known crystals as ‘shiny stars’ and all not yet discovered crystals hidden in empty spots on the same map. Appendix A shows these geographic-style maps of all four databases in our invariant coordinates.

The impact is the eficient barrier for noisy duplicates of known structures because the invariants quickly find nearest neighbors of newly claimed materials in the existing databases, as shown for all crystals from the GNoME [8] and A-lab [75] datasets.

## REFERENCES

[1] P. K. Agarwal, K. Fox, A. Nath, A. Sidiropoulos, and Y. Wang, Computing the Gromov-Hausdorf distance for metric trees, Transactions on Algorithms, 14 (2018), pp. 1–20.

[2] H. Alt, K. Mehlhorn, H. Wagener, and E. Welzl, Congruence, similarity, and symmetries of geometric objects, Discrete and Computational Geometry, 3 (1988), pp. 237–256.

[3] O. Anosova et al., A complete and bi-continuous invariant of protein backbones under rigid motion, MATCH Comm. Math. Comp. Chemistry, 94 (2025), pp. 97–134.

[4] O. Anosova et al., Recognition of near-duplicate periodic patterns by continuous metrics with approximation guarantees, Pattern Recognition, 171 (2026), p. 112108.

[5] O. Anosova and V. Kurlin, Introduction to periodic geometry and topology, arXiv:2103.02749.

[6] O. Anosova and V. Kurlin, An isometry classification of periodic point sets, in Proceedings of Discrete Geometry and Mathematical Morphology, 2021, pp. 229–241.

[7] O. Anosova and V. Kurlin, Geometric Data Science, 2025, arXiv:2512.05040.

[8] O. Anosova, V. Kurlin, and M. Senechal, The importance of definitions in crystallography, International Union of Crystallography Journal, 11 (2024), pp. 453–463.

[9] O. Anosova and M. Senechal, Seeing through ice, The Mathematical Intelligencer, to appear, (2026).

[10] J. Balasingham et al., Material property prediction using graphs based on generically complete isometry invariants, Integr. Materials and Manufact. Inn., 13 (2024), pp. 555–568.

[11] J. Balasingham, V. Zamaraev, and V. Kurlin, Accelerating material property prediction using generically complete isometry invariants, Scientific Reports, 14 (2024), p. 10132.

[12] I. Batatia, D. P. Kovacs, G. Simm, C. Ortner, and G. Csanyi<sup>´</sup> , Mace: Higher order equivariant message passing neural networks for fast and accurate force fields, Advances in Neural Information Processing Systems, 35 (2022), pp. 11423–11436.

[13] M. Boutin and G. Kemper, On reconstructing n-point configurations from the distribution of distances or areas, Advances in Applied Mathematics, 32 (2004), pp. 709–735.

[14] P. Brass and C. Knauer, Testing congruence and symmetry for general 3-dimensional objects, Computational Geometry, 27 (2004), pp. 3–11.

[15] M. Bright, A. I. Cooper, and V. Kurlin, A complete and continuous map of the lattice isometry space for all 3-dimensional lattices, arXiv:2109.11538, (2021).

[16] M. Bright et al., Geographic-style maps for 2D lattices, Acta Cryst A, 79 (2023), pp. 1–13.

[17] M. J. Bright, A. I. Cooper, and V. A. Kurlin, Continuous chiral distances for 2-dimensional lattices, Chirality, 35 (2023), pp. 920–936.

[18] T. Caelli, On generating spatial configurations with identical interpoint distance distributions, in Proc. 7th Australian Conference on Combinatorial Mathematics, 1979, pp. 69–75.

[19] H.-G. Carstens et al., Geometrical bijections in discrete lattices, Combinatorics, Probability and Computing, 8 (1999), pp. 109–129.

[20] D. S. Chawla, Crystallography databases hunt for fraudulent structures, ACS Central Science, 9 (2023), p. 1853–1855.

[21] P. Chew, D. Dor, A. Efrat, and K. Kedem, Geometric pattern matching in d-dimensional space, Discrete Comp. Geometry, 21 (1999), pp. 257–274.

[22] J. Chisholm and S. Motherwell, Compack: a program for identifying crystal structure similarity using distances, J. Applied Crystal., 38 (2005), pp. 228–231.

[23] S. Cohen and L. Guibas, The Earth Mover’s Distance: Lower bounds and invariance under translation, tech. report, Stanford University, 1997.

[24] J. Conway and N. Sloane, Low-dimensional lattices. VI. Voronoi reduction of threedimensional lattices, Proceedings Royal Society A, 436 (1992), pp. 55–68.

[25] L. Cosmo et al., Isospectralization, or how to hear shape, style, and correspondence, in Computer Vision and Pattern Recognition, 2019, pp. 7529–7538.

[26] B. N. Delone, N. P. Dolbilin, M. I. Shtogrin, and R. V. Galiulin, A local criterion for regularity of a system of points, in Dokl. Akad. Nauk SSSR, vol. 227, 1976, pp. 19–21.

[27] N. Dolbilin, J. Lagarias, and M. Senechal, Multiregular point systems, Discrete & Computational Geometry, 20 (1998), pp. 477–498.

[28] M. Duneau and C. Oguey, Bounded interpolations between lattices, Journal of Physics A: Mathematical and General, 24 (1991), p. 461.

[29] H. Edelsbrunner, T. Heiss, V. Kurlin, P. Smith, and M. Wintraecken, The density fingerprint of a periodic point set, in SoCG, 2021, pp. 32:1–32:16.

[30] Y. Elkin and V. Kurlin, Counterexamples expose gaps in the proof of time complexity for cover trees introduced in 2006, in Top. Data Analysis and Visualization, 2022, pp. 9–17.

[31] Y. Elkin and V. Kurlin, A new near-linear time algorithm for k-nearest neighbor search using a compressed cover tree, in Int. Conf. Machine Learning, 2023, pp. 9267–9311.

[32] R. P. Feynman, The Feynman lectures on physics: the new millennium edition, vol. 1, 2011.

[33] F. Gieseke, J. Heinermann, C. Oancea, and C. Igel, Bufer kd trees: processing massive nearest neighbor queries on GPUs, in Intern. Conf. Machine Learning, 2014, pp. 172–180.

[34] M. Goodrich, J. S. Mitchell, and M. Orletsky, Approximate geometric pattern matching under rigid motions, Trans. Pattern Analysis and Machine Intel., 21 (1999), pp. 371–379.

[35] C. Gordon, D. Webb, and S. Wolpert, Isospectral plane domains and surfaces via riemannian orbifolds, Inventiones mathematicae, 110 (1992), pp. 1–22.

[36] C. Gordon, D. L. Webb, and S. Wolpert, One cannot hear the shape of a drum, Bulletin of the American Mathematical Society, 27 (1992), pp. 134–138.

[37] S. Gra<sup>ˇ</sup>zulis et al., Crystallography open database–an open-access collection of crystal struc-

tures, J Appl. Crystallography, 42 (2009), pp. 726–729.

[38] F. Hausdorff, Dimension und ¨auβeres maβ, Mathematische Annalen, 79 (1919), pp. 157–179.

[39] D. Hyde, The sorites paradox, in Vagueness: A guide, Springer, 2011, pp. 1–17.

[40] A. Ivic, E. Kratzel, M. K<sup>¨</sup> uhleitner, and W. Nowak<sup>¨</sup> , Lattice points in large regions and related arithmetic functions: recent developments in a very classic topic, Publications of the Scientific Society at the Johann Wolfgang Goethe University, (2006), pp. 89–128.

[41] A. Jain et al., Commentary: The materials project, APL materials, 1 (2013).

[42] M. Kac, Can one hear the shape of a drum?, Amer. Math. Monthly, 73 (1966), pp. 1–23.

[43] E. S. Keeping, Introduction to statistical inference, Courier Corporation, 1995.

[44] D. Kendall, D. Barden, T. Carne, and H. Le, Shape and shape theory, Wiley & Sons, 2009.

[45] J. B. Kruskal and M. Wish, Multidimensional scaling, no. 11, Sage, 1978.

[46] V. Kurlin, A complete isometry classification of 3D lattices, arxiv:2201.10543, (2022).

[47] V. Kurlin, Mathematics of 2D lattices, Found. Comp. Mathematics, 24 (2024), p. 805–863.

[48] V. Kurlin, Polynomial-time algorithms for continuous metrics on atomic clouds of unordered points, MATCH Comm. Math. Comp. Chemistry, 91 (2024), pp. 79–108.

[49] V. Kurlin, Complete and continuous invariants of 1-periodic sequences in polynomial time, SIAM Journal on Mathematics of Data Science, 7 (2025), pp. 1643–1663.

[50] M. Laczkovich, Uniformly spread discrete sets in R<sup>d</sup>, Journal of the London Mathematical Society, 2 (1992), pp. 39–57.

[51] S. Lawton and R. Jacobson, The reduced cell and its crystallographic applications, tech. report, Ames Lab, Iowa State University, 1965.

[52] I. G. Macdonald, Symmetric functions and Hall polynomials, Oxford University Press, 1998.

[53] S. Majhi, J. Vitter, and C. Wenk, Approximating gromov-hausdorf distance in euclidean space, Computational Geometry, 116 (2024), p. 102034.

[54] R. Marin et al., Spectral shape recovery and analysis via data-driven connections, International J Computer Vision, 129 (2021), pp. 2745–2760.

[55] J. McManus and V. Kurlin, Computing the bridge length: the key ingredient in a continuous isometry classification of periodic point sets, Acta Cryst A, 81 (2025).

[56] F. Memoli <sup>´</sup> , Gromov–Wasserstein distances and the metric approach to object matching, Foundations of Computational Mathematics, 11 (2011), pp. 417–487.

[57] F. Memoli, Z. Smith, and Z. Wan<sup>´</sup> , The Gromov-Hausdorf distance between ultrametric spaces: its structure and computation, arXiv:2110.03136, (2021).

[58] M. Mosca and V. Kurlin, Voronoi-based similarity distances between arbitrary crystal lattices, Crystal Research and Technology, 55 (2020), p. 1900197.

[59] A. Patterson, Ambiguities in the X-ray analysis, Phys. Rev., 65 (1944), pp. 195–201.

[60] A. Pulido et al., Functional materials discovery using energy–structure maps, Nature, 543 (2017), pp. 657–664.

[61] S. Rass, S. Konig, S. Ahmad, and M. Goman<sup>¨</sup> , Metricizing the euclidean space towards desired distance relations in point clouds, IEEE Trans. Inf. Forensics and Security, (2024).

[62] M. Reuter, F.-E. Wolter, and N. Peinecke, Laplace–Beltrami spectra as ‘shape-dna’of surfaces and solids, Computer-Aided Design, 38 (2006), pp. 342–366.

[63] Y. Rubner, C. Tomasi, and L. Guibas, The Earth Mover’s Distance as a metric for image retrieval, International Journal of Computer Vision, 40 (2000), pp. 99–121.

[64] P. Sacchi et al., Same or diferent – that is the question: identification of crystal forms from crystal structure data, Cryst Eng Comm, 22 (2020), pp. 7170–7185.

[65] F. Schmiedl, Computational aspects of the Gromov–Hausdorf distance and its application in non-rigid shape matching, Discrete and Computational Geometry, 57 (2017), pp. 854–880.

[66] I. Schoenberg, Remarks to Maurice Frechet’s article “Sur la definition axiomatique d’une classe d’espace distances vectoriellement applicable sur l’espace de Hilbert, Annals of Mathematics, (1935), pp. 724–732.

[67] M. Senechal, Quasicrystals and geometry, CUP Archive, 1996.

[68] S. Shirdhonkar and D. Jacobs, Approximate earth mover’s distance in linear time, in Conference on Computer Vision and Pattern Recognition, 2008, pp. 1–8.

[69] P. Smith and V. Kurlin, A practical algorithm for degree-k voronoi domains of threedimensional periodic point sets, in Lecture Notes in Computer Science (Proceedings of ISVC), vol. 13599, 2022, pp. 377–391.

[70] R. Taylor and P. A. Wood, A million crystal structures: The whole is greater than the sum of its parts, Chemical reviews, 119 (2019), pp. 9427–9477.

[71] M. W. Terban and S. J. Billinge, Structural analysis of molecular materials using the pair distribution function, Chemical Reviews, 122 (2021), pp. 1208–1272.

[72] I. E. Vance, Minimum conditions for congruence of quadrilaterals., School Science and Mathematics, 82 (1982), pp. 403–15.

[73] H. Weyl, The classical groups: their invariants and representations, Princeton Univ., 1946.

[74] D. Widdowson and V. Kurlin, Resolving the data ambiguity for periodic crystals, Advances in Neural Information Processing Systems, 35 (2022), pp. 24625–24638.

[75] D. Widdowson and V. Kurlin, Geographic-style maps with a local novelty distance help navigate in the materials space, Scientific Reports, 15 (2025), p. 27588.

[76] D. Widdowson and V. Kurlin, Higher-order, generically complete, continuous, and polynomial-time isometry invariants of periodic sets, arXiv:2509.15088, (2025).

[77] D. Widdowson, M. M. Mosca, A. Pulido, A. I. Cooper, and V. Kurlin, Average minimum distances of periodic point sets - foundational invariants for mapping all periodic crystals, MATCH Commun. Math. Comput. Chem., 87 (2022), pp. 529–559.

[78] D. E. Widdowson and V. A. Kurlin, Recognizing rigid patterns of unlabeled point clouds by complete and continuous isometry invariants with no false negatives and no false positives, in Computer Vision and Pattern Recognition, 2023, pp. 1275–1284.

[79] A. Wlodawer et al., Duplicate entries in the Protein Data Bank: how to detect and handle them, Acta Cryst D, 81 (2025), pp. 170–180.

[80] D. Zagorac, H. Muller, S. Ruehl, J. Zagorac, and S. Rehme<sup>¨</sup> , Recent developments in the inorganic crystal structure database, J Applied Crystallography, 52 (2019), pp. 918–925.

## Appendix A. Details of experiments on the world’s largest databases.

This appendix describes the main experiments in more detail. Some entries in the CSD and COD are incomplete or disordered (not periodic). After removing such entries, we were left with 852,890 CSD structures and 351,380 COD structures.

First we computed µ<sup>(10)</sup>[PDD(S; 100)] for all entries, taking 27 min 33 sec for the CSD and 12 mins 15 sec for COD (2 ms per structure on average). To find exact geometric matches between databases, we use the k-d tree data structure, designed for fast nearest neighbor lookup. A k-d tree can be constructed from any collection of vectors, which can then be queried for a number of nearest neighbors of a new vector, using a binary tree style algorithm with logarithmic search time.

Then we flattened each matrix $\mu ^ { ( 1 0 ) } [ \mathrm { P D D } ( S ; 1 0 0 ) ]$ to a vector with 1000 dimensions, constructed a k-d tree for both CSD and COD, then queried the 10 nearest neighbors for each item in the other. If the most distant neighbor for any entry is closer than the threshold $1 0 ^ { - 1 0 } \mathrm { \AA }$ (within floating point error), we extend the search and find more neighbors until all pairs within the threshold are found. We found a total of 278,236 geometric matches (almost exact duplicates at the atomic level); an overlap between the databases of one third of the CSD and over 80% of the COD.

Of particular interest are the 235 pairs with near-zero distance but diferent chemical compositions. Indeed, the impossibility of complex organic structures sharing the exact same geometry but not composition implies an error or labeling issue. All the pairs were confirmed as geometric duplicates by manually checking their CIFs and found to have diferent compositions, mostly for the three reasons given below. The 5 remaining pairs not in these three categories are in Table 9 below.

• The source CIF has atoms whose types are labelled diferently by the tags ‘ atom site label’ and ‘ atom site type symbol’. COD entries always use the data in the uploaded CIF, but CSD entries occasionally have data corrected and if so often have a remark describing the correction (109 pairs, Table 6).

• Disorder was modeled as a ‘mixed site’ with one atomic type present and a remark on the CSD entry explaining the disorder (20 pairs, Table 8).

• Types in the CIF are consistent but CSD curators discovered incorrectly labelled atoms which were corrected and given a remark (78 pairs, Table 7).

In addition to cross-comparing the CSD and COD, we also analyzed the ICSD and Materials Project database (MP) and compared them all pairwise, as well as searching

Table 6

<table><tr><td>CSD ID</td><td>COD ID</td><td>CSD ID</td><td>COD ID</td><td>CSD ID</td><td>COD ID</td></tr><tr><td>ABAGUG</td><td>4112689</td><td>KAVYOW</td><td>7008840</td><td>QIQNIN</td><td>4077174</td></tr><tr><td>AFUXEG</td><td>2238369</td><td>KEBQUF</td><td>7018464</td><td>QOQFOT</td><td>4348248</td></tr><tr><td>AJAREI</td><td>7113511</td><td>KEZLOS</td><td>4117778</td><td>QUXBAN</td><td>2017697</td></tr><tr><td>AJAREI</td><td>7103824</td><td>KEZMUZ</td><td>4117772</td><td>RAKMOF</td><td>7114739</td></tr><tr><td>BAKXUH</td><td>8100721</td><td>KIZFOR</td><td>7232188</td><td>RARFUM</td><td>4327332</td></tr><tr><td>BIGNUA</td><td>5000340</td><td>KIZJOT</td><td>4029575</td><td>RIVKOW01</td><td>4310386</td></tr><tr><td>BOQBAK</td><td>2009202</td><td>LABSAI</td><td>2001822</td><td>ROCJUP</td><td>4304894</td></tr><tr><td>CABSAA</td><td>2200584</td><td>LAMQEV</td><td>4116446</td><td>RORGUA</td><td>4323669</td></tr><tr><td>CALWIW</td><td>4114997</td><td>LAVFAP</td><td>2001334</td><td>RORGUA02</td><td>4323669</td></tr><tr><td>CAQFUV</td><td>7027367</td><td>LAZWOY</td><td>2009422</td><td>RUVFET</td><td>4323710</td></tr><tr><td>CUDJAP</td><td>1557108</td><td>LINLOJ</td><td>2003397</td><td>SAQHIC</td><td>1100776</td></tr><tr><td>DECJUS</td><td>4065161</td><td>LINLUP</td><td>2003398</td><td>SAQQUX</td><td>4308912</td></tr><tr><td>DECTAI</td><td>4065524</td><td>LUNDIH</td><td>1507498</td><td>SAXCUP</td><td>2007898</td></tr><tr><td>DEGFOL</td><td>2208310</td><td>MEHCEI</td><td>2208583</td><td>TIPYOG</td><td>2005914</td></tr><tr><td>DEHKUX</td><td>7101047</td><td>MEJRAV</td><td>4101504</td><td>TOCNOO</td><td>4323981</td></tr><tr><td>DOBBIF</td><td>7213201</td><td>MENCAJ</td><td>7009977</td><td>UJECOB</td><td>7012760</td></tr><tr><td>DUDZOS</td><td>4302088</td><td>METSAF</td><td>7702634</td><td>UJIKAZ</td><td>7213431</td></tr><tr><td>EBASIN01</td><td>7708085</td><td>NAJQUK</td><td>4323901</td><td>UVOHIY</td><td>7040448</td></tr><tr><td>EFESUE</td><td>4107864</td><td>NEDXID01</td><td>2105611</td><td>WASKAC</td><td>2001382</td></tr><tr><td>EGELUY</td><td>4108535</td><td>NIQJIJ01</td><td>1549188</td><td>WATMIO</td><td>4309447</td></tr><tr><td>ELOJOE</td><td>4314231</td><td>NOCXIM</td><td>4322709</td><td>WIKRIS</td><td>8102105</td></tr><tr><td>ENIZEH</td><td>2018012</td><td>NOVHUB02</td><td>2103787</td><td>WIRJEM</td><td>2005120</td></tr><tr><td>ESADAD</td><td>4062269</td><td>NUMWOH</td><td>2007448</td><td>XAFDUD</td><td>4321242</td></tr><tr><td>EVEMIB</td><td>4020894</td><td>NUVZOV</td><td>4501471</td><td>XAGJUK</td><td>8101251</td></tr><tr><td>EXATEC</td><td>7050257</td><td>ODEBII</td><td>4115837</td><td>XAVDEF</td><td>4103386</td></tr><tr><td>EXATIG</td><td>7050258</td><td>OGOLUR</td><td>5000295</td><td>XIHVOZ</td><td>4317724</td></tr><tr><td>FONGAQ01</td><td>2005101</td><td>OHEFAI</td><td>7012100</td><td>XIJNOT</td><td>4115818</td></tr><tr><td>FUPJIJ</td><td>7212965</td><td>OHEJIU</td><td>7204467</td><td>XOFXIZ</td><td>1507458</td></tr><tr><td>GESJIY</td><td>4333010</td><td>PAMWIK</td><td>2205526</td><td>XOFXOF</td><td>1507459</td></tr><tr><td>GETSAD</td><td>7245388</td><td>PAXKEG</td><td>2235126</td><td>XOPNAT</td><td>7218637</td></tr><tr><td>GUHYOX</td><td>7010289</td><td>PAYSUF</td><td>2235091</td><td>XUFLUH</td><td>7034643</td></tr><tr><td>HABTAF</td><td>2001740</td><td>PHOXBZ01</td><td>2017696</td><td>YEJQAF</td><td>2012123</td></tr><tr><td>HIXWEQ</td><td>2008462</td><td>PIHJUL</td><td>4030494</td><td>ZAGCUJ</td><td>1559337</td></tr><tr><td>IKOSIL</td><td>4065905</td><td>QAHFOV</td><td>7012335</td><td>ZAYRUM</td><td>2003941</td></tr><tr><td>JECBID</td><td>7006569</td><td>QAZTEQ</td><td>4077596</td><td>ZEXQUO</td><td>2004127</td></tr><tr><td>JUCJOJ</td><td>4003435</td><td>QEJYUA</td><td>4508631</td><td>ZIKMAH</td><td>2004275</td></tr></table>

109 exact geometric matches (within 10<sup>−10˚</sup>A) between the CSD and COD where the original CIF has atoms labelled as diferent types by ‘ atom site label’ and ‘ atom site type symbol’. Several of the CSD entries have a remark noting that atoms were corrected in curation.

for duplicates within each database. Table 10 below shows how many matches were found, and how many also shared the same composition.

Table 12 compares the proven properties of past and new descriptors.

Appendix B. Examples and instructions for the PDD code and data. This appendix explains the code at https://pypi.org/project/average-minimum-

<table><tr><td>CSD ID</td><td>COD ID</td><td>CSD ID</td><td>COD ID</td><td>CSD ID</td><td>COD ID</td></tr><tr><td>AFUKIX</td><td>7211182</td><td>KUTWUU</td><td>7126770</td><td>RIDYAI</td><td>7131471</td></tr><tr><td>AJIRAM01</td><td>2100097</td><td>LEBTET</td><td>7110143</td><td>ROBKID01</td><td>1520266</td></tr><tr><td>BAPLOT09</td><td>7121265</td><td>MARSIH</td><td>4321045</td><td>SALGUK</td><td>7155485</td></tr><tr><td>BASLAJ</td><td>7050473</td><td>MAVZUG</td><td>7107511</td><td>SELHAU</td><td>4027023</td></tr><tr><td>BASMAK</td><td>7050478</td><td>MIPNEG</td><td>4335723</td><td>SIJBAQ</td><td>7109679</td></tr><tr><td>BEPWUQ</td><td>4507409</td><td>MOGHAU</td><td>7123768</td><td>SOVZOT</td><td>4063498</td></tr><tr><td>BIHVUL</td><td>7210243</td><td>NAFTIA</td><td>7223916</td><td>TAVWEW</td><td>7129345</td></tr><tr><td>BIKJEN</td><td>7231097</td><td>NAJMER</td><td>7050031</td><td>TEMMOQ</td><td>7056766</td></tr><tr><td>BODZEB</td><td>7215818</td><td>NEHFUE</td><td>4131268</td><td>TETQUI</td><td>7711227</td></tr><tr><td>BOMMEX</td><td>4124237</td><td>NEYJIM</td><td>7021415</td><td>UCACAF</td><td>7119310</td></tr><tr><td>CIPDIQ</td><td>7213596</td><td>NIFJAO</td><td>4022923</td><td>UGOVER</td><td>4115188</td></tr><tr><td>COLNUP</td><td>4034420</td><td>NIMXOY</td><td>4334458</td><td>UGUBIJ</td><td>7220063</td></tr><tr><td>COTNAC</td><td>7219615</td><td>NUKCAZ</td><td>7035092</td><td>UGUSIB</td><td>1551384</td></tr><tr><td>DAGRUB</td><td>4349194</td><td>NUQVAY</td><td>7118051</td><td>UKAXUB</td><td>7234657</td></tr><tr><td>DENBAD</td><td>7710591</td><td>OKUJOV</td><td>4347519</td><td>UMESIQ</td><td>7225104</td></tr><tr><td>DIBGAX</td><td>7151087</td><td>OMIJIF</td><td>7118994</td><td>UVOHOE</td><td>7040449</td></tr><tr><td>DISNAW</td><td>1543965</td><td>PAQCEQ</td><td>4061419</td><td>UYEBUX</td><td>7236357</td></tr><tr><td>DOJFEQ</td><td>7230639</td><td>PECRUL</td><td>4300654</td><td>VEFLUR</td><td>1561274</td></tr><tr><td>DOSSOW</td><td>7123961</td><td>PIBTAW</td><td>1505325</td><td>VENJIJ</td><td>4331164</td></tr><tr><td>DUFXOS</td><td>7104457</td><td>PICFIR</td><td>4072624</td><td>VOCNUY</td><td>7239443</td></tr><tr><td>EMUMEF</td><td>1503106</td><td>PIGJEW</td><td>4080504</td><td>WOTMEA</td><td>4036052</td></tr><tr><td>ETEPIC</td><td>2203286</td><td>PINHUP</td><td>1558382</td><td>WULGIV</td><td>4036188</td></tr><tr><td>EWABIO</td><td>4324780</td><td>PUTCOY</td><td>7055058</td><td>XEXCOV</td><td>7045895</td></tr><tr><td>FEBBOH</td><td>7130024</td><td>QAMKAU</td><td>7705818</td><td>YEJNOU</td><td>7710456</td></tr><tr><td>FOBXAY</td><td>7122779</td><td>QANLIE</td><td>7061176</td><td>YEPSUI</td><td>8000091</td></tr><tr><td>FORWOA</td><td>7116555</td><td>QOTVUS</td><td>7221578</td><td>YURCEV</td><td>7036965</td></tr><tr><td>GACZEQ</td><td>7151378</td><td>QOWKOE</td><td>4341138</td><td>YUYDAZ</td><td>7037146</td></tr><tr><td>IQAFEN</td><td>7225754</td><td>QUCXAP</td><td>7117360</td><td>ZEYKIA</td><td>7230274</td></tr><tr><td>ISORIU</td><td>7242793</td><td>RADBAB</td><td>7025360</td><td>ZIDBOF</td><td>7210579</td></tr><tr><td>ISUFAE</td><td>7205743</td><td>REGVII</td><td>4116980</td><td>ZIGDIG</td><td>7246585</td></tr><tr><td>JEMLAP</td><td>4101489</td><td>REMVOU</td><td>2006347</td><td>ZUNNUU</td><td>7059654</td></tr><tr><td>JOHXUB</td><td>7114582</td><td>REYRES</td><td>4116989</td><td>ZITXUV</td><td>2004330</td></tr></table>

Table 7  
97 exact geometric matches (within floating point error of $1 0 ^ { - 1 0 } \mathrm { \AA } )$ between the CSD and COD with diferent chemical compositions where erroneously labelled atoms were corrected by the CSD entry in curation. Most entries have a remark mentioning the correction.

distance.

B.1. Pseudocode for computing Pointwise Distance Distributions. The algorithm accepts any periodic point set $S \subset \mathbb { R } ^ { n }$ in the form of a unit cell U and a motif $M \subset S$ . The cell is given as a square $n \times n$ matrix with basis vectors in the columns, and the motif points in Cartesian form lying inside the unit cell. For dimension 3, the typical Crystallographic Information File (CIF) with six unit cell parameters and motif points in terms of the cell basis is easily converted to this format. Otherwise, the unit cell and motif points can be given directly, in any dimension. Specifically, the PDD function’s interface is as follows:

<table><tr><td>CSD ID</td><td>COD ID</td><td>CSD ID</td><td>COD ID</td><td>CSD ID</td><td>COD ID</td></tr><tr><td>FIQDUI</td><td>7713232</td><td>NUTZOT</td><td>7036505</td><td>ZUGVOM</td><td>2004798</td></tr><tr><td>GODSEY</td><td>4305065</td><td>QALLUL</td><td>4505437</td><td>ZUGVUS</td><td>2004799</td></tr><tr><td>GOHPAU01</td><td>2102515</td><td>TIPSAM</td><td>2101647</td><td>ZUGWAZ</td><td>2004800</td></tr><tr><td>LIJXAD</td><td>2010401</td><td>TIPSAM01</td><td>2101646</td><td>ZUGWED</td><td>2004801</td></tr><tr><td>LIJXEH</td><td>2010402</td><td>TIPSAM02</td><td>2101648</td><td>ZUGWIH</td><td>2004802</td></tr><tr><td>MUMXIB01</td><td>2102385</td><td>TOGVOA</td><td>2005985</td><td>ZUHCOW</td><td>2004740</td></tr><tr><td>NUTZIN</td><td>7036504</td><td>ZUGVIG</td><td>2004797</td><td></td><td></td></tr></table>

Table 8  
20 exact geometric matches (within floating point error $1 0 ^ { - 1 0 } \mathrm { \AA } )$ between the CSD and COD with diferent compositions where disorder was modeled as a ‘mixed site’ with only one of two atomic types listed. Usually the CSD entry has a remark describing the disorder.

<table><tr><td>CSD ID</td><td>COD ID</td><td>Remark</td></tr><tr><td>APEJUD</td><td>1544509</td><td>APEJUD has atom label ‘Unknown1?’</td></tr><tr><td>HIWHEA</td><td>4321802</td><td>C1 ↔ N1C</td></tr><tr><td>IPOQOU</td><td>4063641</td><td>N2 ↔ C22</td></tr><tr><td>LEFYIF</td><td>4300748</td><td>B1, B2, C5, C1 ↔ C27, C17, B21, B11</td></tr><tr><td>NIDPIB</td><td>7208250</td><td>N2 ↔ O21TABLE 9</td></tr></table>

5 exact geometric matches (within $1 0 ^ { - 1 0 } \mathrm { \AA } )$ between the CSD and COD with diferent compositions. It could not be confirmed if the last four pairs are erroneous or corrected by the CSD.

## Input:

• motif: array shape $( m , n )$ . Coordinates of motif points in Cartesian form.

• cell: array shape $( n , n )$ . Represents the unit cell in Cartesian form.

• k: int > 0. Number of columns to return in PDD(S; k).

## Output:

• pdd: array with k + 1 columns.

Before giving the pseudocode, we outline the key objects and functions in use:

• A generator g, which creates points from the set S to find distances to,

• KDTrees (canonically k is the dimension here, in our case it’s denoted n), data structures designed for fast nearest-neighbor lookup in $\mathbb { R } ^ { n }$

Once g is constructed, next(g) is called to get new points from the infinite set S. The first call returns all points in the given unit cell (i.e. the motif), and successive calls returns points from unit cells further from the origin in a spherical fashion.

A KDTree is constructed with a point set T, then queried with another Q, returning a matrix with distances from all points in Q to their nearest neighbors (up to some given number, k below) in T, as well as the indices of these neighbors in T.

The functions collapse\_equal\_rows and lexsort\_rows, which perform the collapsing and lexicographical sorting steps of computing PDD, respectively, are assumed to be implemented elsewhere. The following pseudocode finds PDD(S; k) for a periodic set S described by motif and cell:

def PDD(motif, cell, k):

cloud = [] # contains points from S

g = point\_generator(motif, cell)

<table><tr><td>databases</td><td>matches</td><td>same composition</td></tr><tr><td>CSD vs COD</td><td>276,494</td><td>276,376</td></tr><tr><td>CSD vs ICSD</td><td>3,272</td><td>3,270</td></tr><tr><td>COD vs ICSD</td><td>35,162</td><td>32,023</td></tr><tr><td>COD vs MP</td><td>14</td><td>4</td></tr><tr><td>ICSD vs MP</td><td>71</td><td>32</td></tr></table>

Number of exact matches (EMD within $1 0 ^ { - 1 0 } \mathrm { \AA } )$ between the four major databases.

![](images/5e151bf239972e20ae46ab0c8fb92c99c7398c0749ccb139ec627cd6df736593.jpg)

![](images/1ab240a86f0a8364aeb57a20e7d1bb804a1c55fdc097a9fc0c466b579ff14793.jpg)  
Fig. 4. The projections of the CSD in the invariants $\mathrm { P P C , A D A _ { 1 } , A D A _ { 2 } , A D A _ { 3 } }$

Table 11

These times for all comparisons $b y$ COMPACK [22] are extrapolated on the same machine, which completed Table 3 of near-duplicates across all the major databases within 2 hours.

<table><tr><td>database</td><td>periodic crystals</td><td>unordered pairs</td><td>COMPACK time, sec</td><td>years</td></tr><tr><td>CSD</td><td>907,246</td><td>411,547,198,635</td><td> $4.81 \times 10^{10}$ </td><td>1526</td></tr><tr><td>COD</td><td>357,510</td><td>63,906,521,295</td><td> $7.48 \times 10^{9}$ </td><td>237</td></tr><tr><td>ICSD</td><td>170,206</td><td>14,484,956,115</td><td> $1.69 \times 10^{9}$ </td><td>53</td></tr><tr><td>MP</td><td>153,235</td><td>11,740,405,995</td><td> $1.37 \times 10^{9}$ </td><td>43</td></tr><tr><td>GNoME</td><td>384,938</td><td>74,088,439,453</td><td> $8.67 \times 10^{9}$ </td><td>274</td></tr></table>

<table><tr><td>Descriptor</td><td>Invariant</td><td>Continuity</td><td>Complete</td><td>Reconstruction</td><td>Time</td></tr><tr><td>primitive cell</td><td>×</td><td>×</td><td>×</td><td>×</td><td>√</td></tr><tr><td>reduced cell</td><td>√</td><td>×</td><td>×</td><td>×</td><td>√</td></tr><tr><td>space group</td><td>√</td><td>×</td><td>×</td><td>×</td><td>√</td></tr><tr><td>PDF [71]</td><td>√</td><td>√</td><td>×</td><td>×</td><td>√*</td></tr><tr><td>MACE [12]</td><td>√</td><td>×</td><td>√*</td><td>×</td><td>√*</td></tr><tr><td>densities [29]</td><td>√</td><td>√</td><td>√*</td><td>×</td><td>√*</td></tr><tr><td>AMD [77]</td><td>√</td><td>√</td><td>×</td><td>×</td><td>√</td></tr><tr><td>PDD [74]</td><td>√</td><td>√</td><td>√*</td><td>√*</td><td>√</td></tr><tr><td>isosets [6, 4]</td><td>√</td><td>√</td><td>√</td><td>√</td><td>√*</td></tr></table>

Table 12

Comparison of crystal descriptors in the context of Problem 1.6. $\checkmark ^ { * }$ in the ‘Computable’ column indicates that only an approximate algorithm exists for distances, and $\checkmark ^ { * }$ in the ‘Complete’ and ‘Reconstruction’ columns means that the condition holds in general position. For example, all invariants based on local atomic environments, such as MACE [12], discontinuously change under almost any perturbation that arbitrarily scales up a primitive cell as in Fig. 2 (left), except the complete isosets [6] whose continuous metric was designed to be Lipschitz continuous [4].

```python
while len(cloud) < k:
    points = next(g)
    cloud.extend(points)

# first distance query
tree = KDTree(cloud)
D_, inds = tree.query(motif, k)
D = zeros_like(D Tampa)

# repeat until distances don't change,
# then all nearest neighbors are found
while not D == D_:
    D = D_
    cloud.extend(next(g))
    tree = KDTree(cloud)
    D_, inds = tree.query(motif, k)
pdd = collapse_equal_rows(D_)
pdd = lexsort_rows(pdd)
return pdd
```

B.2. Instructions for the attached PDD code and specific examples. A Python script implementing Pointwise Distance Distributions along with examples can be found in the zip archive included in this submission. Python 3.7 or greater is required. The dependency packages are NumPy $( < 1 . 2 2 )$ , SciPy $( \ge 1 . 6 . 1 )$ , numba $( \geq$ 0.55.0) and ase $( \ge 3 . 2 2 . 0 )$ ; if you do not wish to afect any currently installed versions on your machine, create and activate a virtual environment before the following.

![](images/59abf10389fe02c7ea56b37aab7c4773f3af35e87eebc2f8132f64c022d5fc89.jpg)

![](images/54d0c837a558ecb799551759dd6eb79bbfc5a1175d05373e0bcf6a7084e483b6.jpg)  
Fig. 5. The projections of the COD in the invariants PPC, ADA<sub>1</sub>, ADA<sub>2</sub>, ADA<sub>3</sub>.

Unzip the archive and in a terminal navigate to the unzipped folder. Install the requirements by running pip install -r requirements.txt. Run python followed by the example script of choice, and then any arguments (outlined below), e.g.

\$ python kite\_trapezium\_example.py

trapezium: [(0, 0), (1, 1), (3, 1), (4, 0)]

PDD:

![](images/99a5f133ffc12ef451779576d65ad66b70107ed974054ca3def07cb339503855.jpg)

![](images/ebdf9b20c20076b118136b432a1bbfec53225523625f8a32235afea32ee09f7e.jpg)  
Fig. 6. The projections of the ICSD in the invariants PPC, ADA<sub>1</sub>, ADA<sub>2</sub>, ADA<sub>3</sub>.

[[0.5 1.41421356 2. 3.16227766]

[0.5 1.41421356 3.16227766 4. ]]

kite: [(0, 0), (1, 1), (1, -1), (4, 0)]

[[0.25 1.41421356 1.41421356 4. ]

[0.5 1.41421356 2. 3.16227766]

[0.25 3.16227766 3.16227766 4. ]]

EMD between trapezium and kite: 0.874032

![](images/4ee9ed46c859b6ac970024d0e09ac1b1da318662ff2c975904c434f80cea177f.jpg)

![](images/f64816ea7f9d7135641f8e3164a9d0e97fff19c102a6a26c4d8fe765a2eaa4f2.jpg)  
Fig. 7. The projections of the MP in the invariants PPC, ADA<sub>1</sub>, ADA<sub>2</sub>, ADA<sub>3</sub>.

Here is the list of included example scripts and their parameters:

• kite\_trapezium\_example.py prints the PDDs of the 4-point sets K (kite) and $T$ (trapezium) in Fig. 8 (left), along with their EMD.

• 1D\_sets\_example.py shows that the 1D periodic sets in Fig. 8 (right) are distinguished by their PDDs for any $0 < r \leq 1$ . This script requires r to be passed after the file name, e.g. ‘python 1D\_sets\_example.py 0.5’.

• T2\_14\_15\_example.py compares the crystals shown in Fig. 9, whose original CIFs are included. This optionally accepts the number k of columns in the computed PDD, e.g. ‘python T2\_14\_15\_example.py $\texttt { -- k } 5 0 ^ { \prime }$ compares by PDD with $k = 5 0$ . If not included, $k = 1 0 0$ is used as the default.

![](images/683a390f985c87f46482af560bb2236be03bf2d6d73c2b4d808b13bb628a0f79.jpg)  
Fig. 8. Left: the 4-point sets $\boldsymbol { K } = \{ ( \pm 2 , 0 ) , ~ ( \pm 1 , 1 ) \}$ and $T = \{ ( \pm 2 , 0 ) , ( - 1 , \pm 1 ) \}$ have the <sub>same</sub> <sub>pairwise</sub> <sub>distances</sub> √<sub>2,</sub> √<sub>2,</sub> <sub>2,</sub> √<sub>10,</sub> √<sub>10,</sub> <sub>4.</sub> <sub>Right:</sub> <sub>the</sub> <sub>sequences</sub> $S ( \overset { \cdot } { r } ) = \{ 0 , r , 2 + r , 4 \} + 8 \mathbb { Z }$ and $Q ( r ) = \{ 0 , 2 + r , 4 , 4 + r \}$ + 8Z for $0 < r \leq 1$ have the same Patterson function [59, p. 197, Fig. 2].

![](images/d43b80de85dc8b1c587edc2aa2f2993eeebed7b0a9176f299ca9de577baf9c18.jpg)  
Fig. 9. Crystals 14, 15 from the database of 5679 simulated crystals reported in [60] consist of identical T2 molecules and have very diferent Crystallographic Information Files (with diferent motifs in unit cells of distinct shapes) but are nearly identical under isometry.

• CSD\_duplicates\_example.py computes and compares the PDDs of isometric crystals from the CSD discussed in section A, giving distances of exactly zero. This optionally accepts the parameter k controlling the number of columns in the computed PDD, in the same way as T2\_14\_15\_example.py.

If you wish to run the code on your own sets or CIF files, you can use the functions exposed in the main script pdd.py. Use pdd.read\_cif() to parse a cif and return a crystal, or define one manually as a tuple (motif, cell) with NumPy arrays. Pass this as the first argument to pdd.pdd() with an integer k as the second to compute the PDD. Pass two PDDs to pdd.emd() to calculate the Earth mover’s distance between them. For finite sets, the function pdd.pdd\_finite() accepts just one argument, an array containing the points, and returns the PDD. Figures 10, 11, 12, 13, 14, show near-duplicates with very diferent cells, which were counted in Table 4.

## Appendix C. Detailed proofs of auxiliary lemmas and Theorem 4.2.

This appendix proves Lemmas 3.4-3.5, which were used in Theorem 3.6, and Theorem 4.2.

Proof of Lemma 3.4. Intersect the three regions $U ^ { - } ( p ; r ) \subset C ( p ; r ) \subset U ^ { + } ( p ; r )$ with S in $\mathbb { R } ^ { n }$ and count all points: $| S \cap U ^ { - } ( p ; r ) | \leq | S \cap C ( p ; r ) | \leq | S \cap U ^ { + } ( p ; r ) | .$

The union $U ^ { - } ( p ; r )$ consists of $m ^ { - } ( p ; r ) = \frac { \mathrm { v o l } [ U ^ { - } ( p ; r ) \cap R ^ { l } ] } { \mathrm { v o l } [ U ] }$ shifted cells, which all have the same volume vo $[ U \cap R ^ { l } ]$ . Since $| S \cap U | = m$ , we get $\left| S \cap U ^ { - } ( p ; r ) \right| =$ $\frac { \mathrm { v o l } [ U ^ { - } ( p ; r ) \cap R ^ { l } ] } { \mathrm { v o l } [ U ] } _ { m }$ . Similarly, we count all points of S in the upper union as follows:

![](images/1d2349cbbc775c27a1b32e2d43344b19d4d0cc6cad86f59e8808e37cd048aa90.jpg)

Fig. 10. In the CSD, near-duplicates PUBTEM (left) and PUBTEM01 (right) have a very small EMD = 0.00038<sup>˚</sup>A on invariants PDA(S; 100), though their unit cells are rather diferent.  
![](images/99729ee69f3edcbb90b7b70f1b09a1c07c5a12e1064d002248b137cd6940f403.jpg)

Fig. 11. In the $C O D ,$ near-duplicates 2310812 (top) and 2310813 (bottom) have a very small EMD = 0.0008<sup>˚</sup>A on invariants PDA(S; 100), though their unit cells difer by a factor of about 3.

$| S \cap U ^ { + } ( p ; r ) | = \frac { \mathrm { v o l } [ U ^ { + } ( p ; r ) \cap R ^ { l } ] } { \mathrm { v o l } [ U ] } m$ . The bounds for $\left| S \cap C ( p ; r ) \right|$ become

$$
\frac {\operatorname{vol} [ U ^ {-} (p ; r) \cap R ^ {l} ]}{\operatorname{vol} [ U ]} m \leq | S \cap C (p; r) | \leq \frac {\operatorname{vol} [ U ^ {+} (p ; r) \cap R ^ {l} ]}{\operatorname{vol} [ U ]} m,
$$

which proves the internal inequalities $m ^ { - } ( p ; r ) m \le | S \cap C ( p ; r ) | \le m ^ { + } ( p ; r ) m$ . Then

$$
\operatorname{vol} [ U ^ {-} (p; r) \cap R ^ {l} ] \leq \frac {\operatorname{vol} [ U \cap R ^ {l} ]}{m} | S \cap C (p; r) | \leq \operatorname{vol} [ U ^ {+} (p; r) \cap R ^ {l} ].
$$

For the width w of the unit cell $U ,$ the smaller cylinder $C ( p ; r - w )$ is completely contained within the lower union $U ^ { - } ( p ; r )$ . Indeed, if $| \vec { q } - \vec { p } | \leq r - w$ , then $q \in U + { \vec { v } }$ for some ${ \vec { v } } \in \Lambda$ . Then $( U + { \vec { v } } )$ is covered by the cylinder $C ( q ; w )$ , hence by $C ( p ; r )$ due to the triangle inequality. The inclusion $C ( p ; r - w ) \subset U ^ { - } ( p ; r )$ implies the lower bound for the volumes: $( r - w ) ^ { l } V _ { l } = \mathrm { v o l } [ C ( p ; r - w ) \cap R ^ { l } ] \leq \mathrm { v o l } [ U ^ { - } ( p ; r ) \cap R ^ { l } ]$ , where $V _ { l }$ is the unit ball volume in $\mathbb { R } ^ { l } .$ . Then ${ \frac { ( r - w ) ^ { l } V _ { l } } { \mathrm { v o l } [ { \cal U } \cap { \cal R } ^ { l } ] } } \leq { \frac { \mathrm { v o l } [ { \cal U } ^ { - } ( p ; r ) \cap { \cal R } ^ { l } ] } { \mathrm { v o l } [ { \cal U } \cap { \cal R } ^ { l } ] } } = m ^ { - } ( p ; r )$ which implies the first required inequality in the lemma:

$$
\left(\frac {r - w}{\operatorname{PPC} (S)}\right) ^ {l} = \frac {(r - w) ^ {l} m V _ {l}}{\operatorname{vol} [ U \cap R ^ {l} ]} \leq \frac {\operatorname{vol} [ U ^ {-} (p ; r) \cap R ^ {l} ]}{\operatorname{vol} [ U \cap R ^ {l} ]} m = m ^ {-} (p; r) m.
$$

![](images/0634825e956422b88804d7b44c164f0ad36da32d60e31af8d44e55ae99019615.jpg)  
a 2 7 2

Fig. 12. In the ICSD, near-duplicates 42291 (top) and 42302 (bottom) have a very small $\mathrm { E M D } = 0 . 0 0 2 4 \mathring \mathrm { A }$ on invariants PDA(S; 100), though their unit cells difer by a factor of about 3.  
![](images/8ed0539e5e80d45fae826ec429fca8b523c17809e7f77083f7350dcf4e6017cf.jpg)  
Fig. 13. In the MP, near-duplicate entries mp-90 (left) and mp-1221808 (right) have a very small EMD = 0.0087<sup>˚</sup>A on invariants PDA(S; 100), though their unit cells substantially difer.

The last required inequality is proved similarly by using $U ^ { + } ( p ; r ) \subset C ( p ; r + w )$ □

Proof of Lemma 3.5. Let $q \in S$ be a k-th neighbor of p in S. There can be several points $q \in S$ at the distance $| q - p | = d _ { k } ( S ; p )$ but the argument below works for any $q .$ The closed cylinder $C ( p ; r )$ with $r = d _ { k } ( S ; p )$ contains the k-th neighbor q of $p$ and hence has more than k points (including p) from S. The upper bound of Lemma 3.4 for $r = d _ { k } ( S ; p )$ implies that $k < | S \cap C ( p ; r ) | \leq { \frac { ( r + w ) ^ { l } } { ( { \mathrm { P P C } } ( S ) ) ^ { l } } }$ . Taking the l-th roots gives $\sqrt [ \ i ] { k } < \frac { r + w } { \mathrm { P P C } ( S ) } , \mathrm { s o } r = d _ { k } ( S ; p ) > \mathrm { P P C } ( S ) \sqrt [ \ i ] { k } - w .$

For any radius r such that $\sqrt { r ^ { 2 } + h ^ { 2 } } < d _ { k } ( S ; p )$ , the closed cylinder $C ( p ; r )$ contains only points at a maximum distance $\sqrt { r ^ { 2 } + h ^ { 2 } }$ from p. Then $C ( p ; r )$ does not include the k-th neighbor q of p and hence contains at most k points (including $p )$ from S. The lower bound of Lemma 3.4 for $r ~ < ~ \sqrt { ( d _ { k } ( S ; p ) ) ^ { 2 } - h ^ { 2 } }$ implies that $\frac { ( r - w ) ^ { l } } { ( \mathrm { P P C } ( S ) ) ^ { l } } \leq | S \cap C ( p ; r ) | \leq k$ . Since the inequality $\frac { ( r - w ) ^ { l } } { ( \mathrm { P P C } ( S ) ) ^ { l } } \le k$ holds for the constant upper bound k and any radius $r < \sqrt { ( d _ { k } ( S ; p ) ) ^ { 2 } - h ^ { 2 } }$ , the same inequality holds for the radius $r = \sqrt { ( d _ { k } ( S ; p ) ) ^ { 2 } - h ^ { 2 } }$ . Then ${ \frac { r - w } { \mathrm { P P C } ( S ) } } \leq { \sqrt [ { \imath } ] { k } }$

$$
r = \sqrt {(d _ {k} (S ; p)) ^ {2} - h ^ {2}} \leq \operatorname{PPC} (S) \sqrt [ l ]{k} + w, \quad d _ {k} (S; p) \leq \sqrt {(\operatorname{PPC} (S) \sqrt [ l ]{k} + w) ^ {2} + h ^ {2}}.
$$

Example C.1 (stronger asymptotic $\mathrm { A D A } _ { k } ( S )  0$ as $k  + \infty$ for $\mathbb { Z } ^ { n } )$ The survey [40] describes progress on the generalized Gauss circle problem expressing the number of points from the cubic lattice $\mathbb { Z } ^ { n }$ within a ball of a radius r as $k = V _ { n } r ^ { n } -$ $O ( r ^ { \alpha _ { n } + \varepsilon } )$ for any $\varepsilon > 0$ , where $\alpha _ { n } < n - 1$ for $n \geq 2$ . The cubic lattice has $\operatorname { P P C } ( \mathbb { Z } ^ { n } ) =$ $1 / \sqrt [ n ] { V _ { n } }$ . Let $d _ { k }$ denote the distance from the origin 0 to its k-th neighbor in $\mathbb { Z } ^ { n }$ . Then $k = V _ { n } d _ { k } ^ { n } - O ( d _ { k } ^ { \alpha _ { n } + \varepsilon } ) , s o \ d _ { k } = \sqrt [ n ] { \frac { k + O ( d _ { k } ^ { \alpha _ { n } + \varepsilon } ) } { V _ { n } } } = \mathrm { P P C } ( \mathbb { Z } ^ { n } ) \sqrt [ n ] { k + O ( d _ { k } ^ { \alpha _ { n } + \varepsilon } ) }$ . Then

$$
\frac {\mathrm{ADA} _ {k} (\mathbb {Z} ^ {n})}{\mathrm{PPC} (\mathbb {Z} ^ {n})} = \frac {d _ {k}}{\mathrm{PPC} (\mathbb {Z} ^ {n})} - \sqrt [ n ]{k} = \sqrt [ n ]{k + O (d _ {k} ^ {\alpha_ {n} + \varepsilon})} - \sqrt [ n ]{k} = \frac {O (d _ {k} ^ {\alpha_ {n} + \varepsilon})}{P _ {n} (\sqrt [ n ]{k + O (d _ {k} ^ {\alpha_ {n} + \varepsilon})} , \sqrt [ n ]{k})},
$$

![](images/61e8aba1d3ad0d5333bc1ce6e381ab1fa98e8df58de728c6776abb2f5480e6c4.jpg)  
Fig. 14. In $t h e \ G N o M E ,$ near-duplicates 4cb3b6ed9f (left) and 776c1b7570 (right) in the GNoME have $\mathrm { E M D } = 0 . 0 0 7 9 \mathring \mathrm { A }$ on invariants PDA(S; 100), though their unit cells are very different.

where $P _ { n }$ is a homogeneous polynomial ofdegree n−1, e.g. $P _ { 2 } ( x , y ) = x + y , P _ { 3 } ( x , y ) =$ $x ^ { 2 } + x y + y ^ { 2 }$ . Since the numerator has the power $\alpha _ { n } < n - 1$ of $d _ { k } = O ( \sqrt [ n ] { k } )$ for $n \geq 2$ , the final expression and hence $\mathrm { A D A } _ { k } ( \mathbb { Z } ^ { n } )$ have limit 0 as $k \to + \infty$

Theorem 4.1 will be proved similar to [77, Theorem 13] by Lemmas C.2, C.3, C.4. Partial cases of Lemmas C.2 and C.3 appeared for $l = n$ in [29, Lemma 2] and for $\mathbb { R } ^ { n }$ in [77, Lemma 8], respectively.

Lemma C.2 (common lattice). Let l-periodic point sets $S , Q \subset \mathbb { R } ^ { n }$ have a bottleneck distance $d _ { B } ( S , Q ) < \operatorname* { m i n } \{ r ( S ) , r ( Q ) \}$ . Then $S , Q$ have a common lattice Λ with a unit cell U such that $S = \Lambda + ( U \cap S )$ and $Q = \Lambda + ( U \cap Q )$

Proof of Lemma C.2. Choose the origin $0 ~ \in ~ \mathbb { R } ^ { n }$ at a point of S. Applying translations, we can assume that primitive unit cells $U ( S ) , U ( Q )$ of the given lperiodic sets $S , Q$ have a vertex at the origin 0. Then $S = \Lambda ( S ) + ( U ( S ) \cap S )$ and $Q = \Lambda ( Q ) + ( U ( Q ) \cap Q )$ , where $\Lambda ( S ) , \Lambda ( Q )$ are l-dimensional lattices of $S , Q .$ respectively. We are given that every point of Q is $d _ { B } ( S , Q )$ -close to a point of S, where the bottleneck distance $d _ { B } ( S , Q )$ is strictly less than the packing radius $r ( Q )$

Assume by contradiction that S, Q have no common lattice. Then there is a point $p \in \Lambda ( S ) \subset S$ whose all integer multiples $k { \overrightarrow { p } } \in \Lambda ( S )$ do not belong to $\Lambda ( Q )$ for $k \in \mathbb { Z } - \{ 0 \}$ . Any such multiple $k { \vec { p } } \in \Lambda ( S ) \subset S$ can be translated by a vector of $\Lambda ( Q )$ to a point $t ( k )$ in the unit cell $U ( Q )$ so that $k { \vec { p } } \equiv t ( k )$ (mod $\Lambda ( Q ) )$ . Since the cell $U ( Q )$ contains infinitely many points $t ( k )$ for $k \neq 0$ , one can find a pair $t ( i ) \neq t ( j )$ at a distance less than $\delta = r ( Q ) - d _ { B } ( S , Q ) > 0$ . For any $m \in \mathbb { Z }$ , the following points are equivalent modulo (translations along the vectors of) the lattice $\Lambda ( Q )$

$$
t (i + m (j - i)) \equiv (i + m (j - i)) \vec {p} = i \vec {p} + m (j \vec {p} - i \vec {p}) \equiv t (i) + m (t (j) - t (i)).
$$

These points for $m \in \mathbb { Z }$ lie in a straight line with gaps $| t ( j ) - t ( i ) | < \delta$ . The open balls with the packing radius $r ( Q )$ and centers at all points of Q do not overlap. Hence all closed balls with the radius $d _ { B } ( S , Q ) < r ( Q )$ and the same centers are at least 2δ away from each other. Due to $| t ( j ) - t ( i ) | < \delta = r ( Q ) - d _ { B } ( S , Q )$ , there is $m \in \mathbb { Z }$ such that $t ( i ) + m ( t ( j ) - t ( i ) )$ is outside the union $Q + \bar { B } ( 0 ; d _ { B } ( S , Q ) )$ of all these smaller balls. Then $t ( i ) + m ( t ( j ) - t ( i ) )$ has a distance more than $d _ { B } ( S , Q )$ from any point of $Q .$ . The translations along all vectors of the lattice $\Lambda ( Q )$ preserve the union of balls $Q + \bar { B } ( 0 ; d _ { B } ( S , Q ) )$ . Then the point $( i + m ( j - i ) ) { \vec { p } } \in \Lambda ( S ) \subset S$ , which is equivalent to $t ( i ) + m ( t ( j ) - t ( i ) )$ modulo $\Lambda ( Q )$ , has a distance more than $d _ { B } ( S , Q )$ from any point of $Q$ . This conclusion contradicts the definition of $d _ { B } ( S , Q )$ 口

Lemma C.3 (perturbed distances). For some $\varepsilon > 0$ , let $g : S  Q$ be a bijection between any discrete sets in a space X with a metric d<sub>X</sub> such that $d _ { X } ( g ( p ) , p ) \leq \varepsilon$ for all $p \in S$ . Then, for any $i \geq 1$ , let $p _ { i } \in S , \tilde { p } _ { i } \in Q$ be the i-th nearest neighbors of $p \in S , \tilde { p } = g ( p ) \in Q$ , respectively. Then the distances from the points $p , \tilde { p }$ to their i-th neighbors $p _ { i } , \tilde { p } _ { i }$ in X are $2 \varepsilon { - } c l o s e$ to each other, i.e. $| d _ { X } ( p , p _ { i } ) - d _ { X } ( \tilde { p } , \tilde { p } _ { i } ) | \leq 2 \varepsilon$

Proof of Lemma C.3. Shifting the point $g ( p )$ back to $p ,$ assume that $p = g ( p )$ is fixed and all other points change their positions by at most $2 \varepsilon$ . Assume by contradiction that the distance from $p$ to its new i-th neighbor $t _ { i }$ is less than $d _ { X } ( p , p _ { i } ) - 2 \varepsilon$ Then all first new i neighbors $\tilde { p } _ { 1 } , \dotsc , \tilde { p } _ { i } \in Q$ of $p$ belong to the open ball with the center $p$ and radius $d _ { X } ( p , p _ { i } ) - 2 \varepsilon . { \mathrm { ~ S i n c e } }$ the bijection $g$ shifted every $\tilde { p } _ { 1 } , \ldots , \tilde { p } _ { i }$ by at most 2ε, their preimages $g ^ { - 1 } ( \tilde { p } _ { 1 } ) , \ldots , g ^ { - 1 } ( \tilde { p } _ { i } )$ belong to the open ball with the center $p$ and the radius $d _ { X } ( p , p _ { i } )$ . Then the i-th neighbor of $p$ within $S$ is among these i preimages, i.e. the distance from $p$ to its i-th nearest neighbor should be strictly less than the assumed value $d _ { X } ( p , p _ { i } )$ . We similarly get a contradiction by assuming that the distance from $p$ to its new i-th neighbor $\tilde { p } _ { i }$ is more than $d _ { X } ( p , p _ { i } ) + 2 \varepsilon$ □

Lemma C.4 (perturbed distance vectors). $F o r \varepsilon > 0$ , let $g : S  Q$ be a bijection between any discrete sets in a space X with a metric $d _ { X }$ so that $d _ { X } ( g ( p ) , p ) \leq \varepsilon$ for all $p \in S$ . Then g changes the vector ${ \vec { R } } ( S , p ) = ( d _ { X } ( p , p _ { 1 } ) , \dots , d _ { X } ( p , p _ { k } ) )$ of the first $k$ minimum distances from any point $p \in S$ to its k nearest neighbors $p _ { 1 } , \dotsc , p _ { k } \in S$ by at most $2 \varepsilon \sqrt [ q ] { k }$ in the distance $L _ { q }$ . So if ${ \vec { R } } ( Q , \tilde { p } ) = ( d _ { X } ( \tilde { p } , \tilde { p } _ { 1 } ) , \dots , d _ { X } ( \tilde { p } , \tilde { p } _ { k } ) )$ is the vector of the first k minimum distances from $\tilde { p } = g ( p )$ to its k nearest neighbors $\tilde { p } _ { 1 } , \ldots , \tilde { p } _ { k }$ in $Q _ { i }$ , then $L _ { q } ( \vec { R } ( S , p ) , \vec { R } ( Q , \tilde { p } ) ) \leq 2 \varepsilon \sqrt [ q ] { k }$

Proof of Lemma $C . 4 \cdot$ . By Lemma C.3, every coordinate of $\vec { R } ( S , p )$ changes by at most $2 \varepsilon$ . Hence the distance $L _ { q } ( \vec { R } ( S , p ) , \vec { R } ( Q , \tilde { p } ) ) \leq \big ( \sum _ { i = 1 } ^ { k } ( 2 \varepsilon ) ^ { q } \big ) ^ { 1 / q } = 2 \varepsilon \sqrt [ q ] { k } .$ □

Proof of Theorem 4.2. The bottleneck distance between the given sets $S , Q \subset X$ is $d _ { B } ( S , Q ) = \operatorname* { i n f } _ { g : S \to Q } \operatorname* { s u p } _ { p \in S } d _ { X } ( g ( p ) , p )$ . Then for any $\delta > 0$ there is a bijection $g : S  Q$ such that $\operatorname* { s u p } _ { p \in S } d _ { X } ( g ( p ) , p ) \leq d _ { B } ( S , Q ) + \delta$ . If the given sets $S , Q$ are finite, one can set $\delta = 0$ . Indeed, there are only finitely many bijections $g : S  Q$ , hence the infimum in the definition above is achieved for one of these bijection $g .$

(a) For any discrete sets $S , Q \subset X$ be with finite subsets $M , T$ of the same number m of points, respectively, we use the notations of Definition 3.1. The given 1-1 perturbation $g : S  Q$ defines the simplest 1-1 flow from the row of any $p \in M$ in the matrix $D ( S , M ; k )$ to the row of $g ( p ) \in T$ in $D ( Q , T ; k )$ by setting $\begin{array} { r } { f _ { i i } = \frac { 1 } { m } } \end{array}$ and $f _ { i j } = 0$ for $i \neq j$ , where $i , j = 1 , \dots , m$ . All rows of $D ( S , M ; k )$ that are identical to each other are collapsed to a single row, similarly for $D ( Q , T ; k )$ . By summing up weights of all collapsed rows, the above flow induces a flow from all distance vectors in $\mathrm { P D D } ( S , M ; k )$ to all distance vectors in $\mathrm { P D D } ( Q , T ; k )$

$\mathrm { T h e n ~ E M D } _ { q } ( \mathrm { P D D } ( S , M ; k ) , \mathrm { P D D } ( Q , T ; k ) ) \ \leq \ \frac { 1 } { m } \sum _ { i = 1 } ^ { m } L _ { q } ( \vec { R } _ { i } ( S ) , \vec { R } _ { i } ( Q ) ) ,$ because $\mathrm { E M D } _ { q }$ minimizes the cost in Definition 4.2. The upper bound $L _ { q } ( \vec { R _ { i } } ( S ) , \vec { R _ { i } } ( Q ) ) \leq$

$2 ( \varepsilon + \delta ) \sqrt [ { \xi } ] { k }$ from Lemma C.4 implies that

$$
\operatorname{EMD} _ {q} (\operatorname{PDD} (S, M; k), \operatorname{PDD} (Q, T; k)) \leq \frac {1}{m} \sum_ {i = 1} ^ {m} 2 (\varepsilon + \delta) \sqrt [ q ]{k} = 2 (\varepsilon + \delta) \sqrt [ q ]{k},
$$

which holds for any small $\delta > 0$ . By taking the limit for $\delta  0$ , we get the required upper bound $\begin{array} { r } { \mathrm { E M D } _ { q } ( \mathrm { P D D } ( S , M ; k ) , \mathrm { P D D } ( Q , T ; k ) ) \leq 2 \varepsilon \sqrt [ q ] { k } . } \end{array}$

(b) In the l-periodic case by Lemma C.2, the given sets $S , Q$ should have a common l-dimensional lattice Λ. Any primitive cell U of Λ is a common unit cell of $S , Q .$ , i.e. $S = \Lambda + ( S \cap U )$ and $Q \ = \ \Lambda + ( Q \cap U )$ , so $\mathrm { P P C } ( S ) \ : = \ : \mathrm { P P C } ( Q )$ Then all $L _ { \infty }$ distances between rows in $\mathrm { P D A } ( S ; k ) , \mathrm { P D A } ( Q ; k )$ are the same as between the corresponding rows in $\mathrm { P D D } ( S ; k ) , \mathrm { P D D } ( Q ; k )$ , see Definition 3.7. Hence $\mathrm { E M D } _ { q } ( \mathrm { P D A } ( S ; k ) , \mathrm { P D A } ( Q ; k ) ) = \mathrm { E M D } _ { q } ( \mathrm { P D D } ( S ; k ) , \mathrm { P D D } ( Q ; k ) ) \leq 2 \varepsilon \sqrt [ q ] { k } \mathrm { ~ b y ~ ( a ) }$

The remaining inequality follows from the PDA case. Indeed, each element of PND(S; k) in a row i and a column $j = 1 , \dots , k$ is obtained from the corresponding element of $\mathrm { P D A } ( S ; k )$ by dividing by $\mathrm { P P C } ( S ) \sqrt { j } \ \geq \ \mathrm { P P C } ( S )$ . Then each distance $L _ { q }$ between corresponding rows in PND(S; k), $\operatorname { P N D } ( Q ; k )$ is at least PPC(S) times smaller than between the same rows in PDA(S; k), PDA(Q; k). Then

$$
\operatorname{EMD} _ {q} (\operatorname{PND} (S; k), \operatorname{PND} (Q; k)) \leq \frac {\operatorname{EMD} _ {q} (\operatorname{PDA} (S ; k) , \operatorname{PDA} (Q ; k))}{\operatorname{PPC} (S)} \leq \frac {2 \varepsilon \sqrt [ q ]{k}}{\operatorname{PPC} (S)}.
$$

Proof of Theorem $4 . 4 \cdot$ . Considering PDD(S; k) as a weighted distribution of rows, $\operatorname { A M D } ( S ; k )$ is its centroid from [23, section 3]. The argument below follows the proof for $q = + \infty$ of [23, Theorem 1] and similarly works for other invariants in parts $^ { ( \mathrm { b , c } ) }$ In the notations of Definition 4.1, we use the inequality $| | \vec { u } | | _ { q } + | | \vec { v } | | _ { q } | | \geq | | \vec { u } + \vec { v } | | _ { q }$ for the q-norm $| | \vec { v } | | _ { q } = \big ( \sum _ { i = 1 } | v _ { i } | ^ { q } \big ) ^ { 1 / q }$ of the Minkowski metric $L _ { q }$ as follows:

$$
\begin{array}{l} \mathrm{EMD} _ {q} (\mathrm{PDD} (S; k), \mathrm{PDD} (Q; k)) = \sum_ {i = 1} ^ {m (S)} \sum_ {j = 1} ^ {m (Q)} f _ {i j} L _ {q} (\vec {R} _ {i} (S), \vec {R} _ {j} (Q)) = \\ \sum_ {i = 1} ^ {m (S)} \sum_ {j = 1} ^ {m (Q)} | | f _ {i j} \big (\vec {R} _ {i} (S) - \vec {R} _ {j} (Q) \big) | | _ {q} \geq | | \sum_ {i = 1} ^ {m (S)} \sum_ {j = 1} ^ {m (Q)} f _ {i j} (\vec {R} _ {i} (S) - \vec {R} _ {j} (Q)) | | _ {q} = \\ | | \sum_ {i = 1} ^ {m (S)} \big (\sum_ {j = 1} ^ {m (Q)} f _ {i j} \vec {R} _ {i} (S) \big) - \sum_ {j = 1} ^ {m (Q)} \big (\sum_ {i = 1} ^ {m (S)} f _ {i j} \vec {R} _ {j} (Q) \big) | | _ {q} = \\ | | \sum_ {i = 1} ^ {m (S)} w _ {i} (S) \vec {R} _ {i} (S) - \sum_ {j = 1} ^ {m (Q)} w _ {j} (Q) \vec {R} _ {j} (Q) | | _ {q} = L _ {q} (\mathrm{AMD} (S; k), \mathrm{AMD} (Q; k)). \end{array}
$$

Many authors considered criteria or complete invariants of congruence for plane quadrilaterals [72], whose vertices are ordered. A complete and continuous invariant of m ordered points under isometry in $\mathbb { R } ^ { n }$ is the $m \times m$ matrix of pairwise distance [66] or the Gram matrix of scalar products [73]. The extension of this approach to m unordered points leads to the exponential complexity because of m! permutations. For $m = 4$ unordered points, Theorem 5.3 proves the completeness of $\mathrm { P D D } ( C ; m - 1 )$ under isometry in any $\mathbb { R } ^ { n }$ . For any $m$ , the invariant ${ \mathrm { P D D } } ( C ; m - 1 )$ can computed in quadratic time $O ( m ^ { 2 } )$ . For $m = 4$ , PDD(C; 3) contains only 12 numbers (6 pairs of distances between 4 points), while $4 ! = 2 4$ distance matrices on 4 points contain at least 144 numbers if we take only distances above the diagonals.

If a cloud C of m points has a line or plane of symmetry L in $\mathbb { R } ^ { 2 }$ or $\mathbb { R } ^ { 3 }$ , then all points $C \backslash L$ split into pairs of points that are symmetric in L and hence have equal rows in ${ \mathrm { P D D } } ( C ; m - 1 )$ . Lemma C.5 shows that the converse holds for $m = 4$

Lemma C.5 (PDD detects symmetry of $m = 4 ~ \mathrm { p o i n t s } )$ . For any cloud $C \subset \mathbb { R } ^ { n }$ of $m = 4$ distinct points for $n = 2 , 3$ , if $\mathrm { P D D } ( C ; 3 )$ has two equal rows, then $C$ is either $( 1 )$ mirror symmetric in the plane passing through two points of C orthogonally to the line segment joining the other points of C, or (2) symmetric by the 180<sup>◦</sup> degree rotation around the line through the mid-points of two pairs of points of C. $I f n = 2$ then C defines a kite, or a parallelogram or an isosceles trapezoid; see Fig. 15.

![](images/a93803de70aa727a7b68cb1b860a30b1bd2c66cc4d40cf52494926fd26cfcbb4.jpg)  
Fig. 15. Left: in $\mathbb { R } ^ { 2 }$ , the convex and non-convex kites have two equal rows $\{ a , b , c \}$ in PDD(C; 3) and are distinguished $b y d = \left| p _ { 3 } - p _ { 4 } \right|$ , see Lemma C.5. Middle: an isosceles trapezoid and parallelogram have $\mathrm { P D D } ( C ; 3 )$ with two pairs of equal rows $\{ a , b , c \}$ and $\{ a , b , d \}$ , e.g. a rectangle $\ f o r \ c = d$ Top right: a trisosceles cloud. Bottom right: a 3-chain-equal cloud, see Example C.6.

Proof. Let points $p _ { 1 } , p _ { 2 } \in C$ have the same row $a \leq b \leq c$ in $\mathrm { P D D } ( C ; 3 )$ . One of the distances $a , b , c$ is between the points $p _ { 1 } , p _ { 2 }$ . Without loss of generality, assume that $| p _ { 1 } - p _ { 2 } | = c .$ . Then $p _ { 1 } , p _ { 2 }$ have distances $a , b$ to the points $p _ { 3 } , p _ { 4 } \in C \setminus \{ p _ { 1 } , p _ { 2 } \}$

Isosceles case. Let $| p _ { 1 } - p _ { 3 } | = a = | p _ { 2 } - p _ { 3 } |$ and $\left| p _ { 1 } - p _ { 4 } \right| = b = \left| p _ { 2 } - p _ { 4 } \right|$ , see Fig. 15 (left). Then $C$ has two equal triangles $\triangle p _ { 1 } p _ { 3 } p _ { 4 } = \triangle p _ { 2 } p _ { 3 } p _ { 4 }$ and two isosceles triangles $\triangle p _ { 3 } p _ { 1 } p _ { 2 }$ and $\triangle p _ { 4 } p _ { 1 } p _ { 2 }$ with equal sides at $p _ { 3 } , p _ { 4 }$ , respectively. Let L be the plane that passes through $p _ { 3 } , p _ { 4 }$ and is orthogonal to the line segment $[ p _ { 1 } , p _ { 2 } ]$ . Then the mirror reflection in L swaps $p _ { 1 } , p _ { 2 }$ . If $n = 2 .$ , C defines a (non-)convex kite.

Non-isosceles case. Then $\left| p _ { 1 } - p _ { 3 } \right| = a = \left| p _ { 2 } - p _ { 4 } \right|$ and $\left| p _ { 2 } - p _ { 3 } \right| = b = \left| p _ { 1 } - p _ { 4 } \right| ,$ see Fig. 15 (middle). Let L be the perpendicular bisector of the line segment $[ p _ { 3 } , p _ { 4 } ]$ The mirror reflection in L swaps $p _ { 3 }  p _ { 4 }$ and either swaps $p _ { 1 }  p _ { 2 }$ (then C defines an isosceles trapezoid in $\mathbb { R } ^ { 2 } )$ or maps $p _ { 2 }$ to $p _ { 2 } ^ { \prime }$ , so that $p _ { 1 } , p _ { 2 } ^ { \prime } , p _ { 3 } , p _ { 4 }$ satisfy the previous case. In the latter case, the composition with the reflection in the plane through $p _ { 3 } , p _ { 4 }$ orthogonal to $[ p _ { 1 } , p _ { 2 } ^ { \prime } ]$ is the $1 8 0 ^ { \circ }$ degree rotation that swaps the points as $p _ { 1 }  p _ { 2 }$ and $p _ { 3 }  p _ { 4 }$ . If $n = 2$ , then $C$ defines a parallelogram, see Fig. 15 (bottom middle).

Example C.6 (trisosceles and 3-chain-equal clouds in $\mathbb { R } ^ { 3 } )$ . Fig. 15 (right) shows trisosceles and 3-chain-equal clouds that have 3 pairs of equal distances and a chain

of 3 equal distances, their PDDs are $\left( \begin{array} { c c c } { { a } } & { { a } } & { { c } } \\ { { a } } & { { b } } & { { b } } \\ { { a } } & { { b } } & { { c } } \\ { { b } } & { { c } } & { { c } } \end{array} \right) , \left( \begin{array} { c c c } { { a } } & { { a } } & { { b } } \\ { { a } } & { { a } } & { { c } } \\ { { a } } & { { b } } & { { d } } \\ { { a } } & { { c } } & { { d } } \end{array} \right)$ , respectively.

Proof of Theorem 5.3. Case $m = 2$ . Any cloud $C \subset \mathbb { R } ^ { n }$ of $m = 2$ unordered points $p _ { 1 } , p _ { 2 }$ (labelled only for convenience) has $\mathrm { P D D } ( C ; 1 )$ consisting of the single distance $| p _ { 1 } - p _ { 2 } |$ , which uniquely determines C under isometry in any $\mathbb { R } ^ { n }$

$$
m = 3
$$

$$
C \subset \mathbb {R} ^ {n}
$$

$$
m = 3
$$

$$
a \leq b \leq c
$$

$$
\operatorname{PDD} (C; 2) = \left( \begin{array}{c c} a & b \\ a & c \\ b & c \end{array} \right)
$$

of $\mathrm { P D D } ( C ; 2 )$ gives us $a \leq b .$ . Each of the remaining two rows of $\mathrm { P D D } ( C ; 2 )$ should contain at least one value of a or $b ,$ also in all degenerate cases such as $a = b$ . Removing these repeated values from the other two rows gives us $c ,$ also in the case $b = c$ . So $\mathrm { P D D } ( C ; 2 )$ identifies $a \leq b \leq c$ and hence $C _ { i }$ uniquely under isometry in any $\mathbb { R } ^ { n }$

Case $m = 4$ , then $n \leq 3$ . For a cloud $C \subset \mathbb { R } ^ { 3 }$ of $m = 4$ unordered points, $\mathrm { P D D } ( C ; 3 )$ is $\textrm { a 4 } \times 3$ matrix. Assume that $\mathrm { P D D } ( C ; 3 )$ has two equal rows $a \leq b \leq c$

Isosceles case. In the first case of Lemma C.5 in Fig. 15 (left), PDD(C; 3) has two more rows $\{ a , a , d \}$ and $\{ b , b , d \}$ including two repeated distances $( \operatorname { s a y } , \ a , b )$ among $a , b , c$ . We can form two isosceles triangles with sides $a , a , c$ and $b , b , c ,$ , which can be rotated in $\mathbb { R } ^ { 3 }$ around their common side of the length $c ,$ but their positions are fixed under isometry in $\mathbb { R } ^ { 3 }$ by the distance d between their non-shared vertices.

Non-isosceles case. In the second case of Lemma C.5 in Fig. 15 (middle), the matrix $\mathrm { P D D } ( C ; 3 )$ has two pairs of equal rows of distances $\{ a , b , c \}$ and $\{ a , b , d \}$ . Each of these triples uniquely determines a pair of equal triangles with a common side that are symmetric in the perpendicular bisector to this side. For example, if we start with a fixed position of $[ p _ { 3 } , p _ { 4 } ] \mathrm { ~ i n ~ } \mathbb { R } ^ { 3 }$ , the union of equal triangles $\triangle p _ { 1 } p _ { 3 } p _ { 4 } = \triangle p _ { 2 } p _ { 3 } p _ { 4 }$ in Fig. 15 (middle) is uniquely determined under isometry by the length d of $[ p _ { 1 } , p _ { 2 } ]$ . In $\mathbb { R } ^ { 2 }$ , the parallelogram and isosceles trapezoid are distinguished by $d .$

Now we can assume that all rows of $\mathrm { P D D } ( C ; 3 )$ are diferent. Then all points can be uniquely labelled as $p _ { 1 } , p _ { 2 } , p _ { 3 } , p _ { 4 }$ according to the lexicographic order of rows. Our aim is to get $\mathrm { P D D } ( \{ p _ { 2 } , p _ { 3 } , p _ { 4 } \} ; 2 )$ , reconstruct $\triangle p _ { 2 } p _ { 3 } p _ { 4 }$ , and then uniquely add $p _ { 1 }$

Case of a row with 3 equal distances. Let $\mathrm { P D D } ( C ; 3 )$ have a row of $\left( \operatorname { s a y } \right) p _ { 1 }$ with 3 equal distances a. After removing the row of $p _ { 1 }$ , the distance $a$ from the rows of $p _ { 2 } , p _ { 3 } , p _ { 4 }$ , we get $\mathrm { P D D } ( \{ p _ { 2 } , p _ { 3 } , p _ { 4 } \} ; 2 )$ . This smaller $3 \times 2$ matrix determines $\triangle p _ { 2 } p _ { 3 } p _ { 4 }$ uniquely under isometry in $\mathbb { R } ^ { 3 }$ . For a fixed $\triangle p _ { 2 } p _ { 3 } p _ { 4 }$ , the position of $p _ { 1 }$ in $\mathbb { R } ^ { 3 }$ is determined by its distance a to $p _ { 2 } , p _ { 3 } , p _ { 4 }$ , uniquely under the mirror reflection relative to the plane of $\triangle p _ { 2 } p _ { 3 } p _ { 4 }$ . If $n = 2$ , then $p _ { 1 }$ is the unique circumcenter of $\triangle p _ { 2 } p _ { 3 } p _ { 4 }$

Case of a row with 3 unique distances. Let $\mathrm { P D D } ( C ; 3 )$ have a row of $( \operatorname { s a y } ) \ p _ { 1 }$ where each of the distances $a , b , c \ ( \mathrm { s a y } , \mathrm { t o } p _ { 2 } , p _ { 3 } , p _ { 4 } )$ appears in at most one other row (then $a , b , c$ are distinct). After removing the row of $p _ { 1 }$ , the distance $a$ from the row $p _ { 2 }$ , the distance b from the row of $p _ { 3 }$ , and the distance c from the row of $p _ { 4 }$ , we get $\mathrm { P D D } ( \{ p _ { 2 } , p _ { 3 } , p _ { 4 } \} ; 2 )$ . This $3 \times 2$ matrix determines $\triangle p _ { 2 } p _ { 3 } p _ { 4 }$ , uniquely under isometry in $\mathbb { R } ^ { 3 }$ . Then the position of $p _ { 1 }$ in $\mathbb { R } ^ { 3 }$ is determined by its distances $a , b , c$ to $p _ { 2 } , p _ { 3 } , p _ { 4 }$ respectively, under a mirror reflection relative to the plane of the triangle $\triangle p _ { 2 } p _ { 3 } p _ { 4 }$

Case of one distance in $\it 4$ rows. Then two pairs of points have disjoint edges of

the same length, e.g. $\left| p _ { 1 } - p _ { 2 } \right| = a = \left| p _ { 3 } - p _ { 4 } \right|$ , so $\mathrm { P D D } ( C ; 3 ) = \left( \begin{array} { l l l } { a } & { b } & { c } \\ { a } & { d } & { e } \\ { a } & { b } & { d } \\ { a } & { c } & { e } \end{array} \right)$

$b = | p _ { 1 } - p _ { 3 } | , c = | p _ { 1 } - p _ { 4 } | , d = | p _ { 2 } - p _ { 3 } | , e = | p _ { 2 } - p _ { 4 } |$ . Then $c \neq d$ and $b \neq e .$ , else $\mathrm { P D D } ( C ; 3 )$ has two equal rows (considered above), similarly when $b = c$ and $d = e$

If a equals one of $b , c , d , e \ ( \mathrm { s a y } , \ e )$ , C is a 3-chain-equal cloud in Fig. 15 (bottom right) and the argument below still works. If $b \neq c ,$ we remove the row of $p _ { 1 }$ , the distance $b$ from the only row of $p _ { 3 }$ containing $b ,$ the distance $c$ from the only row of $p _ { 4 }$ containing c, and then remove $a$ from the remaining row of $p _ { 2 }$ . This reduction to $\mathrm { P D D } ( \{ p _ { 2 } , p _ { 3 } , p _ { 4 } \} ; 2 )$ allows us to reconstruct $C ,$ uniquely under isometry in $\mathbb { R } ^ { 3 }$ , as in the case of a row with 3 unique distances. If $b = c$ but d $\neq e$ , we remove the row of $p _ { 2 }$ , the distance $d$ from the only row of $p _ { 3 }$ containing $d ,$ the distance $e$ from the only row of $p _ { 4 }$ containing $e ,$ and then remove $a$ from the remaining row of $p _ { 1 }$ , which allows us to uniquely reconstruct $C ,$ as in the case of a row with 3 unique distances above.

The final case: no distance appears in all 4 distinct rows and but every row has a distance appearing in 3 rows, hence at least four times, including two times in the same row. Then $C$ is a trisosceles cloud in Fig. 15 (top right). If any of the remaining distances $a , b , c$ are equal, $\mathrm { P D D } ( C ; 3 )$ has two equal rows (the case considered above). Then we remove any row (say $a , b , b )$ with two repeated distances, the distance $b$ from the only two rows containing $b ,$ and the distance $a$ from the remaining row. This reduction to PDD $( \{ p _ { 2 } , p _ { 3 } , p _ { 4 } \} ; 2 )$ , allows us to reconstruct $\triangle p _ { 2 } p _ { 3 } p _ { 4 }$ , uniquely under isometry in $\mathbb { R } ^ { 3 }$ . Though $p _ { 1 }$ has equal distances to two of the vertices (say $p _ { 2 } , p _ { 3 } )$ , the ambiguity of reconstructing $p _ { 1 }$ in $\mathbb { R } ^ { 3 }$ by its distances to $p _ { 2 } , p _ { 3 } , p _ { 4 }$ , is only under the mirror reflections relative to the bisector plane of $[ p _ { 2 } , p _ { 3 } ]$ and the plane of $\triangle p _ { 2 } p _ { 3 } p _ { 4 } . \square$