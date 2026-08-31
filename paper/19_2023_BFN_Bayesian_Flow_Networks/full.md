# Bayesian Flow Networks

Alex Graves, Rupesh Kumar Srivastava, Timothy Atkinson, Faustino Gomez

{alex,rupesh,timothy,tino}@nnaisense.com

NNAISENSE

## Abstract

This paper introduces Bayesian Flow Networks (BFNs), a new class of generative model in which the parameters of a set of independent distributions are modified with Bayesian inference in the light of noisy data samples, then passed as input to a neural network that outputs a second, interdependent distribution. Starting from a simple prior and iteratively updating the two distributions yields a generative procedure similar to the reverse process of difusion models; however it is conceptually simpler in that no forward process is required. Discrete and continuous-time loss functions are derived for continuous, discretised and discrete data, along with sample generation procedures. Notably, the network inputs for discrete data lie on the probability simplex, and are therefore natively diferentiable, paving the way for gradient-based sample guidance and few-step generation in discrete domains such as language modelling. The loss function directly optimises data compression and places no restrictions on the network architecture. In our experiments BFNs achieve competitive log-likelihoods for image modelling on dynamically binarized MNIST and CIFAR-10, and outperform all known discrete difusion models on the text8 character-level language modelling task<sup>1</sup>.

## 1 Introduction

Large-scale neural networks have revolutionised generative modelling over the last few years, with an unprecedented ability to capture complex relationships among many variables. Building a convincing joint model of all the pixels in a high resolution image, for example, was impossible before the advent of modern generative networks.

Key to the expressive power of most of these networks — including autoregressive models e.g. [9, 47], flow-based models [33], deep VAEs [50] and difusion models [42] — is that the joint distribution they encode is broken down into a series of steps, thereby eluding the “curse of dimensionality” that would doom any efort to explicitly define all the interactions among so many variables. In colloquial terms they solve a hard problem by splitting it into easy pieces.

A general way to view such distributions is as an exchange of messages between a sender, Alice, who has access to some data, and her friend Bob, who wishes to receive it in as few bits as possible. At each step Alice sends a message to Bob that reveals something about the data. Bob attempts to guess what the message is: the better his guess the fewer bits are needed to transmit it. After receiving the message, Bob uses the information he has just gained to improve his guess for the next message. The loss function is the total number of bits required for all the messages.

In an autoregressive language model, for example, the messages are the word-pieces the text is divided into. The distribution encoding Bob’s prediction for the first message is of necessity uninformed: a zero-gram prior based on the relative frequencies of diferent word-pieces. The transmission cost is the negative log-probability under this prior. Bob then uses the first word-piece to predict the second; on average, the second prediction will be slightly more informed than the first, and the expected transmission cost will be slightly lower. The process repeats with the predictions improving at each step. The sum of the transmission costs is the negative log-probability of the complete text sequence, which is the loss function minimised by maximum likelihood training. It is also the minimum number of bits that would be required for Alice to transmit the pieces to Bob using arithmetic coding [54]. There is therefore a direct correspondence between fitting an autoregressive model with maximum likelihood and training it for data compression.

Autoregressive networks are currently state-of-the-art for language modelling [30], and in general perform well on discrete data where a natural ordering exists. However they have proved less efective in domains such as image generation, where the data is continuous and no natural order exists among variables (e.g. there is no reason to generate one pixel before another). They also have the drawback that generating samples requires as many network updates as there are variables in the data.

Difusion models are an alternative framework that has proved particularly efective for image generation [5, 35]. In this case the transmission procedure is a little more complex<sup>2</sup>. Each message Bob receives is a noisy version of the message before, where the noise is designed so that in expectation the messages approach the data. The transmission cost at each step is the Kullback-Leibler divergence between the distribution from which Alice draws the message and Bob’s prediction of that distribution (which is a reparameterisation of his prediction of the data, and which is therefore improved by the information he gained from the previous message). The sum of the KL divergences is the evidence lower bound minimised by difusion training [42]; it is also the expected number of bits needed to transmit the data using an eficient bits-back coding scheme [12, 52]. Once again there is an exact equivalence between the loss function used to train the model and the model’s ability to compress data, as elucidated by previous authors [48].

We posit that the superiority of difusion over autoregression for image generation lies in the way difusion progresses from coarse to fine image details as the level of noise decreases — a more natural way to construct an image than one dot at a time. However difusion has yet to match autoregression for discrete data, which is unfortunate, as difusion models have the advantage of decoupling the number of generation steps from the number of variables. A fundamental challenge is that when the data is discrete, the noise in the difusion process is also discrete, and therefore discontinuous. To return to the transmission metaphor, if the data is a piece of text, then Bob begins the process with a totally garbled text, every symbol of which is either randomly altered or left unchanged by each of Alice’s messages. A key motivation for this work was our belief that a fully continuous transmission process — where Alice’s messages smoothly alter Bob’s beliefs — would be more efective for discrete data. Moreover this should open the door to gradient-based sample guidance [5] and few-step generation techniques [38, 44, 53], similar to those that have been developed for continuous difusion.

Bayesian Flow Networks (BFNs), the model introduced in this paper, difer from difusion models in that the network operates on the parameters of a data distribution, rather than on a noisy version of the data itself. This ensures that the generative process is fully continuous and diferentiable, even when the data is discrete. BFNs can be summarised by the following transmission scheme (Figure 1). Bob has an “input distribution” which is initially a simple prior: a standard normal for continuous data, a uniform categorical for discrete data. At each transmission step he feeds the parameters of the input distribution (e.g. the mean of a normal distribution, the probabilities of a categorical distribution) into a neural network. The network outputs the parameters of a second distribution referred to as the “output distribution”. Alice then creates a “sender distribution” by adding noise to the data according to a predefined schedule, and Bob creates a “receiver distribution” by convolving the output distribution with the same noise distribution used by Alice: intuitively, for every value the data could take on, Bob constructs the sender distribution Alice would have used if that value was correct, then sums over all these hypothetical sender distributions, weighted by the probability of the corresponding value under the output distribution. Alice picks a sample from the sender distribution and sends it to Bob at a cost equal to the KL divergence from receiver to sender. Bob then uses the sample to update his input distribution, following the rules of Bayesian inference. Usefully, the Bayesian updates are available in closed-form as long as the input distribution models all the variables in the data independently. Once the update is complete, Bob again feeds the parameters of the input distribution to the network which returns the parameters of the output distribution. The process repeats for n steps, at which point Bob can predict the data accurately enough that Alice can send it to him without any noise.

![](images/17dd8e7b33b24ea5f1ae7f8e762c30dc210bb2f1a98121ddd2d9844b982c68ac.jpg)  
Figure 1: System Overview. The figure represents one step of the modelling process of a Bayesian Flow Network. The data in this example is a ternary symbol sequence, of which the first two variables (‘B’ and ‘A’) are shown. At each step the network emits the parameters of the output distribution based on the parameters of the previous input distribution. The sender and receiver distributions (both of which are continuous, even when the data is discrete) are created by adding random noise to the data and the output distribution respectively. A sample from the sender distribution is then used to update the parameters of the input distribution, following the rules of Bayesian inference. Conceptually, this is the message sent by Alice to Bob, and its contribution to the loss function is the KL divergence from the receiver to the sender distribution.

Note the key diference between the input and output distributions: the input distribution receives information about each variable in the data independently (via the Bayesian updates), and is therefore unable to exploit contextual information, such as neighbouring pixels in an image or related words in a text; the output distribution, on the other hand, is produced by a neural network that jointly processes all the parameters in the input distribution, giving it access to all available context. Intuitively, the combination of the input and output distributions represents a division of labour between Bayesian inference and deep learning that plays to both of their strengths: the former provides a mathematically optimal and finely controllable way to collect and summarise information about individual variables, while the latter excels at integrating information over many interrelated variables.

The above transmission process defines an n-step loss function that can be generalised to continuous time by sending n to ∞. In continuous time the Bayesian updates become a Bayesian flow of information from the data to the network. As well as removing the need to predefine the number of steps during training, the continuous-time loss function is mathematically simpler and easier to compute than the discrete-time loss. A BFN trained with continuous-time loss can be run for any number of discrete steps during inference and sampling, with performance improving as the number of steps increases.

The rest of the paper is structured as follows. A short summary of related work is given in Section 2. The basic framework of BFNs, along with a general derivation of the discrete and continuous time loss functions is provided in Section 3. Specialisations of the framework to continuous, discretised and discrete data are provided in Sections 4–6, along with pseudocode for training, evaluating and sampling from the network. Experimental results on the CIFAR-10, dynamically binarized MNIST and text8 datasets are provided in Section 7 and concluding remarks are given in Section 8.

## 2 Related Work

Of existing methods, Bayesian Flow Networks are most closely related to difusion models. However the two difer in some crucial aspects. Most obviously BFNs embody a function from one distribution to another — rather than from data to a distribution, like difusion models and most other probabilistic networks. One advantage of this approach is that, because the parameters of a categorical distribution are real-valued probabilities, the inputs to the network are continuous even when the data is discrete. This contrasts with discrete difusion, which natively uses discrete samples as input [1, 15, 42].

Numerous authors have proposed continuous variants of discrete difusion. Typically these rely either on mapping to and from a continuous embedding space [2, 6, 22, 45], or on restricting continuous difusion to the probability simplex [10, 24, 25, 34]. While we do not directly compare against the above methods, we note that continuity is an inherent property of the Bayesian Flow framework (the network inputs automatically lie on the probability simplex by virtue of being the parameters of a categorical distribution), rather than a constraint added to an existing system. As well as reducing the number of free parameters and design choices (e.g. the continuous embedding space, the mapping functions), this ensures that BFNs directly optimise the negative log-likelihood of discrete data, unlike continuous difusion methods for discrete data, which typically require either simplified loss functions [25] or auxiliary loss terms [22] to make learning stable.

For continuous data, BFNs are most closely related to variational difusion models [18], with a very similar continuous-time loss function. The main diference in this case is that the network inputs are considerably less noisy in BFNs than in variational difusion and other continuous difusion models. This is because the generative process of BFNs begins with the parameters of a fixed prior, whereas that of difusion models begins with pure noise. We hypothesise that the reduction in noise could lead to faster learning on large datasets where the model underfits; however we have yet to test this hypothesis experimentally.

Another key diference from difusion models is that there is no need to define and invert a forward process for BFNs, which arguably makes it easier to adapt them to diferent distributions and data types. We showcase this flexibility by adapting BFNs to continuous, discretised and discrete data, with minimal changes to the training procedure. This contrasts with e.g. discretised difusion, which requires carefully defined transition matrices [1].

## 3 Bayesian Flow Networks

This section covers the basic mathematical formalism of Bayesian Flow Networks, laying out the structure of the various functions and distributions required by the model, along with the discrete and continuous-time loss functions used for training. Specific instantiations of the general framework for continuous, discretised and discrete data are given in Sections 4–6.

## 3.1 Input and Sender Distributions

Given D-dimensional data $\mathbf { x } = \left( x ^ { ( 1 ) } , \ldots , x ^ { ( D ) } \right) \in \mathcal { X } ^ { D }$ , let $\pmb \theta = \big ( \theta ^ { ( 1 ) } , \dots , \theta ^ { ( D ) } \big )$ be the parameters of a factorised input distribution $p _ { I } ( \cdot \mid \theta )$ , with

$$
p _ {I} (\mathbf {x} \mid \boldsymbol {\theta}) = \prod_ {d = 1} ^ {D} p _ {I} (x ^ {(d)} \mid \theta^ {(d)}).\tag{1}
$$

For example, $\theta ^ { ( d ) }$ may consist of the probabilities of a categorical distribution. Let $p _ { s } \left( \cdot \mid \mathbf { x } ; \alpha \right)$ be a similarly factorised sender distribution with $\mathbf { y } = \left( y ^ { ( 1 ) } , \ldots , \bar { y } ^ { ( D ) } \right) \in \mathcal { y } ^ { D }$ and

$$
p _ {S} \left(\mathbf {y} \mid \mathbf {x}; \alpha\right) = \prod_ {d = 1} ^ {D} p _ {S} \left(y ^ {(d)} \mid x ^ {(d)}; \alpha\right),\tag{2}
$$

where $\alpha \in \mathbb { R } ^ { + }$ is an accuracy parameter defined such that when $\alpha = 0$ , the sender samples are entirely uninformative about x and as α increases the samples become progressively more informative.

## 3.2 Output Distribution $p _ { o } ( \cdot \mid \theta , t )$

During the data transmission process, the input parameters θ are passed along with the process time t as input to a neural network Ψ. The network then emits an output vector $\Psi ( \pmb \theta , t ) = $ $\left( \Psi ^ { ( 1 ) } ( \pmb { \theta } , t ) , \dots , \Psi ^ { ( D ) } ( \pmb { \theta } , t ) \right)$ which is used to parameterise an output distribution factorised in the same way as the input and sender distributions:

$$
p _ {O} (\mathbf {x} \mid \boldsymbol {\theta}, t) = \prod_ {d = 1} ^ {D} p _ {O} (x ^ {(d)} \mid \Psi^ {(d)} (\boldsymbol {\theta}, t)).\tag{3}
$$

As discussed in the introduction, the key diference between the input and output distributions is that while each $p _ { I } ( x ^ { ( d ) } \mid \theta ^ { ( d ) } )$ depends only on information gathered via $p _ { S } \left( y ^ { ( d ) } \mid x ^ { ( d ) } ; \alpha \right)$ about $x ^ { ( d ) }$ , each $p _ { o } ( x ^ { ( d ) } \mid \Psi ^ { ( d ) } ( \pmb { \theta } , t ) )$ ) depends (via the network) on all of θ and hence all of x. The output distribution, unlike the input distribution, can therefore exploit context information, such as surrounding pixels in an image or related words in a text.

## 3.3 Receiver Distribution $p _ { { \scriptscriptstyle R } } ( \cdot \mid \theta ; t , \alpha )$

Given sender distribution $p _ { s } \left( \cdot \mid \mathbf { x } ; \alpha \right)$ and output distribution $p _ { o } ( \cdot \mid \theta , t )$ the receiver distribution over $y ^ { D }$ is defined as

$$
p _ {R} (\mathbf {y} \mid \boldsymbol {\theta}; t, \alpha) = \underset {p _ {O} (\mathbf {x} ^ {\prime} | \boldsymbol {\theta}; t)} {\mathbb {E}} p _ {S} \left(\mathbf {y} \mid \mathbf {x} ^ {\prime}; \alpha\right).\tag{4}
$$

Intuitively this can be understood as a receiver who knows the form of the sender distribution $p _ { S } \left( \cdot \mid \mathbf { x } ; \alpha \right)$ but does not know x, and therefore integrates over all $\mathbf { x } ^ { \prime } \in \mathcal { X } ^ { D }$ , and hence all possible sender distributions, weighted by the probability given to $\mathbf { x } ^ { \prime }$ by the output distribution $p _ { O } ( \mathbf { x } \mid \mathbf { \theta } , t )$ The receiver distribution therefore combines two sources of uncertainty: the “known unknown” of the sender distribution entropy (which is a function of α), and the “unknown unknown” of the output distribution entropy.

## 3.4 Bayesian Updates

Given parameters θ and sender sample y drawn with accuracy α the Bayesian update function h is derived by applying the rules of Bayesian inference to compute the updated parameters $\pmb { \theta } ^ { \prime } \mathrm { ; }$ :

$$
\boldsymbol {\theta} ^ {\prime} \leftarrow h (\boldsymbol {\theta}, \mathbf {y}, \alpha).\tag{5}
$$

The Bayesian update distribution $p _ { \scriptscriptstyle U } ( \cdot \mid \pmb \theta , \mathbf { x } ; \alpha )$ is then defined by marginalizing out y:

$$
p _ {U} (\boldsymbol {\theta} ^ {\prime} \mid \boldsymbol {\theta}, \mathbf {x}; \alpha) = \underset {p _ {S} (\mathbf {y} | \mathbf {x}; \alpha)} {\mathbb {E}} \delta \left(\boldsymbol {\theta} ^ {\prime} - h (\boldsymbol {\theta}, \mathbf {y}, \alpha)\right),\tag{6}
$$

where $\delta \left( \cdot - { \pmb a } \right)$ is the multivariate Dirac delta distribution centred on the vector a. In Sections 4.4 and 6.7 we will prove that both forms of $p _ { { \scriptscriptstyle U } } ( \cdot \mid \boldsymbol { \theta } , { \bf x } ; \alpha )$ considered in this paper have the following property: the accuracies are additive in the sense that if $\alpha = \alpha _ { a } + \alpha _ { b }$ then

$$
p _ {U} (\boldsymbol {\theta} ^ {\prime \prime} \mid \boldsymbol {\theta}, \mathbf {x}; \alpha) = \underset {p _ {U} (\boldsymbol {\theta} ^ {\prime} | \boldsymbol {\theta}, \mathbf {x}; \alpha_ {a})} {\mathbb {E}} p _ {U} (\boldsymbol {\theta} ^ {\prime \prime} \mid \boldsymbol {\theta} ^ {\prime}, \mathbf {x}; \alpha_ {b}).\tag{7}
$$

It follows from this property that given prior input parameters $\pmb { \theta } _ { 0 }$ , the probability of observing parameters $\pmb \theta _ { n }$ after drawing a sequence of n sender samples $\mathbf { y } _ { 1 } , \ldots , \mathbf { y } _ { n }$ with accuracies $\alpha _ { 1 } , \ldots , \alpha _ { n }$ is

$$
\underset {p _ {U} (\boldsymbol {\theta} _ {1} | \boldsymbol {\theta} _ {0}, \mathbf {x}; \alpha_ {1})} {\mathbb {E}} \underset {p _ {U} (\boldsymbol {\theta} _ {2} | \boldsymbol {\theta} _ {1}, \mathbf {x}; \alpha_ {2})} {\mathbb {E}} \dots \underset {p _ {U} (\boldsymbol {\theta} _ {n - 1} | \boldsymbol {\theta} _ {n - 2}, \mathbf {x}; \alpha_ {n - 1})} {\mathbb {E}} p _ {U} (\boldsymbol {\theta} _ {n} \mid \boldsymbol {\theta} _ {n - 1}, \mathbf {x}; \alpha_ {n}) = p _ {U} \left(\boldsymbol {\theta} _ {n} \mid \boldsymbol {\theta} _ {0}, \mathbf {x}; \sum_ {i = 1} ^ {n} \alpha_ {i}\right)\tag{8}
$$

## 3.5 Accuracy Schedule $\beta ( t )$

By performing an infinite number of transmission steps, the Bayesian update process can be generalized to continuous time. Let $t \in [ 0 , 1 ]$ be the process time and let $\alpha ( t ) > 0$ be the accuracy rate at time t. Now define the accuracy schedule $\beta ( t )$ as

$$
\beta (t) = \int_ {t ^ {\prime} = 0} ^ {t} \alpha (t ^ {\prime}) d t ^ {\prime}.\tag{9}
$$

It follows from the above definitions that $\beta ( t )$ is a monotonically increasing function of $t ,$ that $\beta ( 0 ) = 0$ , and that $\textstyle { \frac { d \beta ( t ) } { d t } } = \alpha ( t )$

Specific forms of $\beta ( t )$ for continuous and discrete data are provided in Sections 4.5 and 6.8. Both are derived using simple heuristics, with a deeper investigation left for future work.

## 3.6 Bayesian Flow Distribution $p _ { F } ( \cdot \mid { \bf x } ; t )$

Given prior parameters $\pmb { \theta } _ { 0 }$ , Bayesian update distribution $p _ { \scriptscriptstyle U } ( \cdot \mid \pmb \theta , \mathbf { x } ; \alpha )$ and accuracy schedule $\beta ( t )$ the Bayesian flow distribution $p _ { F } ( \cdot \mid { \bf x } ; t )$ is the marginal distribution over input parameters at time $t ,$ defined by

$$
p _ {F} (\boldsymbol {\theta} \mid \mathbf {x}; t) = p _ {U} (\boldsymbol {\theta} \mid \boldsymbol {\theta} _ {0}, \mathbf {x}; \beta (t)).\tag{10}
$$

## 3.7 Loss Function $L ( \mathbf { x } )$

Given prior parameters $\pmb { \theta } _ { 0 }$ and accuracy schedule $\beta ( t )$ , consider a sequence of n sender samples $\mathbf { y } _ { 1 } , \ldots , \mathbf { y } _ { n }$ sampled at times $t _ { 1 } , \ldots , t _ { n }$ where $t _ { i } = i / n$ . The sender distribution at step i is $p _ { S } \left( \cdot \mid \mathbf { x } ; \alpha _ { i } \right)$ where

$$
\alpha_ {i} = \beta (t _ {i}) - \beta (t _ {i - 1}),\tag{11}
$$

the receiver distribution at step i is $p _ { R } ( \cdot \mid \pmb { \theta } _ { i - 1 } ; t _ { i - 1 } , \alpha _ { i } )$ , and the input parameter sequence $\theta _ { 1 } , \ldots , \theta _ { n }$ is recursively calculated from

$$
\boldsymbol {\theta} _ {i} = h (\boldsymbol {\theta} _ {i - 1}, \mathbf {y}, \alpha_ {i}).\tag{12}
$$

Define the n-step discrete-time loss $L ^ { n } ( \mathbf { x } )$ as the expected number of nats required to first transmit $\mathbf { y } _ { 1 } , \ldots , \mathbf { y } _ { n } ,$ and the reconstruction loss $L ^ { r } ( \mathbf { x } )$ as the expected number of nats required to then transmit x. Since — using a bits-back coding scheme [7, 12] — it requires $D _ { K L } \left( p _ { S } \parallel p _ { R } \right)$ nats to transmit a sample from $p _ { s }$ to a receiver with $p _ { R }$

$$
L ^ {n} (\mathbf {x}) = \underset {p (\boldsymbol {\theta} _ {1}, \dots , \boldsymbol {\theta} _ {n - 1})} {\mathbb {E}} \sum_ {i = 1} ^ {n} D _ {K L} \left(p _ {S} (\cdot | \mathbf {x}; \alpha_ {i}) \| p _ {R} (\cdot | \boldsymbol {\theta} _ {i - 1}; t _ {i - 1}, \alpha_ {i})\right),\tag{13}
$$

where

$$
p (\boldsymbol {\theta} _ {1}, \dots , \boldsymbol {\theta} _ {n}) = \prod_ {i = 1} ^ {n} p _ {U} (\boldsymbol {\theta} _ {i} \mid \boldsymbol {\theta} _ {i - 1}, \mathbf {x}; \alpha_ {i}),\tag{14}
$$

and since the number of nats needed to transmit x using an arithmetic coding scheme [54] based on $p ( x )$ is $- \ln p ( x )$ , and the marginal probability of $\pmb \theta _ { n }$ is given by $p _ { F } ( \cdot \mid \mathbf { x } , 1 )$ ,

$$
L ^ {r} (\mathbf {x}) = - \underset {p _ {F} (\boldsymbol {\theta} | \mathbf {x}, 1)} {\mathbb {E}} \ln p _ {O} (\mathbf {x} \mid \boldsymbol {\theta}; 1).\tag{15}
$$

Note that $L ^ { r } ( \mathbf { x } )$ is not directly optimised in this paper; however it is indirectly trained by optimising $L ^ { n } ( \mathbf { x } )$ since both are minimised by matching the output distribution to the data. Furthermore, as long as $\beta ( 1 )$ is high enough, the input distribution at $t = 1$ will be very close to x, making it trivial for the network to fit $p _ { O } ( \mathbf { x } \mid \pmb { \theta } ; 1 )$ .

The loss function $L ( \mathbf { x } )$ is defined as the total number of nats required to transmit the data, which is the sum of the n-step and reconstruction losses:

$$
L (\mathbf {x}) = L ^ {n} (\mathbf {x}) + L ^ {r} (\mathbf {x})\tag{16}
$$

Alternatively $L ( \mathbf { x } )$ can be derived as the loss function of a variational autoencoder (VAE; [19]). Consider the sequence $\mathbf { y } _ { 1 } , \ldots , \mathbf { y } _ { n }$ as a latent code with posterior probability given by

$$
q \left(\mathbf {y} _ {1}, \dots , \mathbf {y} _ {n}\right) = \prod_ {i = 1} ^ {n} p _ {S} \left(\mathbf {y} _ {i} \mid \mathbf {x}; \alpha_ {i}\right),\tag{17}
$$

and autoregressive prior probability given by

$$
p \left(\mathbf {y} _ {1}, \dots , \mathbf {y} _ {n}\right) = \prod_ {i = 1} ^ {n} p _ {R} \left(\mathbf {y} _ {i} \mid \boldsymbol {\theta} _ {i - 1}; t _ {i - 1}, \alpha_ {i}\right).\tag{18}
$$

Then, noting that the decoder probability $p ( \mathbf { x } \mid \mathbf { y } _ { 1 } , \ldots , \mathbf { y } _ { n } ) = p _ { o } ( \mathbf { x } \mid \pmb { \theta } _ { n } ; 1 )$ , the complete transmission process defines a VAE with loss function given by the negative variational lower bound (VLB)

$$
L (\mathbf {x}) = - \operatorname{VLB} (\mathbf {x}) = D _ {K L} (q \| p) - \underset {\mathbf {y} _ {1}, \dots , \mathbf {y} _ {n} \sim q} {\mathbb {E}} \ln p (\mathbf {x} | \mathbf {y} _ {1}, \dots , \mathbf {y} _ {n})\tag{19}
$$

$$
= L ^ {n} (\mathbf {x}) + L ^ {r} (\mathbf {x}).\tag{20}
$$

## 3.8 Discrete-Time Loss $L ^ { n } ( \mathbf { x } )$

Eq. 13 can be rewritten as

$$
L ^ {n} (\mathbf {x}) = n \underset {i \sim U \{1, n \}} {\mathbb {E}} \underset {p _ {U} (\boldsymbol {\theta} _ {1} | \boldsymbol {\theta} _ {0}, \mathbf {x}; \alpha_ {1})} {\mathbb {E}} \dots \underset {p _ {U} (\boldsymbol {\theta} | \boldsymbol {\theta} _ {i - 2}, \mathbf {x}; \alpha_ {i - 1})} {\mathbb {E}} D _ {K L} \left(p _ {S} (\cdot | \mathbf {x}; \alpha_ {i}) \| p _ {R} (\cdot | \boldsymbol {\theta}; t _ {i - 1}, \alpha_ {i})\right),\tag{21}
$$

where $U \{ 1 , n \}$ is the uniform distribution over the integers from 1 to n. Furthermore, it follows from Eqs. 8 and 10 that

$$
\underset {p _ {U} (\boldsymbol {\theta} _ {1} | \boldsymbol {\theta} _ {0}, \mathbf {x}; \alpha_ {1})} {\mathbb {E}} \dots \underset {p _ {U} (\boldsymbol {\theta} | \boldsymbol {\theta} _ {i - 2}, \mathbf {x}; \alpha_ {i - 1})} {\mathbb {E}} = \underset {p _ {U} (\boldsymbol {\theta} | \boldsymbol {\theta} _ {0}, \mathbf {x}; \beta (t _ {i - 1}))} {\mathbb {E}}\tag{22}
$$

$$
= \underset {p _ {F} (\boldsymbol {\theta} | \mathbf {x}; t _ {i - 1})} {\mathbb {E}},\tag{23}
$$

and hence

$$
L ^ {n} (\mathbf {x}) = n \underset {i \sim U \{1, n \}, p _ {F} (\boldsymbol {\theta} | \mathbf {x}; t _ {i - 1})} {\mathbb {E}} D _ {K L} \left(p _ {S} \left(\cdot \mid \mathbf {x}; \alpha_ {i}\right) \| p _ {R} (\cdot \mid \boldsymbol {\theta}; t _ {i - 1}, \alpha_ {i})\right),\tag{24}
$$

which allows us approximate $L ^ { n } ( \mathbf { x } )$ via Monte-Carlo sampling without computing the n-step sum.

## 3.9 Continuous-Time Loss $L ^ { \infty } ( \mathbf { x } )$

Eq. 24 can be used to train the network directly. However this presupposes that n is fixed during training. Furthermore, for discrete and discretised data the KL terms do not have analytic solutions, leading to noisy gradient estimates.

Inspired by Variational Difusion Models [18] we derive a continuous-time loss function $L ^ { \infty } ( \mathbf { x } )$ by taking the limit of $L ^ { n } ( \mathbf { x } )$ as $n  \infty$ . This turns out to be mathematically simpler than the discrete-time loss, as well as removing both the noisy gradients for the discrete and discretised KL terms and the need to fix n during training.

Let

$$
\epsilon \stackrel {\mathrm{def}} {=} \frac {1}{n},\tag{25}
$$

$$
\alpha (t, \epsilon) \stackrel {\mathrm{def}} {=} \beta (t) - \beta (t - \epsilon),\tag{26}
$$

$$
L ^ {\infty} (\mathbf {x}) \stackrel {\mathrm{def}} {=} \lim _ {n \to \infty} L ^ {n} (\mathbf {x}).\tag{27}
$$

Then, from the definition of $L ^ { n } ( \mathbf { x } )$ in Eq. 24,

$$
L ^ {\infty} (\mathbf {x}) = \lim _ {\epsilon \to 0} \frac {1}{\epsilon} \underset {t \sim U (\epsilon , 1), p _ {F} (\pmb {\theta} | \mathbf {x}, t - \epsilon)} {\mathbb {E}} D _ {K L} \left(p _ {S} \left(\cdot \mid \mathbf {x}; \alpha (t, \epsilon)\right) \parallel p _ {R} (\cdot \mid \pmb {\theta}; t - \epsilon , \alpha (t, \epsilon))\right),\tag{28}
$$

where $U ( a , b )$ is the continuous uniform distribution over the interval $[ a , b ]$ . As we will see, for all the sender, receiver distribution pairs in this paper,

$$
D _ {K L} \left(p _ {S} (\cdot | \mathbf {x}; \alpha) \| p _ {R} (\cdot | \boldsymbol {\theta}; \alpha , t)\right) = \sum_ {d = 1} ^ {D} D _ {K L} \left(\mathcal {N} \left(g (x ^ {(d)}), C \alpha^ {- 1}\right) \| P ^ {(d)} (\boldsymbol {\theta}, t) * \mathcal {N} (0, C \alpha^ {- 1})\right),\tag{29}
$$

where $g : \mathcal { X }  \mathcal { Y }$ is a function from data space to sender space, $P ^ { ( d ) } ( \pmb { \theta } , t )$ is a distribution over Y with finite expectation and variance, ∗ denotes the convolution of two probability distributions and C is a scalar constant.

The following proposition is now required:

Proposition 3.1. For a continuous univariate probability distribution P with finite expectation $E [ P ]$ and variance Var[P], the convolution $P * \mathcal { N } ( 0 , \sigma ^ { 2 } )  \mathcal { N } ( E [ P ] , \sigma ^ { 2 } )$ as $\sigma ^ { 2 } \to \infty$

Proof. Let $\epsilon ^ { 2 }$ be some variance in the interval $( 0 , \textstyle { \frac { \pi } { 8 } } )$ and consider the sequence of random variables

$X _ { 0 } , X _ { 1 } , \ldots , X _ { n }$ where $X _ { 0 } \sim P$ and $X _ { j } \sim \mathcal { N } \left( 0 , \epsilon ^ { 2 } \right)$ for $j > 0$ . Define

$$
Y _ {j} \stackrel {{\text { def }}} {{=}} \left\{ \begin{array}{l l} X _ {0} - E [ P ] & \text { if   } j = 0, \\ X _ {j} & \text { otherwise }. \end{array} \right.\tag{30}
$$

$$
R _ {n} \stackrel {\mathrm{def}} {=} \sum_ {j = 0} ^ {n} Y _ {j},\tag{31}
$$

$$
S _ {n} ^ {2} \stackrel {\text { def }} {=} \sum_ {j = 1} ^ {n} V a r [ Y _ {j} ] = n \epsilon^ {2},\tag{32}
$$

$$
T _ {n} ^ {2} \stackrel {\mathrm{def}} {=} V a r [ P ] + S _ {n} ^ {2}.\tag{33}
$$

It follows from the definition of convolution that $\begin{array} { r } { \sum _ { j = 0 } ^ { n } X _ { j } \sim P * N \left( 0 , n \epsilon ^ { 2 } \right) } \end{array}$ . Since $n \epsilon ^ { 2 }  \infty$ as $n  \infty$ , and $\textstyle \sum _ { i = 0 } ^ { n } X _ { j } \ = \ R _ { n } + E [ P ]$ , the result is proved if it can be shown that as $n  \infty$ $R _ { n } \to \mathcal N \left( 0 , n \epsilon ^ { 2 } \right)$ or equivalently $R _ { n } / ( \epsilon \sqrt { n } )  \mathcal { N } ( 0 , 1 )$

The Lyapunov central limit theorem [8] states that if there exists $\lambda \ > \ 0$ such that $\begin{array} { r } { \operatorname* { l i m } _ { n  \infty } \frac { 1 } { T _ { n } ^ { 2 + \lambda } } \sum _ { j = 0 } ^ { n } E ( | Y _ { j } | ^ { 2 + \lambda } ) = 0 } \end{array}$ then $R _ { n } / T _ { n } \to \mathcal { N } ( 0 , 1 )$ . First note that $T _ { n } ^ { 2 } \to S _ { n } ^ { 2 } = n \epsilon ^ { 2 }$ as $n \to \infty$ . Hence if $R _ { n } / T _ { n } \to \mathcal { N } \left( 0 , 1 \right)$ then $R _ { n } / ( \epsilon \sqrt { n } )  \mathcal { N } ( 0 , 1 )$ . Now set $\lambda = 1$ and observe that for $Y _ { j } \sim { \mathcal { N } } \left( 0 , \epsilon ^ { 2 } \right) , \mathbb { E } \left( | Y _ { j } | ^ { 3 } \right)$ is the third moment of the half-normal distribution, which is $\epsilon ^ { 3 } \sqrt { \frac { 8 } { \pi } }$ Our choice of $\epsilon ^ { 2 }$ therefore ensures that $E \left( | Y _ { j } | ^ { 3 } \right) < \epsilon ^ { 2 }$ for $j > 0$ . Also note that $T _ { n } ^ { 3 } > S _ { n } ^ { 3 }$ and, since $E [ P ]$ and $V a r [ P ]$ are finite, $E \left( | Y _ { 0 } | ^ { 3 } \right) < C$ for some constant C. Hence

$$
\frac {1}{T _ {n} ^ {3}} \sum_ {j = 0} ^ {n} E \left(| Y _ {j} | ^ {3}\right) <   \frac {1}{S _ {n} ^ {3}} \left(C + n \epsilon^ {2}\right) = \frac {C}{\epsilon^ {3} n ^ {3 / 2}} + \frac {1}{\epsilon \sqrt {n}} \xrightarrow {n \to \infty} 0.\tag{34}
$$

It follows from the continuity of $\beta ( t )$ and Eq. 26 that $\alpha ( t , \epsilon ) ^ { - 1 } \to \infty { \mathrm { ~ a s ~ } } \epsilon \to 0$ . Therefore, Proposition 3.1 can be applied to Eq. 29 to yield

$$
\lim _ {\epsilon \to 0} D _ {K L} \left(p _ {S} (\cdot | \mathbf {x}, \alpha_ {t}) \| p _ {R} (\cdot | \boldsymbol {\theta}, \alpha_ {t}, t)\right) = \sum_ {d = 1} ^ {D} D _ {K L} \left(\mathcal {N} \left(g (x ^ {(d)}), \frac {C}{\alpha (t , \epsilon)}\right) \| \mathcal {N} \left(E [ P ^ {(d)} (\boldsymbol {\theta}, t) ], \frac {C}{\alpha (t , \epsilon)}\right)\right)\tag{35}
$$

$$
= \frac {\alpha (t , \epsilon)}{2 C} \left\| g (\mathbf {x}) - E [ P (\pmb {\theta}, t) ] \right\| ^ {2},\tag{36}
$$

where

$$
g (\mathbf {x}) = \left(g (x ^ {(1)}), \dots , g (x ^ {(D)})\right),\tag{37}
$$

$$
E [ P (\boldsymbol {\theta}, t) ] = \left(E [ P ^ {(1)} (\boldsymbol {\theta}, t) ], \dots , E [ P ^ {(D)} (\boldsymbol {\theta}, t) ]\right).\tag{38}
$$

Therefore,

$$
L ^ {\infty} (\mathbf {x}) = \underset {t \sim U (0, 1), p _ {F} (\pmb {\theta} | \mathbf {x}, t)} {\mathbb {E}} \lim _ {\epsilon \to 0} \frac {\alpha (t , \epsilon)}{\epsilon} \frac {\| g (\mathbf {x}) - E [ P (\pmb {\theta} , t) ] \| ^ {2}}{2 C}.\tag{39}
$$

Substituting from Eq. 26,

$$
\lim _ {\epsilon \to 0} \frac {\alpha (t , \epsilon)}{\epsilon} = \lim _ {\epsilon \to 0} \frac {\beta (t) - \beta (t - \epsilon)}{\epsilon} = \frac {d \beta (t)}{d t} = \alpha (t),\tag{40}
$$

and hence

$$
L ^ {\infty} (\mathbf {x}) = \underset {t \sim U (0, 1), p _ {F} (\pmb {\theta} | \mathbf {x}, t)} {\mathbb {E}} \alpha (t) \frac {\| g (\mathbf {x}) - E [ P (\pmb {\theta} , t) ] \| ^ {2}}{2 C}.\tag{41}
$$

## 3.10 Sample Generation

Given prior parameters $\pmb { \theta } _ { 0 }$ , accuracies $\alpha _ { 1 } , \ldots , \alpha _ { n }$ and corresponding times $t _ { i } = i / n$ , the n-step sampling procedure recursively generates $\theta _ { 1 } , \ldots , \theta _ { n }$ by sampling $\mathbf { x } ^ { \prime }$ from $p _ { o } ( \cdot \mid \pmb { \theta } _ { i - 1 } , t _ { i - 1 } ) , \mathbf { y }$ from $p _ { S } \left( \cdot \mid \mathbf { x } ^ { \prime } , \alpha _ { i } \right)$ (meaning that $\mathbf { y } \sim p _ { { } _ { R } } ( \cdot \mid \pmb { \theta } _ { i - 1 } ; t _ { i - 1 } , \alpha _ { i } )$ — see Eq. 4), then setting $\pmb \theta _ { i } = h ( \pmb \theta _ { i - 1 } , \mathbf y )$ Given $\pmb \theta _ { n }$ the network is run one more time and the final sample is drawn from $p _ { o } ( \cdot \mid \theta _ { n } , 1 )$

## 4 Continuous Data

For continuous data $\mathcal { X } = \mathbb { R }$ and hence $\mathbf { x } \in \mathbb { R } ^ { D }$ . In our experiments, x is normalised to lie in $[ - 1 , 1 ] ^ { D }$ to ensure that the network inputs remain in a reasonable range; however this is not essential for the mathematical framework.

## 4.1 Input Distribution $p _ { I } ( \cdot \mid \theta )$

The input distribution for continuous data is a diagonal normal:

$$
\boldsymbol {\theta} \stackrel {{\text { def }}} {{=}} \{\boldsymbol {\mu}, \rho \}\tag{42}
$$

$$
p _ {I} (\mathbf {x} \mid \boldsymbol {\theta}) \stackrel {\mathrm{def}} {=} \mathcal {N} \left(\mathbf {x} \mid \boldsymbol {\mu}, \rho^ {- 1} \boldsymbol {I}\right),\tag{43}
$$

where I is the $D \times D$ identity matrix. We define the prior parameters as

$$
\boldsymbol {\theta} _ {0} \stackrel {{\text { def }}} {{=}} \{\mathbf {0}, 1 \},\tag{44}
$$

where 0 is the length D vectors of zeros. Hence the input prior is a standard multivariate normal:

$$
p _ {I} (\mathbf {x} \mid \boldsymbol {\theta} _ {0}) = \mathcal {N} (\mathbf {x} \mid \mathbf {0}, I).\tag{45}
$$

The usual Bayesian approach would be to fit the prior mean and variance to the training data. However we found that a standard prior worked better in practice, as well as simplifying the equations. It is important to remember that the distributions $p _ { I } ( \mathbf { x } \mid \pmb { \theta } _ { 0 } )$ are never used directly to make predictions, but rather to inform the network’s predictions. All that matters is that the parameters fed into the network accurately and accessibly encode the information received so far about x. The network can easily learn the empirical prior of the training set and use that to correct its predictions.

![](images/c0791405c5f63b061d38beeae2b6deb98b7be1bc5e3e500b5036327ec0ecd929.jpg)  
Figure 2: Bayesian updates for continuous data. For univariate data $x = 0 . 7 $ the initial input distribution parameters $\theta _ { 0 } = \{ \mu _ { 0 } = 0 , \rho _ { 0 } = 1 \}$ are updated to $\theta _ { 1 } = \{ \mu _ { 1 } , \rho _ { 1 } \} , \theta _ { 2 } = \{ \mu _ { 2 } , \rho _ { 2 } \} , \theta _ { 3 } = \{ \mu _ { 3 } , \rho _ { 3 } \}$ by iterating Eqs. 49 and 50 with sender samples y<sub>1</sub>, y<sub>2</sub>, y<sub>3</sub> drawn with accuracies 2, 4, 6 respectively. Note how the input mean $( \mu _ { 1 } , \mu _ { 2 } , \mu _ { 3 } )$ stochastically approaches the data, while the input precision smoothly increases.

## 4.2 Bayesian Update Function $h ( \pmb \theta _ { i - 1 } , \mathbf y , \alpha )$

Given a univariate Gaussian prior $\mathcal { N } \left( { \mu _ { a } , \rho _ { a } ^ { - 1 } } \right)$ over some unknown data x it can be shown [28] that the Bayesian posterior after observing a noisy sample y from a normal distribution $\mathcal { N } \left( x , \alpha ^ { - 1 } \right)$ with known precision α is $\mathcal { N } \left( \mu _ { b } , \rho _ { b } ^ { - 1 } \right)$ , where

$$
\rho_ {b} = \rho_ {a} + \alpha ,\tag{46}
$$

$$
\mu_ {b} = \frac {\mu_ {a} \rho_ {a} + y \alpha}{\rho_ {b}}.\tag{47}
$$

Since both $p _ { I } ( \mathbf { x } \mid \pmb { \theta } )$ and $p _ { S } \left( \mathbf { y } \mid \mathbf { x } ; \alpha \right)$ distributions are normal with diagonal covariance, Eqs. 46 and 47 can be applied to obtain the following Bayesian update function for parameters $\pmb { \theta } _ { i - 1 } = \{ \pmb { \mu } _ { i - 1 } , \rho _ { i - 1 } \}$ and sender sample y drawn from $p _ { S } \left( \cdot \mid \mathbf { x } ; \alpha I \right) = \mathcal { N } \left( \mathbf { x } , \alpha ^ { - 1 } I \right)$

$$
h (\{\boldsymbol {\mu} _ {i - 1}, \rho_ {i - 1} \}, \mathbf {y}, \alpha) = \{\boldsymbol {\mu} _ {i}, \rho_ {i} \},\tag{48}
$$

with

$$
\rho_ {i} = \rho_ {i - 1} + \alpha ,
$$

$$
\pmb {\mu} _ {i} = \frac {\pmb {\mu} _ {i - 1} \rho_ {i - 1} + \mathbf {y} \alpha}{\rho_ {i}}.\tag{49}
$$

(50)

## 4.3 Bayesian Update Distribution $p _ { v } ( \cdot \mid \pmb { \theta } , \mathbf { x } ; \alpha )$

Eq. 50 computes $\pmb { \mu } _ { i }$ given a single sample y from the sender distribution. To marginalise over $\mathbf { y } \sim { \mathcal { N } } \left( \mathbf { y } \mid \mathbf { x } , \alpha ^ { - 1 } I \right)$ as defined in Eq. 6, the following standard identity for normal distributions

![](images/09129029ce228ccac4fbc09ce7a2c6e6a5bd959ee94f9f0dff6b85bbd482f28b.jpg)  
Figure 3: Bayesian update distribution for continuous data. For $x = 0 . 7 ,$ , the plot shows the distribution $p ( \mu \mid \theta _ { 0 } , x ; \alpha )$ over input mean $\mu$ from Eq. 52 given initial parameters $\mu _ { 0 } = 0 , \rho _ { 0 } = 1$ and 11 α values spaced log-linearly between $e ^ { - 5 }$ and $e ^ { 5 }$ . Note how the distribution is tightly concentrated around $\mu _ { 0 }$ for very low alpha, then smoothly progresses to a tight concentration around x for high alpha.

can be applied:

$$
X \sim \mathcal {N} \left(\mu_ {X}, \sigma_ {X} ^ {2}\right) \implies a X + b \sim \mathcal {N} \left(a \mu_ {X} + b, a ^ {2} \sigma_ {X} ^ {2}\right) \forall a, b \in \mathbb {R}.\tag{51}
$$

Substituting $X = \mathbf { y } , \mu _ { X } = \mathbf { x } , \sigma _ { X } ^ { 2 } = \alpha ^ { - 1 } \pmb { I } ,$ $\begin{array} { r } { a = \frac { \alpha } { \rho _ { i } } } \end{array}$ and $\begin{array} { r } { b = \frac { \mu _ { i - 1 } \rho _ { i - 1 } } { \rho _ { i } } } \end{array}$ , Eq. 50 gives:

$$
\pmb {\mu} _ {i} \sim \mathcal {N} \left(\frac {\alpha \mathbf {x} + \pmb {\mu} _ {i - 1} \rho_ {i - 1}}{\rho_ {i}}, \frac {\alpha}{\rho_ {i} ^ {2}} \pmb {I}\right),\tag{52}
$$

and therefore (since $\pmb { \mu } _ { i }$ is the only random part of $\pmb \theta _ { i } )$

$$
p _ {U} (\boldsymbol {\theta} _ {i} \mid \boldsymbol {\theta} _ {i - 1}, \mathbf {x}; \alpha) = \mathcal {N} \left(\boldsymbol {\mu} _ {i} \mid \frac {\alpha \mathbf {x} + \boldsymbol {\mu} _ {i - 1} \rho_ {i - 1}}{\rho_ {i}}, \frac {\alpha}{\rho_ {i} ^ {2}} \boldsymbol {I}\right).\tag{53}
$$

## 4.4 Additive Accuracies

We can check that the sender accuracies are additive in the sense required by $\operatorname { E q } .$ . 7 by first observing that if $\pmb { \theta } _ { i - 1 } = \{ \pmb { \mu } _ { i - 1 } , \rho _ { i - 1 } \}$ is drawn from $p ( \cdot \mid \pmb \theta _ { i - 2 } , \mathbf x ; \alpha _ { a } )$ then

$$
\pmb {\mu} _ {i - 1} \sim \mathcal {N} \left(\frac {\alpha_ {a} \mathbf {x} + \pmb {\mu} _ {i - 2} \rho_ {i - 2}}{\rho_ {i - 1}}, \frac {\alpha_ {a}}{\rho_ {i - 1} ^ {2}} \pmb {I}\right).\tag{54}
$$

Define

$$
\pmb {\mu} _ {i} ^ {\prime} \stackrel {\mathrm{def}} {=} \frac {\alpha_ {b} \mathbf {x} + \pmb {\mu} _ {i - 1} \rho_ {i - 1}}{\rho_ {i}} = \frac {\rho_ {i - 1}}{\rho_ {i}} \pmb {\mu} _ {i - 1} + \frac {\alpha_ {b} \mathbf {x}}{\rho_ {i}},\tag{55}
$$

and apply Identity 51 with $\begin{array} { r } { a = \frac { \rho _ { i - 1 } } { \rho _ { i } } } \end{array}$ and $\begin{array} { r } { b = \frac { \alpha _ { b } \mathbf { x } } { \rho _ { i } } } \end{array}$ to see that

$$
\pmb {\mu} _ {i} ^ {\prime} \sim \mathcal {N} \left(\frac {\rho_ {i - 1}}{\rho_ {i}} \frac {\alpha_ {a} \textbf {x} + \pmb {\mu} _ {i - 2} \rho_ {i - 2}}{\rho_ {i - 1}} + \frac {\alpha_ {b} \textbf {x}}{\rho_ {i}}, \frac {\rho_ {i - 1} ^ {2}}{\rho_ {i} ^ {2}} \frac {\alpha_ {a}}{\rho_ {i - 1} ^ {2}} \pmb {I}\right)\tag{56}
$$

$$
= \mathcal {N} \left(\frac {(\alpha_ {a} + \alpha_ {b}) \mathbf {x} + \pmb {\mu} _ {i - 2} \rho_ {i - 2}}{\rho_ {i}}, \frac {\alpha_ {a}}{\rho_ {i} ^ {2}} \pmb {I}\right).\tag{57}
$$

Now observe that if $\pmb \theta _ { i } = \{ \mu _ { i } , \rho _ { i } \}$ is drawn from $p ( \cdot \mid \pmb { \theta } _ { i - 1 } , \mathbf { x } ; \alpha _ { b } )$ then

$$
\boldsymbol {\mu} _ {i} \sim \mathcal {N} \left(\frac {\alpha_ {b} \mathbf {x} + \boldsymbol {\mu} _ {i - 1} \rho_ {i - 1}}{\rho_ {i}}, \frac {\alpha_ {b}}{\rho_ {i} ^ {2}} \boldsymbol {I}\right),\tag{58}
$$

and hence

$$
\pmb {\mu} _ {i} \sim \pmb {\mu} _ {i} ^ {\prime} + \epsilon ,\tag{59}
$$

where

$$
\epsilon \sim \mathcal {N} \left(\mathbf {0}, \frac {\alpha_ {b}}{\rho_ {i} ^ {2}} \boldsymbol {I}\right).\tag{60}
$$

Another standard identity for Gaussian variables can now be applied:

$$
X \sim \mathcal {N} \left(\mu_ {X}, \sigma_ {X} ^ {2}\right), Y \sim \mathcal {N} \left(\mu_ {Y}, \sigma_ {Y} ^ {2}\right) \implies X + Y \sim \mathcal {N} \left(\mu_ {X} + \mu_ {Y}, \sigma_ {X} ^ {2} + \sigma_ {Y} ^ {2}\right),\tag{61}
$$

to see that

$$
\pmb {\mu} _ {i} \sim \mathcal {N} \left(\frac {(\alpha_ {a} + \alpha_ {b}) \mathbf {x} + \pmb {\mu} _ {i - 2} \rho_ {i - 2}}{\rho_ {i}}, \frac {\alpha_ {a} + \alpha_ {b}}{\rho_ {i} ^ {2}} \pmb {I}\right),\tag{62}
$$

and hence

$$
\underset {p _ {U} (\boldsymbol {\theta} _ {i - 1} | \boldsymbol {\theta} _ {i - 2}, \mathbf {x}; \alpha_ {a})} {\mathbb {E}} p _ {U} (\boldsymbol {\theta} _ {i} \mid \boldsymbol {\theta} _ {i - 1}, \mathbf {x}; \alpha_ {b}) = p _ {U} (\boldsymbol {\theta} _ {i} \mid \boldsymbol {\theta} _ {i - 2}, \mathbf {x}; \alpha_ {a} + \alpha_ {b}),\tag{63}
$$

as required.

## 4.5 Accuracy Schedule $\beta ( t )$

We derive $\beta ( t )$ for continuous data by requiring that the expected entropy of the input distribution linearly decreases with t. Intuitively, this means that information flows into the input distribution at a constant rate. Define

$$
H (t) \stackrel {{\text { def }}} {{=}} \underset {p _ {F} (\boldsymbol {\theta} | \mathbf {x}; t)} {\mathbb {E}} H (p _ {I} (\cdot \mid \boldsymbol {\theta}))\tag{64}
$$

$$
= \frac {D}{2} \ln \left(\frac {2 \pi e}{1 + \beta (t)}\right).\tag{65}
$$

Then if H(t) linearly decreases with t,

$$
H (t) = (1 - t) H (0) + t H (1)\tag{66}
$$

$$
\Longrightarrow \ln \left(\frac {2 \pi}{1 + \beta (t)}\right) = (1 - t) \ln (2 \pi) + t \ln \left(\frac {2 \pi}{1 + \beta (1)}\right)\tag{67}
$$

$$
\Longrightarrow - \ln (1 + \beta (t)) = - t \ln (1 + \beta (1))\tag{68}
$$

$$
\Longrightarrow (1 + \beta (t)) ^ {- 1} = (1 + \beta (1)) ^ {- t}.\tag{69}
$$

Define $\sigma _ { 1 }$ to be the standard deviation of the input distribution at $t = 1$ . We will choose $\sigma _ { 1 }$ empirically to minimise the loss; in general it should be small enough to ensure that the reconstruction loss is low, but not so small as to create unnecessary transmission costs. Recalling that the precision $\rho$ at time t is $1 + \beta ( t )$ , we see that

$$
\sigma_ {1} ^ {2} = (1 + \beta (1)) ^ {- 1}.\tag{70}
$$

Therefore

$$
(1 + \beta (t)) ^ {- 1} = \sigma_ {1} ^ {2 t}\tag{71}
$$

$$
\Longrightarrow \beta (t) = \sigma_ {1} ^ {- 2 t} - 1\tag{72}
$$

$$
\Longrightarrow \alpha (t) = \frac {d \left(\sigma_ {1} ^ {- 2 t} - 1\right)}{d t}\tag{73}
$$

$$
= - \frac {2 \ln \sigma_ {1}}{\sigma_ {1} ^ {2 t}}.\tag{74}
$$

## 4.6 Bayesian Flow Distribution $p _ { F } ( \cdot \mid { \bf x } ; t )$

Recall from Eq. 10 that

$$
p _ {F} (\boldsymbol {\theta} \mid \mathbf {x}; t) = p _ {U} (\boldsymbol {\theta} \mid \boldsymbol {\theta} _ {0}, \mathbf {x}, \beta (t)).\tag{75}
$$

Therefore, setting $\pmb { \theta } _ { i - 1 } = \pmb { \theta } _ { 0 } = \{ \mathbf { 0 } , 1 \}$ and $\alpha = \beta ( t )$ in Eq. 53, and recalling that $\rho = 1 + \beta ( t )$

$$
p _ {F} (\boldsymbol {\theta} \mid \mathbf {x}; t) = \mathcal {N} \left(\boldsymbol {\mu} \mid \frac {\beta (t)}{1 + \beta (t)} \mathbf {x}, \frac {\beta (t)}{(1 + \beta (t)) ^ {2}} \boldsymbol {I}\right)\tag{76}
$$

$$
= \mathcal {N} (\boldsymbol {\mu} \mid \gamma (t) \mathbf {x}, \gamma (t) (1 - \gamma (t)) \boldsymbol {I}),\tag{77}
$$

where

$$
\gamma (t) \stackrel {{\text { def }}} {{=}} \frac {\beta (t)}{1 + \beta (t)}\tag{78}
$$

$$
= \frac {\sigma_ {1} ^ {- 2 t} - 1}{\sigma_ {1} ^ {- 2 t}}\tag{79}
$$

$$
= 1 - \sigma_ {1} ^ {2 t}.\tag{80}
$$

![](images/f11a76464e208aab620fb6648ef8be77c44d249591339d2175131ee5a0e670f3.jpg)  
Time (t)  
Figure 4: Bayesian flow for continuous data. For $x = 0 . 8 , \sigma _ { 1 } = 0 . 0 2$ and $\gamma ( t )$ defined as in $\operatorname { E q n }$ . 80, the plot shows stochastic parameter trajectories for the input distribution mean $\mu$ (white lines) superimposed on a log-scale heatmap of the Bayesian flow distribution $p ( \theta \mid x ; t )$ . Note how the trajectories all begin at $\mu _ { 0 } = 0$ then fan out before converging on x.

## 4.7 Output Distribution $p _ { o } ( \cdot \mid \theta ; t )$

Following standard practice for difusion models [43], the output distribution is defined by reparameterising a prediction of the Gaussian noise vector $\epsilon \sim \mathcal { N } \left( 0 , I \right)$ used to generate the mean $\pmb { \mu }$ passed as input to the network. Recall from Eq. 77 that

$$
\boldsymbol {\mu} \sim \mathcal {N} (\gamma (t) \mathbf {x}, \gamma (t) (1 - \gamma (t)) \boldsymbol {I}),\tag{81}
$$

and hence

$$
\pmb {\mu} = \gamma (t) \mathbf {x} + \sqrt {\gamma (t) (1 - \gamma (t))} \pmb {\epsilon}\tag{82}
$$

$$
\Longrightarrow \mathbf {x} = \frac {\boldsymbol {\mu}}{\gamma (t)} - \sqrt {\frac {1 - \gamma (t)}{\gamma (t)}} \boldsymbol {\epsilon}.\tag{83}
$$

The network outputs an estimate $\hat { \pmb { \epsilon } } ( \pmb { \theta } , t )$ of ϵ and this is transformed into an estimate $\hat { { \mathbf x } } ( \pmb \theta , t )$ of x by

$$
\hat {\mathbf {x}} (\boldsymbol {\theta}, t) = \frac {\boldsymbol {\mu}}{\gamma (t)} - \sqrt {\frac {1 - \gamma (t)}{\gamma (t)}} \hat {\epsilon} (\boldsymbol {\theta}, t).\tag{84}
$$

Given $\hat { \mathbf { \Omega } } \hat { \mathbf { \Omega } } ( \theta , t )$ the output distribution is

$$
p _ {O} (\mathbf {x} \mid \boldsymbol {\theta}; t) = \delta (\mathbf {x} - \hat {\mathbf {x}} (\boldsymbol {\theta}, t)),\tag{85}
$$

Note that $\gamma ( 0 ) = 0$ , making the transformation from $\hat { \pmb { \epsilon } } ( \pmb { \theta } , t )$ to $p _ { O } ( \mathbf { x } \mid \mathbf { \boldsymbol { \theta } } ; t )$ undefined at $t = 0$ . We therefore set $p _ { o } ( \mathbf { x } \mid \pmb { \theta } ; t ) = \mathbf { 0 }$ for t under some small threshold $t _ { m i n }$ . Also, $\hat { { \mathbf x } } ( \pmb \theta , t )$ is clipped to lie within the allowed range $[ x _ { m i n } , x _ { m a x } ]$ for x. In our experiments $t _ { m i n } = 1 \mathrm { e } { - 6 }$ and $[ x _ { m i n } , x _ { m a x } ] =$ $[ - 1 , 1 ]$

![](images/a123503274ef5424c185dba6c780f75e871469815535b3ef372a4e72dace647e.jpg)  
Figure 5: Input variance for Bayesian Flow Networks and difusion models. For $\sigma _ { 1 } = 0 . 0 0 1$ and $\gamma ( t )$ defined as in Eqn. 80, the blue line shows the variance $\gamma ( t ) ( 1 - \gamma ( t ) )$ of the distribution over the input mean µ as a function of t (see Eq. 77). Note that the variance is 0 at $t = 0$ (since the input prior $\mu _ { 0 }$ is deterministic) and becomes small again as t approaches 1 and $\mu$ becomes increasingly concentrated around the data. The green and red lines show the equivalent network input variance for two diferent noise schedules from the literature (linear [13] and cosine [29]) during the reverse process of a difusion model (note that t is reversed relative to difusion convention). The input variance is much lower for Bayesian Flow Networks.

## 4.8 Sender Distribution $p _ { s } \left( \cdot \mid \mathbf { x } ; \alpha \right)$

The sender space $\mathcal { V } = \mathcal { X } = \mathbb { R }$ for continuous data, and the sender distribution is normal with precision α:

$$
p _ {S} \left(\mathbf {y} \mid \mathbf {x}; \alpha\right) = \mathcal {N} \left(\mathbf {y} \mid \mathbf {x}, \alpha^ {- 1} \boldsymbol {I}\right).\tag{86}
$$

## 4.9 Receiver Distribution $p _ { { \scriptscriptstyle R } } ( \cdot \mid \theta ; t , \alpha )$

Substituting Eqs. 85 and 86 into Eq. 4,

$$
p _ {R} (\mathbf {y} \mid \boldsymbol {\theta}; t, \alpha) = \underset {\delta (\mathbf {x} ^ {\prime} - \hat {\mathbf {x}} (\boldsymbol {\theta}, t))} {\mathbb {E}} \mathcal {N} \left(\mathbf {y} \mid \mathbf {x} ^ {\prime}, \alpha^ {- 1} \boldsymbol {I}\right)\tag{87}
$$

$$
= \mathcal {N} (\mathbf {y} \mid \hat {\mathbf {x}} (\boldsymbol {\theta}, t), \alpha^ {- 1} \boldsymbol {I}).\tag{88}
$$

## 4.10 Reconstruction Loss $L ^ { r } ( \mathbf { x } )$

Truly continuous data requires infinite precision to reconstruct, which makes the reconstruction loss problematic. However it would be reasonable to assume that either the data is finely discretised (as all information is on a digital computer), or that it contains some noise. The reconstruction loss for discretised data is presented in Section 5.3. Alternatively, if we assume the presence of normally distributed measurement noise on x, with fixed isotropic variance $\sigma ^ { 2 }$ , then a noisy version of the reconstruction loss can be defined as the expected KL divergence between $\mathcal { N } \left( \mathbf { x } , \sigma ^ { 2 } I \right)$ and the output distribution at $t = 1$

$$
L ^ {r} (\mathbf {x}) = \underset {p _ {F} (\boldsymbol {\theta} | \mathbf {x}, 1)} {\mathbb {E}} D _ {K L} \left(\mathcal {N} \left(\mathbf {x}, \sigma^ {2} \boldsymbol {I}\right) \| \mathcal {N} \left(\hat {\mathbf {x}} (\boldsymbol {\theta}, 1), \sigma^ {2} \boldsymbol {I}\right)\right)\tag{89}
$$

$$
= \underset {p _ {F} (\boldsymbol {\theta} | \mathbf {x}, 1)} {\mathbb {E}} \frac {1}{2 \sigma^ {2}} \left\| \mathbf {x} - \hat {\mathbf {x}} (\boldsymbol {\theta}, 1) \right\| ^ {2}.\tag{90}
$$

![](images/425d972d0052c61fbec1196291074480dafd561928344746d24897aec165816f.jpg)  
Figure 6: Sender, output and receiver distributions for continuous data. Note that the sender and receiver distributions have identical variance and the output distribution is a Dirac delta distribution centred on the network prediction ${ \hat { x } } ( \theta , t )$

The noise does not directly afect training, as the reconstruction loss is not optimised. However the value of σ places a natural upper limit on the value that should be chosen for $\sigma _ { 1 }$ : there is no point transmitting the data to greater precision than it was originally measured. Empirically, we find that when $\sigma _ { 1 } < \sigma / 2$ the reconstruction loss is very small.

## 4.11 Discrete-Time Loss $L ^ { n } ( \mathbf { x } )$

From Eqs. 86 and 88,

$$
D _ {K L} \left(p _ {S} (\cdot | \mathbf {x}, \alpha_ {i}) \| p _ {R} (\cdot | \boldsymbol {\theta} _ {i - 1}; t _ {i - 1}, \alpha_ {i})\right) = D _ {K L} \left(\mathcal {N} \left(\mathbf {x}, \alpha_ {i} ^ {- 1} \boldsymbol {I}\right) \| \mathcal {N} \left(\hat {\mathbf {x}} (\boldsymbol {\theta} _ {i - 1}, t _ {i - 1}), \alpha_ {i} ^ {- 1} \boldsymbol {I}\right)\right)\tag{91}
$$

$$
= \frac {\alpha_ {i}}{2} \left\| \mathbf {x} - \hat {\mathbf {x}} (\pmb {\theta} _ {i - 1}, t _ {i - 1}) \right\| ^ {2},\tag{92}
$$

and from Eqs. 11 and 72,

$$
\alpha_ {i} = \beta (t _ {i}) - \beta (t _ {i - 1})\tag{93}
$$

$$
= \sigma_ {1} ^ {- 2 i / n} - \sigma_ {1} ^ {- 2 (i - 1) / n}\tag{94}
$$

$$
= \sigma_ {1} ^ {- 2 i / n} \left(1 - \sigma_ {1} ^ {2 / n}\right).\tag{95}
$$

Therefore, substituting into Eq. 24,

$$
L ^ {n} (\mathbf {x}) = \frac {n}{2} \left(1 - \sigma_ {1} ^ {2 / n}\right) _ {i \sim U \{1, n \}, p _ {F} (\pmb {\theta} _ {i - 1} | \mathbf {x}; t _ {i - 1})} \frac {\| \mathbf {x} - \hat {\mathbf {x}} (\pmb {\theta} _ {i - 1} , t _ {i - 1}) \| ^ {2}}{\sigma_ {1} ^ {2 i / n}},\tag{96}
$$

where $t _ { i - 1 } = ( i - 1 ) / n$

## 4.12 Continuous-time Loss $L ^ { \infty } ( \mathbf { x } )$

Eq. 29 claimed that

$$
D _ {K L} \left(p _ {S} (\cdot | \mathbf {x}, \alpha) \| p _ {R} (\cdot | \boldsymbol {\theta}, \alpha , t)\right) = D _ {K L} \left(\mathcal {N} (g (\mathbf {x}), C \alpha^ {- 1} \boldsymbol {I}) \| P (\boldsymbol {\theta}, t) * \mathcal {N} (\mathbf {0}, C \alpha^ {- 1} \boldsymbol {I})\right),\tag{97}
$$

for some embedding function $g : \mathcal { X }  \mathcal { Y }$ , constant C and distribution $p _ { \pmb { \theta } }$ over $y ^ { D }$ with finite mean and variance. If g is the identity function, $C = 1$ and

$$
P (\mathbf {y} \mid \boldsymbol {\theta}, t) = \delta (\mathbf {y} - \hat {\mathbf {x}} (\boldsymbol {\theta}, t)),\tag{98}
$$

then $P ( \pmb \theta , t )$ has finite mean and variance and

$$
\mathcal {N} \left(\mathbf {y} \mid g (\mathbf {x}), C \alpha^ {- 1} \pmb {I}\right) = \mathcal {N} \left(\mathbf {y} \mid \mathbf {x}, \alpha^ {- 1} \pmb {I}\right) = p _ {S} \left(\mathbf {y} \mid \mathbf {x}; \alpha\right),\tag{99}
$$

$$
P (\mathbf {y} \mid \pmb {\theta}, t) * \mathcal {N} (\mathbf {0}, C \alpha^ {- 1} \pmb {I}) = \mathcal {N} (\mathbf {y} \mid \hat {\mathbf {x}} (\pmb {\theta}, t), \alpha^ {- 1} \pmb {I}) = p _ {R} (\mathbf {y} \mid \pmb {\theta}, \alpha , t),\tag{100}
$$

so the claim is true and the continuous-time loss from $\operatorname { E q }$ 41 applies, with $E [ P ( \pmb { \theta } , t ) ] = \hat { \mathbf { x } } ( \pmb { \theta } , t )$ and $\alpha ( t )$ as defined in Eq 74, yielding

$$
L ^ {\infty} (\mathbf {x}) = - \ln \sigma_ {1} \underset {t \sim U (0, 1); p _ {F} (\pmb {\theta} | \mathbf {x}; t)} {\mathbb {E}} \frac {\| \mathbf {x} - \hat {\mathbf {x}} (\pmb {\theta} , t) \| ^ {2}}{\sigma_ {1} ^ {2 t}}.\tag{101}
$$

## 4.13 Pseudocode

Pseudocode for evaluating the n-step loss $L ^ { n } ( \mathbf { x } )$ and continuous-time loss $L ^ { \infty } ( \mathbf { x } )$ for continuous data is presented in Algorithms 1 and 2, while the sample generation procedure is presented in Algorithm 3.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
# Note that  $\theta = \{\mu, \rho\}$ , but  $\rho$  is fully determined by t
# For our experiments  $t_{min} = 1e-6$ ,  $[x_{min}, x_{max}] = [-1, 1]$ 
function CTS_OUTPUT_PREDICTION( $\mu \in R^{D}, t \in [0, 1], \gamma &gt; \in R^{+}, t_{min} \in R^{+}, x_{min}, x_{max} \in R$ )
if  $t &lt; t_{min}$  then
 $\hat{\mathbf{x}}(\boldsymbol{\theta}, t) \leftarrow \mathbf{0}$ 
else
Input ( $\mu, t$ ) to network, receive  $\hat{\epsilon}(\boldsymbol{\theta}, t)$  as output
 $\hat{\mathbf{x}}(\boldsymbol{\theta}, t) \leftarrow \frac{\mu}{\gamma} - \sqrt{\frac{1-\gamma}{\gamma}} \hat{\epsilon}(\boldsymbol{\theta}, t)$ 
clip  $\hat{\mathbf{x}}(\boldsymbol{\theta}, t)$  to  $[x_{min}, x_{max}]$ 
end if
Return  $\hat{\mathbf{x}}(\boldsymbol{\theta}, t)$ 
end function
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 Discrete-Time Loss $L^n(\mathbf{x})$ for Continuous Data

Require: $\sigma_1 \in \mathbb{R}^+$, number of steps $n \in \mathbb{N}$

Input: continuous data $\mathbf{x} \in \mathbb{R}^D$ $i \sim U\{1, n\}$ $t \leftarrow \frac{i-1}{n}$ $\gamma \leftarrow 1 - \sigma_1^{2t}$ $\boldsymbol{\mu} \sim \mathcal{N}(\gamma \mathbf{x}, \gamma(1 - \gamma)\boldsymbol{I})$ $\hat{\mathbf{x}}(\boldsymbol{\theta}, t) \leftarrow \text{CTS\_OUTPUT\_PREDICTION}(\boldsymbol{\mu}, t, \gamma)$ $L^n(\mathbf{x}) \leftarrow \frac{n(1 - \sigma_1^{2/n})}{2\sigma_1^{2i/n}} \| \mathbf{x} - \hat{\mathbf{x}}(\boldsymbol{\theta}, t) \|^2$
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 Continuous-Time Loss $L^{\infty}(\mathbf{x})$ for Continuous Data

Require: $\sigma_{1}\in\mathbb{R}^{+}$

Input: continuous data $\mathbf{x}\in\mathbb{R}^{D}$ $t\sim U(0,1)$ $\gamma\leftarrow 1-\sigma_{1}^{2t}$ $\boldsymbol{\mu}\sim\mathcal{N}(\gamma\mathbf{x},\gamma(1-\gamma)\boldsymbol{I})$ $\hat{\mathbf{x}}(\boldsymbol{\theta},t)\leftarrow\text{CTS\_OUTPUT\_PREDICTION}(\boldsymbol{\mu},t,\gamma)$ $L^{\infty}(\mathbf{x})\leftarrow-\ln\sigma_{1}\sigma_{1}^{-2t}\|\mathbf{x}-\hat{\mathbf{x}}(\boldsymbol{\theta},t)\|^{2}$
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 3 Sample Generation for Continuous Data

Require:  $\sigma_{1} \in R^{+}$ , number of steps  $n \in N$ $\mu \leftarrow 0$ $\rho \leftarrow 1$ 

for i = 1 to n do

 $t \leftarrow \frac{i-1}{n}$ $\hat{\mathbf{x}}(\boldsymbol{\theta}, t) \leftarrow \text{CTS\_OUTPUT\_PREDICTION}(\boldsymbol{\mu}, t, 1 - \sigma_{1}^{2t})$ $\alpha \leftarrow \sigma_{1}^{-2i/n} \left(1 - \sigma_{1}^{2/n}\right)$ $y \sim \mathcal{N}(\hat{\mathbf{x}}(\boldsymbol{\theta}, t), \alpha^{-1} I)$ $\mu \leftarrow \frac{\rho \mu + \alpha y}{\rho + \alpha}$ $\rho \leftarrow \rho + \alpha$ 

end for

 $\hat{\mathbf{x}}(\boldsymbol{\theta}, 1) \leftarrow \text{CTS\_OUTPUT\_PREDICTION}(\boldsymbol{\mu}, 1, 1 - \sigma_{1}^{2})$ 

Return  $\hat{\mathbf{x}}(\boldsymbol{\theta}, 1)$
</div>

## 5 Discretised Data

This section considers continuous data that has been discretised into K bins. For example, 8-bit images are discretised into 256 bins, 16-bit audio is discretised in $2 ^ { 1 6 } = 6 5$ , 536 bins. This data is represented by tiling [−1, 1] into K intervals, each of length $2 / K$ . Let $k _ { l } , \ k _ { c }$ and $k _ { r }$ denote respectively the left, centre and right of interval k, and let $\{ 1 , K \}$ denote the set of integers from 1 to K. Then for $k \in \{ 1 , K \}$ ,

$$
k _ {c} = \frac {2 k - 1}{K} - 1,\tag{102}
$$

$$
k _ {l} = k _ {c} - \frac {1}{K},\tag{103}
$$

$$
k _ {r} = k _ {c} + \frac {1}{K}.\tag{104}
$$

Let $k ( \mathbf { x } ) = \bigl ( k ( x ^ { ( 1 ) } ) , \ldots , k ( x ^ { ( D ) } ) \bigr ) \in \{ 1 , K \} ^ { D }$ be the vector of the indices of the bins occupied by $\mathbf { x } = \left( x ^ { ( 1 ) } , \ldots , x ^ { ( D ) } \right) \in \mathbb { R } ^ { D }$ , and let $k _ { l } ( \mathbf { x } ) , k _ { c } ( \mathbf { x } )$ and $k _ { r } ( \mathbf { x } )$ be the corresponding vectors of left edges, centres and right edges of the bins. If the data has not already been discretised, we set ${ \bf x } = k _ { c } ( { \bf x } )$ For example if the red channel in an 8-bit RGB image has index 110, it will be represented by the number $\begin{array} { r } { \frac { 2 * ( 1 1 0 ) - 1 } { 2 5 6 } - 1 = - 0 . 1 4 4 5 3 1 2 5 } \end{array}$ . Note that each $x ^ { ( d ) }$ therefore lies in the range $\begin{array} { r } { [ \frac { 1 } { K } - 1 , 1 - \frac { 1 } { K } ] } \end{array}$ and not [−1, 1].

![](images/3bf8320e425de069788fdd4401ba844c8a9bc3a0a0802bdb1cede584106af2e7.jpg)  
Figure 7: Output distribution for discretised data. For univariate data x discretised into $K = 1 6$ bins, the green line shows the continuous distribution $\mathcal { N } \left( \mu _ { x } , \sigma _ { x } ^ { 2 } \right)$ that is discretised to yield the output distribution $p _ { o } ( x \mid \theta , t )$ , as described in Section 5.1. Bin boundaries are marked with vertical grey lines. The heights of the green bars represent the probabilities assigned to the respective bins by $p _ { o } ( x \mid \theta , t )$ . For ease of visualisation these heights are rescaled relative to the probability density, as indicated on the right axis. Note the clipping $\mathrm { a t \pm 1 } \mathrm { : }$ : the area under the dotted green line to the left of −1 is added to the probability of the first bin, the area under the dotted green line to the right of 1 is added to the probability of the last bin.

The input distribution $p _ { I } ( \mathbf { x } \mid \pmb { \theta } )$ , prior parameters $\pmb \theta _ { 0 } .$ , sender distribution $p _ { s } \left( \mathbf { y } \mid \mathbf { x } ; \alpha \right)$ , Bayesian update function $h ( \pmb \theta _ { i - 1 } , \mathbf y , \alpha )$ , Bayesian update distribution $p _ { { \scriptscriptstyle U } } ( \pmb \theta _ { i } \ | \ \pmb \theta _ { i - 1 } , \mathbf { x } ; \alpha )$ , Bayesian flow distribution $p _ { F } ( \pmb { \theta } | \mathbf { x } ; t )$ and accuracy schedule $\beta ( t )$ are all identical to the continuous case described in Section 4. It may surprise the reader that the output distribution is discretised while the input, sender and receiver distributions are not. We made this choice partly for mathematical convenience (Bayesian updates are considerably more complex for discretised distributions; [1]) and partly because we suspected that it would easier for the network to interpret continuous means than discrete probabilities as input. In a similar vein to our argument for standard priors in Sec. 4.1, we remind the reader that the input distribution only serves to inform the network and not directly to model the data; all that matters is that the input parameters contain enough information to allow the network to make accurate predictions.

Section 4.11 noted that the level of measurement noise assumed for continuous data should inform the choice of standard deviation $\sigma _ { 1 }$ for the input distribution at $t = 1$ (which in turn defines the accuracy schedule $\beta ( t ) )$ ). For discretised data a similar role is played by the width of the discretisation bins, as these place a natural limit on how precisely the data needs to be transmitted. For example, for 8-bit data with 256 bins and hence a bin width of $1 / 1 2 8$ , setting $\sigma _ { 1 } = 1 \mathrm { e } { - 3 }$ corresponds to a final input distribution with standard deviation roughly one eighth of the width of the bin, which should be precise enough for the network to identify the correct bin with very high probability.

One caveat with discretisation is that calculating the loss has $O ( K )$ computational cost, which may be prohibitive for very finely discretised data. In any case, the benefits of discretisation tend to decrease as the number of bins increases, as we will see in our experiments.

## 5.1 Output Distribution $p _ { o } ( \cdot \mid \theta , t )$

Discretised continuous distributions ofer a natural and expressive way to model discretised data with neural networks [39]. As in Section 4.7, the network outputs $\Psi ( \pmb \theta , t )$ are not used to predict x directly, but rather to model the Gaussian noise vector e used to generate the mean sample µ passed as input to the network.

First $\Psi ( \pmb \theta , t )$ is split into two length D vectors, $\pmb { \mu } _ { \epsilon }$ and ln $\pmb { \sigma } _ { \epsilon }$ . Then these are transformed to $\mu _ { x }$ and $\sigma _ { x }$ using

$$
\boldsymbol {\mu} _ {x} = \left\{ \begin{array}{l l} \boldsymbol {0} & \text {if t <   t_{min}}, \\ \frac {\boldsymbol {\mu}}{\gamma (t)} - \sqrt {\frac {1 - \gamma (t)}{\gamma (t)}}   \boldsymbol {\mu} _ {\epsilon} & \text {otherwise}, \end{array} \right.\tag{105}
$$

$$
\boldsymbol {\sigma} _ {x} = \left\{ \begin{array}{l l} \mathbf {1} & \text { if } t <   t _ {m i n}, \\ \sqrt {\frac {1 - \gamma (t)}{\gamma (t)}} \exp (\ln \boldsymbol {\sigma} _ {\epsilon}) & \text { otherwise }. \end{array} \right.\tag{106}
$$

For each $d \in \{ 1 , D \}$ , define the following univariate Gaussian cdf

$$
F \left(x \mid \mu_ {x} ^ {(d)}, \sigma_ {x} ^ {(d)}\right) = \frac {1}{2} \left[ 1 + \mathrm{erf} \left(\frac {x - \mu_ {x} ^ {(d)}}{\sigma_ {x} ^ {(d)} \sqrt {2}}\right) \right],\tag{107}
$$

and clip at [−1, 1] to obtain

$$
G \left(x \mid \mu_ {x} ^ {(d)}, \sigma_ {x} ^ {(d)}\right) = \left\{ \begin{array}{l l} 0 & \text {if x\leq -1}, \\ 1 & \text {if x\geq 1}, \\ F \left(x \mid \mu_ {x} ^ {(d)}, \sigma_ {x} ^ {(d)}\right) & \text {otherwise}. \end{array} \right.\tag{108}
$$

Then, for $k \in \{ 1 , K \}$ ,

$$
p _ {O} ^ {(d)} (k \mid \pmb {\theta}; t) \stackrel {\mathrm{def}} {=} G (k _ {r} \mid \mu_ {x} ^ {(d)}, \sigma_ {x} ^ {(d)}) - G (k _ {l} \mid \mu_ {x} ^ {(d)}, \sigma_ {x} ^ {(d)}),\tag{109}
$$

and hence

$$
p _ {O} (\mathbf {x} \mid \boldsymbol {\theta}, t) = \prod_ {d = 1} ^ {D} p _ {O} ^ {(d)} \left(k (x ^ {(d)}) \mid \boldsymbol {\theta}; t\right).\tag{110}
$$

## 5.2 Receiver Distribution $p _ { { \scriptscriptstyle R } } ( \cdot \mid \theta ; t , \alpha )$

Substituting Eq. 110 and Eq. 86 into Eq. 4 gives

$$
p _ {R} (\mathbf {y} \mid \boldsymbol {\theta}; t, \alpha) = \underset {p _ {O} (\mathbf {x} ^ {\prime} | \boldsymbol {\theta}, t)} {\mathbb {E}} \mathcal {N} \left(y ^ {(d)} \mid k _ {c} (\mathbf {x} ^ {\prime}), \alpha^ {- 1} \boldsymbol {I}\right)\tag{111}
$$

$$
= \prod_ {d = 1} ^ {D} \int_ {x ^ {\prime}} d x ^ {\prime} p _ {o} ^ {(d)} \left(k (x ^ {\prime}) \mid \pmb {\theta}; t\right) \mathcal {N} \left(y ^ {(d)} \mid k _ {c} (x ^ {\prime}), \alpha^ {- 1}\right)\tag{112}
$$

$$
= \prod_ {d = 1} ^ {D} \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \boldsymbol {\theta}; t) \mathcal {N} \left(y ^ {(d)} \mid k _ {c}, \alpha^ {- 1}\right).\tag{113}
$$

x = 0.38, α = 20, μx = -0.05, σx = 0.30  
![](images/5b82ad8ca55514c1415ba2c53c51d1896a0d6ce61f9af07e682e15ce6e9bdc7f.jpg)

![](images/8e583204ed430e3d4fe0edcf1c6fab5935316883ff97e48442481884ac77b622.jpg)

![](images/b7da7672ef1f642ffffa390b0bb630fbb7cad5660221d8705ed02586c4f414db.jpg)  
Figure 8: Sender, output and receiver distributions for discretised data. For data x discretised into 8 bins, the three plots depict the sender distribution (red line), the discretised output distribution (green bars; heights reflect the probabilities assigned to each bin, rescaled as in Figure 7) and receiver distribution (blue line) for progressively increasing values of α, and for progressively more accurate predictions of x (both of which typically happen as t increases). Also shown are the continuous distribution $\mathcal { N } ( x \mid \mu _ { x } , \sigma _ { x } ^ { 2 } )$ (dotted green line) which is discretized to create the output distribution and the continuous receiver distribution from Section 4 (dashed orange line). Bin boundaries are marked with vertical grey lines. Note the KL divergences printed in the top right: taking discretisation into account leads to a lower KL due to the density “bumps” at the bin centres where x could be. The advantage of discretisation becomes more pronounced as the prediction gets closer to x and more of the probability mass is concentrated in the correct bin.

## 5.3 Reconstruction Loss $L ^ { r } ( \mathbf { x } )$

The reconstruction loss for discretised data is

$$
L ^ {r} (\mathbf {x}) = - \underset {p _ {F} (\boldsymbol {\theta} | \mathbf {x}, 1)} {\mathbb {E}} \ln p _ {O} (\mathbf {x} \mid \boldsymbol {\theta}; 1)\tag{114}
$$

$$
= - \underset {p _ {F} (\boldsymbol {\theta} | \mathbf {x}, 1)} {\mathbb {E}} \sum_ {d = 1} ^ {D} \ln p _ {O} ^ {(d)} \left(k (x ^ {(d)}) \mid \boldsymbol {\theta}; 1\right).\tag{115}
$$

## 5.4 Discrete-time Loss $L ^ { n } ( \mathbf { x } )$

From Eqs. 86 and 113,

$$
D _ {K L} \left(p _ {S} (\cdot | \mathbf {x}, \alpha_ {i}) \right\| p _ {R} (\cdot | \pmb {\theta} _ {i - 1}; t _ {i - 1}, \alpha_ {i}))\tag{116}
$$

$$
= D _ {K L} \left(\mathcal {N} \left(\mathbf {x}, \alpha_ {i} ^ {- 1} \boldsymbol {I}\right) \| \prod_ {d = 1} ^ {D} \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \boldsymbol {\theta} _ {i - 1}, t _ {i - 1}) \mathcal {N} \left(k _ {c}, \alpha_ {i} ^ {- 1}\right)\right),\tag{117}
$$

which cannot be calculated in closed form, but can be estimated with Monte-Carlo sampling. Substituting into Eq. 24,

$$
L ^ {n} (\mathbf {x}) = n \underset {i \sim U \{1, n \}, p _ {F} (\boldsymbol {\theta} | \mathbf {x}; t _ {i - 1}), \mathcal {N} \left(\mathbf {y} | \mathbf {x}, \alpha_ {i} ^ {- 1} \boldsymbol {I}\right)} {\mathbb {E}} \ln \mathcal {N} \left(\mathbf {y} \mid \mathbf {x}, \alpha_ {i} ^ {- 1} \boldsymbol {I}\right)\tag{118}
$$

$$
- \sum_ {d = 1} ^ {D} \ln \left(\sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \boldsymbol {\theta}, t _ {i - 1}) \mathcal {N} \left(y ^ {(d)} \mid k _ {c}, \alpha_ {i} ^ {- 1}\right)\right).\tag{119}
$$

## 5.5 Continuous-time Loss $L ^ { \infty } ( \mathbf { x } )$

Justifying the claim made in Eq. 29 follows almost the same reasoning here as in Section 4.12, with $C = 1$ and $g$ the identity function. The only diference is that

$$
P (\mathbf {y} \mid \boldsymbol {\theta}; t) = \prod_ {d = 1} ^ {D} \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \boldsymbol {\theta}, t) \delta (y ^ {(d)} - k _ {c}),\tag{120}
$$

which clearly has finite variance and mean. Since

$$
P (\mathbf {y} \mid \boldsymbol {\theta}, t) * \mathcal {N} \left(\mathbf {0}, C \alpha^ {- 1} \boldsymbol {I}\right) = p _ {R} (\mathbf {y} \mid \boldsymbol {\theta}, \alpha , t),\tag{121}
$$

the claim holds and the continuous time loss from Eq 41 can be applied with

$$
E [ P (\boldsymbol {\theta}, t) ] = \left(\sum_ {k = 1} ^ {K} p ^ {(1)} (k \mid \boldsymbol {\theta}, t) k _ {c}, \dots , \sum_ {k = 1} ^ {K} p ^ {(D)} (k \mid \boldsymbol {\theta}, t) k _ {c}\right) \stackrel {{\text { def }}} {{=}} \hat {\mathbf {k}} (\boldsymbol {\theta}, t),\tag{122}
$$

and $\alpha ( t )$ as defined in $\mathrm { E q ~ } 7 4$ , yielding

$$
L ^ {\infty} (\mathbf {x}) = - \ln \sigma_ {1} \underset {t \sim U (0, 1), p _ {F} (\boldsymbol {\theta} | \mathbf {x}; t)} {\mathbb {E}} \frac {\left\| \mathbf {x} - \hat {\mathbf {k}} (\boldsymbol {\theta} , t) \right\| ^ {2}}{\sigma_ {1} ^ {2 t}}.\tag{123}
$$

Note that $\hat { \mathbf { k } } ( \pmb \theta , t )$ is a function of the complete discretised distribution $p _ { O } ( \mathbf { x } \mid \mathbf { \theta } _ { } , t )$ , hence $L ^ { \infty } ( \mathbf { x } )$ depends on both $\pmb { \mu } _ { \mathbf { x } }$ and $\pmb { \sigma _ { \mathbf { x } } }$ , and not only on $\mu _ { \mathbf { x } } .$ , as for continuous data. This also means that calculating $L ^ { \infty } ( \mathbf { x } )$ has $O ( K )$ computational cost for discretised data.

## 5.6 Pseudocode

Pseudocode for evaluating the discrete-time loss $L ^ { n } ( \mathbf { x } )$ and continuous-time loss $L ^ { \infty } ( \mathbf { x } )$ for discretised data is presented in Algorithms 4 and 5, while sample generation is presented in Algorithm 6.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
function DISCRETISED_CDF( $\mu \in R, \sigma \in R^{+}, x \in R$ )
 $F(x) \leftarrow \frac{1}{2} \left[ 1 + \operatorname{erf}\left(\frac{x-\mu}{\sigma\sqrt{2}}\right) \right]$ $G(x) \leftarrow \begin{cases} 0 &amp; \text{if } x \leq -1 \\ 1 &amp; \text{if } x \geq 1 \\ F(x) &amp; \text{otherwise} \end{cases}$ 
Return  $G(x)$ 
end function
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
# For our experiments  $t_{min} = 1e-6$ 
#  $k_l = \frac{2(k-1)}{K} - 1$ ,  $k_r = \frac{2k}{K} - 1$ 

function DISCRETISED_OUTPUT_DISTRIBUTION( $\mu \in R^D, t \in [0,1]$ ,  $K \in N, \gamma \in R^+$ ,  $t_{min} \in R^+$ ).
if  $t &lt; t_{min}$  then
    $\mu_x \leftarrow 0$ $\sigma_x \leftarrow 1$ 
else
    Input ( $\mu, t$ ) to network, receive ( $\mu_\epsilon, \ln \sigma_\epsilon$ ) as output
    $\mu_x \leftarrow \frac{\mu}{\gamma} - \sqrt{\frac{1-\gamma}{\gamma}} \mu_\epsilon$ $\sigma_x \leftarrow \sqrt{\frac{1-\gamma}{\gamma}} \exp(\ln \sigma_\epsilon)$ 
end if
for  $d \in \{1, D\}$ ,  $k \in \{1, K\}$  do
    $p_O^{(d)}(k \mid \theta; t) \leftarrow \text{DISCRETISED\_CDF}(\mu_x^{(d)}, \sigma_x^{(d)}, k_r) - \text{DISCRETISED\_CDF}(\mu_x^{(d)}, \sigma_x^{(d)}, k_l)$ 
end for
Return  $p_O(\cdot \mid \theta; t)$ 
end function
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 4 Discrete-Time Loss $L^n(\mathbf{x})$ for Discretised Data

# $k_c = \frac{2k-1}{K} - 1$

Require: $\sigma_1 \in \mathbb{R}^+$, number of steps $n \in \mathbb{N}$, number of bins $K \in \mathbb{N}$

Input: discretised data $\mathbf{x} \in [\frac{1}{K} - 1, 1 - \frac{1}{K}]^D$ $i \sim U\{1, n\}$ $t \leftarrow \frac{i-1}{n}$ $\gamma \leftarrow 1 - \sigma_1^{2t}$ $\boldsymbol{\mu} \sim \mathcal{N}(\gamma \mathbf{x}, \gamma(1 - \gamma)\mathbf{I})$ $\alpha \leftarrow \sigma_1^{-2i/n}\left(1 - \sigma_1^{2/n}\right)$ $\mathbf{y} \sim \mathcal{N}(\mathbf{x}, \alpha^{-1}\mathbf{I})$ $p_O(\cdot | \boldsymbol{\theta}; t) \leftarrow \text{DISCRETISED\_OUTPUT\_DISTRIBUTION}(\boldsymbol{\mu}, t, K, \gamma)$ $L^n(\mathbf{x}) \leftarrow n\left[\ln \mathcal{N}(\mathbf{y} | \mathbf{x}, \alpha^{-1}\mathbf{I}) - \sum_d \ln\left(\sum_k p_O^{(d)}(k | \boldsymbol{\theta}; t)\mathcal{N}(y^{(d)} | k_c, \alpha^{-1})\right)\right]$
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 5 Continuous-Time Loss $L^{\infty}(\mathbf{x})$ for Discretised Data   
Require: $\sigma_1\in \mathbb{R}^+$ , number of bins $K\in \mathbb{N}$   
Input: discretised data $\mathbf{x}\in [\frac{1}{K} -1,1 - \frac{1}{K}]^{D}$ $t\sim U(0,1)$ $\gamma \leftarrow 1 - \sigma_1^{2t}$ $\pmb {\mu}\sim \mathcal{N}(\gamma \mathbf{x},\gamma (1 - \gamma)\pmb {I})$ $\pmb {p}_o(\cdot |\pmb {\theta};t)\gets \mathrm{DISCRETISED\_OUTPUT\_DISTRIBUTION}(\pmb {\mu},t,K,\gamma)$ $\hat{\mathbf{k}} (\pmb {\theta},t)\gets \big(\sum_k p_O^{(1)}(k|\pmb {\theta};t)k_c,\dots ,\sum_k p_O^{(D)}(k|\pmb {\theta};t)k_c\big)$ $L^{\infty}(\mathbf{x})\gets -\ln \sigma_{1}\sigma_{1}^{-2t}\left\| \mathbf{x} - \hat{\mathbf{k}} (\pmb {\theta},t)\right\| ^2$
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 6 Sample Generation for Discretised Data

$\# k_c = \left(k_c^{(1)}, \ldots, k_c^{(D)}\right)$

Require: $\sigma_1 \in \mathbb{R}^+$, number of steps $n \in \mathbb{N}$, number of bins $K \in \mathbb{N}$ $\mu \leftarrow 0$ $\rho \leftarrow 1$

for $i = 1$ to $n$ do

$t \leftarrow \frac{i-1}{n}$ $\mathbf{k} \sim \text{DISCRETISED\_OUTPUT\_DISTRIBUTION}(\boldsymbol{\mu}, t, K, 1 - \sigma_1^{2t})$ $\alpha \leftarrow \sigma_1^{-2i/n} \left(1 - \sigma_1^{2/n}\right)$ $\mathbf{y} \sim \mathcal{N}(\mathbf{k}_c, \alpha^{-1} \mathbf{I})$ $\boldsymbol{\mu} \leftarrow \frac{\rho \boldsymbol{\mu} + \alpha \mathbf{y}}{\rho + \alpha}$ $\rho \leftarrow \rho + \alpha$

end for

$\mathbf{k} \sim \text{DISCRETISED\_OUTPUT\_DISTRIBUTION}(\boldsymbol{\mu}, 1, K, 1 - \sigma_1^2)$

Return $\mathbf{k}_c$
</div>

## 6 Discrete Data

We now consider discrete data in which no meaningful order or distance exists between the classes, unlike the discretised continuous data covered in the previous section. Some obvious examples are text characters, classification labels or any binary data. In this context the data is represented as a D dimensional vector of class indices: $\bar { \mathbf { x } } = \left( x ^ { ( 1 ) } , \ldots , x ^ { ( D ) } \right) \in \{ 1 , K \} ^ { D }$ , where $\{ 1 , K \}$ is the set of integers from 1 to K.

## 6.1 Input Distribution $p _ { I } ( \cdot \mid \pmb \theta )$

For discrete data, the input distribution is a factorised categorical over the class indices. Let $\pmb { \theta } = \big ( \theta ^ { ( 1 ) } , \dots , \theta ^ { ( D ) } \big ) \in [ 0 , 1 ] ^ { K D }$ with $\theta ^ { ( d ) } = \left( \theta _ { 1 } ^ { ( d ) } , \ldots , \theta _ { K } ^ { ( d ) } \right) \in \bar { \Delta } ^ { K - 1 }$ , where $\theta _ { k } ^ { ( d ) }$ is the probability assigned to class k for variable d. Then

$$
p _ {I} (\mathbf {x} \mid \boldsymbol {\theta}) = \prod_ {d = 1} ^ {D} \theta_ {x ^ {(d)}} ^ {(d)}.\tag{124}
$$

The input prior is uniform with

$$
\boldsymbol {\theta} _ {0} = \frac {1}{K},\tag{125}
$$

where $\frac { 1 } { K }$ is the length KD vector whose entries are all $\textstyle { \frac { 1 } { K } }$ . We chose a uniform prior—rather than an empirical prior fit to the training data—for the same reasons we chose a standard normal prior for continuous data: it’s mathematically simpler, and the disparity between the true prior and the simple prior can easily be corrected by the network.

## 6.2 Output Distribution $p _ { o } ( \cdot \mid \theta ; t )$

Given data x, network inputs θ, t and corresponding network outputs $\Psi ( \pmb \theta , t ) = \big ( \Psi ^ { ( 1 ) } ( \pmb \theta , t ) , \dots , \Psi ^ { ( D ) } ( \pmb \theta , t ) \big )$ $\in \mathbb { R } ^ { K D }$ , the output distribution for discrete data is as follows:

$$
p _ {O} ^ {(d)} (k \mid \pmb {\theta}; t) = \left(\mathrm{softmax} (\Psi^ {(d)} (\pmb {\theta}, t))\right) _ {k},\tag{126}
$$

$$
p _ {O} (\mathbf {x} \mid \boldsymbol {\theta}; t) = \prod_ {d = 1} ^ {D} p _ {O} ^ {(d)} (x ^ {(d)} \mid \boldsymbol {\theta}; t).\tag{127}
$$

Note that for binary data only the probability $\theta _ { 1 } ^ { ( d ) }$ that $k = 1$ is fed into the network, on the grounds that the probability of $k = 2$ can easily be inferred from $\theta _ { 2 } ^ { ( d ) } = 1 - \theta _ { 1 } ^ { ( d ) }$ . The output distribution for binary data is determined by applying the logistic sigmoid function elementwise to the length D output vector to get the probability for $k = 1$

$$
p _ {O} ^ {(d)} (1 \mid \boldsymbol {\theta}; t) = \sigma (\Psi^ {(d)} (\boldsymbol {\theta}, t))  ,\tag{128}
$$

where

$$
\sigma (x) = \frac {1}{1 - e ^ {- x}},\tag{129}
$$

then inferring the probabilities for $k = 2$ from

$$
p _ {O} ^ {(d)} (2 \mid \boldsymbol {\theta}; t) = 1 - p _ {O} ^ {(d)} (1 \mid \boldsymbol {\theta}; t).\tag{130}
$$

In principle one class could also be removed from the inputs and outputs when $K > 2$ and inferred from the others. However this would require the network to internalise a slightly more sophisticated inference procedure that could potentially slow down learning. We therefore followed deep-learning convention and included a redundant input and output unit for $K > 2$

All probabilities are rescaled to the range $[ - 1 , 1 ]$ by multiplying by two then subtracting one before feeding them into the network.

## 6.3 Sender Distribution $p _ { s } \left( \cdot \mid \mathbf { x } ; \alpha \right)$

Given $\omega \in [ 0 , 1 ]$ , and a vector of D class indices ${ \bf k } = \left( k ^ { ( 1 ) } , \dots , k ^ { ( D ) } \right) \in \{ 1 , K \} ^ { D }$ , let

$$
p (k ^ {(d)} \mid x ^ {(d)}; \omega) \stackrel {\mathrm{def}} {=} \frac {1 - \omega}{K} + \omega \delta_ {k ^ {(d)} x ^ {(d)}},\tag{131}
$$

where $\delta _ { i j }$ is the Kronecker delta function. Clearly $p ( k ^ { ( d ) } \mid x ^ { ( d ) } ; \omega ) \geq 0$ ∀k and $\scriptstyle \sum _ { k = 1 } ^ { K } p ( k ^ { ( d ) }$ $x ^ { ( d ) } ; \omega ) \stackrel { \cdot } { = } 1$ , so the vector

$$
a (x ^ {(d)}, \omega) \stackrel {{\text { def }}} {{=}} \left(p (1 \mid x ^ {(d)}; \omega), \dots , p (K \mid x ^ {(d)}; \omega)\right),\tag{132}
$$

defines a valid distribution over K classes. To simplify notation we will from now on drop the superscripts and refer to $x ^ { ( d ) }$ as $x , p ( k ^ { ( d ) } \mid x ^ { ( d ) } ; \omega )$ as $p ( k \mid x ; \omega )$ and so on, except where necessary to remove ambiguity.

Consider a vector of integer counts $c = ( c _ { 1 } , \ldots , c _ { K } ) \in \{ 1 , m \} ^ { K }$ , corresponding to the number of times each of the K classes is observed among m independent draws from $a ( x , \omega )$ . Then the probability of observing c is given by the following multinomial distribution:

$$
p (c \mid x, \omega) = \operatorname{Multi} (m, a (x, \omega))\tag{133}
$$

$$
= \frac {m !}{c _ {1} ! \ldots c _ {K} !} \prod_ {k = 1} ^ {K} (p (k \mid x; \omega)) ^ {c _ {k}}\tag{134}
$$

$$
= \frac {m !}{c _ {1} ! \ldots c _ {K} !} \prod_ {k = 1} ^ {K} \left(\frac {1 - \omega}{K} + \omega \delta_ {k x}\right) ^ {c _ {k}}.\tag{135}
$$

Now consider the fraction $c _ { k } / m$ of observations of class k in c. Clearly

$$
\lim _ {m \to \infty} \frac {c _ {k}}{m} = p (k \mid x; \omega),\tag{136}
$$

meaning that for any finite $\omega$ it would be possible to deduce from c what the value of x is if m is suficiently large. However as ω shrinks, $p ( k \mid x ; \omega )$ becomes closer to uniform, meaning that a larger m is required to unambigously identify x from c. By defining the accuracy $\alpha \ { \stackrel { \mathrm { d e f } } { = } } \ m \omega ^ { 2 }$ and sending $m  \infty$ (and hence $\omega  0$ for any finite α), $p ( c \mid x , \omega )$ can therefore be used to define a continuous-valued sender distribution that smoothly varies from totally uninformative at $\alpha = 0$ to totally informative as $\alpha \to \infty$ , like the sender distribution for continuous data.

It can be proved from the central limit theorem that for any set of discrete probabilities $p = \{ p _ { 1 } , . . . , p _ { K } \}$ , where $0 < p _ { k } < 1 \forall k$ , that if $c \sim \mathrm { M u l t i } ( m , p )$ then in the limit $m  \infty$ the following result holds [8]:

$$
\frac {c - m p}{\sqrt {m p}} \sim \mathcal {N} (0, I),\tag{137}
$$

where I is the $K \times K$ identity matrix. Therefore

$$
\begin{array}{c} \lim _ {m \to \infty} p (c _ {k} \mid x, \omega) = \mathcal {N} \left(c _ {k} \mid m p (k \mid x; \omega), m p (k \mid x; \omega)\right) \\ = \frac {1}{\sqrt {2 \pi m p (k \mid x ; \omega)}} \exp \left(\frac {- [ c _ {k} - m p (k \mid x , \omega) ] ^ {2}}{2 m p (k \mid x ; \omega)}\right). \end{array}\tag{138}
$$

(139)

Now define

$$
\xi \stackrel {\mathrm{def}} {=} 1 + \frac {\omega K}{1 - \omega}.\tag{140}
$$

And the length K sender sample $y = \left( y _ { 1 } , \dots , y _ { K } \right)$ as

$$
y _ {k} \stackrel {\mathrm{def}} {=} \left(c _ {k} - \frac {m}{K}\right) \ln \xi .\tag{141}
$$

Note that $y ,$ unlike $x ,$ is continuous $( \mathcal { V } = \mathbb { R } ^ { K } , \mathcal { X } = \{ 1 , K \} )$ , and that $\textstyle { \left( c - { \frac { m } { K } } \right) }$ measures the number of times each class is observed, minus the average number of observations per class. Intuitively, y provides information about the relative concentration of the classes among the counts, with (since ln $\xi > 0 )$ positive values for classes observed more frequently than the mean and negative values for those observed less frequently than the mean. As $m \omega ^ { 2 }$ grows the concentration increases around the true class, and hence y become more informative about x.

Rearranging Eq. 141,

$$
c _ {k} = \frac {y _ {k}}{\ln \xi} + \frac {m}{K}\tag{142}
$$

$$
\Longrightarrow \frac {d c _ {k}}{d y _ {k}} = \frac {1}{\ln \xi},\tag{143}
$$

which we can use for the following change of variables:

$$
\begin{array}{l} p (y _ {k} \mid x, \omega) = \left| \frac {d c _ {k}}{d y _ {k}} \right| p (c _ {k} \mid x, \omega) \\ = \frac {1}{\ln \xi \sqrt {2 \pi m p (k \mid x , \omega)}} \exp \left(\frac {- \left[ \frac {y _ {k}}{\ln \xi} + \frac {m}{K} - m p (k \mid x , \omega) \right] ^ {2}}{2 m p (k \mid x , \omega)}\right), \end{array}\tag{144}
$$

(145)

where we have used the fact that $\xi \ge 1$ and hence $\begin{array} { r } { \frac { d c _ { k } } { d y _ { k } } \geq 0 } \end{array}$ . Recall that $\alpha = m \omega ^ { 2 }$ and hence $\begin{array} { r } { m = \frac { \alpha } { \omega ^ { 2 } } } \end{array}$ which can be substituted into the above to yield

$$
p (y _ {k} \mid x, \omega) = \frac {1}{\frac {1}{\omega} \ln \xi} \frac {1}{\sqrt {2 \pi \alpha p (k \mid x , \omega)}} \exp \left(\frac {- \left[ \frac {y _ {k}}{\frac {1}{\omega} \ln \xi} + \frac {\alpha}{\omega} \left(\frac {1}{K} - p (k \mid x , \omega)\right) \right] ^ {2}}{2 \alpha p (k \mid x , \omega)}\right).\tag{146}
$$

Substituting from Eq. 131,

$$
\frac {1}{K} - p (k \mid x, \omega) = \omega \left(\frac {1}{K} - \delta_ {k x},\right),\tag{147}
$$

and hence

$$
p (y _ {k} \mid x, \omega) = \frac {1}{\frac {1}{\omega} \ln \xi} \frac {1}{\sqrt {2 \pi \alpha p (k \mid x , \omega)}} \exp \left(\frac {- \left[ \frac {y _ {k}}{\frac {1}{\omega} \ln \xi} - \alpha \left(\delta_ {k x} - \frac {1}{K}\right) \right] ^ {2}}{2 \alpha p (k \mid x , \omega)}\right).\tag{148}
$$

Applying the identity $\begin{array} { r } { \ln ( 1 + x ) = \sum _ { n = 1 } ^ { \infty } { \frac { ( - 1 ) ^ { n - 1 } } { n } } x ^ { n } } \end{array}$ for $| x | < 1$ to ln $\begin{array} { r } { \xi = \ln \left( 1 + \frac { \omega K } { 1 - \omega } \right) } \end{array}$ it can be seen that

$$
\ln \xi \in \frac {\omega K}{1 - \omega} + O (\omega^ {2}),\tag{149}
$$

and hence

$$
\lim _ {\omega \to 0} \frac {1}{\omega} \ln \xi = K.\tag{150}
$$

Furthermore, it follows directly from Eq. 131 that

$$
\lim _ {\omega \to 0} p (k \mid x, \omega) = \frac {1}{K} \forall k \in \{1, K \}.\tag{151}
$$

Now define

$$
p _ {S} \left(y _ {k} \mid x; \alpha\right) \stackrel {{\text { def }}} {{=}} \lim _ {\omega \rightarrow 0} p (y _ {k} \mid x, \omega).\tag{152}
$$

Plugging Eq. 150 and 151 into Eq. 148,

$$
p _ {S} (y _ {k} \mid x; \alpha) = \frac {1}{K \sqrt {2 \pi \alpha \frac {1}{K}}} \exp \left(\frac {- [ \frac {y _ {k}}{K} - \alpha (\delta_ {k x} - \frac {1}{K}) ] ^ {2}}{2 \alpha \frac {1}{K}}\right)\tag{153}
$$

$$
= \frac {1}{\sqrt {2 \pi \alpha K}} \exp \left(\frac {- [ y _ {k} - \alpha (K \delta_ {k x} - 1) ] ^ {2}}{2 \alpha K}\right)\tag{154}
$$

$$
= \mathcal {N} \left(\alpha \left(K \delta_ {k x} - 1\right), \alpha K\right).\tag{155}
$$

Restoring the superscript,

$$
p _ {S} \left(y ^ {(d)} \mid x ^ {(d)}; \alpha\right) = \mathcal {N} \left(\alpha \left(K \mathbf {e} _ {x ^ {(d)}} - \mathbf {1}\right), \alpha K \mathbf {I}\right),\tag{156}
$$

where 1 is a vector of ones, I is the identity matrix and ${ \bf e } _ { j } \in \mathbb { R } ^ { K }$ is the projection from the class index $j$ to the length K one-hot vector defined by $( { \bf e } _ { j } ) _ { k } = \delta _ { j k }$ , and therefore

$$
p _ {S} \left(\mathbf {y} \mid \mathbf {x}; \alpha\right) = \mathcal {N} \left(\mathbf {y} \mid \alpha \left(K \mathbf {e _ {x}} - \mathbf {1}\right), \alpha K \mathbf {I}\right),\tag{157}
$$

where $\mathbf { e } _ { \mathbf { x } } \overset { \mathrm { d e f } } { = } \left( \mathbf { e } _ { x ^ { ( 1 ) } } , \ldots , \mathbf { e } _ { x ^ { ( D ) } } \right) \in \mathbb { R } ^ { K D }$

## 6.4 Receiver Distribution $p _ { { \scriptscriptstyle R } } ( \cdot \mid \theta ; t , \alpha )$

Substituting Eq. 127 and Eq. 157 into Eq. 4 gives the following receiver distribution for dimension d:

$$
p _ {R} ^ {(d)} (y ^ {(d)} \mid \pmb {\theta}; t, \alpha) = \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \pmb {\theta}; t) \mathcal {N} \left(\alpha \left(K \mathbf {e} _ {k} - \mathbf {1}\right), \alpha K \pmb {I}\right),\tag{158}
$$

$$
p _ {R} (\mathbf {y} \mid \boldsymbol {\theta}; t, \alpha) = \prod_ {d = 1} ^ {D} p _ {R} ^ {(d)} (y ^ {(d)} \mid \boldsymbol {\theta}; t, \alpha).\tag{159}
$$

## 6.5 Bayesian Update Function $h ( \pmb \theta _ { i - 1 } , \mathbf y , \alpha )$

Recall from Section 6.1 that $( \theta _ { i - 1 } ) _ { k } ^ { ( d ) }$ is the probability assigned to $x ^ { ( d ) } = k$ by $p ( x ^ { ( d ) } \mid \theta _ { i - 1 } )$ Dropping the superscript and returning to the count distribution $p ( c \mid x , \omega )$ defined in Eq. 133, the posterior probability that $x = k$ after observing c is

$$
p (k \mid c; \omega) = \frac {p (c \mid k ; \omega) (\theta_ {i - 1}) _ {k}}{\sum_ {k ^ {\prime} = 1} ^ {K} p (c \mid k ^ {\prime} ; \omega) (\theta_ {i - 1}) _ {k ^ {\prime}}}.\tag{160}
$$

Substituting Eq. 135 into Eq. 160 and cancelling terms in the enumerator and denominator,

$$
p (k \mid c; \omega) = \frac {\left[ \frac {1 - \omega}{K} \right] ^ {m - c _ {k}} \left[ \frac {1 - \omega}{K} + \omega \right] ^ {c _ {k}} (\theta_ {i - 1}) _ {k}}{\sum_ {k ^ {\prime} = 1} ^ {K} \left[ \frac {1 - \omega}{K} \right] ^ {m - c _ {k ^ {\prime}}} \left[ \frac {1 - \omega}{K} + \omega \right] ^ {c _ {k ^ {\prime}}} (\theta_ {i - 1}) _ {k ^ {\prime}}}\tag{161}
$$

$$
\left[ \frac {1 - \omega}{K} \right] ^ {m} \left[ 1 + \frac {\omega K}{1 - \omega} \right] ^ {c _ {k}} (\theta_ {i - 1}) _ {k}
$$

$$
\left[ \frac {1 - \omega}{K} \right] ^ {m} \sum_ {k ^ {\prime} = 1} ^ {K} \left[ 1 + \frac {\omega K}{1 - \omega} \right] ^ {c _ {k ^ {\prime}}} (\theta_ {i - 1}) _ {k ^ {\prime}}\tag{162}
$$

$$
= \frac {\left[ 1 + \frac {\omega K}{1 - \omega} \right] ^ {c _ {k}} (\theta_ {i - 1}) _ {k}}{\sum_ {k ^ {\prime} = 1} ^ {K} \left[ 1 + \frac {\omega K}{1 - \omega} \right] ^ {c _ {k ^ {\prime}}} (\theta_ {i - 1}) _ {k ^ {\prime}}}\tag{163}
$$

$$
= \frac {\xi^ {c _ {k}} (\theta_ {i - 1}) _ {k}}{\sum_ {k ^ {\prime} = 1} ^ {K} \xi^ {c _ {k ^ {\prime}}} (\theta_ {i - 1}) _ {k ^ {\prime}}}.\tag{164}
$$

Now define

$$
h (\theta , y) \stackrel {\mathrm{def}} {=} \frac {e ^ {y} \theta}{\sum_ {k = 1} ^ {K} e ^ {y _ {k}} \theta_ {k}}.\tag{165}
$$

Substituting the definition of $y _ { k }$ from Eq. 141 into the definition of $h ( \theta , y )$ from Eq. 165,

$$
(h (\theta_ {i - 1}, y)) _ {k} = \frac {\exp (- \frac {m}{K} \ln \xi) \exp (c _ {k} \ln \xi) (\theta_ {i - 1}) _ {k}}{\exp (- \frac {m}{K} \ln \xi) \sum_ {k ^ {\prime} = 1} ^ {K} \exp (c _ {k ^ {\prime}} \ln \xi) (\theta_ {i - 1}) _ {k ^ {\prime}}}\tag{166}
$$

$$
\exp (\ln \xi^ {c _ {k}}) (\theta_ {i - 1}) _ {k}
$$

$$
\overline {{\sum_ {k ^ {\prime} = 1} ^ {K} \exp (\ln \xi^ {c _ {k ^ {\prime}}}) (\theta_ {i - 1}) _ {k ^ {\prime}}}}\tag{167}
$$

$$
\xi^ {c _ {k}} (\theta_ {i - 1}) _ {k}
$$

$$
- \overline {{\sum_ {k ^ {\prime} = 1} ^ {K} \xi^ {c _ {k ^ {\prime}}} (\theta_ {i - 1}) _ {k ^ {\prime}}}},\tag{168}
$$

(169)

and hence, from Eq. 164,

$$
h (\theta_ {i - 1}, y) _ {k} = p (k \mid c; \omega).\tag{170}
$$

Therefore in the limit $m  \infty$ with $m \omega ^ { 2 } = \alpha$ , the stochastic parameter update from $\theta _ { i - 1 }$ to $\theta _ { i }$ induced by drawing c from multi $( m , a ( x , \omega ) )$ can be sampled by first drawing $y$ from $p _ { s } \left( \cdot \mid x , \alpha \right)$ then setting $\theta _ { i } = h ( \theta _ { i - 1 } , y )$ . Hence the Bayesian update function is

$$
h (\pmb {\theta} _ {i - 1}, \mathbf {y}, \alpha) \stackrel {\mathrm{def}} {=} \frac {e ^ {\mathbf {y}} \pmb {\theta} _ {i - 1}}{\sum_ {k = 1} ^ {K} e ^ {\mathbf {y} _ {k}} (\pmb {\theta} _ {i - 1}) _ {k}},\tag{171}
$$

where the redundant parameter α has been included for consistency with the update function for continuous data.

## 6.6 Bayesian Update Distribution $p _ { { \boldsymbol v } } ( \cdot \mid \pmb { \theta } _ { i - 1 } , \mathbf { x } ; \alpha )$

Substituting Eqs. 157 and 171 into Eq. 6,

$$
p _ {U} (\boldsymbol {\theta} \mid \boldsymbol {\theta} _ {i - 1}, \mathbf {x}; \alpha) = \underset {\mathcal {N} (\mathbf {y} | \alpha (K \mathbf {e} _ {\mathbf {x}} - \mathbf {1}), \alpha K \boldsymbol {I})} {\mathbb {E}} \delta \left(\boldsymbol {\theta} - \frac {e ^ {\mathbf {y}} \boldsymbol {\theta} _ {i - 1}}{\sum_ {k = 1} ^ {K} e ^ {\mathbf {y} _ {k}} (\boldsymbol {\theta} _ {i - 1}) _ {k}}\right).\tag{172}
$$

## 6.7 Additive Accuracies

It follows from the definition of the update distribution that if $y _ { a }$ is drawn from $p _ { S } \left( \cdot \mid x ; \alpha _ { a } \right)$ then $\theta _ { i - 1 } = h ( y _ { a } , \theta _ { i - 2 } )$ is drawn from $p ( \cdot \mid \theta _ { i - 2 } , x ; \alpha _ { a } )$ . Furthermore, if $y _ { b }$ is drawn from $p _ { s } \left( \cdot \mid x ; \alpha _ { b } \right)$ then $\theta _ { i } = h ( y _ { b } , \theta _ { i - 1 } ) = h ( y _ { b } , h ( y _ { a } , \theta _ { i - 2 } ) )$ is drawn from $\mathbb { E } _ { p _ { I ^ { \prime } } ( \theta _ { i - 1 } \mid \theta _ { i - 2 } , x ; \alpha _ { a } ) } p _ { U } ( \theta _ { i } \mid \theta _ { i - 1 } , x ; \alpha _ { b } )$ . Substituting the definition of h from Eqn 165,

$$
h (y _ {b}, h (y _ {a}, \theta_ {i - 2})) = \frac {\exp (y _ {b}) \frac {\exp (y _ {a}) \theta_ {i - 2}}{\sum_ {k ^ {\prime} = 1} ^ {K} \exp ((y _ {a}) _ {k ^ {\prime}}) (\theta_ {i - 2}) _ {k ^ {\prime}}}}{}
$$

$$
h (y _ {b}, h (y _ {a}, \theta_ {i - 2})) = \frac {1}{\sum_ {k = 1} ^ {K} \exp \left((y _ {b}) _ {k}\right) \frac {\exp ((y _ {a}) _ {k}) (\theta_ {i - 2}) _ {k}}{\sum_ {k ^ {\prime} = 1} ^ {K} \exp ((y _ {a}) _ {k ^ {\prime}}) (\theta_ {i - 2}) _ {k ^ {\prime}}}}\tag{173}
$$

$$
\exp (y _ {b}) \exp (y _ {a}) \theta_ {i - 2}
$$

$$
\overline {{{\sum_ {k = 1} ^ {K} \exp ((y _ {b}) _ {k}) \exp ((y _ {a}) _ {k}) (\theta_ {i - 2}) _ {k}}}}\tag{174}
$$

$$
\exp (y _ {a} + y _ {b}) \theta_ {i - 2}
$$

$$
= \overline {{\sum_ {k = 1} ^ {K} \exp \left((y _ {a} + y _ {b}) _ {k}\right) (\theta_ {i - 2}) _ {k}}}\tag{175}
$$

$$
= h (y _ {a} + y _ {b}, \theta_ {i - 2}).\tag{176}
$$

From Eqn. 156

$$
y _ {a} \sim \mathcal {N} (\alpha_ {a} (K \mathbf {e} _ {x} - \mathbf {1}), \alpha_ {a} K I),\tag{177}
$$

$$
y _ {b} \sim \mathcal {N} (\alpha_ {b} (K \mathbf {e} _ {x} - \mathbf {1}), \alpha_ {b} K I)\tag{178}
$$

(179)

and hence, from Identity 61

$$
y _ {a} + y _ {b} \sim \mathcal {N} \left(\left(\alpha_ {a} + \alpha_ {b}\right) \left(K \mathbf {e} _ {\mathbf {x}} - \mathbf {1}\right), \left(\alpha_ {a} + \alpha_ {b}\right) K \mathbf {I}\right).\tag{180}
$$

Therefore, if $y$ is drawn from $p _ { s } \left( \cdot \mid x ; \alpha _ { a } + \alpha _ { b } \right)$ and $\theta _ { i } = h ( y , \theta _ { i - 2 } )$ then $\theta _ { i }$ is drawn from $\mathbb { E } _ { p _ { U } ( \theta _ { i - 1 } | \theta _ { i - 2 } , x ; \alpha _ { a } ) } p _ { U } ( \theta _ { i } \mid \theta _ { i - 1 } , x ; \alpha _ { b } )$ and

$$
\underset {p _ {U} (\boldsymbol {\theta} _ {i - 1} | \boldsymbol {\theta} _ {i - 2}, \mathbf {x}; \alpha_ {a})} {\mathbb {E}} p _ {U} (\boldsymbol {\theta} _ {i} \mid \boldsymbol {\theta} _ {i - 1}, \mathbf {x}; \alpha_ {b}) = p _ {U} (\boldsymbol {\theta} _ {i} \mid \boldsymbol {\theta} _ {i - 2}, \mathbf {x}; \alpha_ {a} + \alpha_ {b}),\tag{181}
$$

as required.

## 6.8 Accuracy Schedule $\beta ( t )$

As with continuous data, the guiding heuristic for $\beta ( t )$ was to decrease the expected entropy of the input distribution linearly with t. In the continuous case, where the entropy is a deterministic function of $\sigma ^ { 2 }$ , applying the heuristic was straightforward; in the discrete case an explicit computation of $\mathbb { E } _ { p _ { F } ( \pmb { \theta } | x ; t ) } H \left[ p _ { I } ( \mathbf { x } | \pmb { \theta } ) \right]$ would be needed. We were unable to derive an analytic expression for this term, but found that

$$
\beta (t) = t ^ {2} \beta (1)\tag{182}
$$

was a reasonable approximation, with $\beta ( 1 )$ determined empirically for each experiment. Therefore

$$
\alpha (t) = \frac {d \beta (t)}{d t} = \beta (1) 2 t.\tag{183}
$$

## 6.9 Bayesian Flow Distribution $p _ { F } ( \cdot \mid { \bf x } ; t )$

Substituting Eq. 172 into Eq. 10,

$$
p _ {F} (\boldsymbol {\theta} \mid \mathbf {x}; t) = \underset {\mathcal {N} (\mathbf {y} | \beta (t) (K \mathbf {e} _ {\mathbf {x}} - \mathbf {1}), \beta (t) K \boldsymbol {I})} {\mathbb {E}} \delta \left(\boldsymbol {\theta} - \frac {e ^ {\mathbf {y}} \boldsymbol {\theta} _ {0}}{\sum_ {k = 1} ^ {K} e ^ {\mathbf {y} _ {k}} (\boldsymbol {\theta} _ {0}) _ {k}}\right).\tag{184}
$$

Since the prior is uniform with $\textstyle \theta _ { 0 } = { \frac { 1 } { K } }$ , this reduces to

$$
p _ {F} (\boldsymbol {\theta} \mid \mathbf {x}; t) = \underset {\mathcal {N} (\mathbf {y} | \beta (t) (K \mathbf {e _ {x}} - \mathbf {1}), \beta (t) K I)} {\mathbb {E}} \delta \left(\boldsymbol {\theta} - \mathrm{softmax} (\mathbf {y})\right),\tag{185}
$$

which can be sampled by drawing y from $\mathcal { N } \left( \beta ( t ) \left( K \mathbf { e _ { x } } - \mathbf { 1 } \right) , \beta ( t ) K I \right)$ then setting $\pmb \theta = \mathrm { s o f t m a x } ( \mathbf y )$

The sender distribution for discrete data can therefore be interpreted as a source of softmax logits for the Bayesian flow distribution; the higher the sender accuracy α is, the larger in expectation the logits corresponding to x will be in ${ \mathbf { y } } ,$ hence the closer $\pmb \theta$ will be to $\mathbf { e _ { x } }$ and the more information the network will gain about x.

## 6.10 Reconstruction Loss $L ^ { r } ( \mathbf { x } )$

The reconstruction loss for discrete data is

$$
L ^ {r} (\mathbf {x}) = - \underset {p _ {F} (\boldsymbol {\theta} | \mathbf {x}, 1)} {\mathbb {E}} \ln p _ {O} (\mathbf {x} \mid \boldsymbol {\theta}; 1).\tag{186}
$$

![](images/d5597acd5f114f7aac5e3677a854bb3729039d6015d6a9c83170a6a09775d038.jpg)  
Figure 9: Accuracy schedule vs. expected entropy for discrete data. The surface plot shows the expectation over the parameter distribution $p ( \theta \mid x ; \beta )$ of the entropy of the categorical input distribution $p ( x \mid \theta )$ for $K = 2 { \mathrm { ~ t o ~ } } 3 0$ and $\sqrt { \beta } = 0 . 0 1$ to 3. The red and cyan lines highlight the entropy curves for 2 and $2 7$ classes, the two values that occur in our experiments. The red and cyan stars show the corresponding values we chose for $\sqrt { \beta ( 1 ) }$

## 6.11 Discrete-time Loss $L ^ { n } ( \mathbf { x } )$

From Eqs. 156 and 158,

$$
\begin{array}{l} D _ {K L} \left(p _ {S} \left(\cdot \mid x ^ {(d)}; \alpha\right) \| p _ {R} ^ {(d)} (\cdot \mid \boldsymbol {\theta}; t, \alpha)\right) \\ = D _ {K L} \left(\mathcal {N} \left(\alpha \left(K \mathbf {e} _ {x ^ {(d)}} - \mathbf {1}\right), \alpha K \mathbf {I}\right) \| \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \boldsymbol {\theta}; t) \mathcal {N} \left(\alpha \left(K \mathbf {e} _ {k} - \mathbf {1}\right), \alpha K \mathbf {I}\right)\right). \end{array}\tag{187}
$$

(188)

Therefore, substituting into Eq. 24,

$$
\begin{array}{l} L ^ {n} (\mathbf {x}) = n \underset {i \sim U \{1, n \}, p (\boldsymbol {\theta} | \mathbf {x}; t _ {i - 1}), \mathcal {N} (\mathbf {y} | \alpha_ {i} (K \mathbf {e} _ {\mathbf {x}} - \mathbf {1}), \alpha_ {i} K \mathbf {I})} {\mathbb {E}} \ln \mathcal {N} \left(\mathbf {y} \mid \alpha_ {i} \left(K \mathbf {e} _ {\mathbf {x}} - \mathbf {1}\right), \alpha_ {i} K \mathbf {I}\right) \\ - \sum_ {d = 1} ^ {D} \ln \left(\sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \boldsymbol {\theta}; t _ {i - 1}) \mathcal {N} \left(y ^ {(d)} \mid \alpha_ {i} \left(K \mathbf {e} _ {k} - \mathbf {1}\right), \alpha_ {i} K \mathbf {I}\right)\right), \end{array}\tag{189}
$$

(190)

![](images/9361d42b6f8f42aba80a1c0f01a15cf7c85ef538cd8ec5e0cceb5fda577b117a.jpg)

![](images/52c594747b6149a5ede4b3aa7ef2fc671a269cf738aa623e41afc6a3a370155f.jpg)

![](images/a393ee20022558ed33942d58814e3390e1be2794809e6d0bb57e38fb0b2e8a67.jpg)

![](images/c4bbfda9abe42d6ada4641696c476f6504b8e413f5395f2051096d4358056d5b.jpg)

![](images/4549cd885b6c8a96ca6d065601da6e2d2cc964791047757042c6421ab0e2854f.jpg)

![](images/1db96ca08ed1c6ef8bc3fdfb100fab9205d3851a20c4e43c791cb5a3c1ad1de9.jpg)

![](images/d2d9a9c2716163e4324223ae9a435da5492f988fee25a6971786dab60f03d38c.jpg)

![](images/b31af0bc49050e476d2735106eeb242751f612e680e9592ded839154ca06a9ae.jpg)

![](images/f839f6e2db0c05c035e795c803cd9005154e5681b771c5c663581763bb422d3d.jpg)  
Figure 10: Bayesian flow for discrete data. For $K = 3 .$ , the input distribution parameters $\pmb { \theta } = ( \theta _ { 1 } , \theta _ { 2 } , \theta _ { 3 } )$ can be visualised as points on the 2-simplex, with the data x corresponding to the bottom left corner. For the accuracy schedule $\beta ( t )$ from Eq. 182, the white line shows a single input parameter trajectory starting from $\theta _ { 0 } = { \overset { \cdot } { \left( { \frac { 1 } { 3 } } , { \frac { 1 } { 3 } } , { \frac { 1 } { 3 } } \right) } }$ and evolving under the Bayesian update distribution $p _ { \boldsymbol { v } } \big ( \pmb { \theta } _ { i } \ \big | \ \pmb { \theta } _ { i - 1 } ; \boldsymbol { x } , \beta \big ( t _ { i } \big ) - \beta \big ( t _ { i - 1 } \big ) \big )$ from Eq. 172, superimposed on log-scale heatmaps of the Bayesian flow distribution $p _ { F } ( \pmb { \theta } \mid x ; t )$ from Eq. 185, plotted at regular intervals from t = 0.02 to 1.

where, from Eq. 182,

$$
\alpha_ {i} = \beta (t _ {i}) - \beta (t _ {i - 1})\tag{191}
$$

$$
= \beta (1) \left(\left(\frac {i}{n}\right) ^ {2} - \left(\frac {i - 1}{n}\right) ^ {2}\right)\tag{192}
$$

$$
= \beta (1) \left(\frac {2 i - 1}{n ^ {2}}\right).\tag{193}
$$

![](images/7bda4a8a8ba2cb3b7223b059d0512597e18160a038849e4360a3a1d5f3626328.jpg)  
Time (t)  
Figure 11: Bayesian flow for binary data. For the input probability $p _ { 1 }$ of class one, the plot shows several parameter trajectories starting from $p _ { 1 } = 0 . 5$ at $t = 0$ and evolving under the Bayesian update distribution to $t = 1$ , superimposed on a log-scale heatmap of the Bayesian flow distribution. $\beta ( 1 ) = 4$ in this plot. Note that both here and in Figure 10 the convergence towards the data appears slower and noisier than the equivalent trajectories for continuous data in Figure 4. This is a fundamental consequence of discreteness: since all points in $\mathcal { X }$ are equidistant the input distributions cannot concentrate on values close to x as the trajectories progress.

## 6.12 Continuous-time Loss $L ^ { \infty } ( \mathbf { x } )$

Let

$$
\mathbf {v} \stackrel {\mathrm{def}} {=} \frac {\mathbf {y}}{\alpha} + 1,\tag{194}
$$

and apply Identity 51 to see that if

$$
y ^ {(d)} \sim p _ {S} \left(\cdot \mid x ^ {(d)}; \alpha\right) = \mathcal {N} \left(\alpha (K \mathbf {e} _ {x ^ {(d)}} - \mathbf {1}), \alpha K \mathbf {I}\right),\tag{195}
$$

then

$$
v ^ {(d)} \sim \mathcal {N} \left(K \mathbf {e} _ {x ^ {(d)}}, \frac {K}{\alpha} \boldsymbol {I}\right),\tag{196}
$$

and similarly if

$$
y ^ {(d)} \sim p _ {R} ^ {(d)} (\cdot | \boldsymbol {\theta}; t, \alpha) = \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k | \boldsymbol {\theta}; t) \mathcal {N} \left(y ^ {(d)} | \alpha (K \mathbf {e} _ {k} - \mathbf {1}), \alpha K \boldsymbol {I}\right),\tag{197}
$$

then

$$
\begin{array}{l} v ^ {(d)} \sim \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \boldsymbol {\theta}; t) \mathcal {N} \left(K \mathbf {e} _ {k}, \frac {K}{\alpha} \boldsymbol {I}\right) \\ = K \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \boldsymbol {\theta}; t) \delta (\cdot - \mathbf {e} _ {k}) * \mathcal {N} \left(\mathbf {0}, \frac {K}{\alpha} \boldsymbol {I}\right). \end{array}\tag{198}
$$

(199)

The Kullback-Leibler divergence is invariant under afine transformations of variables, hence

$$
\begin{array}{l} D _ {K L} \left(p _ {S} \left(\cdot \mid x ^ {(d)}; \alpha\right) \| p _ {R} ^ {(d)} (\cdot \mid \boldsymbol {\theta}; t, \alpha_ {i})\right) \\ = D _ {K L} \left(\mathcal {N} \left(K \mathbf {e} _ {x ^ {(d)}}, \frac {K}{\alpha} \boldsymbol {I}\right) \| \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \boldsymbol {\theta}; t) K \delta (\cdot - \mathbf {e} _ {k}) * \mathcal {N} \left(\mathbf {0}, \frac {K}{\alpha} \boldsymbol {I}\right)\right). \end{array}\tag{200}
$$

(201)

Now set $C = K , g ( x ^ { ( d ) } ) = K \mathbf { e } _ { x ^ { ( d ) } }$ and

$$
P ^ {(d)} (\pmb {\theta}, t) = K \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \pmb {\theta}; t) \delta (\cdot - \mathbf {e} _ {k}),\tag{202}
$$

which has finite variance and the following finite expectation

$$
E [ P ^ {(d)} (\pmb {\theta}, t) ] = K \hat {\mathbf {e}} ^ {(d)} (\pmb {\theta}, t),\tag{203}
$$

where

$$
\hat {\mathbf {e}} ^ {(d)} (\pmb {\theta}, t) \stackrel {\mathrm{def}} {=} \sum_ {k = 1} ^ {K} p _ {O} ^ {(d)} (k \mid \pmb {\theta}; t) \mathbf {e} _ {k}.\tag{204}
$$

The conditions in $\operatorname { E q } .$ . 29 are therefore satisfied and Eqs. 203 and 183 can be substituted into Eq. 41 to yield

$$
L ^ {\infty} (\mathbf {x}) = K \beta (1) \underset {t \sim U (0, 1), p _ {F} (\pmb {\theta} | \mathbf {x}, t)} {\mathbb {E}} t \| \mathbf {e} _ {\mathbf {x}} - \hat {\mathbf {e}} (\pmb {\theta}, t) \| ^ {2},\tag{205}
$$

where

$$
\hat {\mathbf {e}} (\boldsymbol {\theta}, t) \stackrel {{\text { def }}} {{=}} \left(\hat {\mathbf {e}} ^ {(1)} (\boldsymbol {\theta}, t), \dots , \hat {\mathbf {e}} ^ {(D)} (\boldsymbol {\theta}, t)\right).\tag{206}
$$

## 6.13 Pseudocode

Pseudocode for evaluating the discrete-time loss $L ^ { n } ( \mathbf { x } )$ and continuous-time loss $L ^ { \infty } ( \mathbf { x } )$ for discrete data is presented in Algorithms 7 and 8, while sample generation is presented in Algorithm 9.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
function DISCRETE_OUTPUT_DISTRIBUTION( $\theta\in[0,1]^{KD},t\in[0,1]$ )
Input ( $\theta,t$ ) to network, receive  $\Psi(\theta,t)$  as output
for  $d\in\{1,D\}$  do
    if k=2 then
    $p_{O}^{(d)}(1|\theta;t)\leftarrow\sigma\left(\Psi^{(d)}(\theta,t)\right)$ $p_{O}^{(d)}(2|\theta;t)\leftarrow1-p_{O}^{(d)}(1|\theta;t)$ 
    else
    $p_{O}^{(d)}(\cdot|\theta;t)\leftarrow\text{softmax}(\Psi^{(d)}(\theta,t))$ 
    end if
    end for
    Return  $p_{O}(\cdot|\theta;t)$ 
end function
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 7 Discrete-Time Loss $L^n(\mathbf{x})$ for Discrete Data

Require: $\beta(1) \in \mathbb{R}^+$, number of steps $n \in \mathbb{N}$, number of classes $K \in \mathbb{N}$

Input: discrete data $\mathbf{x} \in \{1, K\}^D$ $i \sim U\{1, n\}$ $t \leftarrow (i - 1)/n$ $\beta \leftarrow \beta(1)t^2$ $\mathbf{y}' \sim \mathcal{N}\left(\beta\left(K\mathbf{e}_{\mathbf{x}} - \mathbf{1}\right), \beta K\mathbf{I}\right)$ $\boldsymbol{\theta} \leftarrow \text{softmax}(\mathbf{y}')$ $p_O(\cdot | \boldsymbol{\theta}; t) \leftarrow \text{DISCRETE\_OUTPUT\_DISTRIBUTION}(\boldsymbol{\theta}, t)$ $\alpha \leftarrow \beta(1)\left(\frac{2i-1}{n^2}\right)$ $\mathbf{y} \sim \mathcal{N}\left(\alpha\left(K\mathbf{e}_{\mathbf{x}} - \mathbf{1}\right), \alpha K\mathbf{I}\right)$ $L^n(\mathbf{x}) \leftarrow n\left[\ln\mathcal{N}\left(\mathbf{y} | \alpha\left(K\mathbf{e}_{\mathbf{x}} - \mathbf{1}\right), \alpha K\mathbf{I}\right) - \sum_d \ln\left(\sum_k p_O^{(d)}(k | \boldsymbol{\theta}; t)\mathcal{N}\left(y^{(d)} | \alpha\left(K\mathbf{e}_k - \mathbf{1}\right), \alpha K\mathbf{I}\right)\right)\right]$
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 8 Continuous-Time Loss $L^{\infty}(\mathbf{x})$ for Discrete Data   
Require: $\beta (1)\in \mathbb{R}^{+}$ , number of classes $K\in \mathbb{N}$   
Input: discrete data $\mathbf{x}\in \{1,K\} ^D$ $t\sim U(0,1)$ $\beta \leftarrow \beta (1)t^2$ $\mathbf{y}\sim \mathcal{N}(\beta (Ke_{\mathbf{x}} - 1),\beta KI)$ $\pmb {\theta}\gets$ softmax(y)   
$p_{O}(\cdot | \pmb {\theta};t)\gets$ DISCRETE_OUTPUT_DISTRIBUTION $(\pmb {\theta},t)$ $\hat{\mathbf{e}} (\pmb {\theta},t)\gets (\sum_k p_O^{(1)}(k|\pmb {\theta};t)\mathbf{e}_k,\dots ,\sum_k p_O^{(D)}(k|\pmb {\theta};t)\mathbf{e}_k)$ $L^{\infty}(\mathbf{x})\gets K\beta (1)t\| \mathbf{e}_{\mathbf{x}} - \hat{\mathbf{e}} (\pmb {\theta},t)\|^2$
</div>

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 9 Sample Generation for Discrete Data

Require: $\beta(1) \in \mathbb{R}^{+}$, number of steps $n \in \mathbb{N}$, number of classes $K \in \mathbb{N}$ $\theta \leftarrow \left(\frac{1}{K}\right)$

for $i = 1$ to $n$ do

$t \leftarrow \frac{i-1}{n}$ $\mathbf{k} \sim \text{DISCRETE\_OUTPUT\_DISTRIBUTION}(\boldsymbol{\theta}, t)$ $\alpha \leftarrow \beta(1) \left(\frac{2i-1}{n^{2}}\right)$ $\mathbf{y} \sim \mathcal{N}(\alpha (Ke_{k}-1), \alpha KI)$ $\boldsymbol{\theta}' \leftarrow e^{\mathbf{y}}\boldsymbol{\theta}$ $\boldsymbol{\theta} \leftarrow \frac{\boldsymbol{\theta}'}{\sum_{k} \boldsymbol{\theta}_{k}'}$

end for

$\mathbf{k} \sim \text{DISCRETE\_OUTPUT\_DISTRIBUTION}(\boldsymbol{\theta}, 1)$

Return k
</div>

<table><tr><td>Model</td><td>Dynamically Binarized MNIST</td><td>CIFAR-10</td></tr><tr><td>Improved DDPM [29]</td><td></td><td>2.94</td></tr><tr><td>NVAE [50]</td><td>78.01</td><td>2.91</td></tr><tr><td> $PixelVAE++^{\dagger}$  [36]</td><td>78.00</td><td>2.90</td></tr><tr><td>Locally Masked  $PixelCNN^{\dagger}$  [16]</td><td>77.58</td><td>2.89</td></tr><tr><td> $Image\ Transformer^{\dagger}$  [31]</td><td></td><td>2.89</td></tr><tr><td>DDPM++ [17]</td><td></td><td>2.88</td></tr><tr><td>LSGM [51]</td><td></td><td>2.87</td></tr><tr><td>VDVAE [3]</td><td></td><td>2.87</td></tr><tr><td>Sparse  $Transformer^{\dagger}$  [4]</td><td></td><td>2.80</td></tr><tr><td>Reflected Diffusion [24]</td><td></td><td>2.68</td></tr><tr><td>VDM [18]</td><td></td><td>2.65</td></tr><tr><td>ARDM-Upscale 4 [14]</td><td></td><td>2.64</td></tr><tr><td>BFN</td><td>77.87</td><td>2.66</td></tr><tr><td>CR-NVAE* [41]</td><td>76.93</td><td>2.51</td></tr><tr><td>VDM* [18]</td><td></td><td>2.49</td></tr></table>

Table 1: Comparison of dynamically binarized MNIST and CIFAR-10 results with other methods. The best published results for both datasets (\*) use data augmentation for regularization. Results for models marked with (<sup>†</sup>) are exact values; all other results are upper bounds.

<table><tr><td>n-steps</td><td>10</td><td>25</td><td>50</td><td>100</td><td>784</td><td>1000</td><td>∞</td></tr><tr><td>NPI</td><td>95.21</td><td>84.40</td><td>81.06</td><td>79.46</td><td>78.02</td><td>78.07</td><td>77.87</td></tr></table>

Table 2: Dynamically binarized MNIST results. NPI is nats per image averaged over 2,000 passes through the test set with $L ^ { n } ( \mathbf { x } )$ or $L ^ { \infty } ( \mathbf { x } )$ sampled once per test image per pass. The reconstruction loss $L ^ { r } ( \mathbf { x } )$ (included in NPI) was 0.46. 784 is the total number of pixels per image, hence the number of steps required to generate an image with an autoregressive model.

## 7 Experiments

We evaluated Bayesian Flow Networks (BFNs) on the following generative benchmarks: CIFAR-10 (32×32 8-bit color images), dynamically binarized MNIST (28×28 binarized images of handwritten digits) and text8 (length 256 character sequences with a size 27 alphabet). The continuous (Sec. 4) and discretised (Sec. 5) versions of the system were compared on CIFAR-10, while the discrete version (Sec. 6) was applied to the other datasets. In all cases, the network was trained using the continuous-time loss $L ^ { \infty } ( \mathbf { x } )$ , with the discrete-time loss $L ^ { n } ( \mathbf { x } )$ evaluated for testing only, with various values of n. Standard network architectures and training algorithms were used throughout to allow for direct comparison with existing methods. Because the focus of this paper is on probabilistic modelling rather than image generation, FID scores were not calculated. However, examples of generated data are provided for all experiments.

![](images/bfce90c3cad2e5ca4d89f40ae1ed180fbcaf188e87a5254002b11bf35b6c46ec.jpg)  
(a) Test Data

![](images/4124fbc9a02faf9a6cbe5538ce2502d785aa9363562ba687e66cdbfaa10a789f.jpg)  
(b) Generated Data  
Figure 12: MNIST real and generated data. Samples generated with 100 steps.

## 7.1 Dynamically Binarized MNIST

Data. The binarized MNIST benchmark data was originally created from the MNIST dataset of handwritten images [21] by treating the grayscale pixel intensities as Bernoulli probabilities and sampling a particular binarization [37] which is held fixed during training. In recent years, a variant of the same benchmark has become more popular, with a new binarization sampled from the probabilities for every training batch. The two are not comparable, as the latter, which we refer to as dynamically binarized MNIST, efectively has a larger training set and hence gives better test set performance. All our experiments and the results referenced from the literature use dynamically binarized MNIST.

Setup. The network architecture was based on a U-Net introduced for difusion models [29]. Starting from the hyperparameters used for the CIFAR-10 dataset (see Appendix A in the above reference), we made the following modifications: the number of resblocks was reduced from three to two and the layer widths were reduced from [C, 2C, 2C, 2C] to [C, 2C, 2C] with C = 128. Finally, the input and output of the standard network were concatenated and projected back to the output size. 600 randomly selected training images (1% of the training set) were used as a validation set. The optimiser was AdamW [23] with learning rate 0.0001, weight decay 0.01 and $( \beta _ { 1 } , \beta _ { 2 } ) = ( 0 . 9 , 0 . 9 8 )$ ). Dropout was used with probability 0.5, the training batch size was 512, and β(1) was set to 3 (see Sec. 6.8). The network was trained for 150 000 weight updates until early stopping. An exponential moving average of model parameters with a decay rate of 0.9999 was used for evaluation and sample generation. The total number of learnable parameters was approximately 25M.

Results. As can be seen from Table 1, BFN is close to state-of-the-art for this task with no data augmentation. Table 2 shows the expected inverse relationship between loss and number of steps. Direct optimisation of the n-step loss would likely lead to reduced loss for low values of n; however we leave that for future work. One issue is that the reconstruction loss was relatively high at 0.46 nats per image. The obvious way to decrease this would be to increase $\beta ( 1 )$ , but we found that doing so led to slower learning and worse performance. Along with the loss curves in Figure 14, this suggests that the accuracy schedule is suboptimal for binary data.

![](images/967cd1dde8e4c75f058b4aeaf987a9a6cfc715bc0d313a8261769fddd3c3bbca.jpg)  
(a) Input Distribution

![](images/0d31a7e72cc72ef0074d463a50c1980a3d89b70a2334513dc5cf49950933f30b.jpg)  
(b) Output Distribution

Figure 13: MNIST Input and output distributions. For two test set images the figure shows the white pixel probability at 20 steps evenly spaced between t = 0 and $t = 1 / 3$ . Note how the input probabilities are initially uniform whereas the output distribution initially predicts a superposition of multiple digits, closely matching the per-pixel marginal prior over the training set: this supports our belief that the network learns to correct for the uniform prior in the input distribution. Also note that the output distribution is much less noisy than the input distribution, and that it changes more dramatically as new information is received $( \mathrm { e . g . }$ the network appears to switch from predicting a 6 to a 2 to a 7 for the first image). This highlights the network’s use of context to resolve ambiguity and noise in the input distribution.  
![](images/141927190bb22f4b8ab8d8291f5ede02afac1ab4ede7f4b7719f04b727231e47.jpg)

![](images/402b61cac478d2859ec4af90983fa887fa53123009d92f83bb479dad477b359a.jpg)  
Figure 14: MNIST losses against time. The left plot shows the mean over the test set of the cts. time loss $L ^ { \infty } ( \mathbf { x } )$ used for training for transmission time t between 0 and 1. The right plot shows the average cumulative value of $L ^ { \infty } ( \mathbf { x } )$ up to t, along with the reconstruction loss $L ^ { r } ( \mathbf { x } )$ evaluated at t and the sum of these two losses, which would be the total loss if the transmission process halted at t. Note the unevenness of $L ^ { \infty } ( \mathbf { x } )$ against t: we speculate that rescaling $\beta ( t )$ to make the loss curve more uniform could improve performance.

<table><tr><td>n-steps</td><td>Cts. (256 bins)</td><td>Discd. (256 bins)</td><td>Cts. (16 bins)</td><td>Discd. (16 bins)</td></tr><tr><td>10</td><td>6.18</td><td>3.91</td><td>1.42</td><td>1.16</td></tr><tr><td>25</td><td>3.65</td><td>3.16</td><td>1.11</td><td>1.02</td></tr><tr><td>50</td><td>3.10</td><td>2.93</td><td>1.03</td><td>0.98</td></tr><tr><td>100</td><td>2.86</td><td>2.81</td><td>0.99</td><td>0.96</td></tr><tr><td>250</td><td>2.73</td><td>2.73</td><td>0.97</td><td>0.94</td></tr><tr><td>500</td><td>2.69</td><td>2.71</td><td>0.96</td><td>0.94</td></tr><tr><td>1000</td><td>2.67</td><td>2.70</td><td>0.96</td><td>0.94</td></tr><tr><td>∞</td><td>2.66</td><td>2.68</td><td>0.96</td><td>0.94</td></tr><tr><td> $L^r(x)$ </td><td>0.001</td><td>0.003</td><td>0.073</td><td>0.070</td></tr><tr><td>Updates</td><td>5M</td><td>5M</td><td>250K</td><td>1M</td></tr></table>

Table 3: CIFAR-10 results. All losses are bits per dimension (BPD) averaged over 100 passes through the test set with $L ^ { n } ( \mathbf { x } )$ or $L ^ { \infty } ( \mathbf { x } )$ sampled once per test image per pass. The reconstruction losses $L ^ { r } ( \mathbf { x } )$ (included in BPD) and the number of training updates for each network are shown below.

## 7.2 CIFAR-10

Data. Two sets of generative modelling experiments were conducted on the CIFAR-10 database [20], one at the standard bit-depth of 8, corresponding to 256 discretised bins per colour channel, and one at a reduced bit-depth of 4, corresponding to 16 bins per channel. In both cases the bins evenly partitioned the interval [−1, 1] and the data was pre-processed by assigning each channel intensity to the nearest bin centre, as described in Section 5. The purpose of comparing 16 and 256 bin discretisation was twofold: (1) to test the hypothesis that the advantage of training with the discretised loss from Section 5 rather than the continuous loss from Section 4 would be greater when the number of bins was lower, and (2) to test whether modelling the data at lower precision would lead to improved perceptual quality. No data augmentation, such as horizontal flips or random crops, was used on the training set.

Setup. The network architecture was essentially the same as that used for Variational Difusion Models (VDMs [18]), including the Fourier feature inputs. The only modification was an extra input-output connection similar to the network for MNIST. In total there were approximately 31M learnable parameters. The following hyperparameters were used for all CIFAR-10 experiments: a validation set of 500 randomly selected training images (1% of the training set), the AdamW [23] optmizer with weight decay 0.01, learning rate 0.0002 and $( \beta _ { 1 } , \beta _ { 2 } ) = ( 0 . 9 , 0 . 9 9 )$ , dropout with probability 0.1, training batch size of 128, $t _ { m i n } = 1 \mathrm { e } { - } 6 , \left[ x _ { m i n } , x _ { m a x } \right] = [ - 1 , 1 ]$ , and an exponential moving average of model parameters with a decay rate of 0.9999 for evaluation and sample generation. For the 256 bin experiments $\sigma _ { 1 } = 0 . 0 0 1$ , while for the 16 bin experiments $\sigma _ { 1 } = \sqrt { 0 . 0 0 1 }$ . For the networks trained with continuous loss, the reconstruction loss was measured using the discretised version of $L ^ { r } ( \mathbf { x } )$ from Section 5.3 rather than the continuous version from Section 4.10, using a discretised Gaussian with mean equal to ${ \hat { x } } ( \pmb { \theta } , 1 )$ and std. deviation chosen empirically to be $\sigma _ { 1 }$ for 256 bins and $0 . 7 \sigma _ { 1 }$ for 16 bins. This ensured the results were comparable between continuous and discretised training, and consistent with the literature.

![](images/bf9addb2c8d18be80378f3346c70e7d6c78a4e79f9fcd88fbfbb02a33db008f0.jpg)  
(a) Test Data (256 bins)

![](images/e2e18b0ebfa4a370261b113d0eb285563abee85fa83c935d53a1b6ac78f720f1.jpg)  
(b) Generated Data (256 bins)

![](images/87825aad625b25f2564a446598349865e650436a0567c34ddc06406b58c8314f.jpg)  
(c) Test Data (16 bins)

![](images/8eae7e3b8875f2965b7d0f4be3fe16fb652bc538bc02931d2e1df1b7bc72973f.jpg)  
(d) Generated Data (16 bins)  
Figure 15: CIFAR-10 real and generated data. Samples generated with 4,000 steps, using networks trained with discretised loss. The same random seed was used for both sets of samples. Note the improved image quality of the 16 bin samples compared to the 256 bin samples.

Results. Table 1 shows that the best performing BFN gives 2.66 BPD for the 256 bin data, which is close to the state-of-the-art at 2.64 BPD. The most obvious performance benchmark (given the shared network architecture and similarity in loss function) is the VDM result at 2.65 BPD [18]. However this took 10M weight updates to achieve, and due to time constraints we were only able to train BFNs for 5M updates. Validation performance was still improving after 5M updates, and it remains unclear how much performance would improve with 10M updates.

![](images/012afb4206e779dea107fd80c252b522f30c055a63c06ec6cef29086165a6aea.jpg)  
(a) Input Mean

![](images/b81fcf41665891986158fbc659e21de7ec6ad76f691f470253bbcc988c881d66.jpg)  
(b) Output Mean

Figure 16: CIFAR-10 Input and output distributions. For two test set images the figure shows the means of the input and output distributions at steps evenly spaced between t = 0 and $t = 0 . 2 5$  
![](images/88a08488ef9b5a0ea3c7b038aa0905b7bdd100d29a2517dbcdfa73d5d4b90695.jpg)

![](images/dfe3a8fb5c12d11af7640d145d378b1a1139cad3dd40660ffcf12054fb92e450.jpg)  
Figure 17: CIFAR-10 losses against time. The plot was made using the network trained with discretised loss on 256 bins. Note the high loss at the very start of the process, which we did not observe with discrete data.

Table 3 shows that discretised loss gave better performance than continuous loss for 16 bins, as well as much faster training time (250K updates vs. 1M). This supports the hypothesis that training with discretised loss is most beneficial when the number of bins is relatively low. Furthermore, for both 16 and 256 bins, discretised training gave much better results when the number of steps n was low (e.g. 10 or 25). However continuous loss gave better performance than discretised loss on 256 bins (2.66 BPC vs 2.68); more investigation would be needed to understand why.

Figure 15 shows that discretised training with 16 bins gives better sample quality than training with 256 bins. This is presumably because the loss function of the former is restricted to the first four bits of the data in which — as can be seen by comparing the test data at 16 and 256 bins — most of the perceptually relevant information is contained. An interesting direction for future work would be to train one BFN to model the lower bits of an image, and a second BFN to conditionally upscale to higher bits, as has previously been explored for autoregressive models [14, 27].

<table><tr><td></td><td>Model</td><td>BPC</td></tr><tr><td rowspan="3">Flow-based models</td><td>IAF/SCF†[55]</td><td>1.88</td></tr><tr><td>Argmax Coupling Flow†[15]</td><td>1.80</td></tr><tr><td>Discrete Flow†[49]</td><td>1.23</td></tr><tr><td rowspan="2">Order-agnostic Models</td><td>OA-ARDM [14]</td><td>1.43 ± 0.001</td></tr><tr><td>MAC [40]</td><td>1.40</td></tr><tr><td rowspan="4">Diffusion models</td><td>Multinomial Diffusion [15]</td><td>1.72</td></tr><tr><td>D3PM uniform [1]</td><td>1.61 ± 0.02</td></tr><tr><td>D3PM NN [1]</td><td>1.59 ± 0.03</td></tr><tr><td>D3PM mask [1]</td><td>1.45 ± 0.02</td></tr><tr><td></td><td>BFN</td><td>1.41</td></tr><tr><td>Autoregressive baseline</td><td>Transformer†[1]</td><td>1.23</td></tr><tr><td>Best result*</td><td>Adaptive Span Transformer†[46]</td><td>1.07</td></tr></table>

Table 4: Comparison of text8 results with other methods. The best published model on this dataset (\*) was trained on sequences of length 512. Rest of the above models were trained on sequences of length 256. Results for models marked with (<sup>†</sup>) are exact values; all other results are upper bounds.

<table><tr><td>n-steps</td><td>10</td><td>25</td><td>50</td><td>100</td><td>256</td><td>1000</td><td>∞</td></tr><tr><td>BPC</td><td>1.70</td><td>1.52</td><td>1.47</td><td>1.43</td><td>1.42</td><td>1.41</td><td>1.41</td></tr></table>

Table 5: text8 results. BPC is bits per character averaged over 1M randomly cropped sequences from the test set with $L ^ { n } ( \mathbf { x } )$ or $L ^ { \infty } ( \mathbf { x } )$ sampled once per crop. The reconstruction loss $L ^ { r } ( \mathbf { x } )$ (included in BPC) was 0.006.

## 7.3 text8

Data. The text8 dataset [26] was derived from a subset of the enwik9 Wikipedia dataset by removing punctuation and restricting the text to lowercase Latin letters and spaces, giving an alphabet of size 27. For clarity, we represent the space character with an underscore in figures.

Setup. The network architecture was a Transformer similar to the small model $( d _ { \mathrm { m o d e l } } = 7 6 8 )$ used by Radford et al. [32] except that it uses the GELU activation function [11] and the depth was increased to 24 layers. The input and output of the Transformer were concatenated and then projected back to the output size to produce the final output. The standard training/validation/test split of 90M/5M/5M consecutive characters was used, and the network was trained with a batch size of 3328 sequences of length 256, randomly cropped from the training set, for 1.2 M weight updates using the AdamW optimizer[23]. The learning rate was set to $1 0 ^ { - 4 }$ , weight decay to 0.1 and $( \beta _ { 1 } , \beta _ { 2 } )$ to (0.9, 0.98). An exponential moving average of model parameters with a decay rate of 0.9999 was used for evaluation and sample generation. Dropout was not used, but overfitting was observed towards the end of training indicating that regularization may further improve results. $\beta ( 1 )$ was 0.75. The total number of learnable parameters was approximately 170M. Note that the batch size and number of layers were larger than prior results from difusion models. The first choice increases model capacity while the second tends to make overfitting more likely. These choices were made to maximize the utilization of available resources while achieving results in reasonable time.

![](images/f73e32a4c0af7f7d80e4c043adc6272c2f30fe0858dc89190d23165e53e82cca.jpg)  
Figure 18: text8 real and generated data. Samples generated with 1000 steps.

Results. Table 4 shows that BFN yielded a 1.41 BPC on the text8 test set, which is better than all discrete difusion models we found in the literature, and close to the best order-agnostic model, MAC at 1.40 BPC. We note however that both a standard autoregressive baseline and a discrete flow model perform substantially better at 1.23 BPC. Table 5 shows that performance is reasonably robust to decreased n, with only 100 steps required to reach 1.43 BPC. This result could probably be improved by training with the discrete-time loss.

## 8 Conclusion

This paper introduced Bayesian Flow Networks, a new class of generative model that combines Bayesian inference with neural networks in an iterative modelling process. Discrete and continuoustime loss functions were derived along with sampling procedures, and the model was succesfully applied to continuous, discretised and discrete data. We hope this work will inspire fresh perspectives and new directions for generative modelling research.

## Ackowledgements

We would like to thank Vojtech Micka for his invaluable engineering and infrastructure support.

![](images/8150b9b390156f446e7ab92cd67fbf745f4e59421dd9df90637daf78cb47e7c4.jpg)  
(a) Input Distribution

![](images/15853bf053ebe117cda336e7cf88698b633ff744651af2f074cf1010f84fdac5.jpg)  
(b) Output Distribution  
Figure 19: text8 Input and Output Distributions. The heatmaps show the character probability distributions across part of a test sequence at various times during the flow process. Whereas the expected entropy for each letter decreases independently in the input distribution, the entropy of the output distribution tends to chunk into words and phrases — e.g. the date “one five six one” is confidently predicted early in the process.

## References

[1] Jacob Austin, Daniel D. Johnson, Jonathan Ho, Daniel Tarlow, and Rianne van den Berg. Structured Denoising Difusion Models in Discrete State-Spaces. arXiv preprint arXiv:2107.03006, July 2021.

[2] Ting Chen, Ruixiang Zhang, and Geofrey Hinton. Analog bits: Generating discrete data using difusion models with self-conditioning. arXiv preprint arXiv:2208.04202, 2022.

[3] Rewon Child. Very deep vaes generalize autoregressive models and can outperform them on images. arXiv preprint arXiv:2011.10650, 2020.

![](images/81d0f20920037cdf184a4aea257aafffe9b349403740512051e2cb68e6e09cd8.jpg)  
(a) Input Distribution

![](images/4d438c9c626092a80f0a9acad1b949cc02eed326c73d9252b98dc102b2b0afb8.jpg)  
(b) Output Distribution  
Figure 20: text8 Input and Output Distributions. An alternative visualisation with the character sizes scaled in proportion to their probability.

[4] Rewon Child, Scott Gray, Alec Radford, and Ilya Sutskever. Generating long sequences with sparse transformers. arXiv preprint arXiv:1904.10509, 2019.

[5] Prafulla Dhariwal and Alexander Nichol. Difusion models beat gans on image synthesis. Advances in neural information processing systems, 34:8780–8794, 2021.

[6] Sander Dieleman, Laurent Sartran, Arman Roshannai, Nikolay Savinov, Yaroslav Ganin, Pierre H Richemond, Arnaud Doucet, Robin Strudel, Chris Dyer, Conor Durkan, et al. Continuous difusion for categorical data. arXiv preprint arXiv:2211.15089, 2022.

[7] Jarek Duda. Asymmetric numeral systems. arXiv preprint arXiv:0902.0271, 2009.

[8] H.O. Georgii. Stochastics: Introduction to Probability and Statistics. De Gruyter textbook. Walter De Gruyter, 2008. ISBN 9783110191455. URL https://books.google.co.uk/books ?id=ttJ5xpQX2MgC.

[9] Alex Graves. Generating sequences with recurrent neural networks. arXiv preprint arXiv:1308.0850, 2013.

[10] Xiaochuang Han, Sachin Kumar, and Yulia Tsvetkov. SSD-LM: Semi-autoregressive simplexbased difusion language model for text generation and modular control. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 11575–11596. Association for Computational Linguistics, jul 2023.

[11] Dan Hendrycks and Kevin Gimpel. Gaussian error linear units (gelus). arXiv preprint arXiv:1606.08415, 2016.

[12] Geofrey E Hinton and Drew Van Camp. Keeping the neural networks simple by minimizing the description length of the weights. In Proceedings of the sixth annual conference on Computational learning theory, pages 5–13, 1993.

[13] Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising difusion probabilistic models. Advances in neural information processing systems, 33:6840–6851, 2020.

[14] Emiel Hoogeboom, Alexey A Gritsenko, Jasmijn Bastings, Ben Poole, Rianne van den Berg, and Tim Salimans. Autoregressive difusion models. arXiv preprint arXiv:2110.02037, 2021.

[15] Emiel Hoogeboom, Didrik Nielsen, Priyank Jaini, Patrick Forr´e, and Max Welling. Argmax Flows and Multinomial Difusion: Learning Categorical Distributions. In Advances in Neural Information Processing Systems, volume 34, pages 12454–12465. Curran Associates, Inc., 2021.

[16] Ajay Jain, Pieter Abbeel, and Deepak Pathak. Locally masked convolution for autoregressive models. In Conference on Uncertainty in Artificial Intelligence, pages 1358–1367. PMLR, 2020.

[17] Dongjun Kim, Seungjae Shin, Kyungwoo Song, Wanmo Kang, and Il-Chul Moon. Soft truncation: A universal training technique of score-based difusion model for high precision score estimation. arXiv preprint arXiv:2106.05527, 2021.

[18] Diederik Kingma, Tim Salimans, Ben Poole, and Jonathan Ho. Variational difusion models. Advances in neural information processing systems, 34:21696–21707, 2021.

[19] Diederik P Kingma and Max Welling. Auto-encoding variational bayes. arXiv preprint arXiv:1312.6114, 2013.

[20] Alex Krizhevsky. Learning multiple layers of features from tiny images. Technical report, University of Toronto, 2009.

[21] Yann LeCun and Corinna Cortes. MNIST handwritten digit database, 2010. URL http: //yann.lecun.com/exdb/mnist/.

[22] Xiang Lisa Li, John Thickstun, Ishaan Gulrajani, Percy Liang, and Tatsunori B. Hashimoto. Difusion-lm improves controllable text generation. arXiv preprint arXiv:2205.14217, 2022.

[23] Ilya Loshchilov and Frank Hutter. Decoupled weight decay regularization. arXiv preprint arXiv:1711.05101, 2017.

[24] Aaron Lou and Stefano Ermon. Reflected difusion models. arXiv preprint arXiv:2304.04740, 2023.

[25] Rabeeh Karimi Mahabadi, Jaesung Tae, Hamish Ivison, James Henderson, Iz Beltagy, Matthew E. Peters, and Arman Cohan. Tess: Text-to-text self-conditioned simplex difusion. arXiv preprint arXiv:2305.08379, 2023.

[26] Matt Mahoney. Large text compression benchmark., 2009. URL http://mattmahoney.net/ dc/textdata.html.

[27] Jacob Menick and Nal Kalchbrenner. Generating high fidelity images with subscale pixel networks and multidimensional upscaling. arXiv preprint arXiv:1812.01608, 2018.

[28] Kevin Murphy. Conjugate bayesian analysis of the gaussian distribution. Technical report, University of British Columbia, 2007.

[29] Alexander Quinn Nichol and Prafulla Dhariwal. Improved denoising difusion probabilistic models. In International Conference on Machine Learning, pages 8162–8171. PMLR, 2021.

[30] OpenAI. Gpt-4 technical report. arXiv preprint arXiv:2303.08774, 2023.

[31] Niki Parmar, Ashish Vaswani, Jakob Uszkoreit, Lukasz Kaiser, Noam Shazeer, Alexander Ku, and Dustin Tran. Image transformer. In International conference on machine learning, pages 4055–4064. PMLR, 2018.

[32] Alec Radford, Jefrey Wu, Rewon Child, David Luan, Dario Amodei, Ilya Sutskever, et al. Language models are unsupervised multitask learners. Technical report, OpenAI, 2019.

[33] Danilo Rezende and Shakir Mohamed. Variational inference with normalizing flows. In International conference on machine learning, pages 1530–1538. PMLR, 2015.

[34] Pierre H. Richemond, Sander Dieleman, and Arnaud Doucet. Categorical SDEs with simplex difusion. arXiv preprint arXiv:2210.14784, 2022.

[35] Robin Rombach, Andreas Blattmann, Dominik Lorenz, Patrick Esser, and Bj¨orn Ommer. High-resolution image synthesis with latent difusion models. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 10684–10695, 2022.

[36] Hossein Sadeghi, Evgeny Andriyash, Walter Vinci, Lorenzo Bufoni, and Mohammad H Amin. Pixelvae++: Improved pixelvae with discrete prior. arXiv preprint arXiv:1908.09948, 2019.

[37] Ruslan Salakhutdinov and Iain Murray. On the quantitative analysis of deep belief networks. In Proceedings of the 25th international conference on Machine learning, pages 872–879. ACM, 2008.

[38] Tim Salimans and Jonathan Ho. Progressive distillation for fast sampling of difusion models. arXiv preprint arXiv:2202.00512, 2022.

[39] Tim Salimans, Andrej Karpathy, Xi Chen, and Diederik P Kingma. Pixelcnn++: Improving the PixelCNN with discretized logistic mixture likelihood and other modifications. arXiv preprint arXiv:1701.05517, 2017.

[40] Andy Shih, Dorsa Sadigh, and Stefano Ermon. Training and inference on any-order autoregressive models the right way. Advances in Neural Information Processing Systems, 35:2762–2775, 2022.

[41] Samarth Sinha and Adji Bousso Dieng. Consistency regularization for variational auto-encoders. Advances in Neural Information Processing Systems, 34:12943–12954, 2021.

[42] Jascha Sohl-Dickstein, Eric Weiss, Niru Maheswaranathan, and Surya Ganguli. Deep unsupervised learning using nonequilibrium thermodynamics. In International conference on machine learning, pages 2256–2265. PMLR, 2015.

[43] Yang Song, Jascha Sohl-Dickstein, Diederik P Kingma, Abhishek Kumar, Stefano Ermon, and Ben Poole. Score-based generative modeling through stochastic diferential equations. arXiv preprint arXiv:2011.13456, 2020.

[44] Yang Song, Prafulla Dhariwal, Mark Chen, and Ilya Sutskever. Consistency models. arXiv preprint arXiv:2303.01469, 2023.

[45] Robin Strudel, Corentin Tallec, Florent Altch´e, Yilun Du, Yaroslav Ganin, Arthur Mensch, Will Grathwohl, Nikolay Savinov, Sander Dieleman, Laurent Sifre, et al. Self-conditioned embedding difusion for text generation. arXiv preprint arXiv:2211.04236, 2022.

[46] Sainbayar Sukhbaatar, Edouard Grave, Piotr Bojanowski, and Armand Joulin. Adaptive Attention Span in Transformers. arXiv preprint arXiv:1905.07799, August 2019.

[47] Ilya Sutskever, James Martens, and Geofrey E Hinton. Generating text with recurrent neural networks. In Proceedings of the 28th international conference on machine learning (ICML-11), pages 1017–1024, 2011.

[48] James Townsend, Tom Bird, and David Barber. Practical lossless compression with latent variables using bits back coding. arXiv preprint arXiv:1901.04866, 2019.

[49] Dustin Tran, Keyon Vafa, Kumar Agrawal, Laurent Dinh, and Ben Poole. Discrete flows: Invertible generative models of discrete data. Advances in Neural Information Processing Systems, 32, 2019.

[50] Arash Vahdat and Jan Kautz. Nvae: A deep hierarchical variational autoencoder. Advances in neural information processing systems, 33:19667–19679, 2020.

[51] Arash Vahdat, Karsten Kreis, and Jan Kautz. Score-based generative modeling in latent space. Advances in Neural Information Processing Systems, 34:11287–11302, 2021.

[52] Chris S. Wallace. Classification by minimum-message-length inference. In International Conference on Computing and Information, 1991.

[53] Daniel Watson, William Chan, Jonathan Ho, and Mohammad Norouzi. Learning fast samplers for difusion models by diferentiating through sample quality. arXiv preprint arXiv:2202.05830, 2022.

[54] Ian H Witten, Radford M Neal, and John G Cleary. Arithmetic coding for data compression. Communications of the ACM, 30(6):520–540, 1987.

[55] Zachary Ziegler and Alexander Rush. Latent Normalizing Flows for Discrete Sequences. In Proceedings of the 36th International Conference on Machine Learning, pages 7673–7682. PMLR, May 2019.