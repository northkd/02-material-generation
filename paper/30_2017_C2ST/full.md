# REVISITING CLASSIFIER TWO-SAMPLE TESTS

David Lopez-Paz<sup>1</sup>, Maxime Oquab<sup>1,2</sup>

<sup>1</sup>Facebook AI Research, <sup>2</sup>WILLOW project team, Inria / ENS / CNRS dlp@fb.com, maxime.oquab@inria.fr

## ABSTRACT

The goal of two-sample tests is to assess whether two samples, $S _ { P } \sim P ^ { n }$ and $S _ { Q } \sim$ $Q ^ { m }$ , are drawn from the same distribution. Perhaps intriguingly, one relatively unexplored method to build two-sample tests is the use of binary classifiers. In particular, construct a dataset by pairing the n examples in $S _ { P }$ with a positive label, and by pairing the m examples in $S _ { Q }$ with a negative label. If the null hypothesis ${ } ^ { 6 6 } P = { \bar { Q } } ^ { 5 }$ is true, then the classification accuracy of a binary classifier on a held-out subset of this dataset should remain near chance-level. As we will show, such Classifier Two-Sample Tests (C2ST) learn a suitable representation of the data on the fly, return test statistics in interpretable units, have a simple null distribution, and their predictive uncertainty allow to interpret where P and Q differ.

The goal of this paper is to establish the properties, performance, and uses of C2ST. First, we analyze their main theoretical properties. Second, we compare their performance against a variety of state-of-the-art alternatives. Third, we propose their use to evaluate the sample quality of generative models with intractable likelihoods, such as Generative Adversarial Networks (GANs). Fourth, we showcase the novel application of GANs together with C2ST for causal discovery.

## 1 INTRODUCTION

One of the most fundamental problems in statistics is to assess whether two samples, $S _ { P } \sim P ^ { n }$ and $S _ { Q } \sim Q ^ { m }$ , are drawn from the same probability distribution. To this end, two-sample tests (Lehmann & Romano, 2006) summarize the differences between the two samples into a real-valued test statistic, and then use the value of such statistic to accept<sup>1</sup> or reject the null hypothesis $^ { \bullet } P = Q ^ { \bullet }$ The development of powerful two-sample tests is instrumental in a myriad of applications, including the evaluation and comparison of generative models. Over the last century, statisticians have nurtured a wide variety of two-sample tests. However, most of these tests are only applicable to one-dimensional examples, require the prescription of a fixed representation of the data, return test statistics in units that are difficult to interpret, or do not explain how the two samples under comparison differ.

Intriguingly, there exists a relatively unexplored strategy to build two-sample tests that overcome the aforementioned issues: training a binary classifier to distinguish between the examples in $S _ { F }$ and the examples in $S _ { Q }$ . Intuitively, if $P = Q$ , the test accuracy of such binary classifier should remain near chance-level. Otherwise, if $P \neq Q$ and the binary classifier is able to unveil some of the distributional differences between $S _ { P }$ and $S _ { Q }$ , its test accuracy should depart from chance-level. As we will show, such Classifier Two-Sample Tests (C2ST) learn a suitable representation of the data on the fly, return test statistics in interpretable units, have simple asymptotic distributions, and their learned features and predictive uncertainty provide interpretation on how $P$ and Q differ. In such a way, this work brings together the communities of statistical testing and representation learning.

The goal of this paper is to establish the theoretical properties and evaluate the practical uses of C2ST. To this end, our contributions are:

We review the basics of two-sample tests in Section 2, as well as their common applications to measure statistical dependence and evaluate generative models.

We analyze the attractive properties of C2ST (Section 3) including an analysis of their exact asymptotic distributions, testing power, and interpretability.

We evaluate C2ST on a wide variety of synthetic and real data (Section 4), and compare their performance against multiple state-of-the-art alternatives. Furthermore, we provide examples to illustrate how C2ST can interpret the differences between pairs of samples.

In Section $5 ,$ we propose the use of classifier two-sample tests to evaluate the sample quality of generative models with intractable likelihoods, such as Generative Adversarial Networks (Goodfellow et al., 2014), also known as GANs.

As a novel application of the synergy between C2ST and GANs, Section 6 proposes the use of these methods for causal discovery.

## 2 TWO-SAMPLE TESTING

The goal of two-sample tests is to assess whether two samples, denoted by $S _ { P } \sim P ^ { n }$ and $S _ { Q } \sim Q ^ { m }$ are drawn from the same distribution (Lehmann & Romano, 2006). More specifically, two-sample tests either accept or reject the null hypothesis, often denoted by $H _ { 0 }$ , which stands for ${ } ^ { 6 6 } P = { \bar { Q } } ^ { 5 }$ When rejecting $H _ { 0 } ,$ , we say that the two-sample test favors the alternative hypothesis, often denoted by $H _ { 1 }$ , which stands for $\ " { P } \ne { Q } ^ { , }$ . To accept or reject $H _ { 0 } ,$ two-sample tests summarize the differences between the two samples (sets of identically and independently distributed examples):

$$
S _ {P} := \{x _ {1}, \dots , x _ {n} \} \sim P ^ {n} (X) \text {   and   } S _ {Q} := \{y _ {1}, \dots , y _ {m} \} \sim Q ^ {m} (Y)\tag{1}
$$

into a statistic $\hat { t } \in \mathbb { R }$ . Without loss of generality, we assume that the two-sample test returns a small statistic when the null hypothesis $\mathbf { \bar { \Sigma } } ^ {  } \mathbf { \breve { { P } } } = Q ^ { \ ' }$ is true, and a large statistic otherwise. Then, for a sufficiently small statistic, the two-sample test will accept $H _ { 0 }$ . Conversely, for a sufficiently large statistic, the two-sample test will reject $\bar { \boldsymbol { H } } _ { 0 }$ in favour of $\bar { H _ { 1 } }$

More formally, the statistician performs a two-sample test in four steps. First, decide a significance level $\alpha \in [ 0 , 1 ]$ , which is an input to the two-sample test. Second, compute the two-sample test statistic ${ \hat { t } } .$ Third, compute the p-value $\hat { p } = P ( T \geq \hat { t } | H _ { 0 } )$ , the probability of the two-sample test returning a statistic as large as $\hat { t }$ when $H _ { 0 }$ is true. Fourth, reject $H _ { 0 }$ if $\hat { p } < \alpha .$ , and accept it otherwise.

Inevitably, two-sample tests can fail in two different ways. First, to make a type-I error is to reject the null hypothesis when it is true (a “false positive”). By the definition of p-value, the probability of making a type-I error is upper-bounded by the significance level $\alpha .$ . Second, to make a type-II error is to accept the null hypothesis when it is false (a “false negative”). We denote the probability of making a type-II error by $\beta ,$ , and refer to the quantity $\pi = 1 - \beta$ as the power of a test. Usually, the statistician uses domain-specific knowledge to evaluate the consequences of a type-I error, and thus prescribe an appropriate significance level α. Within the prescribed significance level $\alpha ,$ , the statistician prefers the two-sample test with maximum power π.

Among others, two-sample tests serve two other uses. First, two-sample tests can measure statistical dependence (Gretton et al., 2012a). In particular, testing the independence null hypothesis “the random variables X and Y are independent” is testing the two-sample null hypothesis ${ } ^ {  } { } ^ {  } P ( X , Y ) = $ $P ( X ) P ( Y ) ^ { \prime }$ . In practice, the two-sample test would compare the sample $\bar { \cal S } = \{ ( x _ { i } , y _ { i } ) \} _ { i = 1 } ^ { n } \sim$ $P ( X , Y ) ^ { n }$ to a sample $S _ { \sigma } = \{ ( x _ { i } , y _ { \sigma ( i ) } \bar { ) } \} _ { i = 1 } ^ { n } \sim ( P ( X ) P ( \bar { Y } ) ) ^ { n }$ , where $\sigma$ is a random permutation of the set of indices $\{ 1 , \ldots , n \}$ . This approach is consistent when considering all possible random permutations. However, since independence testing is a subset of two-sample testing, specialized independence tests may exhibit higher power for this task (Gretton et al., 2005).

Second, two-sample tests can evaluate the sample quality of generative models with intractable likelihoods, but tractable sampling procedures. Intuitively, a generative model produces good samples $\hat { S } = \{ \hat { x } _ { i } \} _ { i = 1 } ^ { n }$ if these are indistinguishable from the real data $S = \{ x _ { i } \} _ { i = 1 } ^ { n }$ that they model. Thus, the two-sample test statistic between $\hat { S }$ and $S$ measures the fidelity of the samples $\hat { S }$ produced by the generative model. The use of two-sample tests to evaluate the sample quality of generative models include the pioneering work of Box (1980), the use of Maximum Mean Discrepancy (MMD) criterion (Bengio et al., 2013; Dziugaite et al., 2015; Lloyd & Ghahramani, 2015; Bounliphone et al., 2015; Sutherland et al., 2016), and the connections to density-ratio estimation (Kanamori et al., 2010; Wornowizki & Fried, 2016; Menon & Ong, 2016; Mohamed & Lakshminarayanan, 2016).

Over the last century, statisticians have nurtured a wide variety of two-sample tests. Classical two-sample tests include the t-test (Student, 1908), which tests for the difference in means of two samples; the Wilcoxon-Mann-Whitney test (Wilcoxon, 1945; Mann & Whitney, 1947), which tests for the difference in rank means of two samples; and the Kolmogorov-Smirnov tests (Kolmogorov, 1933; Smirnov, 1939) and their variants (Kuiper, 1962), which test for the difference in the empirical cumulative distributions of two samples. However, these classical tests are only efficient when applied to one-dimensional data. Recently, the use of kernel methods (Smola & Scholkopf, 1998) enabled¨ the development of two-sample tests applicable to multidimensional data. Examples of these tests include the MMD test (Gretton et al., 2012a), which looks for differences in the empirical kernel mean embeddings of two samples, and the Mean Embedding test or ME (Chwialkowski et al., 2015; Jitkrittum et al., 2016), which looks for differences in the empirical kernel mean embeddings of two samples at optimized locations. However, kernel two-sample tests require the prescription of a manually-engineered representation of the data under study, and return values in units that are difficult to interpret. Finally, only the ME test provides a mechanism to interpret how $P$ and Q differ.

Next, we discuss a simple but relatively unexplored strategy to build two-sample tests that overcome these issues: the use of binary classifiers.

## 3 CLASSIFIER TWO-SAMPLE TESTS (C2ST)

Without loss of generality, we assume access to the two samples $S _ { P }$ and $S _ { Q }$ defined in (1), where $x _ { i } , y _ { j } \in { \mathcal { X } }$ , for all $i = 1 , \ldots , n$ and $j = 1 , \ldots , m$ , and $m = n$ . To test whether the null hypothesis $H _ { 0 } : P = Q$ is true, we proceed in five steps. First, construct the dataset

$$
\mathcal {D} = \{(x _ {i}, 0) \} _ {i = 1} ^ {n} \cup \{(y _ {i}, 1) \} _ {i = 1} ^ {n} =: \{(z _ {i}, l _ {i}) \} _ {i = 1} ^ {2 n}.
$$

Second, shuffle at random, and split it into the disjoint training and testing subsets ${ \mathcal { D } } _ { \mathrm { t r } }$ and $\mathcal { D } _ { \mathrm { t e } } .$ where $\mathcal { D } = \mathcal { D } _ { \mathrm { t r } } \cup \mathcal { D } _ { \mathrm { t e } }$ and $n _ { \mathrm { t e } } : = | \mathcal { D } _ { \mathrm { t e } } |$ . Third, train a binary classifier $f : \mathcal { X } \stackrel { \mathbf { \bar { \ o } } } { \to } [ 0 , 1 ]$ on $\mathcal { D } _ { \mathrm { t r } } ;$ ; in the following, we assume that $f ( z _ { i } )$ is an estimate of the conditional probability distribution $p ( l _ { i } = 1 | z _ { i } )$ Fourth, return the classification accuracy on $\mathcal { D } _ { \mathrm { t e } } \mathrm { : }$

$$
\hat {t} = \frac {1}{n _ {\mathrm{te}}} \sum_ {(z _ {i}, l _ {i}) \in \mathcal {D} _ {\mathrm{te}}} \mathbb {I} \left[ \mathbb {I} \left(f (z _ {i}) > \frac {1}{2}\right) = l _ {i} \right]\tag{2}
$$

as our C2ST statistic, where I is the indicator function. The intuition here is that if $P = Q$ , the test accuracy (2) should remain near chance-level. In opposition, if $P \neq Q$ and the binary classifier unveils distributional differences between the two samples, the test classification accuracy (2) should be greater than chance-level. Fifth, to accept or reject the null hypothesis, compute a p-value using the null distribution of the C2ST, as discussed next.

## 3.1 NULL AND ALTERNATIVE DISTRIBUTIONS

Each term I $[ \mathbb { I } ( f ( z _ { i } ) > 1 / 2 ) = l _ { i } ]$ appearing in (2) is an independent Bernoulli(p<sub>i</sub>) random variable, where $p _ { i }$ is the probability of classifying correctly the example $z _ { i }$ in $\mathcal { D } _ { \mathrm { t e } }$

First, under the null hypothesis $H _ { 0 } : P = Q$ , the samples $S _ { P } \sim P ^ { n }$ and $S _ { Q } \sim Q ^ { m }$ follow the same distribution, leading to an impossible binary classification problem. In that case, $n _ { \mathrm { t e } } \hat { t }$ follows a Binomial $\begin{array} { r } { ( n _ { \mathrm { t e } } , p = \frac { 1 } { 2 } ) } \end{array}$ distribution. Therefore, for large $n _ { \mathrm { t e } }$ , we can use the central limit theorem to approximate the null distribution of (2) by $\begin{array} { r } { \mathcal { N } ( \frac { 1 } { 2 } , \frac { 1 } { 4 n _ { \mathrm { t e } } } ) } \end{array}$

Second, under the alternative hypothesis $H _ { 1 } : P \neq Q$ , the statistic $n _ { \mathrm { t e } } \hat { t }$ follows a Poisson Binomial distribution, since the constituent Bernoulli random variables may not be identically distributed. In the following, we will approximate such Poisson Binomial distribution by the Binomial $( n , \bar { p } )$ distribution, where $\textstyle { \bar { p } } = { \frac { 1 } { n } } \sum _ { i = 1 } ^ { \cdot { \bar { n } } } p _ { i }$ (Ehm, 1991). Therefore, we can use the central limit theorem to approximate the alternative distribution of (2) by $\begin{array} { r } { \mathcal { N } ( \bar { p } , \frac { \bar { p } ( 1 - \bar { p } ) } { n _ { \mathrm { t c } } } ) } \end{array}$

## 3.2 TESTING POWER

To analyze the power (probability of correctly rejecting false null hypothesis) of C2ST, we assume that the our classifier has an expected (unknown) accuracy of $\begin{array} { r } { H _ { 0 } : \dot { t } = \frac { 1 } { 2 } } \end{array}$ under the null hypothesis ${ } ^ { \bullet } P = Q ^ { \bullet }$ , and an expected accuracy of $\begin{array} { r } { H _ { 1 } : t = \frac { 1 } { 2 } + \epsilon } \end{array}$ under the alternative hypothesis $^ { 6 6 } P \ne Q ^ { , }$ where $\epsilon \in ( 0 , \frac { 1 } { 2 } )$ is the effect size distinguishing $P$ from Q. Let Φ be the Normal cdf, $n _ { \mathrm { t e } }$ the number of samples available for testing, and α the significance level. Then,

Theorem 1. Given the conditions described in the previous paragraph, the approximate power of the statistic (2) is Φ $\left( \frac { \epsilon \sqrt { n _ { t e } } - \Phi ^ { - 1 } ( 1 - \alpha ) / 2 } { \sqrt { \frac { 1 } { 4 } - \epsilon ^ { 2 } } } \right)$

See Appendix B for a proof. The power bound in Theorem 1 has an optimal order of magnitude for multi-dimensional problems (Bai & Saranadasa, 1996; Gretton et al., 2012a; Reddi et al., 2015). These are problems with fixed d and $n \to \infty$ , where the power bounds do not depend on d.

Remark 1. We leave for future work the study of quadratic-time C2ST with optimal power in $h i g h { \cdot }$ dimensional problems (Ramdas et al., 2015). These are problems where the ratio $n / \bar { d }  c \in [ 0 , \bar { 1 } ]$ and the power bounds depend on d. One possible line ofresearch in this direction is to investigate the power and asymptotic distributions ofquadratic-time C2ST statistics $\begin{array} { r } { \frac { 1 } { n _ { t e } ( n _ { t e } - 1 ) } \sum _ { i \ne j } \mathbb { I } [ \mathbb { I } ( f ( z _ { i } , z _ { j } ) > } \end{array}$ $\begin{array} { r } { \frac { 1 } { 2 } ) = l _ { i } ] , } \end{array}$ , where the classifier $f ( z , z ^ { \prime } )$ predicts ifthe examples $( z , z ^ { \prime } )$ comefrom the same sample.

Theorem 1 also illustrates that maximizing the power of a C2ST is a trade-off between two competing objectives: choosing a classifier that maximizes the test accuracy  and maximizing the size ofthe test set $n _ { \mathrm { t e } } .$ . This relates to the well known bias-variance trade-off in machine learning. Indeed, simple classifiers will miss more nonlinear patterns in the data (leading to smaller test accuracy), but call for less training data (leading to larger test set sizes). On the other hand, flexible classifiers will miss less nonlinear patterns in the data (leading to higher test accuracy), but call for more training data (leading to smaller test sizes). Formally, the relationship between the test accuracy, sample size, and the flexibility of a classifier depends on capacity measures such as the VC-Dimension (Vapnik, 1998). Note that there is no restriction to perform model selection (such as cross-validation) on $\mathcal { D } _ { \mathrm { t r } } .$

Remark 2. We have focused on test statistics (2) built on top of the zero-one loss $\ell _ { 0 - 1 } ( y , y ^ { \prime } ) =$ $\mathbb { I } [ y = y ^ { \prime } ] \in \{ 0 , 1 \}$ These statistics give rise to Bernoulli random variables, which can exhibit high variance. However, our arguments are readily extended to real-valued binary classification losses. Then, the variance of such real-valued losses would describe the norm of the decision function of the classifier two-sample test, appear in the power expression from Theorem $^ { l , }$ and serve as a hyper-parameter to maximize power as in (Gretton et al., 2012b, Section $3 ) . ^ { 2 }$

## 3.3 INTERPRETABILITY

There are three ways to interpret the result of a C2ST. First, recall that the classifier predictions $f ( z _ { i } )$ are estimates of the conditional probabilities $p ( l _ { i } = 1 | z _ { i } )$ for each of the samples $z _ { i }$ in the test set. Inspecting these probabilities together with the true labels $l _ { i }$ determines which examples were correctly or wrongly labeled by the classifier, with the least or the most confidence. Therefore, the values $\bar { f } ( z _ { i } )$ explain where the two distributions differ. Second, C2ST inherit the interpretability of their classifiers to explain whichfeatures are most important to distinguish distributions, in the same way as the ME test (Jitkrittum et al., 2016). Examples of interpretable features include the filters of the first layer of a neural network, the feature importance of random forests, the weights of a generalized linear model, and so on. Third, C2ST return statistics tˆ in interpretable units: these relate to the percentage of samples correctly distinguishable between the two distributions. These interpretable numbers can complement the use of p-values.

## 3.4 PRIOR USES

The reduction of two-sample testing to binary classification was introduced in (Friedman, 2003), studied within the context of information theory in (Perez-Cruz, 2009; Reid & Williamson, 2011),´ discussed in (Fukumizu et al., 2009; Gretton et al., 2012a), and analyzed (for the case of linear discriminant analysis) in (Ramdas et al., 2016). The use of binary classifiers for two-sample testing is increasingly common in neuroscience: see (Pereira et al., 2009; Olivetti et al., 2012) and the references therein. Implicitly, binary classifiers also perform two-sample tests in algorithms that discriminate data from noise, such as unsupervised-as-supervised learning (Friedman et al., 2001), noise contrastive estimation (Gutmann & Hyvarinen, 2012), negative sampling (Mikolov et al., 2013),¨ and GANs (Goodfellow et al., 2014).

![](images/26bf0ced9179e4016b76fbdbc7defef101de97080e332663ae5ac351a5043bce.jpg)

![](images/7b0e4cd40ff2c4e13402c660945f9299909024316270428e8fbf4b633d9e54b9.jpg)

(c) Student-t versus Gaussian  
![](images/fd2d5bd54348b7a38e0d6ffd10d7f6c1d9b53f442f8f46fd363bdb36352afbc3.jpg)

![](images/354bb1f48baa155c83f81969e9c114fb2933fcfd87b25b48ab4106753fcab4c5.jpg)

![](images/cc3e714bf0c1632ee932477470b0a583e302ec9a6f7af9578db0a7631f773f7c.jpg)

![](images/8cbaacd58533f8ea092221dae82038a9c344e1aba205ab36dbcc20ab846c1034.jpg)  
Figure 1: Results (type-I and type-II errors) of our synthetic two-sample test experiments.

## 4 EXPERIMENTS ON TWO-SAMPLE TESTING

We study two variants of classifier-based two-sample tests (C2ST): one based on neural networks (C2ST-NN), and one based on k-nearest neighbours (C2ST-KNN). C2ST-NN has one hidden layer of 20 ReLU neurons, and trains for 100 epochs using the Adam optimizer (Kingma & Ba, 2015). C2ST-KNN uses $k = \lfloor n _ { \mathrm { t r } } ^ { 1 / 2 } \rfloor$ nearest neighbours for classification. Throughout our experiments, we did not observe a significant improvement in performance when increasing the flexibility of these classifiers (e.g., increasing the number of hidden neurons or decreasing the number of nearest neighbors). When analyzing one-dimensional data, we compare the performance of C2ST-NN and C2ST-KNN against the Wilcoxon-Mann-Whitney test (Wilcoxon, 1945; Mann & Whitney, 1947), the Kolmogorov-Smirnov test (Kolmogorov, 1933; Smirnov, 1939), and the Kuiper test (Kuiper, 1962). In all cases, we also compare the performance of C2ST-NN and C2ST-KNN against the linear-time estimate of the Maximum Mean Discrepancy (MMD) criterion (Gretton et al., 2012a), the ME test (Jitkrittum et al., 2016), and the SCF test (Jitkrittum et al., 2016). We use a significance level $\alpha = 0 . 0 5$ across all experiments and tests, unless stated otherwise. We use Gaussian approximations to compute the null distributions of C2ST-NN and C2ST-KNN. We use the implementations of the MMD, ME, and SCF tests gracefully provided by Jitkrittum et al. (2016), the scikit-learn implementation of the Kolmogorov-Smirnov and Wilcoxon tests, and the implementation from https://github.com/aarchiba/kuiper of the Kuiper test. The implementation of our experiments is available at https://github.com/lopezpaz/classifier\_tests.

## 4.1 EXPERIMENTS ON TWO-SAMPLE TESTING

Control of type-I errors We start by evaluating the correctness of all the considered two-sample tests by examining if the prescribed significance level $\alpha = 0 . 0 5$ upper-bounds their type-I error. To do so, we draw $x _ { 1 } , \dots , x _ { n } , y _ { 1 } , \dots , y _ { n } \sim { \mathcal { N } } ( 0 , 1 )$ , and run each two-sample test on the two samples $\{ x _ { i } \} _ { i = 1 } ^ { n }$ and $\{ y _ { i } \} _ { i = 1 } ^ { n }$ . In this setup, a type-I error would be to reject the true null hypothesis. Figure 1(a) shows that the type-I error of all tests is upper-bounded by the prescribed significance level, for all n 25, 50, 100, 500, 1000, 5000, 10000 and 100 random repetitions. Thus, all tests control their type-I error as expected, up to random variations due to finite experiments.

Gaussian versus Student We consider distinguishing between samples drawn from a Normal distribution and samples drawn from a Student’s t-distribution with ν degrees of freedom. We shift and scale both samples to exhibit zero-mean and unit-variance. Since the Student’s t distribution approaches the Normal distribution as ν increases, a two-sample test must focus on the peaks of the distributions to distinguish one from another. Figure 1(b,c) shows the percentage of type-II errors made by all tests as we vary separately n and $\nu ,$ over 100 trials (random samples). We set $n = 2 0 0 0$ when ν varies, and let $\nu = 3$ when n varies. The Wilcoxon-Mann-Whitney exhibits the worst performance, as expected (since the ranks mean of the Gaussian and Student’s t distributions coincide) in this experiment. The best performing method is the the one-dimensional Kuiper test, followed closely by the multi-dimensional tests C2ST-NN and ME.

<table><tr><td>Problem</td><td> $n^{te}$ </td><td>ME-full</td><td>ME-grid</td><td>SCF-full</td><td>SCF-grid</td><td>MMD-quad</td><td>MMD-lin</td><td>C2ST-NN</td></tr><tr><td>Bayes-Bayes</td><td>215</td><td>.012</td><td>.018</td><td>.012</td><td>.004</td><td>.022</td><td>.008</td><td>.002</td></tr><tr><td>Bayes-Deep</td><td>216</td><td>.954</td><td>.034</td><td>.688</td><td>.180</td><td>.906</td><td>.262</td><td>1.00</td></tr><tr><td>Bayes-Learn</td><td>138</td><td>.990</td><td>.774</td><td>.836</td><td>.534</td><td>1.00</td><td>.238</td><td>1.00</td></tr><tr><td>Bayes-Neuro</td><td>394</td><td>1.00</td><td>.300</td><td>.828</td><td>.500</td><td>.952</td><td>.972</td><td>1.00</td></tr><tr><td>Learn-Deep</td><td>149</td><td>.956</td><td>.052</td><td>.656</td><td>.138</td><td>.876</td><td>.500</td><td>1.00</td></tr><tr><td>Learn-Neuro</td><td>146</td><td>.960</td><td>.572</td><td>.590</td><td>.360</td><td>1.00</td><td>.538</td><td>1.00</td></tr></table>

Table 1: Type-I errors (first row) and powers (rest of rows) in distinguishing NIPS papers categories.

<table><tr><td>Problem</td><td> $n^{te}$ </td><td>ME-full</td><td>ME-grid</td><td>SCF-full</td><td>SCF-grid</td><td>MMD-quad</td><td>MMD-lin</td><td>C2ST-NN</td></tr><tr><td>± vs. ±</td><td>201</td><td>.010</td><td>.012</td><td>.014</td><td>.002</td><td>.018</td><td>.008</td><td>.002</td></tr><tr><td>+ vs. -</td><td>201</td><td>.998</td><td>.656</td><td>1.00</td><td>.750</td><td>1.00</td><td>.578</td><td>.997</td></tr></table>

Table 2: Type-I errors (first row) and powers (second row) in distinguishing facial expressions.

Independence testing on sinusoids For completeness, we showcase the use two-sample tests to measure statistical dependence. This can be done, as described in Section 2, by performing a two-sample test between the observed data $\{ ( x _ { i } , y _ { i } ) \} _ { i = 1 } ^ { n }$ and $\{ ( x _ { i } , y _ { \sigma ( i ) } ) \} _ { i = 1 } ^ { n }$ , where $\sigma$ is a random permutation. Since the distributions $P ( X ) P ( Y )$ and $P ( X , Y )$ are bivariate, only the C2ST-NN, C2ST-KNN, MMD, and ME tests compete in this task. We draw $( x _ { i } , y _ { i } )$ according to the generative model $x _ { i } \sim \mathcal { N } ( 0 , 1 ) , \epsilon _ { i } \sim \mathcal { N } ( 0 , \gamma ^ { 2 } )$ , and $y _ { i } \sim \cos ( \delta x _ { i } ) + \epsilon _ { i }$ . Here, $x _ { i }$ are iid examples from the random variable $X .$ , and $y _ { i }$ are iid examples from the random variable $Y .$ . Thus, the statistical dependence between $X$ and $\dot { Y }$ weakens as we increase the frequency $\delta$ of the sinusoid, or increase the variance $\gamma ^ { 2 }$ of the additive noise. Figure 1(d,e,f) shows the percentage of type-II errors made by C2ST-NN, C2ST-KNN, MMD, and ME as we vary separately $n , \delta ,$ and $\gamma$ over 100 trials. We let $n = 2 0 0 0 , \delta = 1 , \gamma = 0 . 2 5$ when fixed. Figure $^ { 1 ( \mathrm { d } , \mathrm { e } , \mathrm { f } ) }$ reveals that among all tests, C2ST-NN is the most efficient in terms of sample size, C2ST-KNN is the most robust with respect to high-frequency variations, and that C2ST-NN and ME are the most robust with respect to additive noise.

Distinguishing between NIPS articles We consider the problem of distinguishing between some of the categories of the 5903 articles published in the Neural Information Processing Systems (NIPS) conference from 1988 to 2015, as discussed in Jitkrittum et al. (2016). We consider articles on Bayesian inference (Bayes), neuroscience (Neuro), deep learning (Deep), and statistical learning theory (Learn). Table 1 shows the type-I errors (Bayes-Bayes row) and powers (rest of rows) for the tests reported in (Jitkrittum et al., 2016), together with C2ST-NN, at a significance level $\alpha = 0 . 0 1$ when averaged over 500 trials. In these experiments, C2ST-NN achieves maximum power, while upper-bounding its type-I error by α.

Distinguishing between facial expressions Finally, we apply C2ST-NN to the problem of distinguishing between positive (happy, neutral, surprised) and negative (afraid, angry, disgusted) facial expressions from the Karolinska Directed Emotional Faces dataset, as discussed in (Jitkrittum et al., 2016). See the fourth plot of Figure 2, first two-rows, for one example of each of these six emotions. Table 2 shows the type-I errors $( \pm \mathrm { \Delta v s } \pm \mathrm { r o w } )$ and the powers $\left( + \mathrm { \Delta v s } - \mathrm { r o w } \right)$ for the tests reported in (Jitkrittum et al., 2016), together with C2ST-NN, at $\alpha = 0 . 0 1$ , averaged over 500 trials. C2ST-NN achieves a near-optimal power, only marginally behind the perfect results of SCF-full and MMD-quad.

## 5 EXPERIMENTS ON GENERATIVE ADVERSARIAL NETWORK EVALUATION

Since effective generative models will produce examples barely distinguishable from real data, twosample tests arise as a natural alternative to evaluate generative models. Particularly, our interest is to evaluate the sample quality of generative models with intractable likelihoods, such as GANs (Goodfellow et al., 2014). GANs implement the adversarial game

$$
\min _ {g} \max _ {d} \underset {x \sim P (X)} {\mathbb {E}} \left[ \log (d (x)) \right] + \underset {z \sim P (Z)} {\mathbb {E}} \left[ \log (1 - d (g (z))) \right],\tag{3}
$$

![](images/3817c5fc6042c895c01d5aa33d084b7cb903d7ec50d97979760068170ecf919a.jpg)  
Table 3: Results on GAN evaluation. Lower test statistics are best. Full results in Appendix A.

where $d ( x )$ depicts the probability of the example x following the data distribution $P ( X )$ versus being synthesized by the generator. This is according to a trainable discriminator function d. In the adversarial game, the generator g plays to fool the discriminator d by transforming noise vectors $z \sim P ( Z )$ into real-looking examples $g ( z )$ On the opposite side, the discriminator plays to distinguish between real examples x and synthesized examples $g ( z )$ . To approximate the solution to (3), alternate the optimization of the two losses (Goodfellow et al., 2014) given by

$$
\begin{array}{r l} & L _ {d} (d) = \mathbb {E} _ {x} [ \ell (d (x), 1) ] + \mathbb {E} _ {z} [ \ell (d (g (z)), 0) ], \\ & L _ {g} (g) = \mathbb {E} _ {x} [ \ell (d (x), 0) ] + \mathbb {E} _ {z} [ \ell (d (g (z)), 1) ]. \end{array}\tag{4}
$$

Under the formalization (4), the adversarial game reduces to the sequential minimization of $L _ { d } ( d )$ and $L _ { g } ( g )$ , and reveals the true goal of the discriminator: to be the C2ST that best distinguishes data examples $x \sim P$ and synthesized examples $\hat { x } \sim \hat { P } .$ , where $\hat { P }$ is the probability distribution induced by sampling $z \sim P ( Z )$ and computing ${ \hat { x } } = g ( z )$ . The formalization (4) unveils the existence of an arbitrary binary classification loss function \` (See Remark 2), which in turn decides the divergence minimized between the real and fake data distributions (Nowozin et al., 2016).

Unfortunately, the evaluation of the log-likelihood of a GANs is intractable. Therefore, we will employ a two-sample test to evaluate the quality of the fake examples $\hat { x } = g ( z )$ . In simple terms, evaluating a GAN in this manner amounts to withhold some real data from the training process, and use it later in a two-sample test against the same amount of synthesized data. When the twosample test is a binary classifier (as discussed in Section 3), this procedure is simply training afresh discriminator on a fresh set of data. Since we train and test this fresh discriminator on held-out examples, it may differ from the discriminator trained along the GAN. In particular, the discriminator trained along with the GAN may have over-fitted to particular artifacts produced by the generator, thus becoming a poor C2ST.

We evaluate the use of two-sample tests for model selection in GANs. To this end, we train a number of DCGANs (Radford et al., 2016) on the bedroom class of LSUN (Yu et al., 2015) and the Labeled Faces in the Wild (LFW) dataset (Huang et al., 2007). We reused the Torch7 code of Radford et al. (2016) to train a set of DCGANs for 1, 10, 50, 100, 200 epochs, where the generator and discriminator networks are convolutional neural networks (LeCun et al., 1998) with $\{ 1 , 2 , 4 , 8 \} \times$ gf and 1, 2, 4, 8 df filters per layer, respectively. We evaluate each DCGAN on 10, 000 held-out examples using the fastest multi-dimensional two-sample tests: MMD, C2ST-NN, and C2ST-KNN.

Our first experiments revealed an interesting result. When performing two-sample tests directly on pixels, all tests obtain near-perfect test accuracy when distinguishing between real and synthesized (fake) examples. Such near-perfect accuracy happens consistently across DCGANs, regardless of the visual quality of their examples. This is because, albeit visually appealing, the fake examples contain checkerboard-like artifacts that are sufficient for the tests to consistently differentiate between real and fake examples. Odena et al. (2016) discovered this phenomenon concurrently with us.

![](images/286b2076fe927e8a9a30e6786924a4e1535b4652250d7bc368d49ba0964d6743.jpg)

![](images/14b7ba7f5e730d97813f50989c56f0d1e079e7af411ac9b7710538e5faf8937c.jpg)

![](images/9fbe505606a1fb988e132711c7813fcf1fd98387a1d069c4c563058c5c5b9329.jpg)  
Figure 2: Interpretability of C2ST. The color map corresponds to the value of p(l = 1 z).

On a second series of experiments, we featurize all images (both real and fake) using a deep convolutional ResNet (He et al., 2015) pre-trained on ImageNet, a large dataset of natural images (Russakovsky et al., 2015). In particular, we use the resnet-34 model from Gross & Wilber (2016). Reusing a model pre-trained on natural images ensures that the test will distinguish between real and fake examples based only on natural image statistics, such as Gabor filters, edge detectors, and so on. Such a strategy is similar to perceptual losses (Johnson et al., 2016) and inception scores (Salimans et al., 2016). In short, in order to evaluate how natural the images synthesized by a DCGAN look, one must employ a “natural discriminator”. Table 3 shows three GANs producing poor samples and three GANs producing good samples for the LSUN and LFW datasets, according to the MMD, C2ST-KNN, C2ST-NN tests on top of ResNet features. See Appendix A for the full list of results. Although it is challenging to provide with an objective evaluation of our results, we believe that the rankings provided by two-sample tests could serve for efficient early stopping and model selection.

Remark 3 (How good is my GAN? Is it overfitting?). Evaluating generative models is a delicate issue (Theis et al., 2016), but two-sample tests may offer some guidance. In particular, good (nonoverfitting) generative models should produce similar two-sample test statistics when comparing their generated samples to both the train-set and the test-set samples. <sup>3</sup> As a general recipe, prefer the smallest (in number ofparameters) generative model that achieves the same and small two-sample test statistic when comparing their generated samples to both the train-set and test-set samples.

We have seen that GANs of different quality may lead to the same (perfect) C2ST statistic. To allow a finer comparison between generative models, we recommend implementing C2ST using a margin classifier with finite norm, or using as statistic the whole area under the C2ST training curve (on train-set or test-set samples).

## 5.1 EXPERIMENTS ON INTERPRETABILITY

We illustrate the interpretability power of C2ST. First, the predictive uncertainty of C2ST sheds light on where the two samples under consideration agree or differ. In the context of GANs, this interpretability is useful to locate captured or dropped modes. In the first plot of Figure 2, a C2ST-NN separates two bivariate Gaussian distributions with different means. When performing this separation, the C2ST-NN provides an explicit decision boundary that illustrates where the two distributions separate from each other. In the second plot of Figure 2, a C2ST-NN separates a Gaussian distribution from a Student’s t distribution with ν = 3, after scaling both to zero-mean and unit-variance. The plot reveals that the peaks of the distributions are their most differentiating feature. Finally, the third plot of Figure 2 displays, for the LFW and LSUN datasets, five examples classified as real with high uncertainty (first row, better looking examples), and five examples classified as fake with high certainty (second row, worse looking examples).

Second, the features learnt by the classifier of a C2ST are also a mechanism to understand the differences between the two samples under study. The third plot of Figure 2 shows six examples from the Karolinska Directed Emotional Faces dataset, analyzed in Section 4.1. In that same figure, we arrange the weights of the first linear layer of C2ST-NN into the feature most activated at positive examples (bottom left, positive facial expressions), the feature most activated at negative examples (bottom middle, negative facial expressions), and the “discriminative feature”, obtained by substracting these two features (bottom right). The discriminative feature of C2ST-NN agrees with the one found by (Jitkrittum et al., 2016): positive and negative facial expressions are best distinguished at the eyebrows, smile lines, and lips. A similar analysis Jitkrittum et al. (2016) on the C2ST-NN features in the NIPS article classification problem (Section 4.1) reveals that the features most activated for the “statistical learning theory” category are those associated to the words inequ, tight, power, sign, hypothesi, norm, hilbert. The features most activated for the “Bayesian inference” category are those associated to the words infer, markov, graphic, conjug, carlo, automat, laplac.

## 6 EXPERIMENTS ON CONDITIONAL GANS FOR CAUSAL DISCOVERY

In causal discovery, we study the causal structure underlying a set of d random variables $X _ { 1 } , \ldots , X _ { d } .$ In particular, we assume that the random variables $X _ { 1 } , \ldots , X _ { d }$ share a causal structure described by a collection of Structural Equations, or SEs (Pearl, 2009). More specifically, we assume that the random variable $X _ { i }$ takes values as described by the SE $X _ { i } = g _ { i } ( \mathrm { P a } ( \dot { X } _ { i } , \mathcal { G } ) , N _ { i } )$ , for all $i = 1 , \ldots , d .$ In the previous, is a Directed Acyclic Graph (DAG) with vertices associated to each of the random variables $X _ { 1 } , \ldots , X _ { d }$ . Also in the same equation, Pa( $X _ { i } , g )$ denotes the set of random variables which are parents of $X _ { i }$ in the graph ${ \mathcal { G } } ,$ and $\mathsf { \bar { N } } _ { i }$ is an independent noise random variable that follows the probability distribution $P ( { \bar { N } } _ { i } )$ . Then, we say that $\bar { X _ { i } }  X _ { j } \mathrm { { i f } } X _ { i } \in \mathrm { { P a } } ( X _ { j } )$ , since a change in $X _ { i }$ will cause a change in $X _ { j } ,$ as described by the i-th SE.

The goal of causal discovery is to infer the causal graph given a sample from $P ( X _ { 1 } , \ldots , X _ { d } )$ . For the sake of simplicity, we focus on the discovery of causal relations between two random variables, denoted by $X$ and $\dot { Y }$ . That is, given the sample ${ \mathcal { D } } = \{ ( x _ { i } , y _ { i } ) \} _ { i = 1 } ^ { n } \sim P ^ { n } ( X , Y )$ , our goal is to conclude whether $^ { 6 6 } X$ causes $Y ^ { 5 }$ , or $^ { 6 6 } Y$ causes $X ^ { \dag }$ . We call this problem cause-effect discovery (Mooij et al., 2016). In the case where $X  Y$ , we can write the cause-effect relationship as:

$$
x \sim P (X), \quad n \sim P (N), \quad y \leftarrow g (x, n).\tag{5}
$$

The current state-of-the-art in the cause-effect discovery is the family of Additive Noise Models, or ANM (Mooij et al., 2016). These methods assume that the SE (5) allow the expression $y  g ( x ) + n .$ and exploit the independence assumption between the cause random variable $\dot { X }$ and the noise random variable N to analyze the distribution of nonlinear regression residuals, in both causal directions.

Unfortunately, assuming independent additive noise is often too simplistic (for instance, the noise could be heteroskedastic or multiplicative). Because of this reason, we propose to use Conditional Generative Adversarial Networks, or CGANs (Mirza & Osindero, 2014) to address the problem of cause-effect discovery. Our motivation is the shocking resemblance between the generator of a CGAN and the SE (5): the random variable X is the conditioning variable input to the generator, the random variable N is the noise variable input to the generator, and the random variable Y is the variable synthesized by the generator. Furthermore, CGANs respect the independence between the cause X and the noise N by construction, since $n \sim P ( N )$ is independent from all other variables. This way, CGANs bypass the additive noise assumption naturally, and allow arbitrary interactions $g ( X , N )$ between the cause variable X and the noise variable $N$

To implement our cause-effect inference algorithm in practice, recall that training a CGAN from X to $Y$ minimizes the two following objectives in alternation:

$$
\begin{array}{r l} & L _ {d} (d) = \mathbb {E} _ {x, y} \left[ \ell (d (x, y), 1) \right] + \mathbb {E} _ {x, z} \left[ \ell (d (x, g (x, z)), 0) \right], \\ & L _ {g} (g) = \mathbb {E} _ {x, y} \left[ \ell (d (x, y), 0) \right] + \mathbb {E} _ {x, z} \left[ \ell (d (x, g (x, z)), 1) \right]. \end{array}
$$

Our recipe for cause-effect is to learn two CGANs: one with a generator $g _ { y }$ from X to Y to synthesize the dataset $\mathcal { D } _ { X  Y } = \{ ( x _ { i } , g _ { y } ( x _ { i } , z _ { i } ) ) \} _ { i = 1 } ^ { n }$ , and one with a generator $g _ { x }$ from $Y$ to $X$ to synthesize the dataset ${ \mathcal D } _ { X  Y } = \{ ( g _ { x } ( y _ { i } , z _ { i } ) , y _ { i } ) \} _ { i = 1 } ^ { n }$ . Then, we prefer the causal direction $X  Y$ if the two-sample test statistic between the real sample $\mathcal { D }$ and ${ \mathcal { D } } _ { X  Y }$ is smaller than the one between $\mathcal { D }$ and $\mathcal { D } _ { Y  X }$ . Thus, our method is Occam’s razor at play: declare the simplest direction (in terms of conditional generative modeling) as the true causal direction.

Table 4 summarizes the performance of this procedure when applied to the 99 Tubingen cause-effect¨ pairs dataset, version August 2016 (Mooij et al., 2016). RCC is the Randomized Causation Coefficient of (Lopez-Paz et al., 2015). The Ensemble-CGAN-C2ST trains 100 CGANs, and decides the causal direction by comparing the top generator obtained in each causal direction, as told by C2ST-KNN.

<table><tr><td>Method</td><td>ANM-HSIC</td><td>IGCI</td><td>RCC</td><td>CGAN-C2ST</td><td>Ensemble</td><td>C2ST type</td></tr><tr><td rowspan="3">Accuracy</td><td rowspan="3">67%</td><td rowspan="3">71%</td><td rowspan="3">76%</td><td>73%</td><td>82%</td><td>KNN</td></tr><tr><td>70%</td><td>73%</td><td>NN</td></tr><tr><td>58%</td><td>65%</td><td>MMD</td></tr></table>

Table 4: Results on cause-effect discovery on the Tubingen pairs experiment.¨

The need to ensemble is a remainder of the unstable behaviour of generative adversarial training, but also highlights the promise of such models for causal discovery.

## 7 CONCLUSION

Our take-home message is that modern binary classifiers can be easily turned into powerful two-sample tests. We have shown that these classifier two-sample tests set a new state-of-the-art in performance, and enjoy unique attractive properties: they are easy to implement, learn a representation of the data on the fly, have simple asymptotic distributions, and allow different ways to interpret how the two samples under study differ. Looking into the future, the use of binary classifiers as two-sample tests provides a flexible and scalable approach for the evaluation and comparison of generative models (such as GANs), and opens the door to novel applications of these methods, such as causal discovery.

## REFERENCES

Z. Bai and H. Saranadasa. Effect of high dimension: by an example of a two sample problem. Statistica Sinica, 1996.

Y. Bengio, L. Yao, and K. Cho. Bounding the test log-likelihood of generative models. arXiv, 2013.

W. Bounliphone, E. Belilovsky, M. B. Blaschko, I. Antonoglou, and A. Gretton. A test of relative similarity for model selection in generative models. arXiv, 2015.

G. E. P. Box. Sampling and bayes’ inference in scientific modelling and robustness. Journal of the Royal Statistical Society, 1980.

K. P. Chwialkowski, A. Ramdas, D. Sejdinovic, and A. Gretton. Fast two-sample testing with analytic representations of probability measures. NIPS, 2015.

K. G. Dziugaite, D. M. Roy, and Z. Ghahramani. Training generative neural networks via Maximum Mean Discrepancy optimization. UAI, 2015.

W. Ehm. Binomial approximation to the poisson binomial distribution. Statistics & Probability Letters, 1991.

J. Friedman, T. Hastie, and R. Tibshirani. The elements of statistical learning. Springer, 2001.

J. H. Friedman. On multivariate goodness of fit and two sample testing. eConf, 2003.

K. Fukumizu, A. Gretton, Gert R. L., B. Scholkopf, and B. Sriperumbudur. Kernel choice and¨ classifiability for rkhs embeddings of probability distributions. NIPS, 2009.

I. Goodfellow, J. Pouget-Abadie, M. Mirza, B. Xu, D. Warde-Farley, S. Ozair, A. Courville, and Y. Bengio. Generative adversarial nets. NIPS, 2014.

A. Gretton, O. Bousquet, A. Smola, and B. Scholkopf. Measuring statistical dependence with¨ hilbert-schmidt norms. In ALT, 2005.

A. Gretton, K. M. Borgwardt, M. J. Rasch, B. Scholkopf, and A. J. Smola. A kernel two-sample test.¨ JMLR, 2012a.

A. Gretton, D. Sejdinovic, H. Strathmann, S. Balakrishnan, M. Pontil, K. Fukumizu, and B. Sriperumbudur. Optimal kernel choice for large-scale two-sample tests. NIPS, 2012b.

S. Gross and M. Wilber. Training and investigating residual nets, 2016. URL http://torch. ch/blog/2016/02/04/resnets.html.

M. U. Gutmann and A. Hyvarinen. Noise-contrastive estimation of unnormalized statistical models,¨ with applications to natural image statistics. JMLR, 2012.

K. He, X. Zhang, S. Ren, and J. Sun. Deep residual learning for image recognition. CVPR, 2015.

G. B. Huang, M. Ramesh, T. Berg, and E. Learned-Miller. Labeled faces in the wild: A database for studying face recognition in unconstrained environments. Technical report, University of Massachusetts, Amherst, 2007.

W. Jitkrittum, Z. Szabo, K. Chwialkowski, and A. Gretton. Interpretable Distribution Features with Maximum Testing Power. NIPS, 2016.

J. Johnson, A. Alahi, and L. Fei-Fei. Perceptual Losses for Real-Time Style Transfer and Super-Resolution. ECCV, 2016.

T. Kanamori, T. Suzuki, and M. Sugiyama. f-divergence estimation and two-sample homogeneity test under semiparametric density-ratio models. arXiv, 2010.

D. Kingma and J. Ba. Adam: A method for stochastic optimization. ICLR, 2015.

A. N. Kolmogorov. Sulla determinazione empirica di una legge di distribuzione. Inst. Ital. Attuari, 1933.

N. H. Kuiper. Tests concerning random points on a circle. Nederl. Akad. Wetensch. Proc., 63, 1962.

Y. LeCun, L. Bottou, Y. Bengio, and P. Haffner. Gradient-based learning applied to document recognition. Proceedings of the IEEE, 1998.

E. L. Lehmann and J. P. Romano. Testing statistical hypotheses. Springer, 2006.

J. R. Lloyd and Z. Ghahramani. Statistical model criticism using kernel two sample tests. NIPS, 2015.

D. Lopez-Paz, K. Muandet, B. Scholkopf, and I. Tolstikhin. Towards a learning theory of cause-effect¨ inference. In ICML, pp. 1452–1461, 2015.

H. B. Mann and D. R. Whitney. On a test of whether one of two random variables is stochastically larger than the other. The annals ofmathematical statistics, 1947.

A. K. Menon and C. S. Ong. Linking losses for density ratio and class-probability estimation. ICML, 2016.

T. Mikolov, I. Sutskever, K. Chen, G. S. Corrado, and J. Dean. Distributed representations of words and phrases and their compositionality. NIPS, 2013.

M. Mirza and S. Osindero. Conditional generative adversarial nets. arXiv, 2014.

S. Mohamed and B. Lakshminarayanan. Learning in Implicit Generative Models. arXiv, 2016.

J. M. Mooij, J. Peters, D. Janzing, J. Zscheischler, and B. Scholkopf. Distinguishing cause from ¨ effect using observational data: methods and benchmarks. JMLR, 2016.

S. Nowozin, B. Cseke, and R. Tomioka. f-GAN: Training generative neural samplers using variational divergence minimization. NIPS, 2016.

A. Odena, V. Dumoulin, and C. Olah. Deconvolution and checkerboard artifacts. http://distill.pub/2016/deconv-checkerboard/, 2016.

E. Olivetti, S. Greiner, and P. Avesani. Induction in neuroscience with classification: issues and solutions. In Machine Learning and Interpretation in Neuroimaging. 2012.

J. Pearl. Causality. Cambridge University Press, 2009.

F. Pereira, T. Mitchell, and M. Botvinick. Machine learning classifiers and fMRI: a tutorial overview. Neuroimage, 2009.

F. Perez-Cruz. Estimation of information theoretic measures for continuous random variables.´ NIPS, 2009.

A. Radford, L. Metz, and S. Chintala. Unsupervised representation learning with deep convolutional generative adversarial networks. ICLR, 2016.

A. Ramdas, S. J. Reddi, B. Poczos, A. Singh, and L. Wasserman. Adaptivity and Computation-Statistics Tradeoffs for Kernel and Distance based High Dimensional Two Sample Testing. arXiv, 2015.

A. Ramdas, A. Singh, and L. Wasserman. Classification accuracy as a proxy for two sample testing. arXiv, 2016.

S. J. Reddi, A. Ramdas, B. Poczos, A. Singh, and L. A. Wasserman. On the high dimensional power´ of a linear-time two sample test under mean-shift alternatives. AISTATS, 2015.

M. D. Reid and R. C. Williamson. Information, divergence and risk for binary experiments. JMLR, 2011.

O. Russakovsky, J. Deng, H. Su, J. Krause, S. Satheesh, S. Ma, Z. Huang, A. Karpathy, A. Khosla, M. Bernstein, A. C. Berg, and L. Fei-Fei. ImageNet large scale visual recognition challenge. IJCV, 2015.

T. Salimans, I. Goodfellow, W. Zaremba, V. Cheung, A. Radford, and X. Chen. Improved techniques for training GANs. NIPS, 2016.

N. V. Smirnov. On the estimation of the discrepancy between empirical curves of distribution for two independent samples. Bull. Math. Univ. Moscou, 1939.

A. J. Smola and B. Scholkopf.¨ Learning with kernels. Citeseer, 1998.

Student. The probable error of a mean. Biometrika, 1908.

D. J. Sutherland, H.-Y. Tung, H. Strathmann, S. De, A. Ramdas, A. Smola, and A. Gretton. Generative Models and Model Criticism via Optimized Maximum Mean Discrepancy. arXiv, 2016.

L. Theis, A. van den Oord, and M. Bethge. A note on the evaluation of generative models. ICLR, 2016.

V. Vapnik. Statistical learning theory. Wiley New York, 1998.

F. Wilcoxon. Individual comparisons by ranking methods. Biometrics bulletin, 1945.

M. Wornowizki and R. Fried. Two-sample homogeneity tests based on divergence measures. Compu tational Statistics, 2016.

F. Yu, A. Seff, Y. Zhang, S. Song, T. Funkhouser, and J. Xiao. LSUN: Construction of a Large-scale Image Dataset using Deep Learning with Humans in the Loop. arXiv, 2015.

## A RESULTS ON EVALUATION OF GENERATIVE ADVERSARIAL NETWORKS

<table><tr><td>gf</td><td>df</td><td>ep</td><td>random sample</td><td>MMD</td><td>KNN</td><td>NN</td></tr><tr><td>-</td><td>-</td><td>-</td><td></td><td>-</td><td>-</td><td>-</td></tr><tr><td>32</td><td>32</td><td>1</td><td></td><td>0.154</td><td>0.994</td><td>1.000</td></tr><tr><td>32</td><td>32</td><td>10</td><td></td><td>0.024</td><td>0.831</td><td>0.996</td></tr><tr><td>32</td><td>32</td><td>50</td><td></td><td>0.026</td><td>0.758</td><td>0.983</td></tr><tr><td>32</td><td>32</td><td>100</td><td></td><td>0.014</td><td>0.797</td><td>0.974</td></tr><tr><td>32</td><td>32</td><td>200</td><td></td><td>0.012</td><td>0.798</td><td>0.964</td></tr><tr><td>32</td><td>64</td><td>1</td><td></td><td>0.330</td><td>0.984</td><td>1.000</td></tr><tr><td>32</td><td>64</td><td>10</td><td></td><td>0.035</td><td>0.897</td><td>0.997</td></tr><tr><td>32</td><td>64</td><td>50</td><td></td><td>0.020</td><td>0.804</td><td>0.989</td></tr><tr><td>32</td><td>64</td><td>100</td><td></td><td>0.032</td><td>0.936</td><td>0.998</td></tr><tr><td>32</td><td>64</td><td>200</td><td></td><td>0.048</td><td>0.962</td><td>1.000</td></tr><tr><td>32</td><td>96</td><td>1</td><td></td><td>0.915</td><td>0.997</td><td>1.000</td></tr><tr><td>32</td><td>96</td><td>10</td><td></td><td>0.927</td><td>0.991</td><td>1.000</td></tr><tr><td>32</td><td>96</td><td>50</td><td></td><td>0.924</td><td>0.991</td><td>1.000</td></tr><tr><td>32</td><td>96</td><td>100</td><td></td><td>0.928</td><td>0.991</td><td>1.000</td></tr><tr><td>32</td><td>96</td><td>200</td><td></td><td>0.928</td><td>0.991</td><td>1.000</td></tr><tr><td>64</td><td>32</td><td>1</td><td></td><td>0.389</td><td>0.987</td><td>1.000</td></tr><tr><td>64</td><td>32</td><td>10</td><td></td><td>0.023</td><td>0.842</td><td>0.979</td></tr><tr><td>64</td><td>32</td><td>50</td><td></td><td>0.018</td><td>0.788</td><td>0.977</td></tr><tr><td>64</td><td>32</td><td>100</td><td></td><td>0.017</td><td>0.753</td><td>0.959</td></tr><tr><td>64</td><td>32</td><td>200</td><td></td><td>0.018</td><td>0.736</td><td>0.963</td></tr><tr><td>64</td><td>64</td><td>1</td><td></td><td>0.313</td><td>0.964</td><td>1.000</td></tr><tr><td>64</td><td>64</td><td>10</td><td></td><td>0.021</td><td>0.825</td><td>0.988</td></tr><tr><td>64</td><td>64</td><td>50</td><td></td><td>0.014</td><td>0.864</td><td>0.978</td></tr><tr><td>64</td><td>64</td><td>100</td><td></td><td>0.019</td><td>0.685</td><td>0.978</td></tr><tr><td>64</td><td>64</td><td>200</td><td></td><td>0.021</td><td>0.775</td><td>0.980</td></tr><tr><td>64</td><td>96</td><td>1</td><td></td><td>0.891</td><td>0.996</td><td>1.000</td></tr><tr><td>64</td><td>96</td><td>10</td><td></td><td>0.158</td><td>0.830</td><td>0.999</td></tr><tr><td>64</td><td>96</td><td>50</td><td></td><td>0.015</td><td>0.801</td><td>0.980</td></tr><tr><td>64</td><td>96</td><td>100</td><td></td><td>0.016</td><td>0.866</td><td>0.976</td></tr><tr><td>64</td><td>96</td><td>200</td><td></td><td>0.020</td><td>0.755</td><td>0.983</td></tr><tr><td>96</td><td>32</td><td>1</td><td></td><td>0.356</td><td>0.986</td><td>1.000</td></tr><tr><td>96</td><td>32</td><td>10</td><td></td><td>0.022</td><td>0.770</td><td>0.991</td></tr><tr><td>96</td><td>32</td><td>50</td><td></td><td>0.024</td><td>0.748</td><td>0.949</td></tr><tr><td>96</td><td>32</td><td>100</td><td></td><td>0.022</td><td>0.745</td><td>0.965</td></tr><tr><td>96</td><td>32</td><td>200</td><td></td><td>0.024</td><td>0.689</td><td>0.981</td></tr><tr><td>96</td><td>64</td><td>1</td><td></td><td>0.287</td><td>0.978</td><td>1.000</td></tr><tr><td>96</td><td>64</td><td>10</td><td></td><td>0.012</td><td>0.825</td><td>0.966</td></tr><tr><td>96</td><td>64</td><td>50</td><td></td><td>0.017</td><td>0.812</td><td>0.962</td></tr><tr><td>96</td><td>64</td><td>100</td><td></td><td>0.019</td><td>0.670</td><td>0.983</td></tr><tr><td>96</td><td>64</td><td>200</td><td></td><td>0.020</td><td>0.711</td><td>0.972</td></tr><tr><td>96</td><td>96</td><td>1</td><td></td><td>0.672</td><td>0.999</td><td>1.000</td></tr><tr><td>96</td><td>96</td><td>10</td><td></td><td>0.671</td><td>0.999</td><td>1.000</td></tr><tr><td>96</td><td>96</td><td>50</td><td></td><td>0.829</td><td>0.999</td><td>1.000</td></tr><tr><td>96</td><td>96</td><td>100</td><td></td><td>0.668</td><td>0.999</td><td>1.000</td></tr><tr><td>96</td><td>96</td><td>200</td><td></td><td>0.849</td><td>0.999</td><td>1.000</td></tr><tr><td>32</td><td>32</td><td>1</td><td></td><td>0.806</td><td>1.000</td><td>1.000</td></tr><tr><td>32</td><td>32</td><td>10</td><td></td><td>0.152</td><td>0.940</td><td>1.000</td></tr><tr><td>32</td><td>32</td><td>50</td><td></td><td>0.042</td><td>0.788</td><td>0.993</td></tr><tr><td>32</td><td>32</td><td>100</td><td></td><td>0.029</td><td>0.808</td><td>0.982</td></tr><tr><td>32</td><td>32</td><td>200</td><td></td><td>0.022</td><td>0.776</td><td>0.970</td></tr><tr><td>32</td><td>64</td><td>1</td><td></td><td>0.994</td><td>1.000</td><td>1.000</td></tr><tr><td>32</td><td>64</td><td>10</td><td></td><td>0.989</td><td>1.000</td><td>1.000</td></tr><tr><td>32</td><td>64</td><td>50</td><td></td><td>0.050</td><td>0.808</td><td>0.985</td></tr><tr><td>32</td><td>64</td><td>100</td><td></td><td>0.036</td><td>0.766</td><td>0.972</td></tr><tr><td>32</td><td>64</td><td>200</td><td></td><td>0.015</td><td>0.817</td><td>0.987</td></tr><tr><td>32</td><td>96</td><td>1</td><td></td><td>0.995</td><td>1.000</td><td>1.000</td></tr><tr><td>32</td><td>96</td><td>10</td><td></td><td>0.992</td><td>1.000</td><td>1.000</td></tr><tr><td>32</td><td>96</td><td>50</td><td></td><td>0.995</td><td>1.000</td><td>1.000</td></tr><tr><td>32</td><td>96</td><td>100</td><td></td><td>0.053</td><td>0.778</td><td>0.987</td></tr><tr><td>64</td><td>96</td><td>200</td><td></td><td>0.037</td><td>0.779</td><td>0.995</td></tr><tr><td>64</td><td>32</td><td>1</td><td></td><td>1.041</td><td>1.000</td><td>1.000</td></tr><tr><td>64</td><td>32</td><td>10</td><td></td><td>0.086</td><td>0.971</td><td>1.000</td></tr><tr><td>64</td><td>32</td><td>50</td><td></td><td>0.043</td><td>0.756</td><td>0.988</td></tr><tr><td>64</td><td>32</td><td>100</td><td></td><td>0.018</td><td>0.746</td><td>0.973</td></tr><tr><td>64</td><td>32</td><td>200</td><td></td><td>0.025</td><td>0.757</td><td>0.972</td></tr><tr><td>64</td><td>64</td><td>1</td><td></td><td>0.836</td><td>1.000</td><td>1.000</td></tr><tr><td>64</td><td>64</td><td>10</td><td></td><td>0.103</td><td>0.910</td><td>0.998</td></tr><tr><td>64</td><td>64</td><td>50</td><td></td><td>0.018</td><td>0.712</td><td>0.973</td></tr><tr><td>64</td><td>64</td><td>100</td><td></td><td>0.020</td><td>0.784</td><td>0.950</td></tr><tr><td>64</td><td>64</td><td>200</td><td></td><td>0.022</td><td>0.719</td><td>0.974</td></tr><tr><td>64</td><td>96</td><td>1</td><td></td><td>1.003</td><td>1.000</td><td>1.000</td></tr><tr><td>64</td><td>96</td><td>10</td><td></td><td>1.015</td><td>1.000</td><td>1.000</td></tr><tr><td>64</td><td>96</td><td>50</td><td></td><td>1.002</td><td>1.000</td><td>1.000</td></tr><tr><td>64</td><td>96</td><td>100</td><td></td><td>1.063</td><td>1.000</td><td>1.000</td></tr><tr><td>64</td><td>96</td><td>200</td><td></td><td>1.061</td><td>1.000</td><td>1.000</td></tr><tr><td>96</td><td>32</td><td>1</td><td></td><td>1.022</td><td>1.000</td><td>1.000</td></tr><tr><td>96</td><td>32</td><td>10</td><td></td><td>0.222</td><td>0.978</td><td>1.000</td></tr><tr><td>96</td><td>32</td><td>50</td><td></td><td>0.026</td><td>0.734</td><td>0.965</td></tr><tr><td>96</td><td>32</td><td>100</td><td></td><td>0.016</td><td>0.735</td><td>0.964</td></tr><tr><td>96</td><td>32</td><td>200</td><td></td><td>0.021</td><td>0.780</td><td>0.973</td></tr><tr><td>96</td><td>64</td><td>1</td><td></td><td>0.715</td><td>1.000</td><td>1.000</td></tr><tr><td>96</td><td>64</td><td>10</td><td></td><td>0.042</td><td>0.904</td><td>0.999</td></tr><tr><td>96</td><td>64</td><td>50</td><td></td><td>0.024</td><td>0.697</td><td>0.971</td></tr><tr><td>96</td><td>64</td><td>100</td><td></td><td>0.028</td><td>0.744</td><td>0.983</td></tr><tr><td>96</td><td>64</td><td>200</td><td></td><td>0.020</td><td>0.697</td><td>0.976</td></tr><tr><td>96</td><td>96</td><td>1</td><td></td><td>0.969</td><td>1.000</td><td>1.000</td></tr><tr><td>96</td><td>96</td><td>10</td><td></td><td>0.920</td><td>1.000</td><td>1.000</td></tr><tr><td>96</td><td>96</td><td>50</td><td></td><td>0.926</td><td>1.000</td><td>1.000</td></tr><tr><td>96</td><td>96</td><td>100</td><td></td><td>0.920</td><td>1.000</td><td>1.000</td></tr><tr><td>96</td><td>96</td><td>200</td><td></td><td>0.923</td><td>1.000</td><td>1.000</td></tr></table>

Table 5: GAN evaluation results on the LSUN dataset, for all epochs (ep), filters in discriminator (df), filters in generator (gf), and test statistics (for MMD, C2ST-KNN, C2ST-NN). A lower test statistic estimates that the GAN produces better samples. Best viewed with zoom.

Table 6: GAN evaluation results on the LFW dataset, for all epochs (ep), filters in discriminator (df), filters in generator (gf), and test statistics (for MMD, C2ST-KNN, C2ST-NN). A lower test statistic estimates that the GAN produces better samples. Best viewed with zoom.

## B PROOF OF THEOREM 1

Our statistic is a random variable $T \ \sim \ { \mathcal N } \left( { \textstyle { \frac { 1 } { 2 } } } , { \frac { 1 } { 4 n _ { \mathrm { t e } } } } \right)$ under the null hypothesis, and $T \sim$ $\begin{array} { r } { \mathcal { N } \left( \frac { 1 } { 2 } + \epsilon , n _ { \mathrm { t e } } ^ { - 1 } \left( \frac { 1 } { 4 } - \epsilon ^ { 2 } \right) \right) } \end{array}$ under the alternative hypothesis. Furthermore, at a significance level $\alpha ,$ the threshold of our statistic is $\begin{array} { r } { z _ { \alpha } = \frac { 1 } { 2 } + \frac { \Phi ^ { - 1 } ( 1 - \alpha ) } { \sqrt { 4 n _ { \mathrm { t e } } } } } \end{array}$ ; under this threshold we would accept the null hypothesis. Then, the probability of making a type-II error is

$$
\begin{array}{l} \mathbb {P} _ {T \sim \mathcal {N} \left(\frac {1}{2} + \epsilon , \frac {\frac {1}{4} - \epsilon^ {2}}{n _ {\mathrm{te}}}\right)} (T <   z _ {\alpha}) = \mathbb {P} _ {T ^ {\prime} \sim \mathcal {N} \left(0, \frac {\frac {1}{4} - \epsilon^ {2}}{n _ {\mathrm{te}}}\right)} \left(T ^ {\prime} <   \frac {\Phi^ {- 1} (1 - \alpha)}{\sqrt {4 n _ {\mathrm{te}}}} - \epsilon\right) \\ \qquad = \Phi \left(\sqrt {\frac {n _ {\mathrm{te}}}{\frac {1}{4} - \epsilon^ {2}}} \left(\frac {\Phi^ {- 1} (1 - \alpha)}{\sqrt {4 n _ {\mathrm{te}}}} - \epsilon\right)\right) \\ \qquad = \Phi \left(\frac {\Phi^ {- 1} (1 - \alpha) / 2 - \epsilon \sqrt {n _ {\mathrm{te}}}}{\sqrt {\frac {1}{4} - \epsilon^ {2}}}\right). \end{array}
$$

Therefore, the power of the test is

$$
\pi (\alpha , n _ {\mathrm{te}}, \epsilon) = 1 - \Phi \left(\frac {\Phi^ {- 1} (1 - \alpha) / 2 - \epsilon \sqrt {n _ {\mathrm{te}}}}{\sqrt {\frac {1}{4} - \epsilon^ {2}}}\right) = \Phi \left(\frac {\epsilon \sqrt {n _ {\mathrm{te}}} - \Phi^ {- 1} (1 - \alpha) / 2}{\sqrt {\frac {1}{4} - \epsilon^ {2}}}\right),
$$

which concludes the proof.

## C ACKNOWLEDGEMENTS

We are thankful to L. Bottou, B. Graham, D. Kiela, M. Rojas-Carulla, I. Tolstikhin, and M. Tygert for their help in improving the quality of this manuscript. This work was partly supported by ERC grant LEAP (no. 336845) and CIFAR Learning in Machines & Brains program.