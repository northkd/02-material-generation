# Random field Ising model on networks with inhomogeneous connections

Sang Hoon Lee,<sup>1,</sup> <sup>∗</sup> Hawoong Jeong,<sup>1,</sup> <sup>†</sup> and Jae Dong Noh<sup>2,</sup> <sup>‡</sup>

<sup>1</sup>Department of Physics, Korea Advanced Institute of Science and Technology, Daejeon 305-701, Republic of Korea <sup>2</sup>Department of Physics, University of Seoul, Seoul 130-743, Republic of Korea (Dated: November 15, 2017)

We study a zero-temperature phase transition in the random field Ising model on scale-free networks with the degree exponent γ. Using an analytic mean-field theory, we find that the spins are always in the ordered phase for $\gamma < 3 .$ On the other hand, the spins undergo a phase transition from an ordered phase to a disordered phase as the dispersion of the random fields increases for $\gamma > 3 .$ . The phase transition may be either continuous or discontinuous depending on the shape of the random field distribution. We derive the condition for the nature of the phase transition. Numerical simulations are performed to confirm the results.

PACS numbers: 64.60.Cn, 89.65.-s, 89.75.Fb, 89.75.Hc

## I. INTRODUCTION

Recently physicists have recognized that the underlying graphs or networks for interacting systems have an intriguing structure. Such complex networks are distinct from the periodic lattices in Euclidean space in many aspects. The structural property of the complex networks has been studied intensively [1, 2, 3]. Besides the network topology itself, traditional topics of statistical physics of complex networks have been investigated as well [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]. Statistical physical systems of networks are attractive since they display theoretically interesting critical phenomena [10, 11, 12]. They are also attractive for a possible application to various phenomena in social systems having a complex underlying network structure [9, 13, 14].

In contrast to the periodic lattices in Euclidean space, complex networks have an inhomogeneous structure. Recent studies reveal that the structural inhomogeneity plays an important role in critical phenomena on complex networks [9, 10, 11, 12, 15, 16]. However, in the study of the critical phenomena, systems with quenched disorder have received little attention with only a few exceptions [17, 18]. In this work we investigate the effect of quenched disorder and structural inhomogeneity on the nature of a phase transition. For this purpose, we study a disorder-driven phase transition in the random field Ising model (RFIM) on scale-free (SF) networks. A SF network is characterized by the power-law degree distribution $P _ { d } ( k ) \sim k ^ { - \gamma }$ with the degree exponent γ. The power-law distribution indicates that SF networks have an inhomogeneous structure and the degree exponent γ determines the strength of the inhomogeneity in structure.

The RFIM has attracted much attention in statistical physics [19, 20, 21, 22, 23, 24, 25, 26, 27]. Being compared with the spin glass model where the quenched disorder is present in the interaction among spins [28], the RFIM has a quenched random external magnetic field applied to each site. The quenched disorder leads to a phase transition from an ordered ferromagnetic phase to a disordered paramagnetic phase. In spite of the simpler structure of the RFIM than the spin glass model, there are still remaining questions and controversies, especially over the nature of the phase transition [19, 20, 21, 22, 23, 24].

We study the zero-temperature phase transition in the RFIM using an analytic mean-field theory. Our analysis shows that the shape of the random field distribution and the degree exponent γ determine the nature of the disorder-driven phase transition. We also perform numerical simulations, which confirm the analytic results. This paper is organized as follows: In Sec. II, an analytic approach based on mean-field theory and its prediction of the phase transition nature are provided. Numerical simulations follow in Sec. III, and Sec. IV summarize our work.

## II. ANALYTIC MEAN-FIELD THEORY

The Hamiltonian of the RFIM on a network is given by

$$
\mathcal {H} = - J \sum_ {i <   j} a _ {i j} s _ {i} s _ {j} - \sum_ {i} h _ {i} s _ {i},\tag{1}
$$

where $s _ { i } ~ = ~ \pm 1$ is the Ising spin variable of node $i \ =$ $1 , 2 , \ldots , N , J > 0$ is the ferromagnetic coupling strength between neighboring spins, and $a _ { i j }$ is the adjacency matrix element of the network. The matrix element $a _ { i j }$ takes the value of 1 (0) if two nodes i and j are (not) connected via a link. The degree of a node i is given by $\begin{array} { r } { \dot { k } _ { i } = \sum _ { j } a _ { i j } . } \end{array}$ PWe will set J = 1 hereafter for notational simplicity. Here the external magnetic field h<sub>i</sub> is a quenched random variable, which is distributed identically and independently according to a distribution function $p ( h )$ . We only consider a symmetric distribution – that is, $p ( h ) = p ( - h )$

It is convenient to write

$$
p (h) = \frac {1}{\Delta} p _ {0} \left(\frac {h}{\Delta}\right),\tag{2}
$$

where $p _ { 0 } ( x )$ is a normalized $[ \int p _ { 0 } ( x ) d x = 1 ]$ function de-Rtermining the shape of the distribution and $\Delta$ is a measure of the disorder strength.

The ferromagnetic coupling J favors the ordered state with all spins up or down. The external magnetic field, however, tends to pin each spin to a random direction. The competition between them may lead to a phase transition, which will be investigated at zero temperature using mean-field theory. In the framework of the mean-field theory, each spin $s _ { i }$ is assumed to be in equilibrium under the efective magnetic field $\begin{array} { r } { \tilde { h _ { i } } \equiv \sum _ { j } a _ { i j } \dot { m } _ { j } + h _ { i } } \end{array}$ where $m _ { j } \equiv \langle s _ { j } \rangle$ Pis the average local magnetization at node $j .$ Hence, the average local magnetization should satisfy the coupled mean-field equation

$$
m _ {i} = \left\langle s _ {i} \right\rangle = \tanh \left(\beta \sum_ {j} a _ {i j} m _ {j} + \beta h _ {i}\right),\tag{3}
$$

where $\beta = 1 / ( k _ { B } T )$ with the Boltzmann constant $k _ { B }$ and temperature $T$

Instead of solving Eq. (3) directly, we make a simplification by assuming that the local magnetization depends only on the degree and the magnetic field – that is, $m _ { i } = m ( k _ { i } , h _ { i } )$ . It could be valid when the network has no internal structure and all nodes with the same degree and the same random field are statistically equivalent [16]. Then $m ( k , h )$ should satisfy

$$
m (k, h) = \tanh \left[ \beta \sum_ {k ^ {\prime}} \int d h ^ {\prime} p (h ^ {\prime}) m (k ^ {\prime}, h ^ {\prime}) k P _ {d} (k ^ {\prime} | k) + \beta h \right]\tag{4}
$$

where $P _ { d } ( k ^ { \prime } | k )$ is the conditional probability that a neigh borhood of a node with the degree k has the degree $k ^ { \prime }$ The conditional probability $P _ { d } ( \bar { k } ^ { \prime } | k )$ measures a correlation between degrees of adjacent nodes. Although many real-world networks display a nontrivial degree correlation [29], we focus our attention on uncorrelated networks in this work for analytic tractability. It will be interesting to study the efect of the degree correlation on critical phenomena, which we leave for future work. Without the correlation, the conditional probability is given by

$$
P _ {d} (k ^ {\prime} | k) = k ^ {\prime} P _ {d} (k ^ {\prime}) / \overline {{k}},\tag{5}
$$

with the mean degree $\overline { { k } } \ [ 1 6 ]$

Now we define the order parameter

$$
m = \sum_ {k} \frac {k P _ {d} (k)}{\overline {{k}}} \int d h p (h) m (k, h)\tag{6}
$$

as the weighted average of the local magnetization. Using Eqs. (4) and (5), one finds that the order parameter should satisfy

$$
m = \int d k \frac {k P _ {d} (k)}{\overline {{k}}} \int d h p (h) \tanh (\beta m k + \beta h)\tag{7}
$$

in the continuum limit. We are interested in the zerotemperature limit where $\beta \to + \infty$ . Using $p ( h ) = p ( - h )$ and $p ( h ) ~ = ~ p _ { 0 } ( h / \Delta ) / \Delta$ , we finally obtain the selfconsistency (SC) equation for the order parameter at zero temperature given by

$$
m = f (m) \equiv \int d k \frac {k P _ {d} (k)}{\overline {{k}}} G (k m / \Delta),\tag{8}
$$

where

$$
G (x) \equiv 2 \int_ {0} ^ {x} d x ^ {\prime} p _ {0} (x ^ {\prime}).\tag{9}
$$

The $\mathrm { S C }$ equation depends on the network inhomogeneity through $P _ { d } ( k )$ , the shape of the random field distribution through $G ( x )$ , and the disorder strength $\Delta .$ . SF networks have the power-law degree distribution. We use the following explicit form for the degree distribution for further analysis:

$$
P _ {d} (k) = c k ^ {- \gamma}\tag{10}
$$

for $k \geq k _ { 0 }$ . Here $k _ { 0 }$ is a cutof and $c = ( \gamma - 1 ) k _ { 0 } ^ { \gamma - 1 }$ is a normalization constant. The lth moment of the degree, if it exists, will be denoted as $\overline { { k ^ { l } } }$ . As for the magnetic field distribution, we assume that $p _ { 0 } ( x )$ in Eq. (2) is analytic at $x = 0 \ [ 3 0 ]$ ]. Then, the function $G ( x )$ in Eq. (9) can be expanded as

$$
G (x) = \sum_ {n = 0} ^ {\infty} b _ {2 n + 1} x ^ {2 n + 1},\tag{11}
$$

where $b _ { 1 } = 2 p _ { 0 } ( 0 ) , b _ { 3 } = p _ { 0 } ^ { \prime \prime } ( 0 ) / 3 .$ and so on. It has the limiting behavior that $G ( x  0 ) = 0$ and $G ( x  \infty ) = 1$

The phase transition nature is determined by the leading behavior of $f ( m )$ near $m \ = \ 0$ (see Fig. 1). For a bounded degree distribution – e.g., Poisson distribution – one can insert Eq. (11) into Eq. (8) and expand $f ( m )$ into a series of m with odd-integer powers. However, with the power-law degree distribution, the function $f ( m )$ has a singular expansion. In that case, one needs to split the function $G ( x )$ into two parts as $G ( x ) = G _ { r } ( x ) \overset { \vartriangle } { + } G _ { s } ( x )$ where $\begin{array} { r } { G _ { r } ( x ) \stackrel { \cdot } { = } \sum _ { n < \tilde { n } } b _ { 2 n + 1 } x ^ { 2 n + 1 } } \end{array}$ and $\begin{array} { r } { G _ { s } ( x ) = G ( x ) - G _ { r } ( x ) } \end{array}$ P. Here ˜n is the largest integer among all satisfying 2 $\mathscr { n } + 1 < \gamma - 2$ . We will show that $G _ { r } \ ~ ( G _ { s } )$ contributes to $f ( m )$ a regular (singular) part consisting of integer (noninteger) powers of m. Since the leading behavior of $f ( m )$ depends on the value of ${ \tilde { n } } ,$ we consider the following three cases separately.

## A. γ > 5 case

In this case, $\tilde { n } > 1$ and $f ( m )$ can be expanded as

$$
\begin{array}{c} f (m) = \sum_ {n = 0} ^ {\tilde {n}} C _ {2 n + 1} \left(\frac {m}{\Delta}\right) ^ {2 n + 1} + \\ c \left(\frac {m}{\Delta}\right) ^ {\gamma - 2} \int_ {m k _ {0} / \Delta} ^ {\infty} d x x ^ {1 - \gamma} G _ {s} (x), \end{array}\tag{12}
$$

![](images/1f510c17ffce1c93fddfafb9a0bdc744f3e322a872043db4e1a8323641d7005e.jpg)

![](images/6ba1ee3cb8a5881c524b6af48b5f31194f53d000b4f7602bbb35db1841182d45.jpg)

![](images/8e6cb1d371a24180458549e485900bccec778d79c4e8d749b88aaa6e63e9b821.jpg)  
FIG. 1: Schematic plots of $f ( m )$ (solid line), which has the infinite slope $\mathrm { a t } \ m = 0 \ ( \mathrm { a } )$ , is convex at $m = 0 \ ( \mathrm { b } )$ and is concave at $m = 0 \ \mathrm { ( c ) }$ . The dashed line represents the graph of $m ,$ , and the solid circle represents the solution for the SC equation $m = f ( m )$ ).

where $C _ { 2 n + 1 } \ = \ b _ { 2 n + 1 } { \overline { { k ^ { 2 n + 2 } } } } / { \overline { { k } } } .$ Note that $G _ { s } ( x ) \ = \ $ $\mathcal { O } ( x ^ { 2 \widetilde { n } + 1 } )$ as $x \to 0$ and $G _ { s } ( \dot { x } ) = \mathcal { O } ( x ^ { 2 \tilde { n } - 1 } )$ as $x  \infty .$ This property guarantees that the integral in the second term converges to a finite value. Hence we find that

$$
f (m) = \frac {2 p _ {0} (0) \overline {{k ^ {2}}}}{\overline {{k}}} \left(\frac {m}{\Delta}\right) + \frac {p _ {0} ^ {\prime \prime} (0) \overline {{k ^ {4}}}}{3 \overline {{k}}} \left(\frac {m}{\Delta}\right) ^ {3} + \mathcal {O} (m ^ {\theta}),\tag{13}
$$

with $\theta = \operatorname* { m i n } \{ \gamma - 2 , 5 \}$

The function $f ( m )$ has a finite slope at $m = 0$ and changes its convexity depending on the shape of the random field distribution given by $p _ { 0 } ( x )$ . This property leads to the following conclusion: For $p _ { 0 } ^ { \prime \prime } ( 0 ) > 0 , f ( m )$ is convex as shown in Fig. 1(b). Then, the order parameter m jumps from a nonzero value to zero at a threshold value of $\Delta .$ . That is to say, the system undergoes a firstorder phase transition. For $p _ { 0 } ^ { \prime \prime } ( 0 ) < 0 , f ( m )$ is concave as shown in Fig. 1(c). Therefore, the system undergoes a continuous phase transition at $\Delta _ { c } = 2 p _ { 0 } ( 0 ) \overline { { k ^ { 2 } } } / \overline { { k } }$ and the order parameter scales as

$$
m \sim (\Delta_ {c} - \Delta) ^ {\beta},\tag{14}
$$

with the order parameter exponent

$$
\beta = 1 / 2.\tag{15}
$$

These results coincide with those for the mean-field model where all spins interact with all others [19, 20, 26].

$$
\mathrm{B.} \quad 3 <   \gamma <   5 \text {   case   }
$$

In this range of $\gamma , \tilde { n } = 1$ and $G _ { r } ( x ) = b _ { 1 } x$ . So the function $f ( m ) ^ { \dagger }$ is given by

$$
f (m) = \frac {b _ {1} \overline {{k ^ {2}}}}{\overline {{k}}} \left(\frac {m}{\Delta}\right) + c \left(\frac {m}{\Delta}\right) ^ {\gamma - 2} \int_ {m k _ {0} / \Delta} ^ {\infty} d x x ^ {1 - \gamma} G _ {s} (x).
$$

Note that $G _ { s } ( x ) = \mathcal { O } ( x ^ { 3 } )$ as $x \to 0$ and $G _ { s } ( x ) = \mathcal { O } ( x )$ as $x  \infty$ since $G _ { s } ( x ) = G ( x ) - b _ { 1 } x$ This property guarantees that the integral converges to a finite value. So we find that

$$
f (m) = \frac {2 p _ {0} (0) \overline {{k ^ {2}}}}{\overline {{k}}} \left(\frac {m}{\Delta}\right) + c D \left(\frac {m}{\Delta}\right) ^ {\gamma - 2} + \mathcal {O} (m ^ {3}),\tag{16}
$$

where the constant D is given by

$$
D = \int d x x ^ {1 - \gamma} (G (x) - 2 p _ {0} (0) x).\tag{17}
$$

The function $f ( m )$ has a finite slope at $m = 0$ and changes its convexity depending on the sign of the constant D. This leads to the following conclusion: For positive $D ,$ the system undergoes a first-order phase transition. For negative $D ,$ , the system undergoes a continuous phase transition at $\Delta _ { c } = \bar { 2 } p _ { 0 } ( 0 ) \overline { { k ^ { 2 } } } / \overline { { k } }$ and the order parameter scales as in Eq. (14) with the critical exponent

$$
\beta = \frac {1}{\gamma - 3}.\tag{18}
$$

We want to stress that the transition nature is determined by the whole shape of the random field distribution given by the function $p _ { 0 } ( x )$ . For $\gamma > 5 .$ , it is determined by the sign of $p _ { 0 } ^ { \prime \prime } ( 0 )$ which is related to the local shape of $p _ { 0 } ( x )$ near $x \ = \ 0$ On the contrary, it is the sign of the constant D that determines the transition nature for $3 ~ < ~ \gamma ~ < ~ 5$ . Hence, one may have the continuous transition even with the magnetic field distribution with $p _ { 0 } ^ { \prime \prime } ( 0 ) > 0$ and vice versa.

One may have a negative D for a distribution $p ( h )$ which has a peak at $h = 0$ and decreases monotonically as $| h |$ increases. In such a case, the Ising spins become disordered gradually as the disorder strength grows. On the other hand, one may have a positive D for a distribution $p ( h )$ which has a peak at nonzero values of $h = \pm h _ { 0 }$ and a deep valley at $h = 0$ . In such a case, the random field breaks the order abruptly.

## C. 2 < γ < 3 case

In this range of $\gamma , \tilde { n } = 0$ and $G _ { s } ( x ) = G ( x )$ . By changing the integration variable k to $x = m k / \Delta$ in Eq. (8), and using Eq. (10), we can write the integral as

$$
f (m) = c \left(\frac {m}{\Delta}\right) ^ {\gamma - 2} \int_ {m k _ {0} / \Delta} ^ {\infty} d x x ^ {1 - \gamma} G (x).\tag{19}
$$

Note that $G ( x )$ vanishes (at most) linearly as $x \to 0$ and saturates to 1 for $x \gg 1$ . These properties guarantee that the integral converges to a finite value in the limit $m \to 0$ , which yields that

$$
f (m) = c ^ {\prime} (m / \Delta) ^ {\gamma - 2} + \mathcal {O} (m ^ {1}),\tag{20}
$$

with a constant $\begin{array} { r } { c ^ { \prime } = c \int _ { 0 } ^ { \infty } d x ~ x ^ { 1 - \gamma } G ( x ) } \end{array}$ . The function $f ( m )$ R has the infinite slope at $m = 0$ and the SC equation $m = f ( m )$ has a nonzero solution

$$
m \sim \Delta^ {- (\gamma - 2) / (3 - \gamma)}\tag{21}
$$

at all values of $\Delta$ [see Fig. $\mathrm { 1 ( a ) } ]$ . Therefore, the system is “always magnetized” irrespective of the shape of the random field distribution and the disorder strength. The SF network with $2 < \gamma < 3 .$ , where the second moment of degree diverges, is famous for its peculiar behavior such as the absence of the percolation and epidemic threshold [2, 15, 31, 32]. This “absence of magnetization threshold” is another example of such characteristic behavior.

In summary, we have a general criterion for the nature of the zero-temperature phase transition of the RFIM with the symmetric random field distribution $p ( h )$ on SF networks with the degree distribution $P _ { d } ( k ) \sim \dot { k } ^ { - \gamma }$ without the degree correlation. For $2 < \gamma < 3 .$ the system is always magnetized and there is no phase transition. For $\gamma > 3 .$ , the system displays a phase transition at a finite value of $\Delta$ . The transition may be either the firstorder or continuous phase transition. The condition for the first-order transition is that $D > 0$ [see Eq. (17)] or $p _ { 0 } ^ { \prime \prime } ( 0 ) > 0$ for $3 < \gamma < 5 \ \mathrm { o r } \ \gamma > 5 $ , respectively. In the opposite case the transition is the continuous one and the critical exponent for the order parameter is given by Eq. (15) or (18), respectively. Finally we add a remark that a logarithmic correction appears when $\gamma = 3$ or 5.

## III. NUMERICAL SIMULATION

We perform a numerical study of the RFIM with the Hamiltonian in Eq. (1) at zero temperature to confirm the analytic result. First we generate a SF network of N nodes and $K = 2 \overline { { k } } N$ links with the degree exponent γ using the so-called static model [33]. The static model has no degree correlation except for the region where $2 < \gamma < 3 \ [ 3 4 ]$ . Nevertheless, the “always magnetized” characteristic of the system from the mean-field analysis still holds for $2 < \gamma < 3$ , as we will see. Random magnetic fields are then assigned to each node according to a distribution function $p ( h ) = p _ { 0 } ( h / \Delta ) / \Delta$ . The groundstate spin configuration $\left\{ s _ { i } \right\}$ is found and the weighted order parameter

$$
m = \frac {1}{\overline {{k}} N} \left| \sum_ {i = 1} ^ {N} k _ {i} s _ {i} \right|
$$

is calculated, where $k _ { i }$ is the degree of node i. The order parameter is averaged over diferent samples to yield $\langle m \rangle$ . Note that each sample has a diferent realization of a network configuration and a diferent realization of random fields. The average over these samples corresponds to the order parameter defined in Eq. (6). The exact ground state of the RFIM can be found numerically by adopting the mapping of the RFIM onto the maximum flow problem [35]. For details of the mapping and the numerical algorithm solving the problem, we refer reader to Ref. [35].

As for the random field distribution $\begin{array} { r l } { p ( h ) } & { { } = } \end{array}$ $p _ { 0 } ( h / \Delta ) / \Delta$ , we use the two functions $p _ { 0 } ( x ) = p _ { + } ( x )$ and $p _ { 0 } ( x ) = p _ { - } ( x )$ which are given by

![](images/25ae24ad94c1591861f62feebbe1ad0ece5594034a6fb066d156626c9f248f41.jpg)  
FIG. 2: hmi versus ∆ with the magnetic field distribution $p ( h ) = p _ { + } ( h / \Delta ) / \Delta$ and $\gamma = 2 . 5 ~ \mathrm { ( a ) }$ , 4.0 (b), and 6.0 (c). The dashed line in (a) has a slope −1.

$$
p _ {+} (x) = \frac {3}{2} x ^ {2},\tag{22}
$$

$$
p _ {-} (x) = \frac {\pi}{4} \cos \left(\frac {\pi x}{2}\right),\tag{23}
$$

in the interval $- 1 \leq x \leq 1$ and zero outside the interval. These functions have the following properties: $p _ { + } ^ { \prime \prime } ( 0 ) > 0$ and $D > 0$ for $p _ { + } ( x )$ , and $p _ { - } ^ { \prime \prime } ( 0 ) < 0$ and $D ~ < ~ 0$ for $p _ { - } ( x )$ . So we can test the analytic result with these two distribution functions.

## A. Numerical result with $p ( h ) = p _ { + } ( h / \Delta ) / \Delta$

We present the numerical data for the sample averaged magnetization $\langle m \rangle$ in Fig. 2. They were obtained from the static model networks with $\gamma = 2 . 5 , \ 4 . 0$ , and 6.0 of sizes $N = 1 0 0 0 , \ldots , 6 4 0 0 0$

At $\gamma = 2 . 5 ,$ the ferromagnetic order with nonzero m persists at high values of ∆. Moreover, the log-log plot in Fig. $2 ( \mathrm { a } )$ suggests that the magnetization decreases algebraically. This behavior is consistent with the analytic result $m \sim \Delta ^ { - ( \gamma - 2 ) / ( 3 - \gamma ) }$ in Eq. (21). According to ${ \mathrm { i t } } ,$ the decay exponent should be −1 at $\gamma = 2 . 5$ There is a little discrepancy in the decay exponent. We attribute the apparent discrepancy to a finite-size efect since the decay exponent approaches the analytic result as N increases. However, we cannot exclude a possibility that it could be due to the negative degree correlation at $\gamma = 2 . 5$

Figures 2(b) and $2 ( \mathrm { c ) }$ show that the order parameter vanishes abruptly at a certain threshold of $\Delta ,$ which is a characteristic of a first-order phase transition. In order to prove the first-order nature we study the order parameter histogram $H ( m )$ near the threshold. Numerically the histogram is measured by the fraction of samples whose order parameter value lies between m and $\begin{array} { r } { m + \delta m . } \end{array}$ which is equal to $H ( m ) \delta m$ . In Fig. 3, we present the histogram $H ( m )$ obtained numerically on the SF networks of $N = 6 4 0 0 0$ nodes with $\delta m = 0 . 0 1$ . At small values of $\Delta$ the histogram is peaked at a nonzero value of $m ,$ while it is peaked at $m = 0$ at high values of $\Delta .$ . In the intermediate values of $\Delta$ , there appear two peaks in the histogram, which indicates the phase coexistence. The two-peak structure near the threshold confirms the firstorder transition nature.

![](images/af9d640e53d589f0f0625bcc87cb5af0c3e4f29a04e998d962fa3b563953c300.jpg)

![](images/5831bbef1e78b1ce4111b58da1b559f79ee619dd33bdeba1871236e200eb3e51.jpg)  
FIG. 3: The histogram on an arbitrary scale of the magnetization at several values of $\Delta$ near the transition on the SF networks of $N = 6 4 0 0 0$ nodes with $\gamma = 4 . 0$ (left column) and 6.0 (right column).

## B. Numerical result with $p ( h ) = p _ { - } ( h / \Delta ) / \Delta$

We present the numerical data obtained with the random field distribution $p ( h ) = p _ { - } ( h / \Delta ) / \Delta$ in Fig. 4. At $\gamma = 2 . 5 \ [ \mathrm { F i g . \ 4 ( a ) } ]$ , the order parameter remains finite and decreases algebraically as $\Delta$ , which is consistent with Eq. (21). At $\gamma = 4 . 0$ and 6.0 [Figs. 4(b) and 4(c)], the order parameter shows a threshold behavior. Unlike the case with $p ( h ) = p _ { + } ( h / \Delta ) / \Delta$ the order parameter approaches zero smoothly as $\Delta$ increases. It indicates that the transition could be a continuous transition.

In order to examine the transition nature, we measure the Binder parameter [36]

$$
U = 1 - \frac {\langle m ^ {4} \rangle}{3 \langle m ^ {2} \rangle^ {2}}.\tag{24}
$$

The Binder parameter is supposed to take a nontrivial value at a critical point with scale invariance. It takes a trivial value $2 / 3$ and 0 in an ordered phase and in a disordered phase, respectively, in the $N  \infty$ limit. A critical point will manifest itself as a crossing point in the plot of U versus $\Delta$ at diferent system sizes $N$

Figure 5 shows the Binder parameter for the three cases, each of which corresponds to $2 < \gamma < 3 , 3 < \gamma < 5$ and $\gamma > 5$ . In Fig. 5(a), there is no crossing point and the value $U = 2 / 3$ , corresponding to the ordered state, persists as the system size grows. This behavior clearly shows that the system is always magnetized in the thermodynamic limit. Figures $5 ( \mathrm { b } )$ and $5 ( \mathrm { c } )$ show that there appear the crossing points at $\Delta _ { c } \simeq 3 8 . 0$ for $\gamma = 4 . 0$ and $\Delta _ { c } \simeq 3 1 . 5$ for $\gamma = 6$ where the Binder parameter is scale invariant and the system is critical. It indicates that the transition is a continuous transition.

![](images/4c03f2e113c7bd05db46d807724bbe31411d6322f63dcf5244d25a704904b795.jpg)

![](images/7cc102814566e445db8c32ac336d86d7b93cb5d611e8205d0f8c2f2f08467fd7.jpg)

![](images/70eb5645f2afc030d808ee9257a3923762cd3fc6ac7576506faf069baf05732e.jpg)  
FIG. 4: hmi versus ∆ with $p ( h ) \ = \ p _ { - } ( h / \Delta ) / \Delta$ and $\gamma =$ 2.5 (a), 4.0 (b), and 6.0 (c). The dashed line in (a) has a slope −1.

Since the phase transition is a continuous one, we expect that the order parameter satisfies the critical finitesize-scaling form [36]

$$
\langle m \rangle = N ^ {- \beta / \nu^ {\prime}} F ((\Delta_ {c} - \Delta) ^ {\nu^ {\prime}} N),\tag{25}
$$

where $\beta$ is the order parameter exponent and $\nu ^ { \prime }$ is the finite-size-scaling exponent. The scaling function $F ( x )$ has the limiting behavior that $F ( x  0 ) \sim$ const and $F ( x \to \infty ) \sim x ^ { \beta / \nu ^ { \prime } }$ so that

$$
\langle m \rangle \sim (\Delta_ {c} - \Delta) ^ {\beta}\tag{26}
$$

for $N \gg ( \Delta _ { c } - \Delta ) ^ { - \nu ^ { \prime } }$ and

$$
\langle m \rangle \sim N ^ {- \beta / \nu^ {\prime}}\tag{27}
$$

for $N \ll ( \Delta _ { c } - \Delta ) ^ { - \nu ^ { \prime } }$

The finite-size-scaling form is used to obtain the critical exponents $\beta$ and $\nu ^ { \prime } .$ . In Fig. 6, we present the scaling plot for the order parameter according to Eq. (25) with the exponent values that give the best data collapse. We estimate that $\beta = 0 . 7 5$ and $\nu ^ { \prime } = 3 . 4 7$ for $\gamma = 4 . 0$ and $\beta = 0 . 4 5$ and $\nu ^ { \prime } = 2 . 8 1$ for $\gamma = 6 . 0$

Repeating the same analysis, we obtained the values of $\beta$ at several values of $\gamma > 3$ . The numerical results are compared with the analytic mean-field results [see Eqs. (18) and (15)] in Fig. 7. For $\gamma > 5$ , the critical exponent β is indeed $1 / 2$ from the simulation result. One finds that the values of $\beta$ for $3 < \gamma < 5$ deviate slightly from the mean-field prediction. Although we suspect that this may be due to the singular dependence of $\beta = 1 / ( \gamma - 3 )$ near $\gamma = 3$ , we cannot exclude a possibility that it may be due to a limitation of the our mean-field approximation.

![](images/ef4b004868ffd22f48f35c935dc427730d23ca833f3506b62d5270b57f6386e4.jpg)

![](images/087ec64fb2c29204b8a48c77380b0c921ca558ccb879cc61a0e13e6c38a2d64a.jpg)

![](images/37b2cf4d67cb4bdf0d0c7131dedf7c2b69da20382000a73e1c4665ca5a980602.jpg)  
FIG. 5: U versus $\Delta$ for various system sizes with the degree exponent (a) $\gamma = 2 . 5 ,$ , (b) $\gamma = 4$ , and $( \mathrm { c ) \gamma = 6 }$

## IV. DISCUSSION AND CONCLUSIONS

The main result of our work is that the RFIM on scalefree networks is always magnetized for $2 < \gamma < 3$ and it has a disorder-driven phase transition for $\gamma > 3$ whose nature depends on the shape of the random field distribution $p ( h ) = p _ { 0 } ( h / \Delta ) / \Delta$ As for the nature of the transition, similar results have been known in regular lattices in high-dimensional Euclidean space [19, 20, 26]: the disorder-driven zero-temperature phase transition is first order or continuous for a convex $\bar { ( p ^ { \prime \prime } ( 0 ) } > 0 )$ or concave $( p ^ { \prime \prime } ( 0 ) < 0 )$ random field distribution, respectively. Our result shows that the same criterion is valid for SF networks with $\gamma > 5$ . For $3 < \gamma < 5$ , the criterion is replaced by positivity or negativity of the quantity D defined in Eq. (17). Roughly speaking, the distributions $p ( h )$ highly peaked at $h = 0$ give rise to the continuous transition, while distributions highly peaked at nonzero $h = \pm h _ { 0 }$ give rise to the first-order transition. One may have a distribution with $p _ { 0 } ^ { \prime \prime } ( 0 ) > 0$ but with $D < 0$ . For example, $p _ { 0 } ( - 1 < x < 1 ) \stackrel { } { = } 3 [ a + ( 1 - a ) x ^ { 2 } ] / [ 2 ( 1 + 2 a ) ]$ with $a = 3 / 4$ is such a function. We checked numerically that it indeed leads to the continuous phase transition at $\gamma = 4$

![](images/b547ea5e52f22240d2068053f3286cc9767c6a266bd8ee2a32f2ef5bfb361dd6.jpg)

![](images/aa7839e8d21d6855104b422e77d3939fb48867ac5e7d31a0a313af81d6b4b91c.jpg)  
FIG. 6: Scaling plot of $\langle m \rangle N ^ { \beta / \nu ^ { \prime } }$ versus $| \Delta _ { c } \mathrm { ~ - ~ } \Delta | ^ { \nu ^ { \prime } } N$ for $\gamma = 4 . 0$ in (a) and $\gamma = 6 . 0$ in (b).

![](images/fa3631bdbe7d6521919203b282e22867beb2f538be65c8db4578b5890c689104.jpg)  
FIG. 7: The critical exponent β as a function of the degree exponent γ. The solid line corresponds to the mean-field result $\beta = 1 / ( \gamma - 3 )$ for $3 < \gamma < 5$ and $\beta = 1 / 2$ for $\gamma > 5$ The numerical simulation is based on the finite-size-scaling method.

In summary, we have investigated the RFIM on scalefree networks with inhomogeneous connections. The network topology, especially the degree exponent γ, is shown to afect the phase transition and the critical exponent. The shape of the random field distribution is also respon-

[1] R. Albert and A.-L. Barab´asi, Rev. Mod. Phys. 74, 47 (2002).

[2] M. E. J. Newman, SIAM Rev. 45, 167 (2003).

[3] S. N. Dorogovtsev and J. F. F. Mendes, Adv. Phys. 51, 1079 (2002); Evolution of Networks: From Biological Nets to the Internet and WWW (Oxford University Press, Oxford, 2003).

[4] A. Pekalski, Phys. Rev. E 64 057104 (2001).

[5] H. Hong, B. J. Kim, and M. Y. Choi, Phys. Rev. E 66 018101 (2002).

[6] B. J. Kim, H. Hong, P. Holme, G. S. Jeon, P. Minnhagen, and M. Y. Choi, Phys. Rev. E 64, 056135 (2001).

[7] J. Viana Lopes, Y. G. Pogorelov, J. M. B. Lopes dos Santos, and R. Toral, Phys. Rev. E 70, 026112 (2004).

[8] D. Jeong, M. Y. Choi, and H. Park, Phys. Rev. E 71, 036103 (2005).

[9] V. Sood and S. Redner, Phys. Rev. Lett. 94, 178701 (2005).

[10] A. V. Goltsev, S. N. Dorogovtsev, and J. F. F. Mendes, Phys. Rev. E 67, 026123 (2003).

[11] S. N. Dorogovtsev, A. V. Goltsev, and J. F. F. Mendes, Eur. Phys. J. B 38, 177 (2004).

[12] F. Igl´oi and L. Turban, Phys. Rev. E 66, 036140 (2002).

[13] Q. Michard and J.-P. Bouchaud, Eur. Phys. J. B 47, 151 (2005).

[14] S.-W. Son, H. Jeong, and J. D. Noh, Eur. Phys. J. B 50, 431 (2006).

[15] R. Pastor-Satorras and A. Vespignani, Phys. Rev. Lett. 86, 3200 (2001).

[16] M. Catanzaro, M. Bogu˜n´a, and R. Pastor-Satorras, Phys. Rev. E 71, 056104 (2005).

[17] D.-H. Kim, G. J. Rodgers, B. Kahng, and D. Kim, Phys. Rev. E 71, 056115 (2005).

[18] J. M. Mooij and H. J. Kappen, e-print cond-mat/0408378.

[19] T. Schneider and E. Pytte, Phys. Rev. B 15, 1519 (1977).

sible for the nature of the phase transition.

## Acknowledgments

This work was supported by Korea Research Foundation Grants Nos. KRF-2004-041-C00139 (J.D.N.) and R14-2002-059-01000-0 (H.J.). The authors thank Professor Doochul Kim and Professor Hyunggyu Park for useful discussions.

[20] A. Aharony, Phys. Rev. B 18, 3318 (1978).

[21] J. Villain, Phys. Rev. Lett. 52, 1543 (1984).

[22] R. Bruinsma and G. Aeppli, Phys. Rev. Lett. 52, 1547 (1984).

[23] J. Z. Imbrie, Phys. Rev. Lett. 53, 1747 (1984).

[24] M. E. J. Newman and G. T. Barkema, Phys. Rev. E 53, 393 (1996).

[25] A. A. Middleton and D. S. Fisher, Phys. Rev. B 65, 134411 (2002).

[26] M. R. Swift, A. J. Bray, A. Maritan, M. Cieplak, and J. R. Banavar, Europhys. Lett. 38, 273 (1997).

[27] J.-C. Angl\`es d’Auriac and N. Sourlas, Europhys. Lett. 39, 473 (1997).

[28] M. M´ezard, G. Parisi, and M. A. Virasoro, Spin Glass Theory and Beyond (World Scientific, Singapore, 1987).

[29] M. E. J. Newman, Phys. Rev. Lett. 89, 208701 (2002).

[30] Generalization to an arbitrary p<sub>0</sub>(x) is straightforward.

[31] M. E. J. Newman, S. H. Strogatz, and D. J. Watts, Phys. Rev. E 64, 026118 (2001).

[32] R. Cohen, K. Erez, D. ben-Avraham, and S. Havlin, Phys. Rev. Lett. 85, 4626 (2000).

[33] K.-I. Goh, B. Kahng, and D. Kim, Phys. Rev. Lett. 87, 278701 (2001).

[34] J.-S. Lee, K.-I. Goh, B. Kahng, and D. Kim, Eur. Phys. J. B 49, 231 (2006).

[35] M. Alava, P. M. Duxbury, C. Moukarzel, and H. Rieger, in Phase Transitions and Critical Phenomena edited by C. Domb and J. L. Lebowitz (Academic, Cambridge, England, 2000) Vol. 18, pp. 141-317; A. Hartmann and H. Rieger, Optimization Algorithms in Physics (Wiley VCH, Berlin, 2002).

[36] K. Binder and D. W. Heerman, Monte Carlo Simulation in Statistical Physics, 2nd ed. (Springer-Verlag, Berlin, 1992).