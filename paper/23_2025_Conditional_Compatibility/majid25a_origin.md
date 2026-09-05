# On the Consistent Recovery of Joint Distributions from Conditionals

Mahbod Majid<sup>\*</sup> Rattana Pukdee<sup>\*</sup> Vishwajeet Agrawal<sup>\*</sup> Burak Varıcı Pradeep Ravikumar Carnegie Mellon University

## Abstract

Self-supervised learning methods that mask parts of the input data and train models to predict the missing components have led to significant advances in machine learning. These approaches learn conditional distributions p(x | x ) simultaneously, where x and x are subsets of the observed variables. In this paper, we examine the core problem of when all these conditional distributions are consistent with some joint distribution, and whether common models used in practice can learn consistent conditionals. We explore this problem in two settings. First, for the complementary conditioning sets where S ∪ T is the complete set of variables, we introduce the concept of path consistency, a necessary condition for a consistent joint. Second, we consider the case where we have access to p(x | x ) for all subsets S and T. In this case, we propose the concepts of autoregressive and swap consistency, which we show are necessary and suficient conditions for a consistent joint. For both settings, we analyze when these consistency conditions hold and show that standard discriminative models may fail to satisfy them. Finally, we corroborate via experiments that proposed consistency measures can be used as proxies for evaluating the consistency of conditionals p(x<sub>T</sub> | x<sub>S</sub>), and common parameterizations may find it hard to learn true conditionals.

## 1 INTRODUCTION

In recent years, self-supervised learning has emerged as a powerful paradigm in machine learning, significantly advancing fields such as natural language processing and computer vision. Models like BERT (Devlin et al., 2019) in NLP and Masked Autoencoders (He et al., 2022) in vision employ strategies where parts of the input data are masked or removed, and the model is trained to predict these missing components from the remaining observed data. Furthermore, large language models (LLMs) (Achiam et al., 2023; Jiang et al., 2023; Dubey et al., 2024) have demonstrated remarkable capabilities employing autoregressive strategies, where the model predicts the next word in a sequence given the preceding context. This autoregressive formulation efectively conditions on a subset of the input data to predict future tokens.

Formally, these self-supervised objectives efectively give us access to conditional distributions p(x<sub>T</sub> | x<sub>S</sub>) where x is a subset of variables (e.g., unmasked) and x<sub>T</sub> is another subset of the remaining variables (e.g., masked). If these conditionals are imperfectly learned, e.g., due to spurious features or general overfitting, they would fail an external consistency requirement: they need not be close to ground truth conditionals. One could say, they might nonetheless be learning something useful about the ground truth distributions: as Box has noted, all models are wrong, but some are useful (Box, 1976). The problem arises when we have not one but many conditional distribution models: then we would get models and predictions that lack internal consistency – even if they have some external validity, they can contradict one another. Such inconsistencies can arise even under stringent parametric assumptions, such as in conditional Poisson models, where the Poisson parameter (as a function of the conditioning variables) has to be negatively correlated with suficient statistics for these to be consistent with each other (Inouye et al., 2017). Naturally, when we have more flexible conditional distributions, the conditions under which we can get inconsistencies can get even more subtle (as we detail in the sequel).

In this paper, we thus address the following general question: given a set of conditional distributions, when are they consistent with some joint distribution? And if so, how can we reconstruct this joint distribution $p ( x )$ from these learned conditionals? Addressing these questions is crucial as extracting a consistent joint distribution allows for probabilistic reasoning, uncertainty quantification, and the generation of new data samples that faithfully represent the underlying data manifold.

We explore these questions in two settings. First, we consider complementary conditioning sets, where we only have access to $p ( x _ { T } | x _ { S } )$ where $T \cup S$ equals the complete set of variables. We introduce the concept of path consistency, a necessary condition for consistent recovery of the joint distribution. Path consistency involves reconstructing $p ( x )$ by navigating the paths in a graphical model, ensuring that the conditional probabilities are aligned along these paths. We investigate which parameterizations lead to conditionals that satisfy path consistency. Specifically, we show that common discriminative models may not satisfy path consistency if not parameterized properly, highlighting limitations in their ability to reconstruct a consistent joint distribution solely from conditional distributions. Notably, we show that logistic regression models satisfy path consistency if and only if formulated within the degree-2 exponential family distributions. This underlines the important role of the exponential family in recovering a consistent joint distribution which was previously studied for univariate conditional distributions (Yang et al., 2015).

Second, we extend our investigation to a more general setting where $T \cup S$ can be a subset of the complete set of variables. Here, we propose an autoregressive path consistency condition based on the observation that we can reconstruct a joint distribution with an autoregressive path, which we prove to be both suficient and necessary for consistency. Furthermore, we introduce the concept of swap consistency, which focuses on the interchangeability of variables within the conditionals that provide an equivalent but easier-toverify condition. However, satisfying these conditions can be challenging; we show that a composition of a linear function and a set-invariant context featurizer does not have enough representational power to ensure consistency (except for a very restricted class of distributions).

In our experiments, we find that both path and swap consistency have a strong correlation with autoregressive consistency, thus providing us with a practical metric to test for consistency without having access to all possible conditionals. Furthermore, we investigate the parameterization of conditionals via more complex neural networks, e.g., multi-layer perceptrons (MLPs). Interestingly, we do not observe a significant improvement over simple logistic parameterization. This finding exposes a significant gap in current modeling approaches, so we pose an open question: How can we parameterize models of conditional distributions consistently that enable us to model rich real-world distributions?

Related Work. Identifying joint distributions from conditionals has been extensively studied in statistics. For discrete conditionals $p ( x | y )$ and $p ( y | x )$ , compatibility conditions based on ratio matrices have been established (Arnold and Press, 1989; Arnold et al., 2004; Song et al., 2010). In probabilistic graphical models, the Hammersley-Cliford theorem (Hammersley and Cliford, 1971; Besag, 1974) shows that conditionals consistent with a Markov random field yield a consistent joint distribution. Yang et al. (2015) later extends this result to conditionals where they have shown that if the univariate conditionals are specified by an exponential family then there exists a unique joint distribution that is consistent with the conditionals and it is also specified by an exponential family (Theorem 2). Our work complements this by showing that logistic univariate conditionals are path consistent only when specified by an exponential family, though we later demonstrate that this may be insuficient for general conditioning settings (Theorem 4.9).

Prior work by Besag (1974); Tierney (1994) noted the possibility of recovering joint distributions by varying one variable at a time, similar to our observations in equations (3) and (4). Hobert and Casella (1998); Wang and Ip (2008); Chen (2010) established that when conditionals correspond to a consistent joint distribution, the recovered joint must be path independent, which aligns with our Proposition 3.3. We build on these results by providing the necessary and suficient conditions for path consistency (Theorem 3.4, Definition 3.2). We further provide an example of this condition for a general class of discriminative models (Theorem 3.5). While previous work focuses on univariate conditionals, we generalize our result to multivariate conditionals in the complementary conditional setting (Section 3.2) and the general conditional setting (Section 4) with a new notion of autoregressive and swap consistency (Definitions 4.3 and 4.5) where we derived the necessary and suficient conditions (Theorem 4.6).

Our work also applies to measuring the compatibility between autoencoders $p ( x | z )$ and $q ( z | x )$ , which represents a special case with two conditionals $f _ { x _ { S } | x _ { T } } , f _ { x _ { T } | x _ { s } }$ where $x _ { S } = x , x _ { T } = z$ . Our path consistency result implies condition iv) in the compatibility criterion of Liu et al. (2021) (Theorem 2.3). Our path consistency metric (Equation (25)) can efectively measure consistency levels in this context, with only two possible paths (x → z and z → x) simplifying the calculation.

## 2 PRELIMINARIES

Let $\mathcal { X } \subseteq \mathbb { R } ^ { d }$ be an instance space and let $P$ be a distribution over X with the probability density (or mass) function $p ( x )$ . For each $x \in \chi .$ , we write $\boldsymbol { x } = ( x _ { 1 } , \dots , x _ { d } )$ where $x _ { i }$ is the $i ^ { \mathrm { t h } }$ coordinate of x. We use uppercase letters $( \mathrm { e . g . , } \ X )$ to represent random variables and lowercase letters $( \mathrm { e . g . , } x )$ for their realizations. We also denote a set $\{ 1 , \ldots , d \}$ by $[ d ]$ For any set $S \subseteq [ d ]$ , we refer $x _ { S }$ to a tuple $( x _ { i } ) _ { i \in S }$

In self-supervised learning, a popular training objective is to mask part of the input and train a model to predict the missing component from the remaining. Formally, for each sample $x ,$ and some set $S \subseteq [ d ]$ 2 $T \subseteq [ d ] \setminus S$ , we are training a model to recover $x _ { T }$ from x<sub>S</sub>. This objective is equivalent to learning the conditional $p ( x _ { T } \mid x _ { S } )$ . We can think of this learning process as projecting the true conditional distribution onto some other parametric space of conditional distributions, such as those parameterized by deep neural networks, so that we learn estimates $f _ { T | S } ( x _ { T } , x _ { S } )$ of $p ( x _ { T } \mid x _ { S } )$ . For diferent pairs of $\{ S , T \}$ , we can learn $f _ { T | S }$ functions separately or can have shared components among them to enhance eficiency. With the true conditional $p ( x _ { T } \mid x _ { S } )$ , there always exists a joint distribution $p ( x )$ which is consistent with all of $p ( x _ { T } \mid x _ { S } )$ by definition. However, the existence of a joint distribution consistent with these estimates $f _ { T | S }$ is not guaranteed. This might depend in subtle ways (as we show in the sequel) on the parametric space and the learning algorithm used to learn these conditional distributions. Formally, we define a consistent joint distribution as follows:

Definition 2.1 (Consistent joint distribution). Let $\mathcal { A } ~ = ~ \{ ( T , S ) ~ | ~ S , T ~ \subseteq ~ [ d ] , S \cap T ~ = ~ \emptyset \}$ be a set of conditioning pairs. Conditional distributions $\{ q ( x _ { T } ; x _ { S } ) \} _ { ( T , S ) \in \mathcal { A } }$ correspond to a consistent joint distribution when there exists a joint distribution $q ^ { * }$ such that

$$
q ^ {*} (x _ {T} \mid x _ {S}) = q (x _ {T}; x _ {S}),\tag{1}
$$

for all $x \in \mathcal { X }$ and $( T , S ) \in A .$

We use the notation $q ( x _ { T } ; x _ { S } )$ to refer to a distribution of x<sub>T</sub> given $x _ { S }$ . Our goal is to examine the conditions under which $\{ f _ { T | S } ( x _ { T } , x _ { S } ) \} _ { ( T , S ) \in \mathcal { A } }$ corresponds to a consistent joint distribution and investigate how to recover that consistent joint distribution.

## 3 COMPLEMENTARY CONDITIONING SETS

We start with the setting of complementary conditioning sets where our set of conditioning sets A contains only pairs $( T , S )$ such that $T \cup S = [ d ]$ and |S| can be of any size. In particular, we first consider the setting when $| S | = d - 1$ , where we learn to predict only one variable from the rest, $\mathcal { A } _ { u } : = \{ ( i , [ d ] \setminus \{ i \} ) \mid i \in [ d ] \}$ We define $x _ { - i } ~ : = ~ x _ { [ d ] \backslash \{ i \} }$ and also write $f _ { i \mid - i }$ for $f _ { \{ i \} | [ d ] \backslash \{ i \} }$ . In this special case, previous work has shown that if the conditionals

$$
\mathcal {F} _ {u} := \left\{f _ {i | - i} (x _ {i}, x _ {- i}) \mid \forall i \in [ d ] \right\}\tag{2}
$$

correspond to a univariate conditional exponential family, then there exists a consistent joint if and only if the univariate conditional distributions have a specific form and share specific sub-functions with each other (Yang et al., 2015). We aim to generalize this result to arbitrary conditional distributions. Although this turns out to be dificult to characterize at such a high level of generality, we are nonetheless able to identify conditions for a slightly more relaxed notion, which we term path consistency.

Before defining this notion, we start by providing a strategy to recover a joint distribution from conditionals and investigate a general necessary condition for the functions $\mathcal { F } _ { u }$ to be consistent. The proofs of all the results in this section are given in Appendix A.

Our key observation is that given conditional distributions $q ( x _ { i } \mid x _ { - i } )$ for all $i \in [ d ]$ , we can always recover the joint distribution $q ( x )$ up to a constant factor via a product of the conditional distributions. For example, if $d = 2$ , then for any $x _ { 1 } , x _ { 2 }$ and ${ \bar { x } } _ { 1 } , { \bar { x } } _ { 2 }$ , we observe that

$$
\frac {q \left(x _ {1} , x _ {2}\right)}{q \left(\bar {x} _ {1} , x _ {2}\right)} = \frac {q \left(x _ {1} \mid x _ {2}\right)}{q \left(\bar {x} _ {1} \mid x _ {2}\right)}, \text {   and   } \frac {q \left(\bar {x} _ {1} , x _ {2}\right)}{q \left(\bar {x} _ {1} , \bar {x} _ {2}\right)} = \frac {q \left(x _ {2} \mid \bar {x} _ {1}\right)}{q \left(\bar {x} _ {2} \mid \bar {x} _ {1}\right)}.
$$

Multiplying these two equations, we get

(3)

$$
\frac {q (x _ {1} , x _ {2})}{q (\bar {x} _ {1} , \bar {x} _ {2})} = \frac {q (x _ {1} \mid x _ {2})}{q (\bar {x} _ {1} \mid x _ {2})} \cdot \frac {q (x _ {2} \mid \bar {x} _ {1})}{q (\bar {x} _ {2} \mid \bar {x} _ {1})}.\tag{4}
$$

Since this holds for any $x _ { 1 } , x _ { 2 } , \bar { x } _ { 1 } , \bar { x } _ { 2 }$ , by fixing ${ \bar { x } } _ { 1 } , { \bar { x } } _ { 2 }$ 2 we can recover the joint distribution $q ( x _ { 1 } , x _ { 2 } )$ up to a constant factor. The strategy here is to go from $( x _ { 1 } , x _ { 2 } )$ to $( \bar { x } _ { 1 } , \bar { x } _ { 2 } )$ by changing one variable at a time. This allows us to write the ratio of the joint distribution as a product of conditional distributions. This leads to a natural approach to recover a joint distribution (up to a constant) from the given $\mathcal { F } _ { u }$

Definition 3.1 (Path-Recovered Joint Distribution). For a set of functions $\mathcal { F } _ { u }$ , a constant $\bar { \boldsymbol { x } } = ( \bar { x } _ { 1 } , \dots , \bar { x } _ { d } )$ and a permutation function $\sigma : [ d ]  [ d ]$ (which represents a path from x to x¯ by changing one variable at a time), the corresponding path-recovered joint distribution is given by

$$
h _ {\sigma , \bar {x}} (x; \{f _ {i | - i} \}) = \prod_ {i = 1} ^ {d} \frac {f _ {\sigma (i) | - \sigma (i)} (x _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime})}{f _ {\sigma (i) | - \sigma (i)} (\bar {x} _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime})},\tag{5}
$$

where $x _ { - i , \sigma } ^ { \prime } = \{ x _ { \sigma ( s ) } | s > i \} \cup \{ \bar { x } _ { \sigma ( s ) } | s < i \}$

![](images/0973d86c0a4492df8abc3a51755e46a1c7da8f652a9e6ad2fc16cfe7268640f6.jpg)  
Figure 1: An illustration of joint distribution recovery with path when $d = 3$ . The colored arrows represent diferent paths from $( x _ { 1 } , x _ { 2 } , x _ { 3 } )$ to $\left( { \bar { x } } _ { 1 } , { \bar { x } } _ { 2 } , { \bar { x } } _ { 3 } \right)$ by changing one variable at a time (left) or when we allow changing multiple variables at a time (right). Each path corresponds to a path-recovered joint distribution (Equation (5)). The path consistency (Definition 3.2) ensures that the recovered joint distribution is the same regardless of the path.

We illustrate the path recovery in Figure 1. Since our main goal is to recover a joint distribution that is independent of any permutation $\sigma ,$ it is desirable if the path-recovered joint $h _ { \sigma , \bar { x } }$ is also independent of permutation σ. We formally define this as a path consistency condition.

Definition 3.2 (Path Consistency). Functions $\mathcal { F } _ { u } =$ $\{ f _ { i | - i } ( x _ { i } , x _ { - i } ) \mid i \in [ d ] \}$ are path consistent if for any $\bar { x } = ( \bar { x } _ { 1 } , \dots , \bar { x } _ { d } )$ and any permutation functions $\sigma , \sigma ^ { \prime }$ $[ d ]  [ d ]$ , we have

$$
h _ {\sigma , \bar {x}} (x; \mathcal {F} _ {u}) = h _ {\sigma^ {\prime}, \bar {x}} (x; \mathcal {F} _ {u}).\tag{6}
$$

In fact, we can show that the path consistency condition is a necessary condition for $\mathcal { F } _ { u }$ to correspond to a consistent joint distribution. Furthermore, if there exists such a consistent joint distribution, path recovery (Equation (5)) will lead to the correct joint distribution (which is also unique), making this a principled approach to recover the joint distribution.

Proposition 3.3 (Correctness of path recovery and Necessity of Path Consistency). If a set of functions $\mathcal { F } _ { u }$ correspond to a consistent joint distribution q, then they are also path consistent, so that for any permutation $\sigma ,$ the path-recovered joint distribution satisfies

$$
h _ {\sigma , \bar {x}} (x; \mathcal {F} _ {u}) = \frac {q (x)}{q (\bar {x})}.\tag{7}
$$

Consequently, path consistency is a necessary condition for $\mathcal { F } _ { u }$ to correspond to a consistent joint distribution.

Moving forward, we will focus on the path consistency condition. We choose to emphasize this condition because it is a desirable property to have as discussed earlier and it is also a necessary condition for a consistent joint. Moreover, path consistency is easier to verify in practice than the consistency condition itself since it only requires checking every permutation σ (of which there are d! permutations), while verifying consistency involves exploring the space of all possible distributions in X. Regardless, both search spaces grow substantially as dimension d increases. Next, we provide a necessary and suficient condition for any $f _ { i \mid - i }$ to be path consistent, which provides insight into how one can design a parameterization of conditionals that are always path consistent.

Theorem 3.4 (Necessary and Suficient Condition for Path Consistency). Functions $f _ { i | - i } ( x _ { i } , x _ { - i } )$ for $i \in [ d ]$ are path consistent if and only if there exist functions $h ( x )$ and $q _ { i } ( x _ { - i } )$ for $i \in [ d ]$ such that

$$
f _ {i | - i} (x _ {i}, x _ {- i}) = h (x) q _ {i} (x _ {- i}).\tag{8}
$$

Theorem 3.4 implies that there must be a shared structure h among all $f _ { i \mid - i }$ for the path consistency to hold. In the next section, we investigate the discrete classification setting, and show that if we learn $f _ { i \mid - i }$ separately for each i with discriminative models, then $f _ { i \mid - i }$ may not be consistent.

## 3.1 Discriminative Models May Not be Path Consistent

Here, we investigate the path consistency of discriminative models for the discrete classification setting where each $x _ { i } \in \{ 1 , \ldots , K \}$ for all $i \in [ d ]$ . We then consider general discriminative models of the form:

$$
f _ {i | - i} (x _ {i}, x _ {- i}) = \frac {\exp \left(W _ {x _ {i} , i} ^ {\top} \phi_ {i} (x _ {- i})\right)}{\sum_ {l = 1} ^ {k} \exp \left(W _ {l , i} ^ {\top} \phi_ {i} (x _ {- i})\right)},\tag{9}
$$

where $\phi _ { i } ( x _ { - i } ) \in \mathbb { R } ^ { m }$ is a feature map and $W _ { l , i } \in \mathbb { R } ^ { m }$ are the softmax weight vectors for the l-th possible value of $x _ { r }$ . In deep neural models, $\phi _ { i } ( x _ { - i } )$ is the presoftmax layer activations, and in logistic regression, $\phi _ { i } ( x _ { - i } ) = x _ { - i }$ . In the next result, we show that path consistency requires that the neural features $\phi _ { i }$ and $\phi _ { j }$ of diferent $f _ { i \mid - i }$ and $f _ { j \vert - j }$ have to follow specific constraints that also involve their softmax weights.

Theorem 3.5. Let $f _ { i | - i } ( x _ { i } , x _ { - i } )$ be parameterized as in Equation (9) for $i \ \stackrel { . } { \in } \ [ d ] . \quad I f \ f _ { i | - i }$ are path consistent, then for any $i , j \in \{ 1 , \ldots , d \}$ and for any possible values $x _ { i } , x _ { i } ^ { \prime } , x _ { j } , x _ { j } ^ { \prime } \in [ K ]$ , we must have

$$
\begin{array}{l} (W _ {x _ {i}, i} - W _ {x _ {i} ^ {\prime}, i}) ^ {\top} \big (\phi_ {i} (x _ {j}, x _ {- \{i, j \}}) - \phi_ {i} (x _ {j} ^ {\prime}, x _ {- \{i, j \}}) \big) \\ = (W _ {x _ {j}, j} - W _ {x _ {j} ^ {\prime}, j}) ^ {\top} \big (\phi_ {j} (x _ {i}, x _ {- \{i, j \}}) - \phi_ {j} (x _ {i} ^ {\prime}, x _ {- \{i, j \}}) \big). \end{array}\tag{10}
$$

This relation is rather specific and if we learn $f _ { i \mid - i }$ and $f _ { j \vert - j }$ independently, it is unlikely that this condition will hold. To see this more clearly, we consider the case of logistic regression where $\phi _ { i } ( x _ { - i } ) = x _ { - i }$ then

Theorem 3.5 implies that the parameterization has to belong to exponential family distribution,

$$
f _ {i | - i} (x _ {i}, x _ {- i}) \propto \exp \left(\sum_ {j \neq i} A _ {i, j} x _ {j} x _ {i} + B _ {i, j} x _ {j}\right),\tag{11}
$$

with $A _ { i , j } = A _ { j , i }$ . We provide examples of models that satisfy Theorem 3.4, Theorem 3.5 in Appendix D. It is an interesting open question whether we can design neural architectures so that these constraints are automatically satisfied, similar to how CNNs architecturally encode translation invariance constraints.

## 3.2 Complementary Conditioning Sets with Arbitrary Size

Next, we consider a more general setting when |S| may be smaller than $n - 1$ . Remarkably, our proposed idea of recovering the joint via paths is still applicable in this case. The key diference is that, instead of moving from x to ¯x with one variable at a time, we may change more than one variable at a time. We only need to ensure that we can change all x to $\bar { x } _ { j }$ . To do this, we first define a complete tuple.

Definition 3.6 (Complete tuple). Let $\mathcal { A } = \{ ( T , S ) ~ \vert$ $T \cup S = [ d ] , T \cap S = \emptyset \}$ be a set of complementary conditioning set pairs. A tuple $\mathcal { T } = ( T _ { 1 } , \dots , T _ { k } )$ is a complete tuple of A $i f \mathsf { U } _ { i = 1 } ^ { k } T _ { i } = [ d ]$ and $( T _ { i } , [ d ] \backslash T _ { i } ) \in$ A for all $i \in [ k ]$

If ${ \mathcal T } = ( T _ { 1 } , \ldots , T _ { k } )$ is a complete tuple of A then for any permutation function $\sigma : [ k ]  [ k ] , \mathcal { T } _ { \sigma } =$ $( T _ { \sigma ( 1 ) } , \dots , T _ { \sigma ( k ) } )$ is also a complete tuple of A. We can use any complete tuple of A to recover a joint distribution with a path along that tuple, and extend our results to this general setting. To this end, we define the general path consistency as follows.

Definition 3.7 (General Path Consistency). Let $A =$ $\{ ( T , S ) \mid T \cup \dot { S } \ = \ [ d ] , T \cap S \ = \ \varnothing \}$ be a set of complementary conditioning set pairs. For a set of functions $\mathcal { F } = \{ f _ { T | S } ( x _ { T } , x _ { S } ) ~ | ~ ( T , S ) \in \mathcal { A } \}$ , a constant $\bar { \boldsymbol { x } } ~ = ~ \left( \bar { x } _ { 1 } , \ldots , \bar { x } _ { d } \right)$ , and a complete tuple of A, ${ \mathcal T } \ = \ ( T _ { 1 } , \ldots , T _ { k } )$ , the corresponding path-recovered joint distribution is given by

$$
h _ {\bar {x}, \mathcal {T}} (x; \mathcal {F}) = \prod_ {i = 1} ^ {k} \frac {f _ {T _ {i} | S _ {i}} \left(x _ {T _ {i}} ^ {\prime} , x _ {S _ {i}} ^ {\prime}\right)}{f _ {T _ {i} | S _ {i}} \left(\bar {x} _ {T _ {i}} , x _ {S _ {i}} ^ {\prime}\right)},\tag{12}
$$

where for $A \in \{ S _ { i } , T _ { i } \} , x _ { A _ { i } } ^ { \prime } = \{ \bar { x } _ { j } \mid j \in A _ { i } \cap U _ { i } \} \cup \{ x _ { j } \mid $ $j \in A _ { i } \setminus U _ { i } \}$ and $\begin{array} { r } { U _ { i } = \bigcup _ { s = 1 } ^ { i - 1 } T _ { s } } \end{array}$ is the union of all variables updated in previous steps. Furthermore, we say that F is path consistent if for any complete tuples $\mathcal { T } _ { 1 } , \mathcal { T } _ { 2 }$ of A, we have

$$
h _ {\bar {x}, \mathcal {T} _ {1}} (x; \mathcal {F}) = h _ {\bar {x}, \mathcal {T} _ {2}} (x; \mathcal {F}).\tag{13}
$$

Similarly to Proposition 3.3, we can show that general path consistency is a necessary condition for consistency, i.e., if $\mathcal { F }$ corresponds to a consistent joint distribution q, the path recovered distribution satisfies

$$
h _ {\bar {x}, \mathcal {T}} (x; \mathcal {F}) = \frac {q (x)}{q (\bar {x})} , \quad \forall x, \bar {x} \in \mathcal {X}.\tag{14}
$$

Furthermore, Theorem 3.4 can be generalized in this case to show that $\mathcal { F }$ is path consistent if and only if there exists $h ( x )$ and $q _ { S } ( x _ { S } )$ for any S and $T = [ d ] \backslash S ,$

$$
f _ {T | S} (x _ {T}, x _ {S}) = h (x) q _ {S} (x _ {S}).\tag{15}
$$

To summarize, we have extensively explored the path consistency condition, which we have shown to be a necessary condition for the existence of a consistent joint distribution. We also provide a necessary and sufficient condition for path consistency, further demonstrating that when each conditional $f _ { i \mid - i }$ is learned separately, this condition may not hold. Generalizing our path consistency results further – bringing them closer to achieving full consistency of conditionals in the setting of complementary conditioning sets – remains an open question for future research.

## 4 GENERAL CONDITIONING SETS

In this section, we extend our analysis to the setting where the conditioning pairs in A include subsets $( T , S )$ such that $T \cup S \subseteq [ d ]$ . First, we consider the case where the set of conditioning pairs contains all possible pairs in the form $( \{ i \} , S )$ for some set S. We denote this as

$$
\mathcal {A} _ {p} := \{(\{i \}, S) \mid \forall i \in [ d ], \forall S \subseteq [ d ] \setminus \{i \} \}.\tag{16}
$$

We also let $\mathcal { F } _ { p } : = \{ f _ { T | S } ( x _ { T } , x _ { S } ) ~ | ~ \forall ( T , S ) \in \mathcal { A } _ { p } \}$ . Note that $\{ ( i , - i ) \ \bar { | } \ i \in [ d ] \} \ \subseteq { \mathcal { A } } _ { p } .$ Hence, the necessary conditions for the existence of a consistent joint distribution discussed in Section 3 continue to hold in this setting. The following proposition clarifies why we are focusing on this set $A _ { p }$ (all proofs for this section are given in Appendix B).

Proposition 4.1. For any conditioning set A such that $\mathcal { A } _ { p } \subseteq \mathcal { A } _ { \mathbb { Z } }$ , the conditionals $\mathcal { F } = \{ f _ { T | S } ( x _ { T } , x _ { S } ) \ |$ $( T , S ) \ { \in } \ A \}$ are consistent provided the following two conditions hold:

(a) The conditionals in $\mathcal { F } _ { p }$ are consistent with a unique joint distribution q.

(b) The conditionals in ${ \mathcal F } _ { A \backslash A _ { p } } ~ = ~ \{ f _ { T | S } ( x _ { T } , x _ { S } ) ~ |$ $( T , S ) \in \mathcal { A } \setminus \mathcal { A } _ { p } \}$ are consistent with q. This can be verified using only ${ \mathcal { F } } _ { p }$

Our key observation is that assuming the first condition holds, the second condition can be verified simply as follows. When ${ \mathcal { F } } _ { p }$ corresponds to a consistent joint distribution q, this, in turn, can be used to recover the marginals $q ( x _ { S } )$ for any $S \subseteq [ d ]$ . This also implies that we can recover the conditionals $q ( x _ { T } \mid x _ { S } ) =$ $q ( x _ { S \cup T } ) / q ( x _ { S } )$ for any $( S , T ) \in \mathcal { A } \backslash \mathcal { A } _ { p }$ . Given these, we can simply check whether $f _ { T | S } ( x _ { T } , x _ { S } ) = q ( x _ { T }$ $x _ { S } )$ . Given this proposition, in the sequel, we focus on $A _ { p }$ and investigate the conditions under which $\mathcal { F } _ { p }$ corresponds to a consistent joint distribution.

Our next key observation is that with access to conditionals of the form $q ( x _ { i } \mid x _ { S } )$ , we can utilize an autoregressive model to recover the joint distribution. Specifically, if we have access to the sequence of conditionals $q ( x _ { 1 } ) , q ( x _ { 2 } \mid x _ { 1 } ) , \ldots , q ( x _ { d } \mid x _ { 1 } , \ldots , x _ { d - 1 } )$ , we can reconstruct the joint distribution by:

$$
q (x) = q (x _ {1}) \prod_ {i = 2} ^ {d} q (x _ {i} \mid x _ {<   i}),\tag{17}
$$

where $x _ { < i } = ( x _ { 1 } , x _ { 2 } , \dotsc , x _ { i - 1 } )$ . This leads to another approach to recover a joint distribution.

Definition 4.2 (Joint Distribution Recovery with $\mathrm { A u - }$ toregressive Model). For a set of functions ${ \mathcal { F } } _ { p }$ and a permutation function $\sigma : [ d ]  [ d ]$ , the joint distribution recovered via an autoregressive model with respect to $\sigma$ is given by

$$
g _ {\sigma} (x; \mathcal {F} _ {p}) = \prod_ {i = 1} ^ {d} f _ {\sigma (i) | \sigma (<   i)} \bigl (x _ {\sigma (i)}, x _ {\sigma (<   i)} \bigr),\tag{18}
$$

where $f _ { \sigma ( i ) | \sigma ( < i ) } = f _ { \{ \sigma ( i ) \} | \{ \sigma ( 1 ) , \dots , \sigma ( i - 1 ) \} }$ and $x _ { \sigma ( < i ) } =$ $( x _ { \sigma ( 1 ) } , x _ { \sigma ( 2 ) } , \ldots , x _ { \sigma ( i - 1 ) } )$

Since we are recovering a joint distribution that is independent of a permutation $\sigma ,$ it would also be desirable if $g _ { \sigma } ( x ; \mathcal { F } _ { p } )$ is independent of any permutation σ. We define a notion of path consistency for the autoregressive joint distribution recovery.

Definition 4.3 (Autoregressive Path Consistency). A set of functions ${ \mathcal { F } } _ { p }$ is said to be autoregressive path consistent if for any two permutations σ and $\sigma ^ { \prime } ,$ the autoregressive recovered joint distributions are equal:

$$
g _ {\sigma} (x; \mathcal {F} _ {p}) = g _ {\sigma^ {\prime}} (x; \mathcal {F} _ {p}).\tag{19}
$$

As with the path consistency notion specified in Definition 3.2, the autoregressive consistency defined above is also a necessary condition for consistency. But, perhaps surprisingly, it is also a suficient condition for consistency.

Theorem 4.4. A set of functions $\mathcal { F } _ { p }$ is consistent if and only if it is autoregressive path consistent. In particular, when $\mathcal { F } _ { p }$ is consistent, the joint distribution is given by $q ( \boldsymbol { x } ) = g _ { \sigma } ( \boldsymbol { x } ; \mathcal { F } _ { p } )$ for any permutation $\sigma .$

This theorem implies that autoregressive path consistency enables a practical algorithm for testing consistency: We can check whether the joint distributions recovered from diferent permutations are equivalent. Specifically, we can compute the joint distributions $g _ { \sigma }$ corresponding to all permutations σ and verify their equality. However, can we provide a simpler condition that is easier to check? Toward this goal, we introduce the concept of swap consistency.

Definition 4.5 (Swap Consistency). A set of functions $\mathcal { F } = \{ f _ { i | S } ( x _ { i } , x _ { S } ) ~ | ~ ( i , S ) \in \mathcal { A } \}$ for some set $\mathcal { A } \subset [ d ] \times 2 ^ { [ d ] }$ is said to be swap consistent $i f$

$$
f _ {i | S \cup \{j \}} f _ {j | S} = f _ {j | S \cup \{i \}} f _ {i | S}\tag{20}
$$

for all $\{ i , j , S \}$ such that $( i , S ) , ( j , S ) , ( i , S \cup \{ j \} ) , ( j , S \cup$ $\{ i \} \in { \mathcal { A } }$

If $\mathcal { F }$ is consistent with a joint $p ,$ then LHS and RHS of (20) represent two ways of factorizing $p ( x _ { i } , x _ { j } | x _ { S } )$ as $p ( x _ { i } , x _ { j } | x _ { S } ) = p ( x _ { i } | x _ { S \cup \{ j \} } ) p ( x _ { j } | x _ { S } ) =$ $p ( x _ { j } | x _ { S \cup \{ i \} } ) p ( x _ { i } | x _ { S } )$ . Hence, swap consistency can be seen as a necessary condition for the consistency of any ${ \mathcal F } .$ . Furthermore, when $\mathcal { F } = \mathcal { F } _ { p }$ , it becomes equivalent to autoregressive consistency since any permutation $\sigma$ is equivalent to a sequence of permutations, each difering by a swap of consecutive terms. Consequently, the swap consistency also becomes suficient for consistency.

Theorem 4.6. If the set of conditionals ${ \mathcal { F } } =$ $\{ f _ { i | S } ( x _ { i } , x _ { S } ) | ( i , S ) \in A \}$ is consistent with some $j o i n t ,$ then $\mathcal { F }$ is swap consistent. Furthermore, when ${ \mathcal { F } } =$ ${ \mathcal { F } } _ { p }$ , that is, $\mathcal { F }$ includes all conditionals, swap consistency also becomes suficient for consistency.

As noted above, swap consistency is a necessary condition for consistency of arbitrary sets ${ \mathcal F } ,$ and hence can be used as a direct necessary if not suficient check for consistency of these as well.

## 4.1 On Parameterization of Conditionals

So far, we have investigated the question of when any given set of conditionals is consistent. Next, we consider this question in the discrete setting where each variable $x _ { j } \in \mathcal { X } = \{ 1 , . . . K \}$ for a discrete set of size $K$ . Our key observation is that conditional distributions could be viewed as set functions over a particular class of sets. Specifically, $f _ { i | S } ( x _ { i } , x _ { S } )$ takes as argument the tuple $( x , i , S )$ , which could be mapped to the following set:

$$
C (x, i, S) = \{(i, j, x _ {j}) \mid j \in S \} \cup \{(i, j) \mid j \not \in S \}\tag{21}
$$

Next, we define the class of such sets $\begin{array} { r l } { \mathcal { C } } & { { } = } \end{array}$ $\cup _ { x \in \mathcal { X } , i , j \in [ d ] } C ( x , i , S ) \subseteq 2 ^ { [ d ] \times [ d ] \times ( \mathcal { X } + 1 ) }$

Proposition 4.7. The set of functions $\{ f _ { i | S } ( x _ { i } , x _ { S } )$ $S \subseteq [ d ] , i \in [ d ] , i \not \in S \}$ for a discrete set X with $| { \mathcal { X } } | =$ K can be equivalently written as a set function $\rho : { \mathcal { C } } $ $\mathbb { R } ^ { K }$ where:

$$
\rho (C (x, i, S)) _ {v} = f _ {i | S} (x _ {i} = v, x _ {S}).
$$

Since $\rho$ is a function acting over a set, we can use the result of Zaheer et al. (2017, Theorem 2) which showed that any $f : { \mathcal { C } } \to \mathbb { R }$ with domain as a class of sets can be decomposed as $\begin{array} { r } { f ( C ) = \rho ( \sum _ { c \in C } \phi ( c ) ) } \end{array}$ , for suitable transformations $\phi$ and $\rho .$ This can be readily extended to functions mapping $\dot { \mathcal { C } } \mapsto \mathbb { R } ^ { K }$ . Using an embedding to represent each element $c \in \mathcal { X } \times [ d ] \times [ d ]$ via $\boldsymbol { \phi } ( \boldsymbol { c } ) \in \bar { \mathbb { R } } ^ { D }$ ， we get the following:

Proposition 4.8. For any set of conditionals $\{ f _ { i | S } ( x _ { i } , x _ { S } ) ~ | ~ S \subset [ d ] , i \in [ d ] , i \not \in S \}$ there exists some $g : \mathbb { R } ^ { D } \to \mathbb { R } _ { + } ^ { K }$ and $w _ { i , j , k } , w _ { i , j } \in \mathbb { R } ^ { D }$ for $i , j \in [ d ]$ $k \in \mathcal { X }$ such that

$$
f _ {i | S} (x _ {i} = v, x _ {S}) = g (\psi_ {i} (x _ {S})) _ {v},\tag{22}
$$

$$
w h e r e \psi_ {i} (x _ {S}) = \sum_ {j \in S} w _ {i, j, x _ {j}} + \sum_ {j \not \in S} w _ {i, j}.
$$

Any set of conditionals, whether consistent or not, can be parameterized as described in Proposition 4.8. We aim to characterize the conditions on g under which the resulting conditionals are consistent, or equivalently the set of joint distributions induced by such a parameterized family of $g .$ We show that when $g$ is a logistic parameterization, i.e., a linear layer followed by a sigmoid, it results in a degenerate bag-of-words distribution.

Theorem 4.9. Let $\begin{array} { r } { g ( z ) _ { v } \ = \ \frac { \exp ( w _ { v } ^ { \top } z ) } { \sum _ { k = 1 } ^ { 2 } \exp ( w _ { k } ^ { \top } z ) } } \end{array}$ for some parameters $w _ { k } \in \mathbb { R } ^ { D }$ for each $k \in \{ 1 , 2 \}$ . The set of conditionals $\{ f _ { i | S } ( x _ { i } , x _ { S } ) ~ | ~ S \subset [ d ] , i \in [ d ] , i \not \in { \cal S } \}$ are consistent if and only $i f p ( x )$ can be factorized as

$$
p (x) = \prod_ {\{v \} \in V} p (x _ {v}) \prod_ {\{u, v \} \in E} p (x _ {u}, x _ {v}) \prod_ {C \in \mathcal {C}} p (x _ {C}),\tag{23}
$$

where $V , E , { \mathcal { C } }$ are partitions of the index set [d] into subsets of size 1, 2 and $\geqslant 3$ , respectively, and $p ( x _ { C } )$ is a degenerate distribution that only depends on the count of the words: p(x) ∝ exp(f(sum(x, 1), sum(x, 2)) for some function $f : \mathbb { Z } ^ { 2 } \to \mathbb { R }$ and $s u m ( x , k ) \ =$ $\textstyle \sum _ { i = 1 } ^ { d } \mathbb { I } ( x _ { i } = k )$

Theorem 4.9 implies that the probability distribution that can be consistently parameterized with a logistic function g is very limited where the joint distribution must decompose into isolated components: either independent variables, pairwise interactions, or larger clusters that depend only on aggregate counts of categories rather than specific configurations. We expect to obtain richer distributions as we make g more complex. We pose characterizing joint distributions entailed by richer classes of g (e.g., MLPs, transformers, RNNs) as an open question for future research.

## 5 EXPERIMENTS

The primary goal of our experimental study is to eval uate the performance and consistency of conditional distributions modeled via neural network parameterizations, and test the consistency measures we proposed. Specifically, we aim to

1. Explore whether a deep neural network such as a multi-layer perceptron (MLP) can be used to model g given in Proposition 4.8.

2. Investigate whether path consistency (Definition 3.1) and swap consistency (Definition 4.5) can serve as efective proxies for assessing the consistency of a model.

Data generating process. We follow a similar data generating process to Jiang et al. (2024) (which also learn conditional distributions) and focus on binary variables $\mathcal { X } = \{ 0 , 1 \} ^ { d }$ . To create a controlled environment where the true conditional distributions are known, we construct a joint distribution $p ( x )$ using Bayesian networks. Specifically, we generate three DAGs with $d \in \{ 1 0 , 2 5 , 5 0 \}$ variables and 32, 84, 116 edges, respectively. For each DAG, the entries of the conditional probability table, i.e., $p ( X _ { i } \mid X _ { \mathrm { p a } ( i ) } ) ^ { \prime }$ s where $\mathrm { p a } ( i )$ denotes the parents of node i, are sampled from the uniform distribution $U ( 0 , 1 )$ for each parent configuration.

Learning the conditionals. Since our goal is to learn conditional distributions $p ( x _ { i } | x _ { S } )$ for varying i, $S ,$ the input to the model is a tuple $( i , S , x _ { S } )$ and output is a distribution over $x _ { i } = \{ 0 , 1 \}$ . As customary to the related literature $( \mathrm { e . g . }$ , masked autoencoders), we sample tuples $( x , i , S )$ as follows:

1. Sample an x from the true joint $p .$

2. Sample the size of a mask m from a uniform distribution over $[ d ]$

3. Sample a set $S ^ { \prime }$ with size $| S ^ { \prime } | = m$ with a uniform probability, and sample $i \in [ d ] \backslash S ^ { \prime }$ with a uniform probability.

This process specifies a tuple $( x , i , S )$ which is drawn from some distribution denoted by D. Then, our objective is given by

$$
\min _ {\theta} \mathbb {E} _ {(x, i, S) \sim \mathcal {D}} [ - \log f _ {i | S} (x _ {i} \mid x _ {S}; \theta) ].\tag{24}
$$

To evaluate the goodness of fit of the learned conditionals, we compare the total variation (TV) distance

Table 1: $d _ { \mathrm { T V } }$ between the learned model and the true conditionals when g is a 3 layer MLP with hidden size 64. $\Delta$ represents the percent reduction in $d _ { \mathrm { T V } }$ as the embedding dimension D increases from 2 to 512.

<table><tr><td>d/D</td><td>2</td><td>8</td><td>32</td><td>128</td><td>512</td><td> $\Delta$ </td></tr><tr><td>10</td><td>0.079</td><td>0.068</td><td>0.062</td><td>0.062</td><td>0.059</td><td>25%</td></tr><tr><td>25</td><td>0.121</td><td>0.110</td><td>0.107</td><td>0.104</td><td>0.100</td><td>17%</td></tr><tr><td>50</td><td>0.111</td><td>0.102</td><td>0.098</td><td>0.098</td><td>0.097</td><td>13%</td></tr></table>

Table 2: $d _ { \mathrm { T V } }$ between the learned model and the true conditionals when $g$ is a L-layer MLP with hidden size 128 $( L = 0$ indicates $g$ is a just a sigmoid). $\Delta$ represents the percent reduction in d<sub>TV</sub> as the number of hidden layers increase from 0 to 8.

<table><tr><td>d/L</td><td>0</td><td>3</td><td>8</td><td> $\Delta$ </td></tr><tr><td>10</td><td>0.089</td><td>0.052</td><td>0.049</td><td>47%</td></tr><tr><td>25</td><td>0.129</td><td>0.097</td><td>0.098</td><td>17%</td></tr><tr><td>50</td><td>0.122</td><td>0.089</td><td>0.089</td><td>31%</td></tr></table>

between the model and true conditional distributions,

$$
d _ {\mathrm{TV}} (p, f _ {\theta}) = \mathbb {E} _ {(x, i, S) \sim \mathcal {D}} \Big [ \big | f _ {i | S} (x _ {i} | x _ {S}; \theta) - p (x _ {i} | x _ {S}) \big | \Big ].
$$

Model & training details. We parameterize $f _ { i | S }$ following Proposition 4.8, that is, the weights $w _ { i , j , }$ <sub>,k</sub>, $w _ { i , j }$ for $i \in [ d ] , j \in [ d ] , k \in [ 2 ]$ . We parameterize g with an MLP with l hidden layers, ReLU activation, skip connection, and batch normalization in each layer. We train each model for 20000 steps with a batch size of 256, and use Adam optimizer with a learning rate of 0.01 for the first 2000 steps and 0.001 for the next 18000 steps.

MLPs fail to learn the true conditionals. We present the total variation (TV) distance between the learned model and the true conditionals. To determine whether g parameterized through an MLP can learn the true conditionals, we varied two key factors: the embedding dimension D (Table 1) and the number of hidden layers L (Table 2). We found that as the embedding dimension D increases from 2 to 512, we observe only slight improvements in TV distance, which diminish as the number of variables d increases. In addition, we observe a similar trend as we increase

Table 3: Pearson correlation coeficient of $\mathcal { E } _ { P C }$ and $\mathcal { E } _ { S C }$ with $\mathcal { E } _ { A C }$ when g is a sigmoid $( L = 0 )$ or an MLP with 1 hidden layer.

<table><tr><td>d</td><td>10</td><td>25</td><td>50</td><td>10</td><td>25</td><td>50</td></tr><tr><td>L</td><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td><td>1</td></tr><tr><td>Swap/AR</td><td>0.97</td><td>0.99</td><td>0.99</td><td>0.97</td><td>0.96</td><td>0.98</td></tr><tr><td>Path/AR</td><td>0.89</td><td>0.95</td><td>0.92</td><td>0.56</td><td>0.89</td><td>0.97</td></tr></table>

Table 4: $d _ { \mathrm { T V } }$ between the learned model and the true conditionals when $f$ is parameterized with a transformer where L denote the number of layers and $d _ { \mathrm { e m b } } = d _ { \mathrm { m o d e l } } = 1 2 8 , d _ { \mathrm { h e a d } } = 4$

<table><tr><td>d/L</td><td>1</td><td>4</td><td>9</td></tr><tr><td>10</td><td>0.121</td><td>0.112</td><td>0.127</td></tr><tr><td>25</td><td>0.173</td><td>0.178</td><td>0.176</td></tr><tr><td>50</td><td>0.189</td><td>0.190</td><td>0.179</td></tr></table>

![](images/a5d7fa3a8fc3fe5a0ea7fba474e2d5690ce0e1a2f5bddaea7cdcc8ab8bd8f40d.jpg)  
Figure 2: Measures of Path and Swap Consistency $( \mathcal { E } _ { \mathrm { P C } } , \mathcal { E } _ { \mathrm { S C } } )$ show high correlation with a measure of Autoregressive Consistency $( \mathcal { E } _ { \mathrm { A C } } )$ for a model where g is a 1 layer MLP, with $D = 3 2$ , and number of variables $d = 5 0$

the model complexity via the number of hidden layers where the TV distance only decreases slightly with a diminishing return in d. These results suggest that MLPs struggle to learn conditional distributions, especially as the number of variables grows.

Transformer underperforms compared to our set-invariant parameterization. Further, we investigate the performance of a transformer model on the same task in Table 4 where we provide full details of the implementation in Appendix C. We found that the TV distance of the transformer models is signifi cantly higher even when using up to 9 layers, compared to our models which follow the parameterization given by Proposition 4.8, even when g is just a sigmoid. One possible explanation could be that our parameterization suggests $n ^ { 2 }$ embeddings, one for each pair of $i , j$ whereas transformer only has n embeddings, one for each position i.

Path consistency and swap consistency are effective consistency proxies. Since autoregressive consistency is a necessary and suficient condition for consistency, it serves as a ground truth consistency measure. Next, we define the following metrics to measure each of the proposed consistency measures. For a given distribution we collect all the models $f _ { \theta }$ for $( \theta _ { 1 } , \ldots \theta _ { t } )$ gathered every 500 training steps and compute various consistency metrics.

<table><tr><td>d</td><td> $\mathcal{E}_{\text{SC}}$ </td><td> $\mathcal{E}_{\text{PC}}$ </td><td> $-\log p(x_i \mid x_{[d]\setminus i})$ </td><td> $-\log p(x_i \mid x_{[d]\setminus i,j})$ </td></tr><tr><td>8</td><td>0.43 ± 0.14</td><td>0.48 ± 0.29</td><td>5.31 ± 1.38</td><td>5.98 ± 1.41</td></tr><tr><td>16</td><td>0.29 ± 0.11</td><td>0.45 ± 0.23</td><td>3.57 ± 1.05</td><td>3.88 ± 1.17</td></tr><tr><td>32</td><td>0.23 ± 0.10</td><td>0.37 ± 0.15</td><td>2.92 ± 0.88</td><td>3.08 ± 0.97</td></tr><tr><td>64</td><td>0.16 ± 0.08</td><td>0.25 ± 0.09</td><td>2.46 ± 0.67</td><td>2.62 ± 0.62</td></tr><tr><td>128</td><td>0.09 ± 0.05</td><td>0.18 ± 0.07</td><td>2.27 ± 0.99</td><td>2.34 ± 0.99</td></tr><tr><td>256</td><td>0.09 ± 0.06</td><td>0.19 ± 0.04</td><td>2.21 ± 0.80</td><td>2.24 ± 0.75</td></tr></table>

Table 5: Measures of Path and Swap Consistency of a pretrained BERT model with diferent values of the context length d. We also report the negative log likelihood for each d.

• Path consistency: We take the mean of standard deviation (std) of log $h _ { \sigma }$ as σ is varied. Path consistency would imply a small value of this measure,

$$
\mathcal {E} _ {\mathrm{PC}} (\theta) = \mathbb {E} _ {x, \bar {x} \sim P} \left[ \operatorname{Std} _ {\sigma} [ \log h _ {\sigma , \bar {x}} (x; f _ {\theta}) ] / d \right].\tag{25}
$$

• Autoregressive consistency: Similarly we take the mean of std of log $g _ { \sigma }$ which should be small if autoregressive consistency holds,

$$
\mathcal {E} _ {\mathrm{AC}} (\theta) = \mathbb {E} _ {x \sim P} \left[ \mathrm{Std} _ {\sigma} [ \log g _ {\sigma} (x; f _ {\theta}) ] / d \right].\tag{26}
$$

• Swap consistency: We report the mean of the absolute diference between log of LHS and RHS of Equation (20) with respect to a distribution $\mathcal { D } ^ { \prime }$ over $( x , i , j , S )$ similar to the way we defined D over (x, i, S),

$$
\mathcal {E} _ {\mathrm{SC}} (\theta) = \mathbb {E} _ {(x, i, j, S) \sim \mathcal {D} ^ {\prime}} [ \Delta (f _ {\theta}, x, i, j, S) ],\tag{27}
$$

$$
\begin{array}{c} \Delta (f, x, i, j, S) = \Big | \log \big (f (x _ {i} | x _ {S \cup \{j \}}) f (x _ {j} | x _ {S}) \big) \\ - \log \big (f (x _ {j} | x _ {S \cup \{i \}}) f (x _ {i} | x _ {S}) \big) \Big | / 2  . \end{array}\tag{28}
$$

We note that the metrics defined above directly capture meaningful quantitative metrics for the consistency of our conditionals (rather than being mere yes/no criteria). A detailed discussion of the equations above is provided in Appendix E. In Table 3, we show that $\mathcal { E } _ { \mathrm { P C } }$ and $\mathcal { E } _ { \mathrm { S C } }$ are highly correlated with $\mathcal { E } _ { \mathrm { A C } } .$ This result suggests that our measures of path consistency and swap consistency are not only theoretically desirable but are also a practical and useful proxy for measuring how consistent are the learned conditionals.

Experiments with BERT. We demonstrate that our proposed metrics are applicable to modern selfsupervised models by calculating the consistency metrics on a pretrained BERT model (Devlin et al., 2019). In particular, we consider bert-base-uncased with 110 million parameters and evaluate our consistency metrics on random sentences of varying length from Book-Corpus dataset (Zhu et al., 2015), which was one of the two datasets which BERT was trained on.

We start with the procedure to estimate $\mathcal { E } _ { \mathrm { P C } }$ . For a given context length $d ,$ we sample $n = 1 0 2 4$ random sentences of length at least d from the corpus and select the first d tokens to get n sentences $x ^ { 1 } , \ldots , x ^ { n }$ of length $d .$ Then, we create a random shufle of these sentences to get reference data points $x ^ { \prime 1 } , \ldots , x ^ { \prime n }$ to create pairs $( x ^ { 1 } , x ^ { \prime 1 } ) , \dots , ( x ^ { n } , x ^ { \prime n } )$ . Finally, for each pair, we use $k = 3 0$ random permutations σ to compute $\mathcal { E } _ { \mathrm { P C } }$ according to (25). For $\mathcal { E } _ { \mathrm { S C } }$ , for each $x ^ { 1 } , \ldots x ^ { n }$ , we use $k = 3 0$ random pairs of positions $( i , j ) \in [ d ]$ . Then, use (28) and (27) to calculate $\mathcal { E } _ { \mathrm { S C } }$

We also report mean NLL (negative log likelihood) of $x _ { i }$ given the $x _ { [ d ] \backslash i }$ (logit for token at position i given the sentence with position i masked) and $x _ { i }$ given another masked token at position $j ,$ i.e., given $\boldsymbol { x } _ { [ d ] \backslash \{ i , j \} }$ (logit for token at position i given the sentence with positions $i , j$ masked). We observe that both the proposed consistency metrics and NLL become smaller as d gets larger. Regardless, the value of the consistency metric is still positive for $d = 2 5 6 ,$ which suggests that modern self-supervised models such as BERT may not be consistent, and learning more consistent representations remains an important research problem.

## 6 CONCLUSION

In this paper, we addressed the question: given a set of conditional distributions, when are they consistent with a joint distribution? We introduced consistency conditions which are necessary (and suficient) for a consistent joint distribution which can also serve as a good proxy to evaluate the consistency level in practice. We examined when these conditions hold and demonstrated that standard discriminative models may fail to satisfy them. Furthermore, our experiments showed that even more complex parameterizations fail to achieve consistency. This highlights the inherent dificulty of this problem. We pose an open question on how can we parameterize models of conditional distributions to enable learning of rich joint distributions?

## Acknowledgements

We acknowledge the support of NSF via IIS-2211907, ONR via N00014-23-1-2368, and AFRL and DARPA via FA8750-23-2-1015 and Bloomberg Data Science Fellowship.

## References

Achiam, J., Adler, S., Agarwal, S., Ahmad, L., Akkaya, I., Aleman, F. L., Almeida, D., Altenschmidt, J., Altman, S., Anadkat, S., et al. (2023). Gpt-4 technical report. arXiv preprint arXiv:2303.08774.

Arnold, B. C., Castillo, E., and Sarabia, J. M. (2004). Compatibility of partial or complete conditional probability specifications. Journal of statistical planning and inference, 123(1):133–159.

Arnold, B. C. and Press, S. J. (1989). Compatible conditional distributions. Journal of the American Statistical Association, 84(405):152–156.

Besag, J. (1974). Spatial interaction and the statistical analysis of lattice systems. Journal of the Royal Statistical Society: Series B (Methodological), 36(2):192–225.

Box, G. E. (1976). Science and statistics. Journal of the American Statistical Association, 71(356):791– 799.

Chen, H. Y. (2010). Compatibility of conditionally specified models. Statistics & probability letters, 80(7- 8):670–677.

Devlin, J., Chang, M.-W., Lee, K., and Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. In Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies.

Dubey, A., Jauhri, A., Pandey, A., Kadian, A., Al-Dahle, A., Letman, A., Mathur, A., Schelten, A., Yang, A., Fan, A., et al. (2024). The llama 3 herd of models. arXiv preprint arXiv:2407.21783.

Hammersley, J. M. and Cliford, P. (1971). Markov fields on finite graphs and lattices. Unpublished manuscript, 46.

He, K., Chen, X., Xie, S., Li, Y., Doll´ar, P., and Girshick, R. (2022). Masked autoencoders are scalable vision learners. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 16000–16009.

Hobert, J. P. and Casella, G. (1998). Functional compatibility, markov chains, and gibbs sampling with improper posteriors. Journal of Computational and Graphical Statistics, 7(1):42–60.

Inouye, D. I., Yang, E., Allen, G. I., and Ravikumar, P. (2017). A review of multivariate distributions for count data derived from the poisson distribution. Wiley Interdisciplinary Reviews: Computational Statistics, 9(3):e1398.

Jiang, A. Q., Sablayrolles, A., Mensch, A., Bamford, C., Chaplot, D. S., Casas, D. d. l., Bressand, F., Lengyel, G., Lample, G., Saulnier, L., et al. (2023). Mistral 7b. arXiv preprint arXiv:2310.06825.

Jiang, Y., Rajendran, G., Ravikumar, P. K., Aragam, B., and Veitch, V. (2024). On the origins of linear representations in large language models. In Proc. International Conference on Machine Learning, Vienna, Austria.

Liu, C., Tang, H., Qin, T., Wang, J., and Liu, T.- Y. (2021). On the generative utility of cyclic conditionals. Advances in Neural Information Processing Systems, 34:30242–30256.

Song, C.-C., Li, L.-A., Chen, C.-H., Jiang, T. J., and Kuo, K.-L. (2010). Compatibility of finite discrete conditional distributions. Statistica Sinica, pages 423–440.

Tierney, L. (1994). Markov chains for exploring posterior distributions. the Annals of Statistics, pages 1701–1728.

Wang, Y. J. and Ip, E. H. (2008). Conditionally specified continuous distributions. Biometrika, 95(3):735– 746.

Yang, E., Ravikumar, P., Allen, G. I., and Liu, Z. (2015). Graphical models via univariate exponential family distributions. The Journal of Machine Learning Research, 16(1):3813–3847.

Zaheer, M., Kottur, S., Ravanbakhsh, S., Poczos, B., Salakhutdinov, R. R., and Smola, A. J. (2017). Deep sets. Advances in neural information processing systems, 30.

Zhu, Y., Kiros, R., Zemel, R., Salakhutdinov, R., Urtasun, R., Torralba, A., and Fidler, S. (2015). Aligning books and movies: Towards story-like visual explanations by watching movies and reading books. In Proceedings of the IEEE international conference on computer vision, pages 19–27.

## Checklist

1. For all models and algorithms presented, check if you include:

(a) A clear description of the mathematical setting, assumptions, algorithm, and/or model. [Yes/No/Not Applicable]

(b) An analysis of the properties and complexity (time, space, sample size) of any algorithm. [Yes/No/Not Applicable]

(c) (Optional) Anonymized source code, with specification of all dependencies, including external libraries. [Yes/No/Not Applicable]

2. For any theoretical claim, check if you include:

(a) Statements of the full set of assumptions of all theoretical results. [Yes/No/Not Applicable]

(b) Complete proofs of all theoretical results. [Yes/No/Not Applicable]

(c) Clear explanations of any assumptions. [Yes/No/Not Applicable]

3. For all figures and tables that present empirical results, check if you include:

(a) The code, data, and instructions needed to reproduce the main experimental results (either in the supplemental material or as a URL). [Yes/No/Not Applicable] We have provided all details of the experimental setting and the models in Section 5 and Appendix C.

(b) All the training details (e.g., data splits, hyperparameters, how they were chosen). [Yes/No/Not Applicable] Please refer to Section 5 and Appendix C.

(c) A clear definition of the specific measure or statistics and error bars (e.g., with respect to the random seed after running experiments multiple times). [Yes/No/Not Applicable]

(d) A description of the computing infrastructure used. (e.g., type of GPUs, internal cluster, or cloud provider). [Yes/No/Not Applicable]

4. If you are using existing assets (e.g., code, data, models) or curating/releasing new assets, check if you include:

(a) Citations of the creator If your work uses existing assets. [Yes/No/Not Applicable]

(b) The license information of the assets, if applicable. [Yes/No/Not Applicable]

(c) New assets either in the supplemental material or as a URL, if applicable. [Yes/No/Not Applicable]

(d) Information about consent from data providers/curators. [Yes/No/Not Applicable]

(e) Discussion of sensible content if applicable, e.g., personally identifiable information or offensive content. [Yes/No/Not Applicable]

5. If you used crowdsourcing or conducted research with human subjects, check if you include:

(a) The full text of instructions given to participants and screenshots. [Yes/No/Not Applicable]

(b) Descriptions of potential participant risks, with links to Institutional Review Board (IRB) approvals if applicable. [Yes/No/Not Applicable]

(c) The estimated hourly wage paid to participants and the total amount spent on participant compensation. [Yes/No/Not Applicable]

## On the Consistent Recovery of Joint Distributions from Conditionals: Supplementary Material

## A PROOFS FOR COMPLEMENTARY CONDITIONING SETS

In the following proofs, for brevity, we will occasionally have a slight abuse of notation in which we can swap the order of the inputs of a function, similar to how we do it in probability. For example, if we have a function $h : ( x _ { 1 } , x _ { 2 } , x _ { 3 } )  \mathbb { R }$ , we can write h as

$$
h (x _ {1}, x _ {2}, x _ {3}) = h (x _ {1}, x _ {\{2, 3 \}}) = h (x _ {2}, x _ {1}, x _ {3}),\tag{29}
$$

where we use the index $x _ { i }$ to note that the value is for the $i ^ { \mathrm { t h } }$ input of h and use the set notation $x _ { S }$ to refer to $\{ x _ { i } \mid i \in S \}$

## A.1 Proof of Proposition 3.3

Proposition 3.3 (Correctness of path recovery and Necessity of Path Consistency). If a set of functions $\mathcal { F } _ { u }$ correspond to a consistent joint distribution q, then they are also path consistent, so that for any permutation $\sigma ,$ the path-recovered joint distribution satisfies

$$
h _ {\sigma , \bar {x}} (x; \mathcal {F} _ {u}) = \frac {q (x)}{q (\bar {x})}.\tag{7}
$$

Consequently, path consistency is a necessary condition for $\mathcal { F } _ { u }$ to correspond to a consistent joint distribution.

Proof. Let $\mathcal { F } _ { u }$ correspond to a consistent joint distribution q then for any $i \in [ d ]$ and $x \in \mathcal { X }$

$$
f _ {i \mid - i} (x _ {i}, x _ {- i}) = q (x _ {i} \mid x _ {- i}).\tag{30}
$$

Therefore, for any $x _ { - i }$ we have

$$
\frac {f _ {i | - i} (x _ {i} , x _ {- i})}{f _ {i | - i} (\bar {x} _ {i} , x _ {- i})} = \frac {q (x _ {i} \mid x _ {- i})}{q (\bar {x} _ {i} \mid x _ {- i})} = \frac {q (x _ {i} , x _ {- i})}{q (\bar {x} _ {i} , x _ {- i})}.\tag{31}
$$

We can substitute this back to the definition of the path recovery,

$$
h _ {\sigma , \bar {x}} (x; \{f _ {i | - i} \}) = \prod_ {i = 1} ^ {d} \frac {f _ {\sigma (i) | - \sigma (i)} (x _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime})}{f _ {\sigma (i) | - \sigma (i)} (\bar {x} _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime})}\tag{32}
$$

$$
= \prod_ {i = 1} ^ {d} \frac {q (x _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime})}{q (\bar {x} _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime})}\tag{33}
$$

$$
= \frac {q (x)}{q (\bar {x})}.\tag{34}
$$

The final step is from the definition of $x _ { - l , \sigma } ^ { \prime } = \{ x _ { \sigma ( s ) } | s > l \} \cup \{ \bar { x } _ { \sigma ( s ) } | s < l \}$ where we can rewrite it as

$$
x _ {- l, \sigma} ^ {\prime} = \bigcup_ {i = 1} ^ {l - 1} \{\bar {x} _ {\sigma (i)} \} \cup \bigcup_ {i = l + 1} ^ {d} \{x _ {\sigma (i)} \}.\tag{35}
$$

Therefore,

$$
\{\bar {x} _ {\sigma (l)} \} \cup x _ {- l, \sigma} ^ {\prime} = \{\bar {x} _ {\sigma (l)} \} \cup \bigcup_ {i = 1} ^ {l - 1} \{\bar {x} _ {\sigma (i)} \} \cup \bigcup_ {i = l + 1} ^ {d} \{x _ {\sigma (i)} \}\tag{36}
$$

$$
= \bigcup_ {i = 1} ^ {l} \{\bar {x} _ {\sigma (i)} \} \cup \bigcup_ {i = l + 1} ^ {d} \{x _ {\sigma (i)} \}\tag{37}
$$

$$
= \bigcup_ {i = 1} ^ {l} \{\bar {x} _ {\sigma (i)} \} \cup \bigcup_ {i = l + 2} ^ {d} \{x _ {\sigma (i)} \} \cup \{x _ {\sigma (l + 1)} \}\tag{38}
$$

$$
= x _ {- (l + 1), \sigma} ^ {\prime} \cup \left\{x _ {\sigma (l + 1)} \right\}.\tag{39}
$$

As a consequence, for any l

$$
\frac {q (x _ {\sigma (l + 1)} , x _ {- (l + 1) , \sigma} ^ {\prime})}{q (\bar {x} _ {\sigma (l)} , x _ {- l , \sigma} ^ {\prime})} = 1,\tag{40}
$$

so that these terms cancel each other out and we are left with the numerator of the first term and the denominator of the last term which are q(x) and q(¯x) respectively. □

## A.2 Proof of Theorem 3.4

Theorem 3.4 (Necessary and Suficient Condition for Path Consistency). Functions $f _ { i | - i } ( x _ { i } , x _ { - i } )$ for $i \in [ d ]$ are path consistent if and only if there exist functions h(x) and $q _ { i } ( x _ { - i } ) \ f o r \ i \in [ d ]$ such that

$$
f _ {i | - i} (x _ {i}, x _ {- i}) = h (x) q _ {i} (x _ {- i}).\tag{8}
$$

$P r o o f . \Rightarrow )$ Suppose that $f _ { i \mid - i }$ are path consistent. We first show that $f _ { i \mid - i }$ must be of the form $f _ { i | - i } ( x _ { i } , x _ { - i } ) =$ $h ( x ) q _ { i } ( x _ { - i } )$ for some functions $h , q _ { i }$ . For a fixed constant ¯x, consider a permutation σ such that $\sigma ( 1 ) = i$ Applying the path recovery we have

$$
h _ {\sigma , \bar {x}} (x; \mathcal {F} _ {u}) = \frac {f _ {i | - i} (x _ {i} , x _ {- i})}{f _ {i | - i} (\bar {x} _ {i} , x _ {- i})} \prod_ {j = 2} ^ {d} \frac {f _ {\sigma (j) | - \sigma (j)} (x _ {\sigma (j)} , x _ {- j , \sigma} ^ {\prime})}{f _ {\sigma (j) | - \sigma (j)} (\bar {x} _ {\sigma (j)} , x _ {- j , \sigma} ^ {\prime})}.\tag{41}
$$

Note that the right-hand side terms do not depend on $x _ { i }$ apart from $f _ { i | - i } ( x _ { i } , x _ { - i } )$ because other terms contain $\bar { x } _ { i }$ instead. We define

$$
\frac {1}{q _ {i} (x _ {- i})} = \frac {1}{f _ {i | - i} (\bar {x} _ {i} , x _ {- i})} \prod_ {j = 2} ^ {d} \frac {f _ {\sigma (j) | - \sigma (j)} (x _ {\sigma (j)} , x _ {- j , \sigma} ^ {\prime})}{f _ {\sigma (j) | - \sigma (j)} (\bar {x} _ {\sigma (j)} , x _ {- j , \sigma} ^ {\prime})}.\tag{42}
$$

We have $\begin{array} { r } { h _ { \sigma , \bar { x } } ( x ; \mathcal { F } _ { u } ) = \frac { f _ { i | - i } ( x _ { i } , x _ { - i } ) } { q _ { i } ( x _ { - i } ) } } \end{array}$ , that is, $f _ { i | - i } ( x _ { i } , x _ { - i } ) = h _ { \sigma , \bar { x } } ( x ; \mathcal { F } _ { u } ) q _ { i } ( x _ { - i } )$ . We can repeat the same argument for any $i = 1 , \ldots , d ,$

$$
f _ {i | - i} (x _ {i}, x _ {- i}) = h _ {\sigma^ {(i)}, \bar {x}} (x; \mathcal {F} _ {u}) q _ {i} (x _ {- i}),\tag{43}
$$

where $\boldsymbol { \sigma } ^ { ( i ) }$ is a permutation such that $\sigma ^ { ( i ) } ( 1 ) = i$ . The path consistency condition ensures that we have the same $h ( x )$ for all i that is for any permutation $\boldsymbol { \sigma } ^ { ( i ) } , \boldsymbol { \sigma } ^ { ( j ) }$ we have

$$
h _ {\sigma^ {(i)}, \bar {x}} (x; \mathcal {F} _ {u}) = h _ {\sigma^ {(j)}, \bar {x}} (x; \mathcal {F} _ {u}),\tag{44}
$$

and we denote this as $h ( x )$ . Therefore, there exists a function $h ( x )$ and $q _ { i } ( x _ { - i } )$ ) such that for all $i \in [ d ]$

$$
f _ {i | - i} (x _ {i}, x _ {- i}) = h (x) q _ {i} (x _ {- i}).\tag{45}
$$

⇐) Suppose that $f _ { i | - i } ( x _ { i } , x _ { - i } ) = h ( x ) q _ { i } ( x _ { - i } )$ for some functions $h , q _ { i }$ for all $i \in [ d ]$ . We will show that $\mathcal { F } _ { u }$ are path consistent. For any ¯x and any permutation functions $\sigma , \sigma ^ { \prime }$ , we have

$$
h _ {\sigma , \bar {x}} (x; \mathcal {F} _ {u}) = \prod_ {i = 1} ^ {d} \frac {f _ {\sigma (i) | - \sigma (i)} (x _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime})}{f _ {\sigma (i) | - \sigma (i)} (\bar {x} _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime})}\tag{46}
$$

$$
= \prod_ {i = 1} ^ {d} \frac {h (x _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime}) q _ {\sigma (i)} (x _ {- i , \sigma^ {\prime}})}{h (\bar {x} _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime}) q _ {\sigma (i)} (x _ {- i , \sigma^ {\prime}})}\tag{47}
$$

$$
= \prod_ {i = 1} ^ {d} \frac {h (x _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime})}{h (\bar {x} _ {\sigma (i)} , x _ {- i , \sigma} ^ {\prime})}\tag{48}
$$

$$
= \frac {h (x)}{h (\bar {x})}.\tag{49}
$$

The last equality follows from the cancellation between h between path from x to ¯x which hold from an observation that

$$
\frac {h (x _ {\sigma (l + 1)} , x _ {- (l + 1) , \sigma} ^ {\prime})}{h (\bar {x} _ {\sigma (l)} , x _ {- l , \sigma} ^ {\prime})} = 1.\tag{50}
$$

We refer to Equation (36) for more details on the derivation. Finally, we can see that the recovered $h _ { \sigma , \bar { x } } ( x ; \mathcal { F } _ { u } )$ does not depend on the permutation σ and, therefore, must be the same for all $\sigma .$ . This implies that $f _ { i \mid - i }$ are path consistent. □

## A.3 Proofs for Section 3.1

Theorem 3.5. Let $f _ { i | - i } ( x _ { i } , x _ { - i } )$ be parameterized as in Equation $( 9 ) ~ f o r ~ i \in [ d ] . ~ I f ~ f _ { i | - i }$ are path consistent, then for any $i , j \in \{ 1 , \ldots , d \}$ and for any possible values $x _ { i } , x _ { i } ^ { \prime } , x _ { j } , x _ { j } ^ { \prime } \in [ K ]$ , we must have

$$
\begin{array}{r l} & {(W _ {x _ {i}, i} - W _ {x _ {i} ^ {\prime}, i}) ^ {\top} \big (\phi_ {i} (x _ {j}, x _ {- \{i, j \}}) - \phi_ {i} (x _ {j} ^ {\prime}, x _ {- \{i, j \}}) \big)} \\ & {= (W _ {x _ {j}, j} - W _ {x _ {j} ^ {\prime}, j}) ^ {\top} \big (\phi_ {j} (x _ {i}, x _ {- \{i, j \}}) - \phi_ {j} (x _ {i} ^ {\prime}, x _ {- \{i, j \}}) \big).} \end{array}\tag{10}
$$

Proof. From Equation (9) we have that

$$
f _ {i | - i} (x _ {i}, x _ {- i}) = \frac {\exp \left(W _ {x _ {i} , i} ^ {\top} \phi_ {i} (x _ {- i})\right)}{\sum_ {l = 1} ^ {k} \exp \left(W _ {l , i} ^ {\top} \phi_ {i} (x _ {- i})\right)}.\tag{51}
$$

Since $f _ { i \mid - i }$ are path consistent, Theorem 3.4 implies that there exists a function h and $q _ { i }$ such that

$$
\frac {\exp \left(W _ {x _ {i} , i} ^ {\top} \phi_ {i} (x _ {- i})\right)}{\sum_ {l = 1} ^ {k} \exp \left(W _ {l , i} ^ {\top} \phi_ {i} (x _ {- i})\right)} = h (x) q _ {i} (x _ {- i})\tag{52}
$$

$$
\frac {h (x)}{\exp \left(W _ {x _ {i} , i} ^ {\top} \phi_ {i} (x _ {- i})\right)} = q _ {i} (x _ {- i}) \sum_ {l = 1} ^ {k} \exp \left(W _ {l, i} ^ {\top} \phi_ {i} (x _ {- i})\right).\tag{53}
$$

Note that the terms on the right-hand side are independent of $x _ { i }$ . This implies that as we change the value of $x _ { i } .$ the value of the right-hand side would be the same. Formally, for any $x _ { i } , x _ { i } ^ { \prime } \in [ K ]$

$$
\frac {h (x _ {i} , x _ {- i})}{\exp \left(W _ {x _ {i} , i} ^ {\top} \phi_ {i} (x _ {- i})\right)} = \frac {h (x _ {i} ^ {\prime} , x _ {- i})}{\exp \left(W _ {x _ {i} ^ {\prime} , i} ^ {\top} \phi_ {i} (x _ {- i})\right)},\tag{54}
$$

$$
\frac {h (x _ {i} , x _ {- i})}{h (x _ {i} ^ {\prime} , x _ {- i})} = \frac {\exp \left(W _ {x _ {i} , i} ^ {\top} \phi_ {i} (x _ {- i})\right)}{\exp \left(W _ {x _ {i} ^ {\prime} , i} ^ {\top} \phi_ {i} (x _ {- i})\right)}.\tag{55}
$$

Let $x _ { - \{ i , j \} }$ denote the rest of x without $x _ { i }$ and $x _ { j }$ . With some abuse of notation, we can rewrite the above equation as

$$
\frac {h (x _ {i} , x _ {j} , x _ {- \{i , j \}})}{h (x _ {i} ^ {\prime} , x _ {j} , x _ {- \{i , j \}})} = \frac {\exp \left(W _ {x _ {i} , i} ^ {\top} \phi_ {i} (x _ {j} , x _ {- \{i , j \}})\right)}{\exp \left(W _ {x _ {i} ^ {\prime} , i} ^ {\top} \phi_ {i} (x _ {j} , x _ {- \{i , j \}})\right)}.\tag{56}
$$

Conversely, by swapping i and $j$ we have

$$
\frac {h (x _ {i} , x _ {j} , x _ {- \{i , j \}})}{h (x _ {i} , x _ {j} ^ {\prime} , x _ {- \{i , j \}})} = \frac {\exp \left(W _ {x _ {j} , j} ^ {\top} \phi_ {j} (x _ {i} , v)\right)}{\exp \left(W _ {x _ {j} ^ {\prime} , j} ^ {\top} \phi_ {j} (x _ {i} , x _ {- \{i , j \}})\right)}.\tag{57}
$$

These equations give us the ratio between $h ( x )$ as we change one variable $x _ { i }$ to $x _ { i } ^ { \prime }$ in terms of $W _ { x _ { i } , i } , W _ { x _ { i } ^ { \prime } , i }$ and $\phi _ { i } ( x _ { - i } )$ . Our result comes from an observation that we can change from $( x _ { i } , x _ { j } , x _ { - \{ i , j \} } )$ to $( x _ { i } ^ { \prime } , x _ { j } ^ { \prime } , \dot { x _ { - } } \{ i , j \} )$ in two diferent ways: i) $( x _ { i } , x _ { j } , x _ { - \{ i , j \} } ) \ :  \ : ( x _ { i } ^ { \prime } , x _ { j } , x _ { - \{ i , j \} } ) \ :  \ : ( x _ { i } ^ { \prime } , x _ { j } ^ { \prime } , x _ { - \{ i , j \} } )$ , and ii) $( x _ { i } , x _ { j } , x _ { - \{ i , j \} } ) \ $ $( x _ { i } , x _ { j } ^ { \prime } , x _ { - \{ i , j \} } )  ( x _ { i } ^ { \prime } , x _ { j } ^ { \prime } , x _ { - \{ i , j \} } )$ . This corresponds to

$$
\frac {h (x _ {i} , x _ {j} , x _ {- \{i , j \}})}{h (x _ {i} ^ {\prime} , x _ {j} ^ {\prime} , x _ {- \{i , j \}})} = \frac {h (x _ {i} , x _ {j} , x _ {- \{i , j \}})}{h (x _ {i} ^ {\prime} , x _ {j} , x _ {- \{i , j \}})} \frac {h (x _ {i} ^ {\prime} , x _ {j} , x _ {- \{i , j \}})}{h (x _ {i} ^ {\prime} , x _ {j} ^ {\prime} , x _ {- \{i , j \}})} = \frac {h (x _ {i} , x _ {j} , x _ {- \{i , j \}})}{h (x _ {i} , x _ {j} ^ {\prime} , x _ {- \{i , j \}})} \frac {h (x _ {i} , x _ {j} ^ {\prime} , x _ {- \{i , j \}})}{h (x _ {i} ^ {\prime} , x _ {j} ^ {\prime} , x _ {- \{i , j \}})}.\tag{58}
$$

By substituting (56) and (57) into this equation, we have

$$
\exp \left(W _ {x _ {i}, i} ^ {\top} \phi_ {i} (x _ {j}, x _ {- \{i, j \}}) + W _ {x _ {j}, j} ^ {\top} \phi_ {j} (x _ {i} ^ {\prime}, x _ {- \{i, j \}}) + W _ {x _ {j} ^ {\prime}, j} ^ {\top} \phi_ {j} (x _ {i}, x _ {- \{i, j \}}) + W _ {x _ {i} ^ {\prime}, i} ^ {\top} \phi_ {i} (x _ {j} ^ {\prime}, x _ {- \{i, j \}})\right)\tag{59}
$$

$$
= \exp \left(W _ {x _ {i} ^ {\prime}, i} ^ {\top} \phi_ {i} (x _ {j}, x _ {- \{i, j \}}) + W _ {x _ {j} ^ {\prime}, j} ^ {\top} \phi_ {j} (x _ {i} ^ {\prime}, x _ {- \{i, j \}}) + W _ {x _ {j}, j} ^ {\top} \phi_ {j} (x _ {i}, x _ {- \{i, j \}}) + W _ {x _ {i}, i} ^ {\top} \phi_ {i} (x _ {j} ^ {\prime}, x _ {- \{i, j \}})\right).\tag{60}
$$

Rearranging the terms gives us

$$
(W _ {x _ {i}, i} - W _ {x _ {i} ^ {\prime}, i}) ^ {\top} \big (\phi_ {i} (x _ {j}, x _ {- \{i, j \}}) - \phi_ {i} (x _ {j} ^ {\prime}, x _ {- \{i, j \}}) \big) = (W _ {x _ {j}, j} - W _ {x _ {j} ^ {\prime}, j}) ^ {\top} \big (\phi_ {j} (x _ {i}, x _ {- \{i, j \}}) - \phi_ {j} (x _ {i} ^ {\prime}, x _ {- \{i, j \}}) \big)\tag{61}
$$

Next, we consider a special case of logistic regression where $\phi _ { i } ( x _ { - i } ) = x _ { - i }$ . This lets us better see the impact of Theorem 3.5.

Corollary A.1. Let $f _ { i | - i } ( x _ { i } , x _ { - i } )$ be parameterized as in Equation (9). $I f f _ { i | - i }$ are path consistent and $\phi _ { i } ( x _ { - i } ) =$ $x _ { - i } \in [ K ] ^ { d - 1 }$ , (logistic regression) then we must have,

$$
f _ {i | - i} (x _ {i}, x _ {- i}) \propto \exp \left(\sum_ {j \neq i} A _ {i, j}   x _ {j} x _ {i} + B _ {i, j} x _ {j}\right),\tag{62}
$$

for some constants $A _ { i , j } \in \mathbb { R }$ where $A _ { i , j } = A _ { j , i }$

Proof. Recall that we have a parameterization,

$$
f _ {i | - i} (x _ {i}, x _ {- i}) = \frac {\exp \left(W _ {x _ {i , i}} ^ {\top} \phi_ {i} (x _ {- i})\right)}{\sum_ {l = 1} ^ {k} \exp \left(W _ {l , i} ^ {\top} \phi_ {i} (x _ {- i})\right)},\tag{63}
$$

where $\phi _ { i } ( x _ { - i } ) \in \mathbb { R } ^ { d - 1 }$ and $W _ { l , i } \in \mathbb { R } ^ { d - 1 }$ . For the sake of notational convenience, we add a dummy $i ^ { t h }$ column with value zero to $\phi _ { i }$ and $W _ { l , i }$ so that they are now a vector in $\mathbb { R } ^ { d }$ . Note that this does not change any output of $f _ { i | - i } ( x _ { i } , x _ { - i } )$ but allows us to write an index more concisely. As a result, we observe that

$$
\phi_ {i} (x _ {j}, x _ {- \{i, j \}}) - \phi_ {i} (x _ {j} ^ {\prime}, x _ {- \{i, j \}}) = (x _ {j} - x _ {j} ^ {\prime}) e _ {j},\tag{64}
$$

where $e _ { j }$ denotes a vector in $\mathbb { R } ^ { d }$ with value 1 on the $j ^ { t h }$ coordinate and 0 elsewhere. Applying Theorem 3.5, for any $i , j$ and any $x _ { i } \neq x _ { j } , x _ { i } ^ { \prime } \neq x _ { j } ^ { \prime }$ , we have

$$
\left(W _ {x _ {i}, i} - W _ {x _ {i} ^ {\prime}, i}\right) ^ {\top} \left(\phi_ {i} \left(x _ {j}, x _ {- \{i, j \}}\right) - \phi_ {i} \left(x _ {j} ^ {\prime}, x _ {- \{i, j \}}\right)\right) = \left(W _ {x _ {j}, j} - W _ {x _ {j} ^ {\prime}, j}\right) ^ {\top} \left(\phi_ {j} \left(x _ {i}, x _ {- \{i, j \}}\right) - \phi_ {j} \left(x _ {i} ^ {\prime}, x _ {- \{i, j \}}\right)\right),\tag{65}
$$

$$
(W _ {x _ {i}, i} - W _ {x _ {i} ^ {\prime}, i}) ^ {\top} (x _ {j} - x _ {j} ^ {\prime}) e _ {j} = (W _ {x _ {j}, j} - W _ {x _ {j} ^ {\prime}, j}) ^ {\top} (x _ {i} - x _ {i} ^ {\prime}) e _ {i},\tag{66}
$$

$$
(W _ {x _ {i}, i} - W _ {x _ {i} ^ {\prime}, i}) _ {j} (x _ {j} - x _ {j} ^ {\prime}) = (W _ {x _ {j}, j} - W _ {x _ {j} ^ {\prime}, j}) _ {i} (x _ {i} - x _ {i} ^ {\prime}),\tag{67}
$$

$$
(W _ {x _ {i}, i} - W _ {x _ {i} ^ {\prime}, i}) _ {j} \_ (W _ {x _ {j}, j} - W _ {x _ {j} ^ {\prime}, j}) _ {i}
$$

$$
(x _ {i} - x _ {i} ^ {\prime}) \qquad - \qquad (x _ {j} - x _ {j} ^ {\prime})\tag{68}
$$

We can see that the left-hand side is independent of $x _ { j } , x _ { j } ^ { \prime }$ while the right-hand side is also independent of $x _ { i } , x _ { i } ^ { \prime }$ Since this has to hold for any $x _ { i } , x _ { j }$ , there exists a constant $A _ { i , j }$ for which

$$
\frac {(W _ {x _ {i} , i} - W _ {x _ {i} ^ {\prime} , i}) _ {j}}{(x _ {i} - x _ {i} ^ {\prime})} = \frac {(W _ {x _ {j} , j} - W _ {x _ {j} ^ {\prime} , j}) _ {i}}{(x _ {j} - x _ {j} ^ {\prime})} = A _ {i, j}.\tag{69}
$$

Therefore, we have

$$
\left(W _ {x _ {i}, i} - W _ {x _ {i} ^ {\prime}, i}\right) _ {j} = A _ {i, j} \left(x _ {i} - x _ {i} ^ {\prime}\right),\tag{70}
$$

and setting $x _ { i } ^ { \prime } = c$ for some constant $c ,$

$$
(W _ {x _ {i}, i}) _ {j} = (W _ {c, i}) _ {j} + A _ {i, j} (x _ {i} - c).\tag{71}
$$

Substitute back to Equation (63), we have that

$$
f _ {i | - i} (x _ {i}, x _ {- i}) \propto \exp (W _ {x _ {i}, i} ^ {\top} \phi_ {i} (x _ {- i}))\tag{72}
$$

$$
f _ {i | - i} (x _ {i}, x _ {- i}) \propto \exp (\sum_ {j \neq i} (W _ {x _ {i}, i}) _ {j} x _ {j})\tag{73}
$$

$$
f _ {i | - i} (x _ {i}, x _ {- i}) \propto \exp (\sum_ {j \neq i} ((W _ {c, i}) _ {j} + A _ {i, j} (x _ {i} - c)) x _ {j})\tag{74}
$$

$$
f _ {i | - i} (x _ {i}, x _ {- i}) \propto \exp (\sum_ {j \neq i} A _ {i, j} x _ {i} x _ {j} + B _ {i, j} x _ {j}),\tag{75}
$$

where $A _ { i , j } , B _ { i , j }$ are constant and that $A _ { i , j } = A _ { j , i }$

## A.4 Proof for Section 3.2

Proposition A.2 (Correctness of path recovery). Let $\mathcal { A } = \{ ( T , S ) \mid T \cup S = [ d ] , T \cap S = \emptyset \}$ be a set of complementary conditioning set pairs. If a set of functions $\mathcal { F } = \{ f _ { T | S } ( x _ { T } , x _ { S } ) ~ | ~ ( T , S ) \in \mathcal { A } \}$ correspond to a consistent joint distribution q then for any complete tuple of A, $\mathcal { T } = ( T _ { 1 } , \dots , T _ { k } )$ , and any $x , { \bar { x } }$ , the path-recovered joint distribution satisfies

$$
h _ {\bar {x}, \mathcal {T}} (x; \mathcal {F}) = \frac {q (x)}{q (\bar {x})}.\tag{76}
$$

Consequently, path consistency is a necessary condition for $\mathcal { F }$ to correspond to a consistent joint distribution.

Proof. Let $\mathcal { F }$ correspond to a consistent joint distribution $q ,$ then for any $( T , S ) \in { \mathcal { A } }$ and for any $x \in \mathcal { X }$

$$
f _ {T | S} (x _ {T}, x _ {S}) = q (x _ {T} \mid x _ {S}).\tag{77}
$$

Recall that for a constant $\bar { \boldsymbol { x } } = ( \bar { x } _ { 1 } , \dots , \bar { x } _ { d } )$ , and a complete tuple of A, ${ \mathcal { T } } = ( T _ { 1 } , \dots , T _ { k } )$ , the corresponding path-recovered joint distribution is given by

$$
h _ {\bar {x}, \mathcal {T}} (x; \mathcal {F}) = \prod_ {i = 1} ^ {k} \frac {f _ {T _ {i} | S _ {i}} \left(x _ {T _ {i}} ^ {\prime} , x _ {S _ {i}} ^ {\prime}\right)}{f _ {T _ {i} | S _ {i}} \left(\bar {x} _ {T _ {i}} , x _ {S _ {i}} ^ {\prime}\right)} = \prod_ {i = 1} ^ {k} \frac {q (x _ {T _ {i}} ^ {\prime} \mid x _ {S _ {i}} ^ {\prime})}{q (\bar {x} _ {T _ {i}} \mid x _ {S _ {i}} ^ {\prime})} = \prod_ {i = 1} ^ {k} \frac {q (x _ {T _ {i}} ^ {\prime} , x _ {S _ {i}} ^ {\prime})}{q (\bar {x} _ {T _ {i}} , x _ {S _ {i}} ^ {\prime})},\tag{78}
$$

where $x _ { S _ { i } } ^ { \prime } = \{ \bar { x } _ { j } \mid j \in S _ { i } \cap U _ { i } \} \cup \{ x _ { j } \mid j \in S _ { i } \setminus U _ { i } \} , x _ { T _ { i } } ^ { \prime } = \{ \bar { x } _ { j } \mid j \in T _ { i } \cap U _ { i } \} \cup \{ x _ { j } \mid j \in T _ { i } \setminus U _ { i } \}$ and $\begin{array} { r } { U _ { i } = \bigcup _ { s = 1 } ^ { i - 1 } T _ { s } } \end{array}$ is the union of all variables updated in previous steps. Intuitively, $x _ { S _ { i } } ^ { \prime } , x _ { T _ { i } } ^ { \prime }$ change all $x _ { j }$ that have been updated in the previous step to $\bar { x } _ { j }$ . By definition, we have

$$
\bar {x} _ {T _ {i}} \cup x _ {S _ {i}} ^ {\prime} = \bar {x} _ {T _ {i}} \cup \left\{\bar {x} _ {j} \mid j \in S _ {i} \cap U _ {i} \right\} \cup \left\{x _ {j} \mid j \in S _ {i} \setminus U _ {i} \right\}\tag{79}
$$

$$
= \left\{\bar {x} _ {j} \mid j \in (S _ {i} \cap U _ {i}) \cup T _ {i} \right\} \cup \left\{x _ {j} \mid j \in S _ {i} \setminus U _ {i} \right\}.\tag{80}
$$

Since $S _ { i } \cup T _ { i } = [ d ]$ , we have

$$
\left(S _ {i} \cap U _ {i}\right) \cup T _ {i} = \left(\left([ d ] \setminus T _ {i}\right) \cap \bigcup_ {s = 1} ^ {i - 1} T _ {s}\right) \cup T _ {i} = \bigcup_ {s = 1} ^ {i} T _ {s} = U _ {i + 1},\tag{81}
$$

and

$$
S _ {i} \setminus U _ {i} = ([ d ] \setminus T _ {i}) \setminus \bigcup_ {s = 1} ^ {i - 1} T _ {s} = [ d ] \setminus U _ {i + 1}.\tag{82}
$$

Therefore,

$$
\bar {x} _ {T _ {i}} \cup x _ {S _ {i}} ^ {\prime} = \left\{\bar {x} _ {j} \mid j \in U _ {i + 1} \right\} \cup \left\{x _ {j} \mid j \in [ d ] \setminus U _ {i + 1} \right\}.\tag{83}
$$

On the other hand, we use the fact that $T _ { i + 1 } \cup S _ { i + 1 } = [ d ]$ to show that

$$
x _ {T _ {i + 1}} ^ {\prime} \cup x _ {S _ {i + 1}} ^ {\prime} = \{\bar {x} _ {j} \mid j \in S _ {i + 1} \cap U _ {i + 1} \} \cup \{x _ {j} \mid j \in S _ {i + 1} \setminus U _ {i + 1} \} \cup \{\bar {x} _ {j} \mid j \in T _ {i + 1} \cap U _ {i + 1} \} \cup \{x _ {j} \mid j \in T _ {i + 1} \setminus U _ {i + 1} \}\tag{84}
$$

$$
\begin{array}{l} = \{\bar {x} _ {j} \mid j \in U _ {i + 1} \} \cup \{x _ {j} \mid j \in [ d ] \setminus U _ {i + 1} \} \\ = \bar {x} _ {T _ {i}} \cup x _ {S _ {i}} ^ {\prime}. \end{array}\tag{85}
$$

(86)

Therefore,

$$
\frac {q (x _ {T _ {i + 1}} ^ {\prime} \cup x _ {S _ {i + 1}} ^ {\prime})}{q (\bar {x} _ {T _ {i}} \cup x _ {S _ {i}} ^ {\prime})} = 1,\tag{87}
$$

and that these terms would cancel each other out and we are left with

$$
h _ {\bar {x}, \mathcal {T}} (x; \mathcal {F}) = \frac {q (x _ {T _ {1}} ^ {\prime} , x _ {S _ {1}} ^ {\prime})}{q (\bar {x} _ {T _ {k}} , x _ {S _ {k}} ^ {\prime})} = \frac {q (x)}{q (\bar {x})},\tag{88}
$$

as required.

Theorem A.3 (Suficient and Necessary Condition for Path Consistency). Let $\mathcal { A } = \{ ( T , S ) \mid T \cup S = [ d ] , T \cap S =$ $\emptyset \}$ be a set $o f$ complementary conditioning set pairs. A set of functions $\mathcal { F } = \{ f _ { T | S } ( x _ { T } , x _ { S } ) ~ | ~ ( T , S ) \in \mathcal { A } \}$ are path consistent if and only if there exist functions $h ( x )$ and $q _ { S } ( x _ { S } )$ for any $S$ that $( { \dot { T } } , S ) \in { \mathcal { A } }$ such that

$$
f _ {T | S} (x _ {T}, x _ {S}) = h (x) q _ {S} (x _ {S}).\tag{89}
$$

Proof. The proof strategy is similar to the proof of Theorem $3 . 4 . \ \Rightarrow )$ Assume that $\mathcal { F }$ is path consistent. Then consider a complete tuple $\mathcal { T } = \{ T _ { 1 } , \ldots , T _ { k } \}$ such that $S _ { 1 } = [ d ] \setminus T _ { 1 } = S$ . Also, for simplicity, we write $T = T _ { 1 }$ From path consistency, there exists a unique $h ( x )$ such that

$$
h (x) = h _ {\bar {x}, \mathcal {T}} (x; \mathcal {F}) = \prod_ {i = 1} ^ {k} \frac {f _ {T _ {i} | S _ {i}} \left(x _ {T _ {i}} ^ {\prime} , x _ {S _ {i}} ^ {\prime}\right)}{f _ {T _ {i} | S _ {i}} \left(\bar {x} _ {T _ {i}} , x _ {S _ {i}} ^ {\prime}\right)} = \frac {f _ {T | S} \left(x _ {T} , x _ {S}\right)}{f _ {T | S} \left(\bar {x} _ {T} , x _ {S}\right)} \prod_ {i = 2} ^ {k} \frac {f _ {T _ {i} | S _ {i}} \left(x _ {T _ {i}} ^ {\prime} , x _ {S _ {i}} ^ {\prime}\right)}{f _ {T _ {i} | S _ {i}} \left(\bar {x} _ {T _ {i}} , x _ {S _ {i}} ^ {\prime}\right)}.\tag{90}
$$

This follows from the fact that $x _ { T _ { 1 } } ^ { \prime } = x _ { T _ { 1 } }$ and $x _ { S _ { 1 } } ^ { \prime } = x _ { S }$ . Now, we observe that

$$
\frac {1}{f _ {T | S} (\bar {x} _ {T} , x _ {S})} \prod_ {i = 2} ^ {k} \frac {f _ {T _ {i} | S _ {i}} (x _ {T _ {i}} ^ {\prime} , x _ {S _ {i}} ^ {\prime})}{f _ {T _ {i} | S _ {i}} (\bar {x} _ {T _ {i}} , x _ {S _ {i}} ^ {\prime})},\tag{91}
$$

depends only on $x _ { S }$ , since the term that depends on $x _ { T }$ is replaced by $\hat { x } _ { T }$ . Denote

$$
\frac {1}{q _ {S} (x _ {S})} = \frac {1}{f _ {T | S} (\bar {x} _ {T} , x _ {S})} \prod_ {i = 2} ^ {k} \frac {f _ {T _ {i} | S _ {i}} (x _ {T _ {i}} ^ {\prime} , x _ {S _ {i}} ^ {\prime})}{f _ {T _ {i} | S _ {i}} (\bar {x} _ {T _ {i}} , x _ {S _ {i}} ^ {\prime})},\tag{92}
$$

and we have

$$
h (x) = \frac {f _ {T | S} \left(x _ {T} , x _ {S}\right)}{q _ {S} \left(x _ {S}\right)}.\tag{93}
$$

Therefore, $f _ { T | S } \left( x _ { T } , x _ { S } \right) = h ( x ) q _ { S } ( x _ { S } )$ . The path consistency condition ensures that $h ( x )$ is well-defined and is the same for all complete tuples $\tau$ .

$\left. \right)$ Assume that for a set of function $\mathcal { F } = \{ f _ { T | S } ( x _ { T } , x _ { S } ) ~ | ~ ( T , S ) \in \mathcal { A } \}$ , there exists a function $h , q _ { S }$ where for any $( T , S ) \in A _ { : }$

$$
f _ {T | S} (x _ {T}, x _ {S}) = h (x) q _ {S} (x _ {S}).\tag{94}
$$

We will show that $\mathcal { F }$ is path consistent. For any complete tuple $\mathcal { T } = ( T _ { 1 } , \dots , T _ { k } )$ , we have

$$
h _ {\bar {x}, \mathcal {T}} (x; \mathcal {F}) = \prod_ {i = 1} ^ {k} \frac {f _ {T _ {i} | S _ {i}} \left(x _ {T _ {i}} ^ {\prime} , x _ {S _ {i}} ^ {\prime}\right)}{f _ {T _ {i} | S _ {i}} \left(\bar {x} _ {T _ {i}} , x _ {S _ {i}} ^ {\prime}\right)}\tag{95}
$$

$$
= \prod_ {i = 1} ^ {k} \frac {h (x _ {T _ {i}} ^ {\prime} , x _ {S _ {i}} ^ {\prime}) q _ {S _ {i}} (x _ {S _ {i}} ^ {\prime})}{h (\bar {x} _ {T _ {i}} , x _ {S _ {i}} ^ {\prime}) q _ {S _ {i}} (x _ {S _ {i}} ^ {\prime})}\tag{96}
$$

$$
= \prod_ {i = 1} ^ {k} \frac {h (x _ {T _ {i}} ^ {\prime} , x _ {S _ {i}} ^ {\prime})}{h (\bar {x} _ {T _ {i}} , x _ {S _ {i}} ^ {\prime})}\tag{97}
$$

$$
= \frac {h (x)}{h (\bar {x})}.\tag{98}
$$

This implies that $h _ { \bar { x } , \mathcal { T } } ( x ; \mathcal { F } )$ is independent of $\tau$ and therefore F is path consistent. The final step is due to the fact that

$$
x _ {T _ {i + 1}} ^ {\prime} \cup x _ {S _ {i + 1}} ^ {\prime} = \bar {x} _ {T _ {i}} \cup x _ {S _ {i}} ^ {\prime},\tag{99}
$$

so that terms in between cancel with each other. We refer to (84) for the details of the derivation.

## B PROOFS FOR GENERAL CONDITIONING SETS

## B.1 Proof of Proposition 4.1

Proposition 4.1. For any conditioning set A such that $A _ { p } \subseteq A$ , the conditionals $\mathcal { F } = \{ f _ { T | S } ( x _ { T } , x _ { S } ) ~ | ~ ( T , S ) \in$ A} are consistent provided the following two conditions hold:

(a) The conditionals in ${ \mathcal { F } } _ { p }$ are consistent with a unique joint distribution q.

(b) The conditionals in $\mathcal { F } _ { A \backslash A _ { p } } = \{ f _ { T | S } ( x _ { T } , x _ { S } ) \ | \ ( T , S ) \in A \backslash A _ { p } \}$ are consistent with q. This can be verified using only $\mathcal { F } _ { p }$

Proof. By definition, $\mathcal { F }$ corresponds to a consistent joint distribution if there exists a joint distribution q such that for any $( T , S ) \in A _ { \mathrm { \Gamma } }$

$$
f _ {T | S} (x _ {T}, x _ {S}) = q (x _ {T} \mid x _ {S}).\tag{100}
$$

This implies that $\mathcal { F } _ { p } \subseteq \mathcal { F }$ must be consistent with joint distribution q. To show that q is unique, we observe that we can use an autoregressive recovery to recover q

$$
q (x) = q \left(x _ {1}\right) \prod_ {i = 2} ^ {d} q \left(x _ {i} \mid x _ {<   i}\right),\tag{101}
$$

$$
q (x) = f _ {1 | \emptyset} (x _ {1}) \prod_ {i = 2} ^ {d} f _ {i | <   i} (x _ {i}, x _ {<   i}),\tag{102}
$$

where we write $f _ { i \mid < i }$ in short for $f _ { \{ i \} | \{ 1 , . . . i - 1 \} }$ and $x _ { < i }$ in short for $\{ x _ { 1 } , \ldots , x _ { i - 1 } \}$ . Note that the right-hand side only depends on $\dot { f } _ { i | S } \in \mathcal { F } _ { p } ,$ . Therefore, q must be unique for each $\mathcal { F } _ { p }$ and this concludes a). Next, we can see that the first part of b) is straightforward from the definition. We will show that this condition can be verified with access to ${ \mathcal { F } } _ { p }$ . For any $f _ { T | S } \in \mathcal { F } _ { A \backslash A _ { p } }$ , from consistency with q, we have

$$
f _ {T | S} (x _ {T}, x _ {S}) = q (x _ {T} \mid x _ {S}) = \frac {q (x _ {T \cup S})}{q (x _ {S})}.\tag{103}
$$

The final step is from the fact that q is a valid distribution. Similar to above, if $\mathcal { F } _ { p }$ is consistent with q, we can write $q ( x _ { T } \mid x _ { S } )$ and $q ( x _ { S } )$ as a product of functions in ${ \mathcal { F } } _ { p }$ with an autoregressive recovery. For any $S = \{ s _ { 1 } , \ldots , s _ { k } \}$ ,

$$
q (x _ {S}) = q (x _ {s _ {1}}) \prod_ {i = 2} ^ {d} q (x _ {s _ {i}} \mid x _ {<   s _ {i}})\tag{104}
$$

$$
q (x _ {S}) = f _ {1 | \emptyset} (x _ {s _ {1}}) \prod_ {i = 2} ^ {d} f _ {\{s _ {i} \} | \{s _ {j} | j <   i \}} (x _ {s _ {i}}, x _ {<   s _ {i}})\tag{105}
$$

where we write $x _ { < s _ { i } } = \{ x _ { s _ { j } } \ | \ j < i \}$ for brevity. For a set $S = \{ s _ { 1 } , \ldots , s _ { k } \}$ where for any $i < j , s _ { i } < s _ { j }$ , we denote

$$
g (x, S, \mathcal {F} _ {p}) = f _ {1 | \emptyset} (x _ {s _ {1}}) \prod_ {i = 2} ^ {d} f _ {\{s _ {i} \} | \{s _ {j} | j <   i \}} (x _ {s _ {i}}, x _ {<   s _ {i}})\tag{106}
$$

as an autoregressive recovery for $q ( x _ { S } )$ starting from the variables $x _ { i }$ with the smallest index i to the largest index. We can see that every term in the right-hand side of the equation is in the form of $f _ { i | S }$ so it is a product of members of $\mathcal { F } _ { p }$ . Also, if $\mathcal { F } _ { p }$ is consistent with q, then we must have

$$
g (x, S, \mathcal {F} _ {p}) = q (x _ {S}).\tag{107}
$$

Finally, we conclude that if condition a) holds, then condition b) holds only when for any $f _ { T | S } \in \mathcal { F } _ { A \backslash A _ { p } }$

$$
f _ {T | S} (x _ {T}, x _ {S}) = q (x _ {T} \mid x _ {S}) = \frac {q (x _ {T \cup S})}{q (x _ {S})} = \frac {g (x , S \cup T , \mathcal {F} _ {p})}{g (x , S , \mathcal {F} _ {p})}.\tag{108}
$$

Since the final term depends only on $\mathcal { F } _ { p }$ , we can verify whether the condition b) holds using only ${ \mathcal { F } } _ { p }$

## B.2 Proofs of Theorem 4.4 and Theorem 4.6

Recall that Theorem 4.4 and Theorem 4.6 are given by

Theorem 4.4. A set offunctions ${ \mathcal { F } } _ { p }$ is consistent if and only if it is autoregressive path consistent. In particular, when $\mathcal { F } _ { p }$ is consistent, the joint distribution is given by $q ( \boldsymbol { x } ) = g _ { \sigma } ( \boldsymbol { x } ; \mathcal { F } _ { p } )$ for any permutation σ.

Theorem 4.6. If the set of conditionals $\mathcal { F } = \{ f _ { i | S } ( x _ { i } , x _ { S } ) | ( i , S ) \in \mathcal { A } \}$ is consistent with some joint, then F is swap consistent. Furthermore, when $\mathcal { F } = \mathcal { F } _ { p }$ , that is, F includes all conditionals, swap consistency also becomes suficient for consistency.

In this section, we will prove these theorems with the following plan

1. We will first show that autoregressive path consistency is a necessary condition for a consistent joint.

2. We will show that swap consistency is also a necessary condition for a consistent joint.

3. We will show that when $\mathcal { F } = \mathcal { F } _ { p }$ , swap consistency and autoregressive path consistency are equivalent.

4. Finally, when $\mathcal { F } = \mathcal { F } _ { p } ,$ , autoregressive path consistency and swap consistency are suficient condition for a consistent joint.

Note that, these four results altogether imply Theorem 4.4 and Theorem 4.6.

Proposition B.1. If $\mathcal { F } _ { p }$ corresponds to a consistent joint distribution then it has to be autoregressive path consistent.

Proof. Assume that ${ \mathcal { F } } _ { p }$ corresponds to a consistent joint distribution, then there exists a joint distribution q such that for any $f _ { i | S } \in \mathcal { F } _ { p } .$

$$
f _ {i | S} (x _ {i}, x _ {S}) = q (x _ {i} \mid x _ {S}).\tag{109}
$$

From its definition, an autoregressive path recovery with respect to a permutation σ is given by

$$
g _ {\sigma} (x; \mathcal {F} _ {p}) = \prod_ {i = 1} ^ {d} f _ {\sigma (i) | \sigma (<   i)} \bigl (x _ {\sigma (i)}, x _ {\sigma (<   i)} \bigr),\tag{110}
$$

where $f _ { \sigma ( i ) | \sigma ( < i ) } = f _ { \{ \sigma ( i ) \} | \{ \sigma ( 1 ) , \dots , \sigma ( i - 1 ) \} }$ and $\boldsymbol { x } _ { \sigma ( < i ) } = \left( x _ { \sigma ( 1 ) } , x _ { \sigma ( 2 ) } , \ldots , x _ { \sigma ( i - 1 ) } \right)$ . Substituting (109), we have

$$
g _ {\sigma} (x; \mathcal {F} _ {p}) = \prod_ {i = 1} ^ {d} q (x _ {\sigma (i)} \mid x _ {\sigma (<   i)}) = q (x),\tag{111}
$$

which is independent of the permutation σ. The final Equation holds since $q ( x )$ is a joint distribution so we can recover q with an autoregressive path. Therefore, we can conclude that if ${ \mathcal { F } } _ { p }$ corresponds to a consistent joint distribution then it is also autoregressive path consistent. □

Proposition B.2. If F corresponds to a consistent joint distribution then it has to be swap consistent.

Proof. Assume that $\mathcal { F }$ corresponds to a consistent joint distribution, then there exists a joint distribution q such that for any $f _ { i | S } \in \mathcal { F } _ { p }$

$$
f _ {i | S} (x _ {i}, x _ {S}) = q (x _ {i} \mid x _ {S}).\tag{112}
$$

The proof idea is based on the property that we can factorize a conditional distribution in diferent ways, where for any set S and $i , j \in [ d ] \setminus S$ , we have

$$
q (x _ {i}, x _ {j}, x _ {S}) = q (x _ {i} \mid x _ {j}, x _ {S}) q (x _ {j} \mid x _ {S}) q (x _ {S}),\tag{113}
$$

and

$$
q (x _ {i}, x _ {j}, x _ {S}) = q (x _ {j} \mid x _ {i}, x _ {S}) q (x _ {i} \mid x _ {S}) q (x _ {S}).\tag{114}
$$

As a result, we have

$$
q (x _ {i} \mid x _ {j}, x _ {S}) q (x _ {j} \mid x _ {S}) = q (x _ {j} \mid x _ {i}, x _ {S}) q (x _ {i} \mid x _ {S}).\tag{115}
$$

Substituting (112), we obtain

$$
f _ {i | S \cup \{j \}} (x _ {i}, x _ {S} \cup \{x _ {j} \}) f _ {j | S} (x _ {j}, x _ {S}) = f _ {j | S \cup \{i \}} (x _ {j}, x _ {S} \cup \{x _ {i} \}) f _ {i | S} (x _ {j}, x _ {S}),\tag{116}
$$

which implies that F is swap consistent, by definition.

Proposition B.3. $\mathcal { F } _ { p }$ is autoregressive path consistent if and only if it is swap consistent.

Proof. ⇒) Assume that ${ \mathcal { F } } _ { p }$ is autoregressive path consistent. For any set $S \subseteq [ d ]$ and $i , j \in [ d ] \backslash S .$ , we will show that ${ \mathcal { F } } _ { p }$ satisfies the condition for swap consistency for $( S , i , j )$ . First, we write $S = \{ s _ { 1 } , s _ { 2 } , . . . , s _ { k } \}$ and $T = [ d ] \setminus ( S \cup \{ i , j \} ) = \{ t _ { 1 } , t _ { 2 } , \dotsc , t _ { d - k - 2 } \}$ . We consider a permutation $\sigma : [ d ]  [ d ]$ 2

$$
\sigma (m) = \left\{ \begin{array}{l l} s _ {m} & \text { if } 1 \leqslant m \leqslant k, \\ i & \text { if } m = k + 1, \\ j & \text { if } m = k + 2, \\ t _ {m - k - 2} & \text { if } k + 3 \leqslant m \leqslant d. \end{array} \right.\tag{117}
$$

Equivalently, in one-line notation,

$$
\sigma = \left(s _ {1}, s _ {2}, \ldots , s _ {k}, i, j, t _ {1}, t _ {2}, \ldots , t _ {d - k - 2}\right).\tag{118}
$$

Alternately, define $\sigma ^ { \prime }$ by swapping the i and $j ,$ ,

$$
\sigma^ {\prime} = \left(s _ {1}, s _ {2}, \dots , s _ {k}, j, i, t _ {1}, t _ {2}, \dots , t _ {d - k - 2}\right).\tag{119}
$$

By autoregressive path consistency, we must have,

$$
g _ {\sigma} (x; \mathcal {F} _ {p}) = g _ {\sigma^ {\prime}} (x; \mathcal {F} _ {p}),\tag{120}
$$

$$
\prod_ {l = 1} ^ {d} f _ {\sigma (l) | \sigma (<   l)} (x _ {\sigma (l)}, x _ {\sigma (<   l)}) = \prod_ {l = 1} ^ {d} f _ {\sigma^ {\prime} (l) | \sigma^ {\prime} (<   l)} (x _ {\sigma^ {\prime} (l)}, x _ {\sigma^ {\prime} (<   l)}).\tag{121}
$$

Note that the terms for $l \leqslant k$ and $l \geqslant k + 3$ are equal on both sides, i.e.,

$$
f _ {\sigma (l) | \sigma (<   l)} (x _ {\sigma (l)}, x _ {\sigma (<   l)}) = f _ {\sigma^ {\prime} (l) | \sigma^ {\prime} (<   l)} (x _ {\sigma^ {\prime} (l)}, x _ {\sigma^ {\prime} (<   l)}),\tag{122}
$$

which follows by the definition of σ and $\sigma ^ { \prime }$ . As a result, these terms cancel each other and we are left with

$$
\prod_ {l = k + 1} ^ {k + 2} f _ {\sigma (l) | \sigma (<   l)} (x _ {\sigma (l)}, x _ {\sigma (<   l)}) = \prod_ {l = k + 1} ^ {k + 2} f _ {\sigma^ {\prime} (l) | \sigma^ {\prime} (<   l)} (x _ {\sigma^ {\prime} (l)}, x _ {\sigma^ {\prime} (<   l)}),\tag{123}
$$

$$
f _ {i | S} (x _ {i}, x _ {S}) f _ {j | S \cup \{i \}} (x _ {j}, x _ {S} \cup \{x _ {i} \}) = f _ {j | S} (x _ {j}, x _ {S}) f _ {i | S \cup \{j \}} (x _ {i}, x _ {S} \cup \{x _ {j} \}).\tag{124}
$$

Since this holds for any $( S , i , j )$ , we conclude that $\mathcal { F } _ { p }$ is swap consistent.

$\left. \right)$ Assume that ${ \mathcal { F } } _ { p }$ is swap consistent. We will show that it is also autoregressive path consistent. Our strategy is to show that swap consistency implies that for any permutation σ, if we swap any output of two consecutive indices e.g. $\sigma ^ { \prime } ( k + 1 ) = \sigma ( k ) , \sigma ^ { \prime } ( k ) = \sigma ( k + 1 )$ and keep the rest of the permutation to be the same, then this new permutation $\sigma ^ { \prime }$ would still lead to the same autoregressive recovery. In particular, for any σ, define $\sigma ^ { \prime }$ as

$$
\sigma^ {\prime} (m) = \left\{ \begin{array}{l l} \sigma (m) & \text { if } m \notin \{k, k + 1 \}, \\ \sigma (k + 1) & \text { if } m = k, \\ \sigma (k) & \text { if } m = k + 1. \end{array} \right.\tag{125}
$$

Here, we have that $x _ { \sigma } ( m ) = x _ { \sigma } ^ { \prime } ( m )$ for any $m \not \in \{ k , k + 1 \}$ and that $x _ { < \sigma ( m ) } = x _ { < \sigma ^ { \prime } ( m ) }$ for any m $\neq k + 1$ . Then,

$$
g _ {\sigma^ {\prime}} (x; \mathcal {F} _ {p}) = \prod_ {l = 1} ^ {d} f _ {\sigma^ {\prime} (l) | \sigma^ {\prime} (<   l)}\tag{126}
$$

$$
= \Bigg (\prod_ {l \neq k, k + 1} f _ {\sigma^ {\prime} (l) | \sigma^ {\prime} (<   l)} \Bigg) \cdot f _ {\sigma^ {\prime} (k) | \sigma^ {\prime} (<   k)} \cdot f _ {\sigma^ {\prime} (k + 1) | \sigma^ {\prime} (<   k + 1)}\tag{127}
$$

$$
= \Big (\prod_ {l \neq k, k + 1} f _ {\sigma (l) | \sigma (<   l)} \Big) \cdot f _ {\sigma (k + 1) | \sigma (<   k)} \cdot f _ {\sigma (k) | \sigma (<   k) \cup \{\sigma (k + 1) \}},\tag{128}
$$

where we omitted the input of each function f for simplicity. Note that, by swap consistency, we know that

$$
\begin{array}{r l} f _ {\sigma (k + 1) | \sigma (<   k)} \cdot f _ {\sigma (k) | \sigma (<   k) \cup \{\sigma (k + 1) \}} & = f _ {\sigma (k) | \sigma (<   k)} \cdot f _ {\sigma (k + 1) | \sigma (k) \cup \{\sigma (<   k) \}} \\ & = f _ {\sigma (k) | \sigma (<   k)} \cdot f _ {\sigma (k + 1) | \sigma (<   k + 1)}. \end{array}\tag{129}
$$

(130)

Substituting into (128), we have

$$
g _ {\sigma^ {\prime}} (x; \mathcal {F} _ {p}) = \Big (\prod_ {l \neq k, k + 1} f _ {\sigma (l) | \sigma (<   l)} \Big) \cdot f _ {\sigma (k) | \sigma (<   k)} \cdot f _ {\sigma (k + 1) | \sigma (<   k + 1)} = \prod_ {l = 1} ^ {d} f _ {\sigma (l) | \sigma (<   l)} = g _ {\sigma} (x; \mathcal {F} _ {p}).\tag{131}
$$

We can conclude that $\sigma , \sigma ^ { \prime }$ leads to the same autoregressive recovery. Therefore, swap consistency implies that swapping the output of any two consecutive indices in the permutation does not change the output of the autoregressive recovery of a new permutation. However, we note that we can achieve any permutation from any starting permutation by applying a sequence of these swaps. Thus, every permutation must have the same autoregressive recovery and ${ \mathcal { F } } _ { p }$ must be autoregressive path consistent. □

Proposition B.4. $I f _ { \mathbf { \alpha } } \mathcal { F } _ { p }$ is autoregressive path consistent then $\mathcal { F } _ { p }$ corresponds to a consistent joint distribution.

Proof. Our proof is divided into two parts; first, we will show that the output of the autoregressive recovery $q ( x ) = g _ { \sigma } ( x ; \mathcal { F } _ { p } )$ is a valid distribution, second, we will show that $q$ with consistent with any conditionals $f _ { i | S } ( x _ { i } , x _ { S } )$ . Let σ be an identity permutation where $\sigma ( i ) = i$ . The autoregressive path recovery is given by

$$
g _ {\sigma} (x; \mathcal {F} _ {p}) = \prod_ {l = 1} ^ {d} f _ {l | <   l} (x _ {l}, x _ {<   l}).\tag{132}
$$

We denote this as $q ( x )$ . We will show that q is a valid joint distribution by showing that $q ( x ) > 0$ for any x and the sum of $q ( x )$ over all possible values of x is 1 (the similar result also holds for the continuous setting where we replace the sum with an integration). The first point is trivial since $f _ { l | < l } ( x _ { l } , x _ { < l } ) \geqslant 0$ for any l since $f _ { l | < l }$ is a conditional distribution. On the second point,

$$
\begin{array}{l} \sum_ {x} q (x) = \sum_ {x _ {1}, x _ {2}, \dots , x _ {d}} f _ {1 | \emptyset} (x _ {1}) f _ {2 | 1} (x _ {2}, x _ {1}) \dots f _ {d | <   d} (x _ {d}, x _ {<   d}) \\ = \sum_ {x _ {1}} f _ {1 | \emptyset} (x _ {1}) \left(\sum_ {x _ {2}} f _ {2 | 1} (x _ {2}, x _ {1}) \dots \left(\sum_ {x _ {d - 1}} f _ {d - 1 | <   d - 1} (x _ {d - 1}, x _ {<   d - 1}) \left(\sum_ {x _ {d}} f _ {d | <   d} (x _ {d}, x _ {<   d})\right) \dots\right) \dots\right) \end{array}\tag{133}
$$

(134)

Since $f _ { l | < l }$ are conditional distributions, we know that for any fixed $\bar { x } _ { < l } .$ , we have $\begin{array} { r } { \sum _ { x _ { l } } f _ { l | < l } ( x _ { l } , \bar { x } _ { < l } ) = 1 } \end{array}$ . Therefore, we can start from the deepest term in the bracket, $\begin{array} { r } { \sum _ { x _ { d } } f _ { d | < d } ( x _ { d } , x _ { < d } ) = 1 } \end{array}$ , and then work backward. Now, we have

$$
\sum_ {x} q (x) = \sum_ {x _ {1}} f _ {1 | \emptyset} (x _ {1}) \left(\sum_ {x _ {2}} f _ {2 | 1} (x _ {2}, x _ {1}) \dots \left(\sum_ {x _ {d - 1}} f _ {d - 1 | <   d - 1} (x _ {d - 1}, x _ {<   d - 1})\right) \dots\right).\tag{135}
$$

Using the same argument, the summation over $x _ { d - 1 }$ for each fixed $\bar { x } _ { < d - 1 }$ would be 1 and we can keep doing this until we reach the first term. Thus, we must have

$$
\sum_ {x} q (x) = 1,\tag{136}
$$

which concludes that $q ( x )$ is a valid joint distribution. Next, we will show that $q$ is consistent with any conditional $f _ { i | S } \in \mathcal { F } _ { p } .$ , that is, we need to show that for any $x _ { i } .$ , x<sub>S</sub>

$$
f _ {i | S} (x _ {i}, x _ {S}) = q (x _ {i}, x _ {S}).\tag{137}
$$

First, we note that the conditional $q ( x _ { i } | x _ { S } )$ is defined as

$$
q (x _ {i} | x _ {S}) = \frac {q (x _ {S \cup \{i \}})}{q (x _ {S})},\tag{138}
$$

where the marginal $q ( x _ { S } )$ is computed by

$$
q (x _ {S}) = \sum_ {x _ {[ d ] \setminus S}} q (x _ {S}, x _ {[ d ] \setminus S}).\tag{139}
$$

Denote the set $S = \{ s _ { 1 } , s _ { 2 } , . . . , s _ { k } \}$ . Construct a permutation $\sigma : [ d ]  [ d ]$ such that i) the first k elements are the elements of S, i.e. $\sigma ( i ) = s _ { i }$ for all $i \in [ k ] , \operatorname { i i } )$ the next element is $i , \sigma ( k + 1 ) = i , \operatorname { i i i } )$ the remaining elements are the indices not in $S \cup \{ i \}$ , denoted by $T = [ d ] \setminus ( S \cup \{ i \} )$ ), in any order. With this permutation, we can express $q ( x _ { S \cup \{ i \} } )$ as

$$
q (x _ {S \cup \{i \}}) = \sum_ {x _ {T}} q (x)\tag{140}
$$

$$
= \sum_ {x _ {T}} \left(\prod_ {l = 1} ^ {d} f _ {l | <   l} (x _ {l}, x _ {<   l})\right)\tag{141}
$$

$$
= \sum_ {x _ {T}} \left(\prod_ {l = 1} ^ {d} f _ {\sigma (l) | <   \sigma (<   l)} \left(x _ {\sigma (l)}, x _ {\sigma (<   l)}\right)\right),\tag{142}
$$

where $x _ { T }$ denotes the variables $x _ { j }$ for $j ~ \in ~ T$ , and $\sigma ( < \ l ) \ = \ \{ \sigma ( 1 ) , \sigma ( 2 ) , . . . , \sigma ( l \mathrm { ~ - ~ } 1 ) \}$ . Here, we use the autoregressive path consistency property to ensure that the term above equals to q(x) defined earlier with an identity permutation. Breaking down the product inside the summation, we have

$$
\prod_ {l = 1} ^ {d} f _ {\sigma (l) | <   \sigma (<   l)} = \left(\prod_ {l = 1} ^ {k} f _ {\sigma (l) | <   \sigma (<   l)}\right) \cdot f _ {i | S} \cdot \left(\prod_ {l = k + 2} ^ {d} f _ {\sigma (l) | <   \sigma (<   l)}\right),\tag{143}
$$

where we drop the input of each function for simplicity. We note that the first term only involves variables in S while the second term is $f _ { i | S }$ so that we can factorize the first and the second term from the sum,

$$
\begin{array}{l} q (x _ {S \cup \{i \}}) = \sum_ {x _ {T}} \left(\prod_ {l = 1} ^ {d} f _ {\sigma (l) | <   \sigma (<   l)} (x _ {\sigma (l)}, x _ {\sigma (<   l)})\right) \\ = \left(\prod_ {l = 1} ^ {k} f _ {\sigma (l) | <   \sigma (<   l)}\right) \cdot f _ {i | S} \cdot \sum_ {x _ {T}} \left(\prod_ {l = k + 2} ^ {d} f _ {\sigma (l) | <   \sigma (<   l)}\right). \end{array}\tag{144}
$$

(145)

Similarly to when we were showing that the sum of $q ( x )$ over all possible x is one, we will show that

$$
\sum_ {x _ {T}} \Big (\prod_ {l = k + 2} ^ {d} f _ {\sigma (l) | <   \sigma (<   l)} \Big) = 1.\tag{146}
$$

We can see this by expanding it as

$$
\sum_ {x _ {\sigma (k + 2)}} f _ {\sigma (k + 2) | \sigma (<   k + 2)} (x _ {\sigma (k + 2)}, x _ {\sigma (<   k + 2)}) \Bigg (\dots \Big (\dots \sum_ {x _ {\sigma (d)}} f _ {\sigma (d) | \sigma (<   d)} (x _ {\sigma (d)}, x _ {\sigma (<   d)}) \Big) \dots \Bigg),\tag{147}
$$

where we can use the same argument that for any $l ,$ and any fixed $\bar { x } _ { \sigma ( < l ) }$

$$
\sum_ {x _ {\sigma (l)}} f _ {\sigma (l) | \sigma (<   l)} \left(x _ {\sigma (l)}, \bar {x} _ {\sigma (<   l))}\right) = 1.\tag{148}
$$

Finally, we conclude that

$$
q (x _ {S \cup \{i \}}) = \left(\prod_ {l = 1} ^ {k} f _ {\sigma (l) | <   \sigma (<   l)} (x _ {\sigma (l)}, x _ {\sigma (<   l)})\right) \cdot f _ {i | S} (x _ {i}, x _ {S})  .\tag{149}
$$

Similarly, to compute the marginal $q ( x _ { S } )$ , we sum over both $x _ { i }$ and $x _ { T } ;$

$$
q (x _ {S}) = \sum_ {x _ {i}} \sum_ {x _ {T}} q (x)\tag{150}
$$

$$
= \sum_ {x _ {i}} \left(\prod_ {l = 1} ^ {k} f _ {\sigma (l) | <   \sigma (<   l)} (x _ {\sigma (l)}, x _ {\sigma (<   l)})\right) \cdot f _ {i | S} (x _ {i}, x _ {S})\tag{151}
$$

$$
= \left(\prod_ {l = 1} ^ {k} f _ {\sigma (l) | <   \sigma (<   l)} (x _ {\sigma (l)}, x _ {\sigma (<   l)})\right) \cdot \sum_ {x _ {i}} f _ {i | S} (x _ {i}, x _ {S})\tag{152}
$$

$$
= \left(\prod_ {l = 1} ^ {k} f _ {\sigma (l) | <   \sigma (<   l)} (x _ {\sigma (l)}, x _ {\sigma (<   l)})\right).\tag{153}
$$

Again, the final line holds from the fact that for a fixed $\begin{array} { r } { { \bar { x } } _ { S } , \sum _ { x _ { i } } f _ { i | S } ( x _ { i } , { \bar { x } } _ { S } ) = 1 } \end{array}$ . Now, we can compute the conditional probability $q ( x _ { i } | x _ { S } )$ :

$$
q (x _ {i} | x _ {S}) = \frac {q (x _ {S \cup \{i \}})}{q (x _ {S})} = f _ {i | S} (x _ {i}, x _ {S}).
$$

Thus, we have shown that $q ( x _ { i } | \boldsymbol { x } _ { S } ) = f _ { i | S } ( x _ { i } , \boldsymbol { x } _ { S } )$ for all i and $S ,$ confirming that the constructed q satisfies the required consistency condition. □

## B.3 Proof of Proposition 4.7

Proposition 4.7. The set of functions $\{ f _ { i | S } ( x _ { i } , x _ { S } ) ~ | ~ S \subseteq [ d ] , i \in [ d ] , i \not \in { \cal S } \}$ for a discrete set X with $| { \mathcal { X } } | = K$ can be equivalently written as a set function $\rho : { \mathcal { C } } \to \mathbb { R } ^ { K }$ where:

$$
\rho (C (x, i, S)) _ {v} = f _ {i | S} (x _ {i} = v, x _ {S}).
$$

Proof. Recall the definition of C in (21) as :

$$
C (x, i, S) := \{(i, j, x _ {j}) | j \in S \} \cup \{(i, j) | j \not \in S \}.\tag{154}
$$

First, observe that $C ( x ^ { 1 } , i , S ) = C ( x ^ { 2 } , i , S )$ for all $x _ { 1 } , x _ { 2 }$ , such that $( x _ { 1 } ) _ { S } = ( x _ { 2 } ) _ { S }$ . Thus, $C ( x , i , S )$ only depends on $( x _ { S } , i , S )$ . Hence, let us use $C ( x _ { S } , i , S )$ for $C ( x , i , S )$

Next, define $g ( x _ { S } , i , S ) \in \mathbb { R } ^ { K }$ as

$$
g (x _ {S}, i, S) _ {v} := f _ {i | S} (x _ {i} = v, x _ {S}).\tag{155}
$$

We can readily see that g uniquely defines $\{ f _ { i | S } \}$ . Now we will prove that $C ( x _ { S } , i , S )$ uniquely defines $( x _ { S } , i , S )$ i.e. there exists $C ^ { - 1 }$ such that $C ^ { - 1 } C ( x _ { S } , i , S ) = ( x _ { S } , i , S )$ . Suppose on the contrary that there exists two tuples $( x _ { S ^ { 1 } } ^ { 1 } , i ^ { 1 } , S ^ { 1 } ) , ( x _ { S ^ { 2 } } ^ { 2 } , i ^ { 2 } , S ^ { 2 } )$ such that $C ( x _ { { \cal S } ^ { 1 } } ^ { 1 } , i ^ { 1 } , { \cal S } ^ { 1 } ) = \bar { C } ( x _ { { \cal S } ^ { 2 } } ^ { 2 } , i ^ { 2 } , { \cal S } ^ { 2 } )$ . Since $\{ i : ( i , j ) \in C ( x _ { S } , i , S ) \} = \{ i \}$ $\{ j : ( i , j ) \overset { \sim } { \in } C ( x _ { S } , i , S ) \} = [ d ] / S$ , thus $i ^ { 1 } = i ^ { 2 }$ and $S ^ { 1 } = S ^ { 2 }$ . Finally $\{ ( j , x _ { j } ) : ( i , j , x _ { j } ) \in C ( x _ { S } , i , S ) \} = x _ { S }$ , thus $x _ { S } ^ { 1 } = x _ { S } ^ { 2 }$ . Hence there exists $\stackrel { \cdot \cdot } { \rho } = g \cdot C ^ { - 1 }$ such that $\rho ( C ( x , i , S ) ) _ { v } = \rho ( C ( x , i , S ) ) _ { v } = f _ { i | S } ( x _ { i } = v , x _ { S } )$

## B.4 Proof of Proposition 4.8

Proposition 4.8. For any set of conditionals $\{ f _ { i | S } ( x _ { i } , x _ { S } ) ~ | ~ S \subset [ d ] , i \in [ d ] , i \not \in { \cal S } \}$ there exists some $g : \mathbb { R } ^ { D } $ R<sup>K</sup><sub>+</sub> and $w _ { i , j , k } , w _ { i , j } \in \mathbb { R } ^ { D } \ f o r \ i , j \in [ d ] , k \in \mathcal { X }$ such that

$$
f _ {i | S} (x _ {i} = v, x _ {S}) = g (\psi_ {i} (x _ {S})) _ {v},\tag{22}
$$

where $\begin{array} { r } { \psi _ { i } ( x _ { S } ) = \sum _ { j \in S } w _ { i , j , x _ { j } } + \sum _ { j \notin S } w _ { i , j } . } \end{array}$

Proof. From Proposition 4.7, there exists $\rho : { \mathcal { C } }  \mathbb { R } ^ { K }$ where $\rho ( C ( x , i , S ) ) _ { v } = f _ { i | S } ( x _ { i } = v , x _ { S } )$ . Then, using the result in Zaheer et al. (2017, Theorem 2), ρ can be decomposed as $\begin{array} { r } { \rho ( C ) = g ( \sum _ { c \in C } \phi ( c ) ) } \end{array}$ for some function g. Letting $\phi ( c ) = w _ { c } \in \mathbb { R } ^ { D }$ , we have $\begin{array} { r } { \rho ( C ) = g ( \sum _ { c \in C } w _ { c } ) } \end{array}$ . Since $C ( x _ { S } , i , S ) = \{ ( i , j , \overset { \sim } { x _ { j } } ) | j \in S \} \cup \{ ( i , j ) | j \notin S \}$ , we have $\begin{array} { r } { \rho ( C ( x _ { S } , i , S ) ) = g ( \sum _ { j \in S } w _ { i , j , x _ { j } } + \sum _ { j \notin S } w _ { i , j } ) } \end{array}$ which concludes the proof. □

## B.5 Proof of Theorem 4.9

Theorem B.5. Let $g ( z ) _ { v } = \exp ( w _ { v } ^ { \top } z ) / \sum _ { k = 1 } ^ { K } \exp ( w _ { k } ^ { \top } z )$ for some parameters $w _ { k } \in \mathbb { R } ^ { D }$ for each $k \in [ K ]$ where $K = 2$ . The set of conditionals $\{ f _ { i | S } ( x _ { i } , x _ { S } ) ~ | ~ S \subset [ d ] , i \in [ d ] , i \not \in S \}$ parameterized by

$$
f _ {i | S} (x _ {i} = k, x _ {S}) = g (\psi_ {i} (x _ {S})) _ {k},\tag{156}
$$

where

$$
\psi_ {i} (x _ {S}) = \sum_ {j \in S} z _ {i, j, x _ {k}} + \sum_ {j \not \in S} z _ {i, j},\tag{157}
$$

correspond to a consistent joint distribution only when the joint distribution can be factorized into independent subsets of variables of sizes $\begin{array} { r } { \boldsymbol { { 1 } } , \boldsymbol { { \mathcal { Z } } } , } \end{array}$ or at least 3 where for subsets of size at least 3, the distribution has to be simple and depends only on the counts of the diferent values in the subset. Formally, p(x) can be factorized as

$$
p (x) = \prod_ {\{v \} \in V} p (x _ {v}) \prod_ {\{u, v \} \in E} p (x _ {u}, x _ {v}) \prod_ {C \in \mathcal {C}} p (x _ {C}).\tag{158}
$$

Here $V , E , { \mathcal { C } }$ are partitions of the index set [d] into a subset of size 1,2 and at least 3 respectively

$$
[ d ] = \bigcup_ {v \in V} \{v \} \cup \bigcup_ {\{u, v \} \in E} \{u, v \} \cup \bigcup_ {C \in \mathcal {C}} C.\tag{159}
$$

For any $C \in { \mathcal { C } } _ { i }$ , the distribution p(x<sub>C</sub>) has a specific simple form given by

$$
p (x _ {C}) = f _ {C} (\operatorname{count} (x _ {C}, 1), \dots \operatorname{count} (x _ {C}, K)),\tag{160}
$$

for some function $f _ { C }$ and count $\begin{array} { r } { ( x _ { C } , k ) = \sum _ { c \in C } \mathbb { I } ( x _ { c } = k ) } \end{array}$ . As a result, the variables within C are interchangeable.

Proof. Assume that the set of conditionals is parameterized as in equations (156), (157). corresponds to a consistent joint distribution $p .$ Then for any $i , S$ we have

$$
f _ {i | S} (x _ {i}, x _ {S}) = p (x _ {i} \mid x _ {S}),\tag{161}
$$

We will show that $p ( x )$ can be factorized as in the Theorem above. We break down our proof into 2 parts,

1. Step 1: By using the swap consistency condition and solving the equations with this specific parameterization, we can show that for any pair $i , j \in [ d ]$ , one of the following must hold

(a) $x _ { i } , x _ { j }$ are independent to each other

(b) $x _ { i } , x _ { j }$ are independent of other variables $x _ { S }$

(c) $x _ { i } , x _ { j }$ can be exchanged.

2. Step 2: We will show that the conditions from Step 1 implies that we can factorize $p ( x )$ as desired.

## Step 1: Deriving the conditions for any pair $( i , j )$

We first start with writing $p ( x _ { i } \mid x _ { S } )$ in terms of our parameterization. Recall that we parameterize

$$
\psi_ {i} (x _ {S}) = \sum_ {j \in S} z _ {i, j, x _ {k}} + \sum_ {j \not \in S} z _ {i, j},\tag{162}
$$

so we have

$$
w _ {k} ^ {\top} \psi_ {i} (x _ {S}) = w _ {k} ^ {\top} \big (\sum_ {j \in S} z _ {i, j, x _ {j}} + \sum_ {j \not \in S} z _ {i, j} \big)\tag{163}
$$

$$
= \sum_ {j \in S} w _ {k} ^ {\top} z _ {i, j, x _ {j}} + \sum_ {j \not \in S} w _ {k} ^ {\top} z _ {i, j}\tag{164}
$$

$$
= \sum_ {j \in S} w _ {k} ^ {\top} (z _ {i, j, x _ {j}} - z _ {i, j}) + \sum_ {j = 1} ^ {d} w _ {k} ^ {\top} z _ {i, j}.\tag{165}
$$

Let $v _ { i , j , x _ { j } } ^ { k } = w _ { k } ^ { \top } ( z _ { i , j , x _ { j } } - z _ { i , j } )$ and $\begin{array} { r } { \boldsymbol { v } _ { i } ^ { k } = \sum _ { j = 1 } ^ { d } \boldsymbol { w } _ { k } ^ { \top } \boldsymbol { z } _ { i , j } } \end{array}$ , we also denote $\phi _ { i } ( x _ { S } ) _ { k } = w _ { k } ^ { \top } \psi _ { i } ( x _ { S } )$ . Then, we have

$$
\phi_ {i} (x _ {S}) _ {k} = w _ {k} ^ {\top} \psi_ {i} (x _ {S}) = \sum_ {j \in S} v _ {i, j, x _ {j}} ^ {k} + v _ {i} ^ {k}.\tag{166}
$$

Thus $p ( x _ { i } | x _ { S } )$ is given as

$$
p (x _ {i} | x _ {S}) = \frac {\exp (\phi_ {i} (x _ {S}) _ {x _ {i}})}{\sum_ {k = 1} ^ {K} \exp (\phi_ {i} (x _ {S}) _ {k})} = \frac {\exp (\sum_ {j \in S} v _ {i , j , x _ {j}} ^ {x _ {i}} + v _ {i} ^ {x _ {i}})}{\sum_ {k = 1} ^ {K} \exp (\sum_ {j \in S} v _ {i , j , x _ {j}} ^ {k} + v _ {i} ^ {k})}.\tag{167}
$$

For consistency, using the swap consistency condition (Theorem 4.6), we require that

$$
p (x _ {i}, x _ {j} | x _ {S}) = p (x _ {j} | x _ {S}, x _ {i}) p (x _ {i} | x _ {S}) = p (x _ {i} | x _ {S}, x _ {j}) p (x _ {i} | x _ {S}).\tag{168}
$$

Substituting the parameterization of the conditionals above into these equations, we have

$$
\mathrm{LHS}: p (x _ {j} \mid x _ {S}, x _ {i}) \times p (x _ {i} \mid x _ {S}) = \left[ \frac {\exp (\phi_ {j} (x _ {S}) _ {x _ {j}} + v _ {j , i , x _ {i}} ^ {x _ {j}})}{\sum_ {k = 1} ^ {K} \exp (\phi_ {j} (x _ {S}) _ {k} + v _ {j , i , x _ {i}} ^ {k})} \right] \times \left[ \frac {\exp (\phi_ {i} (x _ {S}) _ {x _ {i}})}{\sum_ {k = 1} ^ {K} \exp (\phi_ {i} (x _ {S}) _ {k})} \right],\tag{169}
$$

$$
\mathrm{RHS}: p (x _ {i} \mid x _ {S}, x _ {j}) \times p (x _ {j} \mid x _ {S}) = \left[ \frac {\exp (\phi_ {i} (x _ {S}) _ {x _ {i}} + v _ {i , j , x _ {j}} ^ {x _ {i}})}{\sum_ {k = 1} ^ {K} \exp (\phi_ {i} (x _ {S}) _ {k} + v _ {i , j , x _ {j}} ^ {k})} \right] \times \left[ \frac {\exp (\phi_ {j} (x _ {S}) _ {x _ {j}})}{\sum_ {k = 1} ^ {K} \exp (\phi_ {j} (x _ {S}) _ {k})} \right].\tag{170}
$$

By the equality of these two expressions, we get

$$
\left[ \frac {\exp (\phi_ {j} (x _ {S}) _ {x _ {j}} + v _ {j , i , x _ {i}} ^ {x _ {j}})}{\sum_ {k = 1} ^ {K} \exp (\phi_ {j} (x _ {S}) _ {k} + v _ {j , i , x _ {i}} ^ {k})} \right] \times \left[ \frac {\exp (\phi_ {i} (x _ {S}) _ {x _ {i}})}{\sum_ {k = 1} ^ {K} \exp (\phi_ {i} (x _ {S}) _ {k})} \right]\tag{171}
$$

$$
= \left[ \frac {\exp (\phi_ {i} (x _ {S}) _ {x _ {i}} + v _ {i , j , x _ {j}} ^ {x _ {i}})}{\sum_ {k = 1} ^ {K} \exp (\phi_ {i} (x _ {S}) _ {k} + v _ {i , j , x _ {j}} ^ {k})} \right] \times \left[ \frac {\exp (\phi_ {j} (x _ {S}) _ {x _ {j}})}{\sum_ {k = 1} ^ {K} \exp (\phi_ {j} (x _ {S}) _ {k})} \right].\tag{172}
$$

Rearranging:

$$
\begin{array}{c} \frac {\exp \left(v _ {j , i , x _ {i}} ^ {x _ {j}}\right)}{\left(\sum_ {k = 1} ^ {K} \exp \left(\phi_ {j} (x _ {S}) _ {k} + v _ {j , i , x _ {i}} ^ {k}\right)\right) \times \left(\sum_ {k = 1} ^ {K} \exp \left(\phi_ {i} (x _ {S}) _ {k}\right)\right)} \\ = \frac {\exp (v _ {i , j , x _ {j}} ^ {x _ {i}})}{\left(\sum_ {k = 1} ^ {K} \exp (\phi_ {i} (x _ {S}) _ {k} + v _ {i , j , x _ {j}} ^ {k})\right) \times \left(\sum_ {k = 1} ^ {K} \exp (\phi_ {j} (x _ {S}) _ {k})\right)} \end{array}\tag{173}
$$

(174)

Cross-multiplying the denominator:

$$
\begin{array}{l} \frac {\left(\sum_ {k = 1} ^ {K} \exp \left(\phi_ {j} (x _ {S}) _ {k} + v _ {j , i , x _ {i}} ^ {k}\right)\right) \times \left(\sum_ {k = 1} ^ {K} \exp \left(\phi_ {i} (x _ {S}) _ {k}\right)\right)}{\exp \left(v _ {j , i , x _ {i}} ^ {x _ {j}}\right)} \\ = \frac {\left(\sum_ {k = 1} ^ {K} \exp (\phi_ {i} (x _ {S}) _ {k} + v _ {i , j , x _ {j}} ^ {k})\right) \times \left(\sum_ {k = 1} ^ {K} \exp (\phi_ {j} (x _ {S}) _ {k})\right)}{\exp (v _ {i , j , x _ {j}} ^ {x _ {i}})} \end{array}\tag{175}
$$

(176)

Simplifying:

$$
\Big (\sum_ {k = 1} ^ {K} \exp \big (\phi_ {j} (x _ {S}) _ {k} + v _ {j, i, x _ {i}} ^ {k} - v _ {j, i, x _ {i}} ^ {x _ {j}} \big) \Big) \times \Big (\sum_ {k = 1} ^ {K} \exp (\phi_ {i} (x _ {S}) _ {k}) \Big)\tag{177}
$$

$$
= \Big (\sum_ {k = 1} ^ {K} \exp (\big (\phi_ {i} (x _ {S}) _ {k} + v _ {i, j, x _ {j}} ^ {k} - v _ {i, j, x _ {j}} ^ {x _ {i}}) \big) \Big) \times \left(\sum_ {k = 1} ^ {K} \exp (\phi_ {j} (x _ {S}) _ {k})\right)\tag{178}
$$

$$
\frac {\left(\sum_ {k = 1} ^ {K} \exp \left(\phi_ {j} (x _ {S}) _ {k} + v _ {j , i , x _ {i}} ^ {k} - v _ {j , i , x _ {i}} ^ {x _ {j}}\right)\right)}{\sum_ {k = 1} ^ {K} \exp (\phi_ {j} (x _ {S}) _ {k})} = \frac {\left(\sum_ {k = 1} ^ {K} \exp \left(\phi_ {i} (x _ {S}) _ {k} + v _ {i , j , x _ {j}} ^ {k} - v _ {i , j , x _ {j}} ^ {x _ {i}}\right)\right)}{\sum_ {k = 1} ^ {K} \exp (\phi_ {i} (x _ {S}) _ {k})}\tag{179}
$$

Expanding $\phi _ { j } ( x _ { S } ) , \phi _ { i } ( x _ { S } )$ the conditions for consistency are summarized as follows.

For all $i , j \in [ d ] , i \neq j , x _ { i } , x _ { j } \in [ K ] , S \subseteq [ d ] / \{ i , j \} , x _ { S } \in [ K ] ^ { | S | }$ , we require

$$
\frac {\sum_ {k = 1} ^ {K} \exp \left(\sum_ {m \in S} v _ {j , m , x _ {m}} ^ {k} + v _ {j} ^ {k} + v _ {j , i , x _ {i}} ^ {k} - v _ {j , i , x _ {i}} ^ {x _ {j}}\right)}{\sum_ {k = 1} ^ {K} \exp (\sum_ {m \in S} v _ {j , m , x _ {m}} ^ {k} + v _ {j} ^ {k})} = \frac {\sum_ {k = 1} ^ {K} \exp \left(\sum_ {m \in S} v _ {i , m , x _ {m}} ^ {k} + v _ {i} ^ {k} + v _ {i , j , x _ {j}} ^ {k} - v _ {i , j , x _ {j}} ^ {x _ {i}}\right)}{\sum_ {k = 1} ^ {K} \exp (\sum_ {m \in S} v _ {i , m , x _ {m}} ^ {k} + v _ {i} ^ {k})}.\tag{180}
$$

For the rest of the proof, we consider the binary variable setting, $K = 2$

Notations : In the rest of the proof, the following notations will be used frequently.

$$
u _ {i, j, k} = v _ {i, j, k} ^ {2} - v _ {i, j, k} ^ {1}
$$

$$
u _ {i} = v _ {i} ^ {2} - v _ {i} ^ {1}\tag{181}
$$

$$
y _ {k} = \mathbb {I} (x _ {k} = 1)
$$

$$
y _ {k} ^ {\prime} = \mathbb {I} (x _ {k} = 2) = 1 - y _ {k}\tag{182}
$$

$$
\alpha_ {j, k} = u _ {j, k, 1} - u _ {j, k, 2}
$$

$$
\nu_ {j, S} = \sum_ {k \in S} u _ {j, k, 2} + u _ {j}\tag{183}
$$

Using $x _ { i } = 1 , x _ { j } = 1$ , the conditions for consistency, Equation (179) becomes

$$
\begin{array}{r} \frac {\exp (\phi_ {j} (x _ {S}) _ {2} + v _ {j , i , 1} ^ {2} - v _ {j , i , 1} ^ {1}) + \exp (\phi_ {j} (x _ {S}) _ {1})}{\exp (\phi_ {j} (x _ {S}) _ {1}) + \exp (\phi_ {j} (x _ {S}) _ {2})} = \frac {\exp (\phi_ {i} (x _ {S}) _ {2} + v _ {i , j , 1} ^ {2} - v _ {i , j , 1} ^ {1}) + \exp ((\phi_ {i} (x _ {S}) _ {1})}{\exp (\phi_ {i} (x _ {S}) _ {1}) + \exp (\phi_ {i} (x _ {S}) _ {2})}, \\ \frac {\exp (\phi_ {j} (x _ {S}) _ {2} - \phi_ {j} (x _ {S}) _ {1} + v _ {j , i , 1} ^ {2} - v _ {j , i , 1} ^ {1}) + 1}{\exp (\phi_ {j} (x _ {S}) _ {2} - \phi_ {j} (x _ {S}) _ {1}) + 1} = \frac {\exp (\phi_ {i} (x _ {S}) _ {2} - \phi_ {i} (x _ {S}) _ {1} + v _ {i , j , 1} ^ {2} - v _ {i , j , 1} ^ {1}) + 1}{\exp (\phi_ {i} (x _ {S}) _ {2} - \phi_ {i} (x _ {S}) _ {1}) + 1}. \end{array}\tag{184}
$$

(185)

Next, let us use the notations in (181) and (182), and substitute $\phi$ from Equation (166) into Equation (185), which gives

$$
\frac {\exp \left(\sum_ {k \in S} u _ {j , k , 1} y _ {k} + u _ {j , k , 2} y _ {k} ^ {\prime} + u _ {j , i , 1} + u _ {j}\right) + 1}{\exp (\sum_ {k \in S} u _ {j , k , 1} y _ {k} + u _ {j , k , 2} y _ {k} ^ {\prime} + u _ {j}) + 1} = \frac {\exp \left(\sum_ {k \in S} u _ {i , k , 1} y _ {k} + u _ {i , k , 2} y _ {k} ^ {\prime} + u _ {i} + u _ {i , j , 1}\right) + 1}{\exp (\sum_ {k \in S} u _ {i , k , 1} y _ {k} + u _ {i , k , 2} y _ {k} ^ {\prime} + u _ {i}) + 1},\tag{186}
$$

$$
\frac {\exp \left(\sum_ {k \in S} (u _ {j , k , 1} - u _ {j , k , 2}) y _ {k} + u _ {j , k , 2} + u _ {j} + u _ {j , i , 1}\right) + 1}{\exp (\sum_ {k \in S} (u _ {j , k , 1} - u _ {j , k , 2}) y _ {k} + u _ {j , k , 2} + u _ {j}) + 1} = \frac {\exp \left(\sum_ {k \in S} (u _ {i , k , 1} - u _ {i , k , 2}) y _ {k} + u _ {i , k , 2} + u _ {i} + u _ {i , j , 1}\right) + 1}{\exp (\sum_ {k \in S} (u _ {i , k , 1} - u _ {i , k , 2}) y _ {k} + u _ {i , k , 2} + u _ {i}) + 1}.\tag{187}
$$

Finally, let us use the notation (183), $\alpha _ { j , k } = u _ { j , k , 1 } - u _ { j , k , 2 }$ and $\begin{array} { r } { \nu _ { j , S } = \sum _ { k \in S } u _ { j , k , 2 } + u _ { j } } \end{array}$ , to rewrite

$$
\frac {\exp \left(\sum_ {k \in S} \alpha_ {j , k} y _ {k} + \nu_ {j , S} + u _ {j , i , 1}\right) + 1}{\exp \left(\sum_ {k \in S} \alpha_ {j , k} y _ {k} + \nu_ {j , S}\right) + 1} = \frac {\exp \left(\sum_ {k \in S} \alpha_ {i , k} y _ {k} + \nu_ {i , S} + u _ {i , j , 1}\right) + 1}{\exp \left(\sum_ {k \in S} \alpha_ {i , k} y _ {k} + \nu_ {i , S}\right) + 1}.\tag{188}
$$

Subtracting 1 from both sides and rearranging, we get

$$
\begin{array}{c} \frac {\exp (\sum_ {k \in S} \alpha_ {j , k} y _ {k} + \nu_ {j , S}) (\exp (u _ {j , i , 1}) - 1)}{\exp (\sum_ {k \in S} \alpha_ {j , k} y _ {k} + \nu_ {j , S}) + 1} = \frac {\exp (\sum_ {k \in S} \alpha_ {i , k} y _ {k} + \nu_ {i , S}) (\exp (u _ {i , j , 1}) - 1)}{\exp (\sum_ {k \in S} \alpha_ {i , k} y _ {k} + \nu_ {i , S}) + 1}, \\ \frac {\exp (u _ {j , i , 1}) - 1}{\exp (- \sum_ {k \in S} \alpha_ {j , k} y _ {k} - \nu_ {j , S}) + 1} = \frac {\exp (u _ {i , j , 1}) - 1}{\exp (- \sum_ {k \in S} \alpha_ {i , k} y _ {k} - \nu_ {i , S}) + 1}. \end{array}\tag{189}
$$

(190)

We can perform similar calculations as above for diferent values of $x _ { i } , x _ { j }$ in Equation (184), to obtain the following conditions.

1. $x _ { i } = 1$ and $x _ { j } = 1 { : }$

$$
\frac {\exp (u _ {j , i , 1}) - 1}{\exp (- \sum_ {k \in S} \alpha_ {j , k} y _ {k} - \nu_ {j , S}) + 1} = \frac {\exp (u _ {i , j , 1}) - 1}{\exp (- \sum_ {k \in S} \alpha_ {i , k} y _ {k} - \nu_ {i , S}) + 1}.\tag{191}
$$

2. $x _ { i } = 1$ and $x _ { j } = 2 \colon$

$$
\frac {\exp (- u _ {j , i , 1}) - 1}{\exp (\sum_ {k \in S} \alpha_ {j , k} y _ {k} + \nu_ {j , S}) + 1} = \frac {\exp (u _ {i , j , 2}) - 1}{\exp (- \sum_ {k \in S} \alpha_ {i , k} y _ {k} - \nu_ {i , S}) + 1}.\tag{192}
$$

3. $x _ { i } = 2$ and $x _ { j } = 1$

$$
\frac {\exp (u _ {j , i , 2}) - 1}{\exp (- \sum_ {k \in S} \alpha_ {j , k} y _ {k} - \nu_ {j , S}) + 1} = \frac {\exp (- u _ {i , j , 1}) - 1}{\exp (\sum_ {k \in S} \alpha_ {i , k} y _ {k} + \nu_ {i , S}) + 1}.\tag{193}
$$

4. $x _ { i } = 2$ and $x _ { j } = 2 \colon$

$$
\frac {\exp (- u _ {j , i , 2}) - 1}{\exp (\sum_ {k \in S} \alpha_ {j , k} y _ {k} + \nu_ {j , S}) + 1} = \frac {\exp (- u _ {i , j , 2}) - 1}{\exp (\sum_ {k \in S} \alpha_ {i , k} y _ {k} + \nu_ {i , S}) + 1}.\tag{194}
$$

Setting 1: $u _ { i , j , 1 } = 0 \implies ( i , j )$ are independent.

If $u _ { j , i , 1 } = 0$ , then from Equation (191), we would have $u _ { i , j , 1 } = 0$ , and from Equation (192), we have $u _ { i , j , 2 } = 0$ which then from Equation (194) implies $u _ { j , i , 2 } = 0$ as well. Then, we would have

$$
p (x _ {i} | x _ {S}, x _ {j}) = p (x _ {i} | x _ {S}) \quad \text { and } \quad p (x _ {j} | x _ {S}, x _ {i}) = p (x _ {j} | x _ {S}).\tag{195}
$$

In other words, $i , j$ are independent. We denote this by $i \perp j$

Setting 2: (i, j) are not independent, $i \ne j .$

Now, we focus on pairs $( i , j )$ that are not independent, and $u _ { i , j , 1 } , u _ { j , i , 1 } \neq 0$ . Denoting

$$
\mu_ {i, j} = \frac {\exp (u _ {j , i , 1}) - 1}{\exp (u _ {i , j , 1}) - 1},\tag{196}
$$

Equation (191) gives

$$
\exp \left(- \sum_ {k \in S} \alpha_ {j, k} y _ {k} - \nu_ {j, S}\right) + 1 = \mu_ {i, j} \cdot \left(\exp \left(- \sum_ {k \in S} \alpha_ {i, k} y _ {k} - \nu_ {i, S}\right) + 1\right).\tag{197}
$$

Substituting $y _ { k } = 0$ in Equation (197) for all k we get

$$
\exp (- \nu_ {j, S}) + 1 = \mu_ {i, j} (\exp (- \nu_ {i, S}) + 1).\tag{198}
$$

We have

$$
\exp (- \nu_ {i, S}) = \frac {\exp (- \nu_ {j , S}) + 1}{\mu_ {i , j}} - 1.\tag{199}
$$

Substituting $y _ { k } = 1$ in Equation (197) for any $k ,$ we get

$$
\exp (- \alpha_ {j, k} - \nu_ {j, S}) + 1 = \mu_ {i, j} (\exp (- \alpha_ {i, k} - \nu_ {i, S}) + 1).\tag{200}
$$

Substituting $\nu _ { i , S }$ in terms of $\nu _ { j , S }$ from Equation (198), this is simplified as

$$
\exp (- \alpha_ {j, k} - \nu_ {j, S}) + 1 = \mu_ {i, j} \left(\exp (- \alpha_ {i, k}) (\frac {\exp (- \nu_ {j , S}) + 1}{\mu_ {i , j}} - 1) + 1\right),\tag{201}
$$

$$
\exp (- \alpha_ {j, k} - \nu_ {j, S}) + 1 - \mu_ {i, j} = \exp (- \alpha_ {i, k}) (\exp (- \nu_ {j, S}) + 1 - \mu_ {i, j}),\tag{202}
$$

$$
\exp (- \alpha_ {i, k}) = \frac {\exp (- \alpha_ {j , k} - \nu_ {j , S}) + 1 - \mu_ {i , j}}{\exp (- \nu_ {j , S}) + 1 - \mu_ {i , j}}.\tag{203}
$$

Substituting $y _ { k } = 1 , y _ { l } = 1$ in Equation (197) for any $k , l$ we get

$$
\exp (- \alpha_ {j, k} - \alpha_ {j, l} - \nu_ {j, S}) + 1 = \mu_ {i, j} (\exp (- \alpha_ {i, k} - \alpha_ {i, l} - \nu_ {i, S}) + 1).\tag{204}
$$

Substituting $\nu _ { i , S }$ from Equation (198) we get

$$
\exp \left(- \alpha_ {j, k} - \alpha_ {j, l} - \nu_ {j, S}\right) + 1 = \mu_ {i, j} \exp \left(- \alpha_ {i, k} - \alpha_ {i, l}\right) \left(\frac {\exp \left(- \nu_ {j , S}\right) + 1}{\mu_ {i , j}} - 1\right) + \mu_ {i, j},\tag{205}
$$

$$
\exp (- \alpha_ {j, k} - \alpha_ {j, l} - \nu_ {j, S}) + 1 - \mu_ {i, j} = \exp (- \alpha_ {i, k} - \alpha_ {i, l}) (\exp (- \nu_ {j, S}) + 1 - \mu_ {i, j}).\tag{206}
$$

Substituting $\alpha _ { i , k } , \alpha _ { i , l }$ from Equation (203) and letting $\bar { \mu } _ { i , j } = 1 - \mu _ { i , j }$ , we have

$$
\exp (- \alpha_ {j, k} - \alpha_ {j, l} - \nu_ {j, S}) + \bar {\mu} _ {i, j} = \exp (- \alpha_ {i, k} - \alpha_ {i, l}) (\exp (- \nu_ {j, S}) + \bar {\mu} _ {i, j})\tag{207}
$$

$$
= \frac {(\exp (- \alpha_ {j , k} - \nu_ {j , S}) + \bar {\mu} _ {i , j}) (\exp (- \alpha_ {j , l} - \nu_ {j , S}) + \bar {\mu} _ {i , j})}{\sqrt {2}}
$$

$$
\exp (- \nu_ {j, S}) + \bar {\mu} _ {i, j}\tag{208}
$$

$$
(\exp (- \nu_ {j, S}) + \bar {\mu} _ {i, j}) (\exp (- \alpha_ {j, k} - \alpha_ {j, l} - \nu_ {j, S}) + \bar {\mu} _ {i, j}) = (\exp (- \alpha_ {j, k} - \nu_ {j, S}) + \bar {\mu} _ {i, j}) (\exp (- \alpha_ {j, l} - \nu_ {j, S}) + \bar {\mu} _ {i, j})\tag{209}
$$

$$
\bar {\mu} _ {i, j} \exp (- \nu_ {j, S}) (\exp (- \alpha_ {j, k} - \alpha_ {j, l}) + 1) = \bar {\mu} _ {i, j} \exp (- \nu_ {j, S}) (\exp (- \alpha_ {j, k}) + \exp (- \alpha_ {j, l}))\tag{210}
$$

$$
\bar {\mu} _ {i, j} (\exp (- \alpha_ {j, k} - \alpha_ {j, l}) + 1) = \bar {\mu} _ {i, j} (\exp (- \alpha_ {j, k}) + \exp (- \alpha_ {j, l}))\tag{211}
$$

$$
\bar {\mu} _ {i, j} (1 - \exp (- \alpha_ {j, k}) - \exp (- \alpha_ {j, l}) + \exp (- \alpha_ {j, k} - \alpha_ {j, l})) = 0\tag{212}
$$

$$
\bar {\mu} _ {i, j} (1 - \exp (- \alpha_ {j, k})) (1 - \exp (- \alpha_ {j, l})) = 0\tag{213}
$$

$$
(1 - \mu_ {i, j}) (1 - \exp (- \alpha_ {j, k})) (1 - \exp (- \alpha_ {j, l})) = 0.\tag{214}
$$

This implies $\mu _ { i , j } = 1$ or $\alpha _ { j , k } = 0$ or $\alpha _ { j , l } = 0 . ~ \mu _ { i , j } = 1$ is equivalent to $u _ { j , i , 1 } = u _ { i , j , 1 }$ . Substituting $\alpha _ { j , k } = 0$ in Equation (203) we also get $\alpha _ { i , k } = 0$ . Since this holds for all pairs $k , l \in S , k \ne l$ and for all S, at least one of the following holds:

$$
u _ {j, i, 1} = u _ {i, j, 1} \quad \text { or } \quad \alpha_ {j, k} = \alpha_ {i, k} = 0 \text {   for   all   } k \in [ d ] / \{i, j, l \} \text {   for   some   } l \in [ d ].\tag{215}
$$

We used the consistency conditions in Equation (191) to derive the above. If we use conditions in Equation (194), with the exact same calculation, we can also derive at least one of the following to hold true:

$$
u _ {j, i, 2} = u _ {i, j, 2} \quad \text { or } \quad \alpha_ {j, k} = \alpha_ {i, k} = 0 \text {   for   all   } k \in [ d ] / \{i, j, l \} \text {   for   some   } l \in [ d ].\tag{216}
$$

Combining the two, we can say at least one of the following holds true

$$
1). u _ {j, i, 1} = u _ {i, j, 1} \mathrm{and} u _ {j, i, 2} = u _ {i, j, 2}\tag{217}
$$

$$
2). \quad \alpha_ {j, k} = \alpha_ {i, k} = 0 \text {   for   all   } k \in [ d ] / \{i, j, l \} \text {   for   some   } l \in [ d ].\tag{218}
$$

Case 1: $u _ { j , i , 1 } \neq u _ { i , j , 1 } , \exists \ k$ which $\alpha _ { j , k } , \alpha _ { i , k } \geqslant 0 .$ and $\forall l \in [ d ] \setminus \{ i , j , k \} , \alpha _ { j , l } , \alpha _ { i , l } = 0$

Using Equations (198), and (200), we have

$$
\mu_ {i j} \exp (- \nu_ {i, S}) (\exp (- \alpha_ {i, k}) - \exp (- \alpha_ {j, k})) = (\mu_ {i j} - 1) (\exp (- \alpha_ {j, k}) - 1).\tag{219}
$$

Since this equation holds for all $S , \nu _ { i , S }$ has to be independent of $S ,$ and thus $\nu _ { i , S } = u _ { i }$ and $u _ { i , l , 2 } = 0$ for all $l \in [ d ] / \{ i , j \}$ . Then, using Equation (198), we also have $\nu _ { j , S } = u _ { j }$ and $u _ { j , l , 2 } = 0$ for all $l \in [ d ] / \{ i , j \}$

Next, revisiting the consistency conditions Equations (191), and (192) by substituting $\nu _ { j , S } = u _ { j } , \nu _ { i , S } = u _ { i }$ , and $\alpha _ { j , k ^ { \prime } } = 0$ for $k ^ { \prime } \neq k ,$ we have

1. $x _ { i } = 1$ and $x _ { j } = 1$ :

$$
\exp (u _ {j, i, 1}) - 1 \quad - \quad \exp (u _ {i, j, 1}) - 1
$$

$$
\exp (- \alpha_ {j, k} - u _ {j}) + 1 ^ {-} \exp (- \alpha_ {i, k} - u _ {i}) + 1 ^ {\prime}\tag{220}
$$

$$
\exp (- u _ {j}) + 1 \mathrm{一} \exp (- u _ {i}) + 1\tag{221}
$$

2. $x _ { i } = 1$ and $x _ { j } = 2 \colon$

$$
\frac {\exp (- u _ {j , i , 1}) - 1}{\exp (\alpha_ {j , k} + u _ {j}) + 1} = \frac {\exp (u _ {i , j , 2}) - 1}{\exp (- \alpha_ {i , k} - u _ {i}) + 1},\tag{222}
$$

$$
\frac {\exp (- u _ {j , i , 1}) - 1}{\exp (u _ {j}) + 1} = \frac {\exp (u _ {i , j , 2}) - 1}{\exp (- u _ {i}) + 1}.\tag{223}
$$

Eliminating $u _ { i , j , 1 } , u _ { j , i , 1 } , u _ { i , j , 2 } , u _ { j , i , 2 }$ (dividing Equation (221) from Equation (220), and Equation (223) from Equation (222)) we get

$$
1. k = 1 \text { and } l = 1:
$$

$$
\frac {\exp (- \alpha_ {j , k} - u _ {j}) + 1}{\exp (- u _ {j}) + 1} = \frac {\exp (- \alpha_ {i , k} - u _ {i}) + 1}{\exp (- u _ {i}) + 1}.\tag{224}
$$

2. k = 1 and l = 2:

$$
\frac {\exp (\alpha_ {j , k} + u _ {j}) + 1}{\exp (u _ {j}) + 1} = \frac {\exp (- \alpha_ {i , k} - u _ {i}) + 1}{\exp (- u _ {i}) + 1}.\tag{225}
$$

Since the RHS of both equations are the same, equating the LHS, we get

$$
\frac {\exp (- \alpha_ {j , k} - u _ {j}) + 1}{\exp (- u _ {j}) + 1} = \frac {\exp (\alpha_ {j , k} + u _ {j}) + 1}{\exp (u _ {j}) + 1}
$$

$$
\exp (u _ {j} + \alpha_ {j, k}) = \exp (u _ {j})\tag{226}
$$

(227)

$$
\alpha_ {j, k} = 0.\tag{228}
$$

Similarly we also get $\alpha _ { i , k } = 0$

Thus, if $i \not \subset j$ and $\mu _ { i , j } \neq 1$ , we have $\alpha _ { i , k } = \alpha _ { j , k } = 0$ for all $k \neq i , j$ . This implies that for all $S \subseteq [ d ] / \{ i , j \}$

$$
p (x _ {i} | x _ {S}) = p (x _ {i}),\tag{229}
$$

$$
p (x _ {j} | x _ {S}) = p (x _ {j}),\tag{230}
$$

$$
p (x _ {i} | x _ {S}, x _ {j}) = p (x _ {i} | x _ {j}),\tag{231}
$$

$$
p (x _ {j} | x _ {S}, x _ {i}) = p (x _ {j} | x _ {i}).\tag{232}
$$

or $i \perp k$ and $j \perp k$ for all $k \neq i , j$

Case 2: $u _ { j , i , 1 } = u _ { i , j , 1 }$ <sub>1</sub> and $u _ { j , i , 2 } = u _ { i , j , 2 }$

$u _ { j , i , 1 } = u _ { i , j , 1 }$ immediately gives us the following

$$
\nu_ {i, S} = \nu_ {j, S},\tag{233}
$$

$$
\alpha_ {i, k} = \alpha_ {j, k}.\tag{234}
$$

From expression of ν we then have

$$
\sum_ {k \in S} u _ {j, k, 2} + u _ {j} = \sum_ {k \in S} u _ {i, k, 2} + u _ {i},\tag{235}
$$

for all $S ,$ which immediately giving us

$$
u _ {i} = u _ {j},\tag{236}
$$

$$
u _ {j, k, 2} = u _ {i, k, 2}.\tag{237}
$$

Combined with definition of $\alpha _ { j , k }$ we also get

$$
u _ {j, k, 1} = u _ {i, k, 1}.\tag{238}
$$

Thus variables $i , j$ are interchangeable. This can be summarized as

$$
p (x _ {i} | x _ {S}) = p (x _ {j} | x _ {S}),\tag{239}
$$

for all $S \subseteq [ d ] / \{ i , j \}$ , and

$$
p (x _ {i} | x _ {S}, x _ {j}) = p (x _ {j} | x _ {S}, x _ {i}).\tag{240}
$$

## Step 2: Deriving the form of joint $p ( x )$ from the identified conditions for any pair (i, j)

To summarize, for any pair $i , j$ we have one of the following conditions that may hold.

C1. Independence: $i \perp j$

$$
p (x _ {i} | x _ {S}, x _ {j}) = p (x _ {i} | x _ {S})\tag{241}
$$

$$
p (x _ {j} | x _ {S}, x _ {i}) = p (x _ {j} | x _ {S})\tag{242}
$$

Because $p ( x _ { i } | x _ { S } ) p ( x _ { j } | x _ { S } , x _ { i } ) = p ( x _ { j } | x _ { S } ) p ( x _ { i } | x _ { S } , x _ { j } )$ , it follow that $p ( x _ { i } | x _ { S } , x _ { j } ) = p ( x _ { i } | x _ { S } )$ if and only if $p ( x _ { j } | x _ { S } , x _ { i } ) = p ( x _ { j } | x _ { S } )$ . Thus, both conditions are equivalent.

C2. Independence of other variables: $\forall k \neq i , j$ we have i ⊥ k and $j \perp k$

C3. Exchange equivalence: i and j can be exchanged

$$
p (x _ {i} | x _ {S}) = p (x _ {j} | x _ {S})\tag{243}
$$

$$
p (x _ {i} | x _ {S}, x _ {j}) = p (x _ {j} | x _ {S}, x _ {i})\tag{244}
$$

Since $p ( x _ { i } | x _ { S } ) p ( x _ { j } | x _ { S } , x _ { i } ) = p ( x _ { j } | x _ { S } ) p ( x _ { i } | x _ { S } , x _ { j } )$ , we have $p ( x _ { i } | \boldsymbol { x } _ { S } ) = p ( x _ { j } | \boldsymbol { x } _ { S } )$ if and only $\begin{array} { r l } { \mathrm { ~ : ~ } f p ( x _ { i } | \boldsymbol { x } _ { S } , x _ { j } ) = } \end{array}$ $p ( x _ { j } | x _ { S } , x _ { i } )$ . Thus, both conditions are equivalent.

To show that $p ( x )$ can be factorized as in the Theorem statement, we rely on a series of lemmas and definitions which we state here.

Lemma B.6. Exchange equivalence (C3) forms an equivalence class.

Proof. 1) Reflexivity is trivially satisfied when $i = j , \ 2 )$ Symmetry: Conditions are symmetric in $i , j . \mathrm { ~ \ 3 ) }$ Transitivity: Let $( i , j )$ and $( j , k )$ be exchange equivalent. Then $p ( x _ { i } | \boldsymbol { x } _ { S } ) = p ( x _ { j } | \boldsymbol { x } _ { S } ) = p ( x _ { k } | \boldsymbol { x } _ { S } )$ , thus $p ( x _ { i } | x _ { S } ) =$ $p ( x _ { k } | x _ { S } )$ □

Definition B.7 (Equivalence class). Let ⟨i⟩ refer to the equivalence class of i with respect to exchange equivalence relation. Any two equivalence classes (not necessarily distinct) $\langle i \rangle , \langle j \rangle$ be called independent denoted by $\langle i \rangle \perp \langle j \rangle$ if for all $k \in \langle i \rangle$ and $l \in \langle j \rangle$ , such that $k \neq l _ { : }$ , we have $k \perp l .$

Lemma B.8. $H i \perp j ,$ , and $\langle j \rangle = \langle k \rangle$ where $k \neq i ,$ then $i \perp k$

Proof. $i \perp j$ implies $p ( x _ { j } | x _ { S } , x _ { i } ) \ = \ p ( x _ { j } | x _ { S } ) . \quad \langle j \rangle \ = \ \langle k \rangle$ implies $p ( x _ { j } | x _ { S } ) \ = \ p ( x _ { k } | x _ { S } )$ and $p ( x _ { j } | x _ { S } , x _ { i } ) \ =$ $p ( x _ { k } | x _ { S } , x _ { i } )$ . Thus we get $p ( x _ { k } | x _ { S } , x _ { i } ) = p ( x _ { k } | x _ { S } )$ , and thus $i \perp k .$ □

The above lemma lets us lift the independence relation to the level of equivalence classes.

Lemma B.9. For $i \neq j , i \perp j$ if and only $i f \left. i \right. \perp \left. j \right.$

Proof. $( \Leftarrow )$ is trivial since it is simply the definition of $\langle i \rangle \perp \langle j \rangle . ( \Rightarrow )$ From Lemma $\mathrm { B } . 8 , i \perp j ^ { \prime }$ for all $\boldsymbol { j ^ { \prime } } \neq i$ such that $\langle j ^ { \prime } \rangle = \langle j \rangle$ ⟩. Again from Lemma B.8, j<sup>′</sup> ⊥ i implies $j ^ { \prime } \perp i ^ { \prime }$ for $i ^ { \prime } \neq j ^ { \prime }$ such that $\left. { i ^ { \prime } } \right. = \left. { i } \right.$ . Together this gives, $i ^ { \prime } \perp j ^ { \prime }$ for all $i ^ { \prime } \in \langle i \rangle , j ^ { \prime } \in \langle j \rangle , j ^ { \prime } \neq i ^ { \prime }$ , which is the required condition for $\langle i \rangle \perp \langle j \rangle$ □

Lemma B.10. $I f | \langle i \rangle | \geqslant 2$ , then for all $j \not \in \langle i \rangle$ , we have that $\langle i \rangle \perp \langle j \rangle$

Proof. Suppose there exists j such that $\langle i \rangle \nearrow \langle j \rangle$ . Since $| \langle i \rangle | \geqslant 2$ , there exists $k , l \in \langle i \rangle$ such that $k \not \perp j$ and $l \not \vdash j .$ Since $\langle k \rangle \neq \langle j \rangle$ and $k \not \vdash j$ , the second condition (C2) must hold, i.e. j is independent of all other variables, but that implies $j \perp l ,$ leading to a contradiction. □

Thus by Lemma B.10 for any $i : | \langle i \rangle | \geqslant 2 , \langle i \rangle$ is independent of all other variables and the joint can be factorized as

$$
p (x) = p (x _ {\langle i \rangle}) p (x _ {[ d ] / \langle i \rangle}).\tag{245}
$$

Using this factorization for all equivalence classes, $i : | \langle i \rangle | \geqslant 2$ we get

$$
p (x) = p \left(x _ {[ d ] / C}\right) \prod_ {\langle i \rangle \subseteq C} p \left(x _ {\langle i \rangle}\right),\tag{246}
$$

where

$$
C = \bigcup_ {i: | \langle i \rangle | \geqslant 2} \langle i \rangle .\tag{247}
$$

Let us denote $V \subseteq [ d ] / C$ is the set of variables which are independent of the rest, thus factorizing p as

$$
p (x) = p \left(x _ {[ d ] / \{C \cup V \}}\right) \prod_ {v \in V} p \left(x _ {v}\right) \prod_ {\langle i \rangle \subseteq C} p \left(x _ {\langle i \rangle}\right).\tag{248}
$$

Now since any variable $i \in [ d ] / \{ C \cup V \}$ , it cannot be independent to all of the rest, i.e. there exists some $j \in [ d ] / \{ C \cup V \}$ such that $i \ne j$ . For this pair $( i , j )$ , from condition $( C 2 )$ they have to be independent from the rest of variables. Thus $p ( x _ { i } , x _ { j } )$ can be factored out. Since this holds for any variable in $[ d ] / \{ C \cup V \}$ , p can be further factorized as

$$
p (x) = \prod_ {v \in V} p (x _ {v}) \prod_ {\{u, v \} \in E} p (x _ {u}, x _ {v}) \prod_ {\langle i \rangle \subseteq C} p (x _ {\langle i \rangle}),\tag{249}
$$

where E is a partition of $[ d ] / \{ C \cup V \}$ . To get a unique factorization we can extract out $\langle i \rangle \subseteq C$ where $| \langle i \rangle | = 2$ and place them as part of E. Let $\mathcal { C } = \{ \langle i \rangle : | \langle i \rangle | \geqslant 3 \}$ , where C is the set of equivalence classes containing three or more variables. The joint can be written as

$$
p (x) = \prod_ {v \in V} p (x _ {v}) \prod_ {\{u, v \} \in E} p (x _ {u}, x _ {v}) \prod_ {C \in \mathcal {C}} p (x _ {C}),\tag{250}
$$

where $V \cup E \cup { \mathcal { C } }$ is a partition of [d] into independent subsets of variables of sizes 1, 2 and greater than or equal to 3, respectively.

Further for any $C \in \mathcal { C } , p ( X _ { C } )$ has the form

$$
p (x _ {C}) = f _ {C} (\operatorname{count} (x _ {C}, 1), \operatorname{count} (x _ {C}, 2)),\tag{251}
$$

for some function $f _ { C } ,$ where count $\begin{array} { r } { ( x _ { C } , k ) = \sum _ { c \in C } \mathbb { I } ( x _ { c } = k ) } \end{array}$ . This comes from the fact that variables in C are exchangeable, i.e. given two permutations of variables in $C , x _ { i _ { 1 } } , \dots x _ { i _ { k } }$ and $x _ { j _ { 1 } } , \ldots x _ { j _ { k } }$ , the probabilities are equal, i.e.

$$
p (x _ {i _ {1}}, \dots x _ {i _ {k}}) = p (x _ {j _ {1}}, \dots x _ {j _ {k}}).\tag{252}
$$

From Zaheer et al. (2017, Theorem 2), any permutation invariant function can be written as a sum, i.e. there exists $f _ { C } , \phi _ { C }$ such that

$$
p (x _ {C}) = f _ {C} \Bigl (\sum_ {c \in C} \phi_ {C} (x _ {c}) \Bigr).\tag{253}
$$

Since any $x _ { c }$ takes two values $x _ { c } = 1$ or $x _ { c } = 2$ , let $\phi _ { C } ( 1 ) = \lambda _ { 1 }$ and $\phi _ { C } ( 2 ) = \lambda _ { 2 }$ , we get

$$
p (x _ {C}) = f _ {C} \left(\sum_ {c \in C} \lambda_ {1} \mathbb {I} \left(x _ {c} = 1\right) + \lambda_ {2} \mathbb {I} \left(x _ {c} = 2\right)\right).\tag{254}
$$

This is a special case of a more general form

$$
p (x _ {C}) = f _ {C} \Big (\sum_ {c \in C} \mathbb {I} (x _ {c} = 1), \sum_ {c \in C} \mathbb {I} (x _ {c} = 2) \Big)
$$

$$
= f _ {C} (\operatorname{count} (x _ {C}, 1), \operatorname{count} (x _ {C}, 2)).\tag{255}
$$

(256)

## C DETAILS OF EXPERIMENTS

## C.1 Model and Dataset Statistics

<table><tr><td>d</td><td># edges</td><td># params</td><td>max params</td></tr><tr><td>10</td><td>32</td><td>221</td><td>1023</td></tr><tr><td>25</td><td>84</td><td>610</td><td> $3.3 \times 10^{7}$ </td></tr><tr><td>50</td><td>116</td><td>647</td><td> $1.1 \times 10^{15}$ </td></tr></table>

Table 6: # edges denote the total number of edges in the DAG, # params denote the total number of parameters in the CPT, i.e. $\Pi _ { i = 1 } ^ { d } 2 ^ { | p a ( i ) | }$ . Max params denote the number of parameters $( 2 ^ { d } - 1 )$ required to specify an arbitrary joint distribution over d variables.

## C.2 Experiments for Transformer

## C.2.1 Transformer Model

We use an encoder-only transformer model that takes a sequence of inputs $U = \left( u _ { i } , \ldots u _ { n } \right)$ where $u _ { i } \in \mathbb { R } ^ { D }$ and transforms them to produce the sequence of outputs $V = \left( v _ { i } , \ldots v _ { n } \right)$ where $v _ { i } \in \mathbb { R } ^ { D }$ . This is achieved by a sequence of intermediate transformations resulting in sequences $U _ { 1 } , \dots U _ { k }$ by positionwise feedforward network and self-attention.

<table><tr><td>n</td><td> $d_{\text{context}}$ </td><td># layers</td><td> $d_{\text{hidden}}$ </td><td># params</td></tr><tr><td>10</td><td>2</td><td>0</td><td>-</td><td>620</td></tr><tr><td>25</td><td>2</td><td>0</td><td>-</td><td>3800</td></tr><tr><td>50</td><td>2</td><td>0</td><td>-</td><td>15100</td></tr><tr><td>10</td><td>512</td><td>8</td><td>128</td><td> $3.4 \times 10^{5}$ </td></tr><tr><td>25</td><td>512</td><td>8</td><td>128</td><td> $1.1 \times 10^{6}$ </td></tr><tr><td>50</td><td>512</td><td>8</td><td>128</td><td> $4.0 \times 10^{6}$ </td></tr></table>

Table 7: Statistics for the smallest $( g$ is a sigmoid) and largest (g is an MLP with $d _ { \mathrm { h i d d e n } }$ neurons in each of the 8 hidden layers) model used in our experiments.

Positionwise Feedforward: In positionwise feedforward network, the current sequence $U _ { j } = ( u _ { 1 } ^ { j } , \dots u _ { n } ^ { j } )$ is transformed to $U _ { j + 1 } = ( u _ { 1 } ^ { j + 1 } , \dots u _ { n } ^ { j + 1 } )$ as

$$
u _ {i} ^ {j + 1} = f _ {\theta^ {j}} (u _ {i} ^ {j}), \quad \text { for } i = 1 \dots n,
$$

where $f$ is a feedforward network (a 2-layer ReLU network followed by layer normalization and skip connection) with parameters $\theta _ { j }$

Multi head self-attention : In the multi-head self-attention mechanism, the transformed output is given as

$$
u _ {i} ^ {j + 1} = \mathrm{Concat} ([ u _ {1} ^ {\prime} \dots u _ {h} ^ {\prime} ]),\tag{257}
$$

$$
u _ {s} ^ {\prime} = \sum_ {k = 1} ^ {n} \alpha_ {i k} ^ {s} W _ {j} ^ {s} u _ {k} ^ {j}, \quad \text { for } s = 1 \dots h,\tag{258}
$$

where $W _ { j } ^ { s }$ for $s = 1 \ldots h$ are learned projection matrices for j’th layer. h is the number of heads. $\alpha _ { i k } ^ { s }$ is given as,

$$
\alpha_ {i k} ^ {s} = \tilde {\alpha} _ {i k} ^ {s} / \sum_ {k = 1} ^ {n} \tilde {\alpha} _ {i k} ^ {s},\tag{259}
$$

$$
\tilde {\alpha} _ {i k} ^ {s} = \exp ((Q _ {j} ^ {s} u _ {k} ^ {j}) ^ {\top} (K _ {j} ^ {s} u _ {i} ^ {j})),\tag{260}
$$

where $Q _ { j } ^ { s } , K _ { j } ^ { s }$ are learned projection matrices for j’th layer and heads $s = 1 \ldots h$

## C.2.2 Adapting transformer for our setting

Given an input $( i , S , X _ { S } )$ , we create the input sequence of length $\vert S \vert + 1$ to be fed to transformer as

$$
(\phi ((j _ {1}, X _ {j _ {1}})), \dots \phi ((j _ {k}, X _ {j _ {k}})), \phi (i))
$$

where $S = \{ j _ { 1 } , \ldots , j _ { k } \}$ and $\phi$ is a learned embedding lookup table. As is common in the usage of transformer for language modeling, we add the embeddings for position $j _ { 1 } , \dots j _ { k }$ and words $X _ { j _ { 1 } } \ldots X _ { j _ { k } }$ as

$$
\phi ((i, v)) = p _ {i} + z _ {v} \text {   for   } v = 1 \dots K  ,\tag{261}
$$

and

$$
\phi (i) = p _ {i} + z _ {0},\tag{262}
$$

where $p _ { 1 } , \ldots . p _ { d }$ are learned positional embeddings for the variables $1 \ldots d$ and $v _ { 1 } , \dots v _ { K }$ are embeddings for the values any x takes that ranges from 1 . . . K. z is an additional embedding referring to the absence of the value or to mark the variable i for which the value is to be predicted. In language modeling, this is referred to as a masked token.

Finally, the last element of the output sequence is used as a prediction for $X _ { i }$ , after projecting back to $\mathbb { R } ^ { K }$ space, i.e. let $v _ { i } \in \mathbb { R } ^ { D }$ refer to the last element of the output sequence, then $X _ { i }$ is predicted as

$$
P (X _ {i} = k) = \frac {\exp (w _ {k} ^ {\top} v _ {i})}{\sum_ {k = 1} ^ {K} \exp (w _ {k} ^ {\top} v _ {i})},\tag{263}
$$

where $w _ { 1 } , \dots , w _ { K }$ are also learned embeddings.

## D Examples of models that satisfy Theorem 3.4, Theorem 3.5

Theorem 3.4 implies that $f _ { i | - i } ( x _ { i } , x _ { - i } )$ must be able to factorize in the form $h ( x ) q _ { i } ( x _ { - i } )$ where $h ( x )$ is a common function for all $f _ { i | - i } ( x _ { i } , x _ { - i } )$ . One example of an architecture that satisfies this condition is to explicitly parameterize h and each $q _ { i }$ with separate neural networks. However, this approach requires d neural networks to model $p ( x _ { i } | \boldsymbol { x } _ { - i } )$ and exponentially many neural networks, to model $p ( x _ { T } | x _ { S } )$ even when $S \cup T = [ d ]$ . For computational eficiency, we require some shared components between diferent conditionals. In our paper, we provide empirical evidence that MLPs are not consistent and pose the problem of designing an eficient and consistent architecture as an open question.

Theorem 3.5 provides a necessary condition for path consistency for parameterizations of the form of softmax layer on a linear layer $W$ on top of a feature map $\phi .$ We do not make any assumptions on $\phi$ so this result is quite general and includes deep neural networks. An example of a model that satisfies this condition is an exponential family in Equation (11). In general, if we have all the feature maps $\phi _ { i } .$ , then having one linear head $W _ { 1 }$ is suficient to recover all $W _ { j }$ up to an additive factor by solving the Equation (10).

## E Quantitative Metrics

In this section, we explain why our proposed metrics are meaningful measures of consistency metric.

1. Path consistency (Equation (25)):

$$
\mathcal {E} _ {\mathrm{PC}} (\theta) = \mathbb {E} _ {x, \bar {x} \sim P} \left[ \operatorname{Std} _ {\sigma} [ \log h _ {\sigma , \bar {x}} (x; f _ {\theta}) ] / d \right].\tag{264}
$$

The term inside the expectation is the standard deviation of $\log ( h _ { \sigma } ( x ; f _ { \theta } ) )$ over a random path σ. As described in Section $3 , h _ { \sigma }$ in Equation (5) is the constructed ratio of the joint distribution of x and $\mathrm { x } '$ given σ. This ratio is independent of σ when the model is consistent (Proposition 3.3). Thus, our metric which calculates the standard deviation of this ratio over diferent paths σ becomes zero. Moreover, when these values are not exactly zero, which implies inconsistency, it still tells us how much the recovered ratio of the joint distribution can vary with the chosen path. Hence, these values being small imply that the conditionals are more robust to the diferent paths, and thus are more consistent.

2. Autoregressive path consistency (Equation (26)):

$$
\mathcal {E} _ {\mathrm{AC}} (\theta) = \mathbb {E} _ {x \sim P} \left[ \operatorname{Std} _ {\sigma} [ \log g _ {\sigma} (x; f _ {\theta}) ] / d \right].\tag{265}
$$

The term inside the expectation is the standard deviation of $\log ( g _ { \sigma } ( x ; f _ { \theta } ) )$ ) over a random path $\sigma .$ As described in Section $4 , g _ { \sigma } ( x )$ is the joint distribution at x recovered by an autoregressive path recovery with a permutation σ. When the conditionals are consistent, $g _ { \sigma } ( x )$ would be independent of σ which implies that our metric which calculates the standard deviation of $\log ( g _ { \sigma } ( x ) )$ would also be zero. In the same manner, our metric would have a smaller value whenever the conditionals are more consistent.

3. Swap consistency metric (Equation (27)):

$$
\mathcal {E} _ {\mathrm{SC}} (\theta) = \mathbb {E} _ {(x, i, j, S) \sim \mathcal {D} ^ {\prime}} [ \Delta (f _ {\theta}, x, i, j, S) ],\tag{266}
$$

$$
\Delta (f, x, i, j, S) = | \log (f (x _ {i} | x _ {S \cup \{j \}}) f (x _ {j} | x _ {S}))
$$

$$
- \log (f (x _ {j} | x _ {S \cup \{i \}}) f (x _ {i} | x _ {S})) |.\tag{267}
$$

The term inside the expectation is the standard deviation of the recovered $P ( x _ { i } , x _ { j } \mid x _ { S } )$ over two diferent paths $S  i  j$ and $S \to j \to i$ . This is based on the observation that in Equation (266), we are calculating $\Delta ( f , x , i , j , S ) = \left| \log \left( f ( x _ { i } \mid x _ { S \cup \{ j \} } ) f ( x _ { j } \mid x _ { S } ) \right) - \log \left( f ( x _ { j } \mid x _ { S \cup \{ i \} } ) f ( x _ { i } \mid x _ { S } ) \right) \right|$ . Here, each term is a diferent way to recover the conditional $P ( x _ { i } , x _ { j } \mid x _ { S } )$ . The standard deviation interpretation follows from the fact that the standard deviation of two values $a , b$ is given by $\vert a - b \vert / 2$ . Similarly, this becomes a meaningful quantitative metric for swap consistency.