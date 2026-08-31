# Wyckoff Transformer: Generation of Symmetric Crystals

Nikita Kazeev <sup>1</sup> Wei Nong <sup>2</sup> Ignat Romanov <sup>3</sup> Ruiming Zhu <sup>2</sup> Andrey Ustyuzhanin <sup>4</sup> <sup>5</sup> <sup>1</sup> Shuya Yamazaki <sup>2</sup> Kedar Hippalgaonkar <sup>1</sup> <sup>2</sup> <sup>6</sup>

## Abstract

Crystal symmetry plays a fundamental role in determining its physical, chemical, and electronic properties such as electrical and thermal conductivity, optical and polarization behavior, and mechanical strength. Almost all known crystalline materials have internal symmetry. However, this is often inadequately addressed by existing generative models, making the consistent generation of stable and symmetrically valid crystal structures a significant challenge. We introduce WyFormer, a generative model that directly tackles this by formally conditioning on space group symmetry. It achieves this by using Wyckoff positions as the basis for an elegant, compressed, and discrete structure representation. To model the distribution, we develop a permutation-invariant autoregressive model based on the Transformer encoder and an absence of positional encoding. Extensive experimentation demonstrates WyFormer’s compelling combination of attributes: it achieves best-in-class symmetry-conditioned generation, incorporates a physics-motivated inductive bias, produces structures with competitive stability, predicts material properties with competitive accuracy even without atomic coordinates, and exhibits unparalleled inference speed. https: //github.com/SymmetryAdvantage/ WyckoffTransformer

## 1. Introduction

Discovery of materials with desirable properties is the cornerstone of civilization – from the stone age to the bronze age and now in the silicon age, the ability to wield materials with different properties and function has transformed society (Pyzer-Knapp et al., 2022). However, for the most part, the search of new materials as well as new functionalities, has proceeded through a traditional route of trialand-error, also called the Edisonian approach (Wang et al., 2024). The space of all possible combinations of atoms forming periodic structures is intractably large, Cao et al. (2024) gauge it at $1 0 ^ { 1 6 0 }$ . It is not possible to fully screen this space or even to enumerate it. Materials that exist under realistic conditions, however, occupy a small part of this set of possibilities (Curtarolo et al., 2013). It consists of the energetically-favored combinations of atoms that are held together through covalent, ionic, metallic and other chemical bonding. A generative model that outputs novel a priori stable materials will speed up automated material design by orders of magnitude.

## 1.1. Space groups and Wyckoff positions

A crystal structure can be represented by lattice vectors and atomic basis. The lattice provides a periodic geometric framework in three-dimensional space, defined by the lattice matrix ${ \bf L } = [ { \bf l } _ { 1 } , { \bf l } _ { 2 } , { \bf l } _ { 3 } ] \in \mathbb { R } ^ { 3 \times 3 }$ , with a basis of an atom (or group of atoms) that occupy any lattice point. The atomic positions in real space are hence given by ${ \bf X } =$ $[ \mathbf { x } _ { 1 } , \mathbf { x } _ { 2 } , \ldots , \mathbf { x } _ { N } ] \in \mathbb { R } ^ { 3 \times N }$ , where N is the number of atoms in the unit cell. These positions can also be expressed in fractional coordinates as $\mathbf { F } = [ \mathbf { f } _ { 1 } , \mathbf { f } _ { 2 } , \ldots , \mathbf { f } _ { N } ] \in [ 0 , 1 ) ^ { 3 \times N }$ related to real-space coordinates by $\mathbf { F } = \mathbf { L } ^ { - 1 } \mathbf { X } .$ , ensuring atomic positions remain consistent within the periodic lattice. The periodic arrangement can be further constrained by the space group G, a finite set of symmetry operations $g \in G$ defined as $g \cdot \mathbf { X } \ = \ R \mathbf { X } + \mathbf { t } .$ , where $R \in O ( 3 )$ is a $3 \times 3$ orthogonal transformation matrix representing rotations, reflections, combinations thereof, and $\textbf { t } \in \mathbb { R } ^ { 3 }$ is a $3 \times 1$ translation vector. These symmetry operations collectively form the 230 distinct space groups, which comprehensively classify all possible crystal symmetries in three dimensions (Fedorow, 1892; Hahn et al., 1983). Each space group defines the allowable positions for atoms within the unit cell. Every periodic crystal possesses at least the simplest level of symmetry, P1, which consists only of translational symmetry. Most known crystals have additional internal symmetry, see Figure 2. This is not merely a mathematical observation; optical, electrical, magnetic, structural and other properties are determined by symmetry, as shown by Malgrange et al. (2014); Yang et al. (2005), as well as our results in Section 3.2.

![](images/cc91cbe432d0c4dd1f45593c5c587863b0d02d96d90b7574ed00bec7eed50722.jpg)  
Figure 1. A toy 2D crystal (Goodall et al., 2020). It contains 4 mirror lines, and one rotation center. There are four Wyckoff positions, illustrated by shading. Magenta is the Wyckoff position that is invariant under all the transformations, it only contains a single point; red and yellow lie on the mirror lines, and teal is only invariant under the identity transformation and occupies the rest of the space. Markers of the corresponding colors show one of the possible locations of an atom belonging to the corresponding Wyckoff position.

Within a given space group $G ,$ a subgroup forms the site symmetry, referring to the set of symmetry operations $G _ { i } = \{ g \in G \mid g \cdot \mathbf { f } _ { i } \sim \mathbf { f } _ { i } \} \subseteq G$ that leave a specific point in the crystal invariant. These operations describe the local symmetrical environment, such as mirrors, screw axes, or inversions centered on a given region. Atoms located at the representative fractional coordinates $\mathbf { f } _ { i }$ generate equivalent positions $\{ R _ { s } { \bf f } _ { i } + { \bf t } _ { s } \} _ { s = 1 } ^ { n _ { s } }$ , where $n _ { s }$ is the multiplicity of the symmetry-equivalent position. Higher site symmetry is in regions where multiple symmetry elements intersect, while those with lower site symmetry include only one symmetry operation. Taking space group 225 Fm-3m as an example, F represents a face-centered lattice, site symmetry subgroup m-3m represents a highly symmetric environment at the center of a cubic unit cell, where multiple symmetry elements intersect, including mirror planes and a 3-fold rotoinversion axis (Hahn et al., 1983). In contrast, another lower site symmetry subgroup .3m corresponds to a less symmetric environment with only a 3-fold rotation axis and a mirror plane.

These site symmetry points, classified by their symmetry properties, are grouped into Wyckoff positions (WPs)

(Wyckoff, 1922). Mathematically, a WP encompasses all points whose site symmetry groups are conjugate subgroups of the full space group (Kantorovich, 2004). An illustration of WPs is present in Figure 1. Two different WPs in the same space group can share the same site symmetry. This is called symmetry equivalence and occurs when the Wyckoff positions can be mapped onto each other using higher-order symmetry operations. Continuing with the Fm-3m space group example, Wyckoff positions 4a (0,0,0) and 4b $( \% , \% , \% , \% )$ appear distinct under conventional symmetry, but a lattice center translation reveals their higher–order symmetry equivalence (see Figure 3). Such a transformation is a coset representative of the affine normalizer, which introduces symmetry operations beyond the space group’s symmetry operations, G. The Euclidean normalizer is defined as the largest symmetry group preserving G, but allowing additional transformations like centering translations or scaling, mapping Wyckoff positions onto each other in a higher-symmetry framework, forming the basis for enumeration and augmentation in the next sections. We further explore this idea in (Yamazaki et al., 2025).

WPs for a given space group are enumerated by Latin letters, typically in order of decreasing site symmetry. Each WP has a defined multiplicity, which represents the number of equivalent atomic positions in the unit cell related by the symmetry operations of that space group. For example WP 2a has the highest site symmetry and multiplicity 2. The number of distinct WPs in a space group is finite, ranging from a single WP in the simplest symmetry group P1 to as many as 27 in the most complex space groups. Wyckoff positions can represent 1D lines, 2D planes, or open 3D regions within the unit cell. These fundamental concepts — lattice, atomic basis, space groups, site symmetry, and Wyckoff positions — define a framework to unequivocally describe crystal structures, which is the foundation to our representation. See also Appendix A for an illustration.

## 1.2. Our contribution

1. Representing a crystal as an unordered set of tokens fused from the chemical elements and Wyckoff positions; Section 2.1.

2. Encoding Wyckoff positions using their universally defined symmetry point groups and symmetry operations descriptors based on spherical harmonics; Section 2.1.

3. Wyckoff Transformer architecture and training protocol that combine autoregressive probability factorization with permutation invariance; Section 2.3.

4. Model invariance with respect to the arbitrary choice of the coset representative of the space group Euclidean normalizer; Sections 2.1, 2.3.

![](images/e4406bd616df3dee8f7f41cc930c01f607dfc0771c2c27919b18c8e2676cd212.jpg)  
Figure 2. Distribution of space groups in MP-20 dataset (Xie et al., 2021) and generated samples. 10 space groups most frequent in MP-20 are labeled, 98% of MP-20 structures belong to symmetry groups other than P1. Plot design by Levy et al. (2024). The comparison of the distribution of generated samples’ space groups to the ground truth distribution is presented in Table 1, column Space Group χ<sup>2</sup>.

![](images/e43f2099873faa5f8fb61951327e71ea4a2362efe82e6136dc26cb5c0e98aa0c.jpg)  
Figure 3. Two equivalent Wyckoff representations of SrTiO<sub>3</sub> mp-4651, depending on the lattice center choice: [Ti, (m-3m, 0)], [Sr, (m-3m, 1)], [O, (4/mm.m, 1)] [Ti, (m-3m, 1)], [Sr, (m-3m, 0)], [O, (4/mm.m, 0)]

5. Empirically, our model outperforms baseline methods in generating novel, symmetric, diverse materials conditioned on space group symmetry; Section 3.2.

6. Despite not using the information about atom coordinates, our model achieves property prediction performance competitive with the machine learning models that use the full structure; Section 3.2.

## 1.3. Related work

Crystal generation is a burgeoning field, with most stateof-the-art models using a differentiable non-invertible SO(3) invariant representation constructed from atom coordinates, such as a graph neural network. Then they use diffusion or flow matching to solve the generation problem (Jiao et al., 2024a;b; Cao et al., 2024; Yang et al., 2023; Zeni et al., 2025; Xie et al., 2021; Klipfel et al., 2023; Luo et al., 2024; Sinha et al., 2024). Our approach uses discrete Wyckoff space and fast autoregressive sampling, compared to gradual refinement in the aforementioned works. WyFormer complements them naturally by providing symmetry constraints and/or initial structure approximation — the synergy with the most suitable partner, DiffCSP++, we evaluate thoroughly.

Wyckoff positions and machine learning. The concept of Wyckoff positions was originally published more than a 100 years ago (Wyckoff, 1922). Given the elegance of the representation, naturally, in modern times WPs have found their way into machine learning. The main limiting factor in their adoption was the ability of machine learning algorithms to handle discrete structured data which is formed by WPs. WP-based representation was used for property prediction (Goodall et al., 2020; Jain & Bligaard, 2018; Moller et al.¨ , 2018; Goodall et al., 2022), and recently in generative models. Our work is inspired by Zhu et al. (2024), the first such model. It uses a VAE over one-hot-encoded information about WPs, as opposed to our Transformer encoder, which is a generally superior architecture for categorical data. AI4Science et al. (2023) use GFlowNet (Bengio et al., 2023) to sample space group and chemical composition, but not the full Wyckoff representation. A concurrent preprint (Cao et al., 2024) independently explores a Transformer-based approach similar to ours; another concurrent work (Levy et al., 2024) uses diffusion over Wyckoff position site symmetry, fractional coordinates, and lattice parameters.

The main difference between our and most other approaches, that are based on Wyckoff positions is that they use Wyckoff letters as the representation. Wyckoff letter definitions depend on the space group, unlike site symmetry, leading to data fragmentation. Levy et al. (2024) also use WP site symmetry, with one-hot-encoding of symmetry operations per axis to represent it; Goodall et al. (2022) use the sum of one-hot-encodings of sites to represent a WP; we treat site symmetry as a categorical variable and use learnable embeddings. Zhu et al. (2024); Cao et al. (2024) don’t take into account dependency of the Wyckoff letters on the arbitrary choice of the coset representative of the space group Euclidean normalizer. Finally, Cao et al. (2024) use positional encoding to establish the relationship between the chemical elements and Wyckoff positions they occupy, while we combine them in one token.

Spherical harmonics are widely used to build a fixed-length descriptor for spatial relationships (Bartok et al. ´ , 2013).

## 2. Wyckoff Transformer (WyFormer)

## 2.1. Tokenization

Our work is based on the inductive bias that for stable materials space group symmetry and Wyckoff sites almost completely define the structure – more than 98% of the materials in MP-20 (Xie et al., 2021) and MPTS-52 (Baird et al., 2024) datasets, which together contain almost all experimentally stable structures from the Materials Project (Jain et al., 2013), have unique Wyckoff representations. Therefore, it is safe to assume that for almost any Wyckoff representation there is either none, or just one stable material conforming to it. Symmetry captured by this discrete part is sufficient to determine properties of a material, such as piezoelectricity via non-centrosymmetry; direct/indirect band gap via positions of the valence/conduction bands in the Brillouin Zone, while the fractional coordinates can be linked to the magnitude of that property. We additionally prove this assumption by predicting various material properties; see Section 3.2. Given a Wyckoff representation, coordinates can be determined as discussed in Section 2.4.

We represent each structure as a set of tokens, as shown in Figure4. The first token contains the space group; the rest are divided into groups of three tokens, each representing a specific WP. The first token in each group is responsible for the type of atom that occupies the position following the site symmetry, while the last token is for the so-called enumeration. Several WPs can have the same site symmetry. To differentiate those WPs we enumerate them separately within each space group and site symmetry according to the conventional WP order (Aroyo et al., 2006). For example, in space group 225 present in Figure4 WP 4a is encoded as (m-3m, 0), 4b as (m-3m, 1), and ${ 8 \subset \mathrm { a s } \left( - 4 3 \mathrm { m } , \right. }$ 0). A more comprehensive example can be found in $\mathsf { A p - }$ pendix S. The purpose of this encoding is to take advantage of the fact that, unlike Wyckoff letters, site symmetry definition is universal across different space groups. An ablation study comparing our representation with Wyckoff letters is in Appendix N.

Such an encoding has an additional advantage. For a given crystal, the conventional unit cell can sometimes be chosen in several equivalent ways, which changes the Wyckoff positions (see Figure 3) corresponding to each atom, but not their site symmetries. We collect all the arbitrariness in one variable, which leaves the rest of the representation strictly invariant to that choice.

Formally, we define Wyckoff representation of a structure as $R = ( G , { \bf E } , { \bf W } )$ , where G is the space group, $W =$ $[ w _ { 1 } , \dots , w _ { m } ]$ are the Wyckoff positions with $w _ { i } = ( s _ { i } , n _ { i } )$

where $s _ { i }$ is the site symmetry, and $n _ { i }$ is the enumeration, and $E = [ e _ { 1 } , \dots , e _ { m } ]$ are the chemical elements occupying them. Spglib (Atsushi Togo & Tanaka, 2024) provides us a mapping $\rho$ from crystal $C = ( L , E , F )$ to R, which is used to preprocess the training dataset. The problem solved by Wyckoff Transformer is sampling the distribution $P ( R | \exists C : \rho ( C )$ is stable), which is enabled by learning the following probabilities: $p ( e _ { i } | G , \ E _ { i - 1 } , \ S _ { i - 1 } , \ N _ { i - 1 } )$ $p ( s _ { i } | E _ { i } , S _ { i - 1 } , N _ { i - 1 } )$ , and $p ( n _ { i } | E _ { I } , \ S _ { I } , \ N _ { i - 1 } )$ , where $E _ { i - 1 } = [ e _ { 1 } , \ldots , e _ { i - 1 } ] , S _ { i - 1 } = [ s _ { 1 } , \ldots , s _ { i - 1 } ] , N _ { i - 1 } =$ $[ n _ { 1 } , \ldots , n _ { i - 1 } ]$

## 2.1.1. SPHERICAL HARMONICS

Enumerations are defined by an arbitrary convention, in this respect they are no better than Wyckoff letters. We address this with a representation that is defined consistently across space groups. Consider a Wyckoff position consisting of a set of k symmetry operations $\{ R _ { i } { \pmb x } + { \pmb t } _ { i } , i = 1 . . . k \}$ We apply these operations to points $\pmb { x } _ { 1 } ~ = ~ [ 0 , 0 , 0 ]$ and $\mathbf { { x } } _ { 2 } ~ = ~ \left[ 1 , 1 , 1 \right]$ obtaining two matrices $W ^ { ( 1 ) }$ and $\dot { W } ^ { ( 2 ) }$ $W _ { i } ^ { ( j ) } = R _ { i } \pmb { x } _ { j } + \pmb { t } _ { i } \pmb { x } _ { j }$ . Finally, we convolve the transformed coordinates with spherical harmonics:

$$
\begin{array}{l} \boldsymbol {\phi} _ {i} ^ {(j)} = \arctan ([ W ^ {(j)} ] _ {i} ^ {2}, W ^ {(j)} ] _ {i} ^ {1}); \boldsymbol {\theta} _ {i} ^ {(j)} = \arccos ([ W ^ {(j)} ] _ {i} ^ {3}) \\ \boldsymbol {h} ^ {(j)} = \sum_ {i = 1} ^ {k} | W _ {i} ^ {(j)} | [ Y _ {n} ^ {0} (\boldsymbol {\theta} _ {i} ^ {(j)}, \boldsymbol {\phi} _ {i} ^ {(j)}),..., Y _ {n} ^ {n} (\boldsymbol {\theta} _ {i} ^ {(j)}, \boldsymbol {\phi} _ {i} ^ {(j)}) ] / k, \end{array}
$$

where n is the degree of spherical harmonics, a parameter, and the resulting complex vectors $\mathbf { \Sigma } _ { h } ( 1 )$ and $\mathbf { \mathnormal { h } } ^ { ( 2 ) }$ each have $n + 1$ dimensions. $n = 2$ is enough to disambiguate all Wyckoff positions with the same site symmetry belonging to the same space groups; $n = 1$ is not. Finally, we obtain the final $2 n + 2$ dimensional descriptor s by concatenation: $\pmb { s } = \Re ( \pmb { h } ^ { ( 1 ) } \oplus \pmb { h } ^ { ( 2 ) } ) \oplus \Im ( \pmb { h } ^ { ( 1 ) } \oplus \pmb { h } ^ { ( 2 ) } )$ . The harmonic representation is not directly invertible; in the main section of the paper, we only use it for property prediction, which results in a slight performance increase, as shown in Appendix O. A way to adapt the harmonics-based representation for structure generation is discussed in Appendix P.

## 2.2. Model architecture

Elements, site symmetries, and enumerations are each embedded with a simple lookup table with trainable weights, the embeddings are concatenated. Then we apply a linear layer to provide each head of the multihead attention with information from all three parts of a token.

Since our model is conditioned on space group, preventing data fragmentation is of utmost importance. To this end, the space group is not encoded just as a categorical variable. Building upon (AI4Science et al., 2023) and similarly to Levy et al. (2024) we use pyXtal to get one-hot-encoded $1 5 \times 1 0$ matrix that represents symmetry elements on each axis for each space group, flatten it, discard the positions that do not vary across the dataset and use the resulting vector as the space group embedding. Then we apply a linear layer, so the representation becomes learnable — but still transferable between space groups.

![](images/e1d448bf564e8d6539205c664b4da10e7490d3e75726cf877717dcb44bc4e81b.jpg)  
Figure 4. An example of structure tokenization, TmMgHg<sub>2</sub> mp-865981

Token sequences are used as input for a Transformer encoder (Vaswani, 2017; Devlin, 2018). Wyckoff representation is permutation-invariant, so is Transformer; we do not use positional encoding, making the model formally permutation-invariant with respect to the input.

De novo generation We use enumerations representation. We additionally add a STOP token to each structure. To represent states where some parts of token are known and others are not, we replace those values with MASK. We also add a fully-connected neural network for each part of the token that we want to predict, three in total. To get the prediction, we take the output of Transformer encoder on the token containing MASK value(s), concatenate it with a one-hot vector encoding presence in the input sequence of each possible value for this token part, and use it as the input for the corresponding fully-connected network.

Property prediction We take the Transformer encoder outputs tokens, excluding the token corresponding to the space group, compute a weighted average with weights being equal to the multiplicities of WPs, and use the result as input for a fully-connected neural network that outputs a scalar predicted value.

## 2.3. Training

Following the approach of Wang et al. (2023); Abramson et al. (2024), we use a simple architecture and do not strictly enforce invariance with respect to the choice of the equivalent Wyckoff representations, but rather leave it as a training goal by picking a randomly selected equivalent representation at every training epoch. It is especially viable because of the low number of variants; in MP-20 dataset for 96% structures there are less than 10.

The experimental results we present were obtained by training separate models for property prediction and de novo generation. A single model to do both is possible, we leave it for the future work.

De novo generation The training pipeline and architecture are shown in Figure 5. We train the model to predict next part of a token in a cascade fashion: first the chemical element conditioned on the previous tokens, then site symmetry conditioned on the previous tokens and the element and, finally, enumeration conditioned on the previous tokens, the element and the site symmetry. On each training iteration we randomly sample known sequence length and the part of the cascade to predict; place MASK tokens as necessary, input the known parts of the sequences into the model, compute cross-entropy loss between the predicted scores and the target.

Unlike Transformer itself, auto-regressive generation is not permutation-invariant. The number of WPs is small, the average in MP-20 is just 3.0; this again allows us to train the model to be invariant with augmentation by shuffling the order of every Wyckoff representation at every training epoch. Moreover, we use multi-class loss when training to predict the first cascade part, chemical element, further reducing learning complexity.

On MP-20 the model is trained for $9 \times 1 0 ^ { 5 }$ epochs using SGD optimizer without batching; due to the efficiency of the representation gradient backpropagation for the entire dataset fits into GPU memory. We use the loss on the validation dataset for early stopping, learning rate scheduling, and manual hyperparameter tuning.

Property prediction The model is trained using MSE loss with batch size 500, and Adam optimizer. For both MP-20 and AFLOW training takes around 5k epochs.

Hyperparameters are available in Appendix L.

## 2.4. Structure generation

We generate crystals conditioned on space group number which is sampled from the combination of training and validation datasets, as illustrated in Figure 7. Wyckoff representation is then autoregressively sampled using WyFormer. We use two ways to generate the final crystal structure conditioned on the representation, the details are described in Appendix C. They both start with randomly sampling a structure conditioned on the Wyckoff representation with pyXtal (Fredericks et al., 2021). Then it’s relaxed with CrySPR (Nong et al., 2024) and CHGNet (Deng et al., 2023)

![](images/e70519c9280ee228c73581e289653c7e1e2cc15c6ec3f1b24171b51bb7b63da6.jpg)  
Figure 5. Model training pipeline. (1) The crystal is converted into a token sequence where the first token is the space group number and then token triplets in the order atom, site, symmetry and enumeration. Then the triplets are randomly shuffled. (2) Randomly sample the number of fully known Wyckoff positions and the part of the next triplet to be predicted; mask unknown tokens, remove unknown Wyckoff positions. (3) Embed the tokens using simple lookup tables; for each Wyckoff positions concatenate tokens corresponding to it in the embedding dimension. (4) A linear layer mixes the features to provide homogeneous input to multiple attention heads. (5) The sequence is passed through the Transformer Encoder. (6) An MLP is applied to the last token of the output sequence. (7) The loss is cross entropy of the prediction and the true value of the token being predicted.

or DiffCSP++ (Jiao et al., 2024b).

## 3. Experimental Evaluation

## 3.1. De novo generation

## 3.1.1. DATASETS

We use MP-20 (Xie et al., 2021), which contains almost all experimentally stable materials in Materials Project (Jain et al., 2013) with a maximum of 20 atoms per unit cell, within 0.08 eV/atom of the convex hull, and formation energy smaller than 2 eV/atom, 45 229 structures in total, split 60/20/20 into train, validation and test parts. Additionally, we train and evaluate WyFormer on MPTS-52 (Baird et al., 2024), a more challenging subset of Materials Projects containing materials with up to 52 atoms per unit cell.

## 3.1.2. METRICS

Structure property similarity metrics Coverage and Property EMD (Wasserstein) distance, have been proposed as a low-cost proxy metric for de novo structure generation by

Xie et al. (2021) and then followed by most of the subsequent work.

Validity Xie et al. (2021) proposed verifying crystal feasibility according to two criteria:

Structural validity means that no two atoms are closer than 0.5A. All structures in MP-20 and almost all structures<sup>˚</sup> produced by state-of-the-art models fulfill it.

Compositional validity means having neutral charge (Davies et al., 2019). Only 90% of MP-20 structures pass this test meaning that nonconforming structures are physically possible if somewhat rare.

Novelty and uniqueness The purpose of de novo generation is to obtain new materials. Generated materials that already exist in the training dataset increase the model performance according to structure stability and similarity metrics, but such structures are useless for material design and just increase the gap between the proxy metrics and the model fitness for its purpose. Therefore we exclude generated materials that are not novel and unique from metric computation. On a deeper level, generative models for materials are subject to exploration/exploitation trade-off: the more physically similar are the sampled materials to the training dataset, the more likely they are stable and distributed similar to the data, but the less useful they are for the purpose of material design. From a purely machine learning point of view, novelty percentage serves a proxy metric for overfitting.

Table 1. Evaluation. Symmetry metrics are computed only using novel structurally valid examples. Note that the 1000 and 105-example metrics are computed using MP-20 train and validation as reference datasets for novelty, while the 10 000-example S.U.N. only uses MP-20 train to remain compatible with the reported values. Bold indicates the values within $p = 0 . 1$ statistical significance threshold from the best. Values marked by <sup>∗</sup>were computed by Miller et al. (2024), the rest by us; see note H.1 for an important caveat; in short, the values in (brackets) are less accurate, but are compatible with each other.

<table><tr><td>Method/Metric</td><td>Novel Unique Templates (#) ↑</td><td>P1 (%) ref = 1.7</td><td>Space Group  $\chi^2 \downarrow$ </td><td>S.U.N. % ↑ $E_{\text{hull}} < 80 \text{ meV}$ </td><td>S.S.U.N. % ↑</td><td>S.U.N. % ↑ $E_{\text{hull}} < 0 \text{ meV}$ </td></tr><tr><td>Sample size</td><td>1000</td><td>1000</td><td>1000</td><td>105</td><td>105</td><td>10000</td></tr><tr><td>Relaxation</td><td>CHGNet</td><td>CHGNet</td><td>CHGNet</td><td>DFT</td><td>DFT</td><td>DFT</td></tr><tr><td>WyFormerCHGNet</td><td>180</td><td>3.24</td><td>0.223</td><td>23.1</td><td>22.3</td><td>-</td></tr><tr><td>WyFormerDiffCSP++</td><td>186</td><td>1.46</td><td>0.212</td><td>22.2</td><td>21.1</td><td>3.83 (4.14)</td></tr><tr><td>DiffCSP++</td><td>10</td><td>2.57</td><td>0.255</td><td>14.4</td><td>14.4</td><td>-</td></tr><tr><td>CrystalFormer</td><td>74</td><td>0.91</td><td>0.276</td><td>20.1</td><td>20.1</td><td>-</td></tr><tr><td>SymmCD</td><td>101</td><td>2.35</td><td>0.24</td><td>20.7</td><td>20.7</td><td>-</td></tr><tr><td>WyCryst</td><td>165</td><td>4.79</td><td>0.710</td><td>5.5</td><td>5.5</td><td>-</td></tr><tr><td>DiffCSP</td><td>76</td><td>36.57</td><td>7.989</td><td>22.2</td><td>20.6</td><td>-(3.34*)</td></tr><tr><td>FlowMM</td><td>51</td><td>44.27</td><td>12.423</td><td>17.8</td><td>16.9</td><td>-(2.34*)</td></tr><tr><td>WyFormer MPTS-52</td><td>386</td><td>0</td><td>0.225</td><td>-</td><td>-</td><td>-</td></tr></table>

Stability determines whether the material, in fact, exists under normal conditions. It is estimated by computing energy above convex hull, and comparing it to a threshold. Materials Project is the source of the reference structures for the hull. The details are in Appendix G.

S.U.N. (Zeni et al., 2025) combines the above into the fraction of stable unique novel structures.

Symmetry of the structures has paramount physical importance. Controlling symmetries also leads to control over physical, electronic, and mechanical behavior, which is desirable in property-directed inverse design of materials. For example, in electronic materials, higher symmetry can improve carrier mobility and uniformity in electronic band structure, enhancing performance in applications such as semiconductors or optoelectronics. Furthermore, highsymmetry structures often exhibit isotropic properties, meaning their behaviors are the same in all directions, making them more versatile for industrial use. We use four metrics for evaluating the ability of the generative models to reproduce the symmetry present in the data and, ultimately, in nature:

– P1 is the percentage of the structures that have symmetry group P1. In MP-20 the corresponding number is just 1.7%.

We argue that presence of symmetry is good proxy value for structure feasibility that is difficult to capture in standard DFT computations, and would require finite-temperature calculations and/or improved methodologies.

– Novel Unique Templates is the number of the novel unique element-agnostic Wyckoff representations (Section 2.1) in the generated sample. Element-agnostic means that we remove the chemical element, while retaining the symmetry information. For example, for the TmMgHg<sub>2</sub> in Figure 4, it will be (X, (m-3m, 0)), (X, (m-3m, 1)), (X, (-43m, 0)) and its equivalent. An important difference between our work and (Levy et al., 2024) is that we take into account equivalence of Wyckoff representations. The metric provides a lower limit on overfitting and physically meaningful sample novelty: if two materials have different symmetry templates, their physical properties will be different, while the inverse is not always true. It serves as an addition to the strict structure novelty, which provides the upper bound. Finally, the ability of a model to generate new templates allows it generate more structures before starting to repeat itself, as we demonstrate in Appendix J.

– Space Group $\chi ^ { 2 }$ is the $\chi ^ { 2 }$ statistic of difference of the frequencies of space groups between the generated and test datasets.

– S.S.U.N. is the percentage of the structures that are symmetric (space group not P1), stable, unique and novel.

## 3.1.3. METHODOLOGY

WyFormer was trained using MP-20 dataset following the original train/test/validation split. We sampled

$1 0 ^ { 4 }$ Wyckoff representations, then obtained structures using CrySPR+CHGNet (WyFormerCHGNet) and DiffCSP++ (WyFormerDiffCSP++) approaches described in Section 3.1.3.

WyCryst (Zhu et al., 2024) only supports a limited number of unique elements per structure, therefore we trained it on a subset of MP-20 containing only binary and ternary compounds, 35 575 in total. An evaluation of WyFormer trained on the same dataset is present in Appendix K. As WyCryst also produces Wyckoff representations, and not structures, the same CrySPR+CHGNet procedure was used to obtain them.

CrystalFormer (Cao et al., 2024) code and weights published by the authors were used by us to produce the sample, conditioned on the space groups sampled from MP-20.

DiffCSP (Jiao et al., 2024a), DiffCSP++ (Jiao et al., 2024b), and SymmCD (Levy et al., 2024) samples were provided by the authors. The DiffCSP++ sampling process is conditioned on Wyckoff templates from the training dataset, which includes the space group.

For each model a data sample containing 1000 structures was relaxed using CHGNet. The generated samples were filtered for uniqueness, more than 99.5% of structures for every method passed the filtering. We computed for DFT for 105 novel structures for each method; detailed description of the settings is available in Appendix H.

Additionally, we computed DFT for 10 000 structures from WyFormer, and compared S.U.N. values to the values reported by Miller et al. (2024).

## 3.1.4. DE NOVO STRUCTURE GENERATION RESULTS

Evaluation results are present in Tables 1 and 2; a sample of generated structures is illustrated in Figure 9.

WyFormer achieves 24% higher S.U.N. on the 10 000- structure sample compared to the best available baseline; best template novelty, fraction of asymmetric structures and space group distribution reproduction. On the 105-structure sample, the difference WyFormer, CrystalFormer, DiffCSP, FlowMM, and SymmCD the difference between S.U.N. and S.S.U.N. values is not statistically significant.

DiffCSP++ has lower stability, despite using a priori valid structure templates from the data. As we show in Appendix J, the lack of template novelty limits the diversity, and the model starts to repeat itself. DiffCSP++ oversamples the structures with the large number of unique elements, WyFormer matches the distribution most closely, as depicted in Figure 10.

CrystalFormer has lower novelty, which means that the model has been overfitted, and the structures are more similar to the training dataset. It also produces a sizable fraction of a priori structurally invalid crystals.

WyCryst suffers from even lower novelty, stability and distribution similarity metrics.

DiffCSP and FlowMM can not be conditioned on the symmetry group, and produce a large fraction of unrealistic asymmetric structures.

SymmCD is a concurrent work based on similar principles, and achieves similar performance, except for a lesser number of Novel Unique Templates.

On MPTS-52, as expected, WyFormer shows higher novelty as well as template novelty. In terms of distribution similarity metrics WyFormer performs largely similarly on MP-20 and MPTS-52. We used CHGNet to predict formation energies estimate S.S.U.N.: 24.4% on MPTS-52, compared to 35.2% on MP-20. This reflects the increased difficulty, and shows that WyFormer is still very much capable of generating stable structures in this setting.

## 3.2. Material property prediction

MP-20 dataset contains two properties: formation energy and band gap, which we predict using WyFormer. The results are shown in Table 3. WyFormer achieves competitive results with the models that use full structures.

We also utilize the AFLOW database (Curtarolo et al., 2012), which contains 4905 compounds spanning a diverse range of chemistries and crystal structures. We predict four properties: thermal conductivity, Debye temperature, bulk modulus, and shear modulus. The data are divided into training, validation, and test sets using a 60/20/20 split. The results are presented in Table 4; WyFormer demonstrated superior performance in predicting thermal conductivity. For the remaining three properties, the model’s performance is comparable to the baselines.

From this we argue that the symmetries and composition of a crystal alone already carry a considerable amount of information about its properties. This is especially true for band gap, where Brillouin zones are defined by symmetry, and thermal conductivity, which is a non-equilibrium phonon transport property conditioned on underlying symmetry of the structure; according to the first order approximation kinetic theory, higher symmetry crystals typically have higher thermal conductivity due to (1) higher group velocities and (2) longer scattering times due to lower anharmonicity (Newnham, 2004; Yang et al., 2021).

## 4. Conclusions and Limitations

$E _ { \mathrm { h u l l } }$ determined from formation energy as a proxy for stability is commonly used, but is imperfect, as it doesn’t take into account configurational and vibrational entropic contributions, and hull determination relies on already known structures. Moreover, our results, along with Miller et al. (2024) show that generated structures with space symmetry group P1 are consistently found stable at a much higher rate than they occur in nature. There are two logical explanations: either DiffCSP and FlowMM have, in passing, discovered a new class of asymmetric materials – or our stability estimation methodology is systematically flawed. In our biased opinion the latter is much more likely.

Table 2. Evaluation of the methods according to validity and property distribution metrics. Structures were relaxed with CHGNet. Following the reasoning in Section 3.1.2, we apply filtering by novelty and structural validity, and do not discard structures based on compositional validity. An evaluation following the protocol proposed by Xie et al. (2021) is available in Appendix I.

<table><tr><td rowspan="2">Method</td><td rowspan="2">Novelty(%) ↑</td><td colspan="2">Validity (%) ↑</td><td colspan="2">Coverage (%) ↑</td><td colspan="3">Property EMD ↓</td></tr><tr><td>Struct.</td><td>Comp.</td><td>COV-R</td><td>COV-P</td><td>ρ</td><td>E</td><td> $N_{\text{elem}}$ </td></tr><tr><td>WyFormerCHGNet</td><td>90.00</td><td>99.56</td><td>80.44</td><td>98.67</td><td>96.72</td><td>0.74</td><td>0.053</td><td>0.097</td></tr><tr><td>WyFormerDiffCSP++</td><td>89.50</td><td>99.66</td><td>80.34</td><td>99.22</td><td>96.79</td><td>0.67</td><td>0.050</td><td>0.098</td></tr><tr><td>DiffCSP++</td><td>89.69</td><td>100.00</td><td>85.04</td><td>99.33</td><td>95.80</td><td>0.15</td><td>0.036</td><td>0.504</td></tr><tr><td>CrystalFormer</td><td>76.92</td><td>86.84</td><td>82.37</td><td>99.87</td><td>95.13</td><td>0.52</td><td>0.100</td><td>0.163</td></tr><tr><td>SymmCD</td><td>88.77</td><td>95.82</td><td>84.88</td><td>99.55</td><td>94.66</td><td>0.62</td><td>0.102</td><td>0.525</td></tr><tr><td>WyCryst</td><td>52.62</td><td>99.81</td><td>75.53</td><td>98.85</td><td>87.10</td><td>0.96</td><td>0.113</td><td>0.286</td></tr><tr><td>DiffCSP</td><td>90.06</td><td>100.00</td><td>80.94</td><td>99.55</td><td>96.21</td><td>0.82</td><td>0.052</td><td>0.294</td></tr><tr><td>FlowMM</td><td>89.44</td><td>100.00</td><td>81.93</td><td>99.67</td><td>99.64</td><td>0.49</td><td>0.036</td><td>0.131</td></tr><tr><td>WyFormer MPTS-52</td><td>98.7%</td><td>99.3%</td><td>76.7%</td><td>-</td><td>-</td><td>0.698</td><td>0.108</td><td>0.228</td></tr></table>

Table 3. One-shot energy and band gap prediction. We computed CHGNet energy predictions on the MP-20 dataset, the rest of the baseline values are from (Lin et al., 2023); The MP-20 test set is a part of CHGNet training set. Xie & Grossman (2018); Jha et al. (2019) report the error between DFT-computed and experimental results ≈ 0.08 eV for energy, and ≈ 0.6 eV for band gap.

<table><tr><td>Method</td><td>Energy meV</td><td>Band gap meV</td><td>Train</td><td>Test</td></tr><tr><td>CGCNN</td><td>31</td><td>292</td><td></td><td></td></tr><tr><td>SchNet</td><td>33</td><td>345</td><td></td><td></td></tr><tr><td>MEGNet</td><td>30</td><td>307</td><td rowspan="3" colspan="2">Materials Project 2018.6.1</td></tr><tr><td>GATGNN</td><td>33</td><td>280</td></tr><tr><td>ALIGNN</td><td>22</td><td>218</td></tr><tr><td>Matformer</td><td>21</td><td>211</td><td></td><td></td></tr><tr><td>PotNet</td><td>19</td><td>204</td><td></td><td></td></tr><tr><td>CHGNet</td><td>34</td><td>-</td><td>MPTrj</td><td>MP-20</td></tr><tr><td>WyFormer</td><td>25</td><td>234</td><td colspan="2">MP-20</td></tr></table>

Novelty and diversity evaluation is a crucial and open question. A model can generate structures that are similar to the ones in the training dataset, and are valid, but not very useful for new material design. Counting complete duplicates is a step in the right direction, but doesn’t measure substantial sample diversity (Hicks et al., 2021).

Table 4. MAE values for AFLOW dataset; baseline values are by Wang et al. (2021).

<table><tr><td>Method</td><td>Thermal conductivity</td><td>Debye temperature</td><td>Bulk modulus</td><td>Shear modulus</td></tr><tr><td>Roost</td><td>2.70</td><td>37.17</td><td>8.82</td><td>9.98</td></tr><tr><td>CrabNet</td><td>2.32</td><td>33.46</td><td>8.69</td><td>9.08</td></tr><tr><td>HotCrab</td><td>2.25</td><td>35.76</td><td>9.10</td><td>9.43</td></tr><tr><td>ElemNet</td><td>3.32</td><td>45.72</td><td>12.12</td><td>13.32</td></tr><tr><td>RF</td><td>2.66</td><td>36.48</td><td>11.91</td><td>10.09</td></tr><tr><td>WyFormer</td><td>2.20</td><td>36.36</td><td>9.63</td><td>10.14</td></tr></table>

An important part of the future work is Crystal Structure Prediction (CSP). Unlike the models that work with atoms and coordinates, it is hard to ensure that WyFormer output strictly conforms to a given stoichiometry. But we can add the stoichiometry as a generation condition, like space group. Then, as as we show in Appendix 6, WyFormer is four orders of magnitude faster than other CSP solutions, which allows to simply use rejection sampling.

In conclusion, we demonstrate that WyFormer represents a novel advancement in generation of realistic symmetric crystals by leveraging Wyckoff positions to encode material symmetries. WyFormer achieves a higher degree of structure diversity compared to baselines by encoding the discrete symmetries of space groups without relying on atomic coordinates. This unique tokenization of symmetry elements enables the model to explore a reduced, yet highly representative space of possible configurations, resulting in more stable and purportedly synthesizable crystals. The model respects the inherent symmetry of crystalline materials, outperforms existing models in generating both novel and physically meaningful structures. These innovations underscore the method’s potential in accelerating material discovery while maintaining accuracy in predicting key properties like formation energy and band gap.

## Acknowledgements

We thank Lei Wang for insights on symmetry-conditioned generation; Andrey Okhotin for insights on permutation invariance and the 10k CHGNet computation; Benjamin Miller for a discussion of the evaluation metrics; Rui Jiao and Daniel Levy for providing data samples.

This research/project is supported by the Ministry of Education, Singapore, under its Research Centre of Excellence award to the Institute for Functional Intelligent Materials (I-FIM, project No. EDUNC-33-18-279-V12). This research/project is supported by the National Research Foundation, Singapore under its AI Singapore Programme (AISG Award No: AISG3-RP-2022-028) and from the MAT-GDT Program at A\*STAR via the AME Programmatic Fund by the Agency for Science, Technology and Research under Grant No. M24N4b0034. The computational work for this article was performed on resources at the National Supercomputing Centre of Singapore (NSCC). Computational work involved in this research work is partially supported by NUS IT’s Research Computing group. The research used computational resources provided by Constructor Tech. This research was supported in part through computational resources of HPC facilities at HSE University.

## Impact Statement

This paper presents work whose goal is to advance the field of Machine Learning. There are many potential societal consequences of our work, none which we feel must be specifically highlighted here.

## References

Abramson, J., Adler, J., Dunger, J., Evans, R., Green, T., Pritzel, A., Ronneberger, O., Willmore, L., Ballard, A. J., Bambrick, J., et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature, pp. 1–3, 2024.

AI4Science, M., Hernandez-Garcia, A., Duval, A., Volokhova, A., Bengio, Y., Sharma, D., Carrier, P. L., Benabed, Y., Koziarski, M., and Schmidt, V. Crystal-GFN: sampling crystals with desirable properties and constraints. arXiv preprint arXiv:2310.04925, 2023.

Aroyo, M. I., Perez-Mato, J. M., Capillas, C., Kroumova, E., Ivantchev, S., Madariaga, G., Kirov, A., and Wondratschek, H. Bilbao crystallographic server: I. databases and crystallographic computing programs. Zeitschrift fur Kristallographie-Crystalline Materials¨ , 221(1):15–27, 2006.

Atsushi Togo, K. S. and Tanaka, I. Spglib: a software library for crystal symmetry search. Sci. Technol. Adv.

Mater., Meth., 4(1):2384822–2384836, 2024. doi: 10. 1080/27660400.2024.2384822. URL https://doi. org/10.1080/27660400.2024.2384822.

Baird, S. G., Sayeed, H. M., Montoya, J., and Sparks, T. D. matbench-genmetrics: A Python library for benchmarking crystal structure generative models using time-based splits of Materials Project structures. Journal of Open Source Software, 9(97):5618, 2024. doi: 10.21105/joss.05618. URL https://doi.org/10. 21105/joss.05618.

Bartok, A. P., Kondor, R., and Cs´ anyi, G. On representing´ chemical environments. Physical Review B—Condensed Matter and Materials Physics, 87(18):184115, 2013.

Bengio, Y., Lahlou, S., Deleu, T., Hu, E. J., Tiwari, M., and Bengio, E. GFlowNet foundations. The Journal of Machine Learning Research, 24(1):10006–10060, 2023.

Cao, Z., Luo, X., Lv, J., and Wang, L. Space group informed transformer for crystalline materials generation. arXiv preprint arXiv:2403.15734, 2024.

Curtarolo, S., Setyawan, W., Hart, G. L., Jahnatek, M., Chepulskii, R. V., Taylor, R. H., Wang, S., Xue, J., Yang, K., Levy, O., Mehl, M. J., Stokes, H. T., Demchenko, D. O., and Morgan, D. AFLOW: An automatic framework for high-throughput materials discovery. Computational Materials Science, 58:218–226, 2012. ISSN 09270256. doi: 10.1016/j.commatsci.2012. 02.005. URL http://dx.doi.org/10.1016/j. commatsci.2012.02.005.

Curtarolo, S., Hart, G. L., Nardelli, M. B., Mingo, N., Sanvito, S., and Levy, O. The high-throughput highway to computational materials design. Nature materials, 12(3): 191–201, 2013.

Davies, D. W., Butler, K. T., Jackson, A. J., Skelton, J. M., Morita, K., and Walsh, A. Smact: Semiconducting materials by analogy and chemical theory. Journal ofOpen Source Software, 4(38):1361, 2019.

Deng, B., Zhong, P., Jun, K., Riebesell, J., Han, K., Bartel, C. J., and Ceder, G. Chgnet as a pretrained universal neural network potential for charge-informed atomistic modelling. Nature Machine Intelligence, 5(9):1031–1041, 2023.

Devlin, J. Bert: Pre-training of deep bidirectional transformers for language understanding. arXiv preprint arXiv:1810.04805, 2018.

Fedorow, E. v. II. Zusammenstellung der krystallographischen Resultate des Herrn Schoenflies und der meinigen. Zeitschriftfur Kristallographie-Crystalline Materials¨ , 20 (1-6):25–75, 1892.

Fredericks, S., Parrish, K., Sayre, D., and Zhu, Q. PyXtal: A Python library for crystal structure generation and symmetry analysis. Computer Physics Communications, 261: 107810, 2021.

Ganose, A. M., Sahasrabuddhe, H., Asta, M., Beck, K., Biswas, T., Bonkowski, A., Bustamante, J., Chen, X., Chiang, Y., Chrzan, D., Clary, J., Cohen, O., Ertural, C., Gallant, M., George, J., Gerits, S., Goodall, R., Guha, R., Hautier, G., Horton, M., Kaplan, A., Kingsbury, R., Kuner, M., Li, B., Linn, X., McDermott, M., Mohanakrishnan, R. S., Naik, A., Neaton, J., Persson, K., Petretto, G., Purcell, T., Ricci, F., Rich, B., Riebesell, J., Rignanese, G.-M., Rosen, A., Scheffler, M., Schmidt, J., Shen, J.-X., Sobolev, A., Sundararaman, R., Tezak, C., Trinquet, V., Varley, J., Vigil-Fowler, D., Wang, D., Waroquiers, D., Wen, M., Yang, H., Zheng, H., Zheng, J., Zhu, Z., and Jain, A. Atomate2: Modular Workflows for Materials Science. ChemRxiv, 2025. URL https://chemrxiv. org/engage/chemrxiv/article-details/ 678e76a16dde43c9085c75e9.

Goodall, R. E., Parackal, A. S., Faber, F. A., and Armiento, R. Wyckoff set regression for materials discovery. In Third Workshop on Machine Learning and the Physical Sciences (NeurIPS 2020), Vancouver, Canada., 2020.

Goodall, R. E., Parackal, A. S., Faber, F. A., Armiento, R., and Lee, A. A. Rapid discovery of stable materials by coordinate-free coarse graining. Science advances, 8(30): eabn4117, 2022.

Gruver, N., Sriram, A., Madotto, A., Wilson, A. G., Zitnick, C. L., and Ulissi, Z. Fine-tuned language models generate stable inorganic materials as text. arXiv preprint arXiv:2402.04379, 2024.

Hahn, T., Shmueli, U., and Arthur, J. W. International tables for crystallography, volume 1. Reidel Dordrecht, 1983.

Hicks, D., Toher, C., Ford, D. C., Rose, F., Santo, C. D., Levy, O., Mehl, M. J., and Curtarolo, S. AFLOW-XtalFinder: a reliable choice to identify crystalline prototypes. npj Computational Materials, 7(1):30, 2021.

Jain, A. and Bligaard, T. Atomic-position independent descriptor for machine learning of material properties. Physical Review B, 98(21):214112, 2018.

Jain, A., Ong, S. P., Hautier, G., Chen, W., Richards, W. D., Dacek, S., Cholia, S., Gunter, D., Skinner, D., Ceder, G., et al. Commentary: The Materials Project: A materials genome approach to accelerating materials innovation. APL materials, 1(1), 2013.

Jha, D., Choudhary, K., and Tavazza, F. e. a. Enhancing materials property prediction by leveraging computational and experimental data using deep transfer learning. Nat Commun 10, 2019.

Jiao, R., Huang, W., Lin, P., Han, J., Chen, P., Lu, Y., and Liu, Y. Crystal structure prediction by joint equivariant diffusion. Advances in Neural Information Processing Systems, 36, 2024a.

Jiao, R., Huang, W., Liu, Y., Zhao, D., and Liu, Y. Space group constrained crystal generation. arXiv preprint arXiv:2402.03992, 2024b.

Kantorovich, L. Quantum theory of the solid state: an introduction, volume 136. Springer Science & Business Media, 2004.

Klipfel, A., Fregier, Y., Sayede, A., and Bouraoui, Z. Uni-´ fied model for crystalline material generation. arXiv preprint arXiv:2306.04510, 2023.

Kresse, G. and Furthmuller, J. Efficient iterative schemes¨ for ab initio total-energy calculations using a plane-wave basis set. Phys. Rev. B, 54:11169–11186, Oct 1996. doi: 10.1103/PhysRevB.54.11169. URL https://link. aps.org/doi/10.1103/PhysRevB.54.11169.

Kresse, G. and Joubert, D. From ultrasoft pseudopotentials to the projector augmented-wave method. Phys. Rev. B, 59:1758–1775, Jan 1999. doi: 10.1103/PhysRevB. 59.1758. URL https://link.aps.org/doi/10. 1103/PhysRevB.59.1758.

Levy, D., Panigrahi, S. S., Kaba, S.-O., Zhu, Q., Galkin, M., Miret, S., and Ravanbakhsh, S. SymmCD: Symmetry-Preserving Crystal Generation with Diffusion Models. In AIfor Accelerated Materials Design-NeurIPS 2024, 2024.

Lin, Y., Yan, K., Luo, Y., Liu, Y., Qian, X., and Ji, S. Efficient approximations of complete interatomic potentials for crystal property prediction. Proceedings of the 40-th International Conference on Machine Learning, 2023.

Luo, X., Wang, Z., Gao, P., Lv, J., Wang, Y., Chen, C., and Ma, Y. Deep learning generative model for crystal structure prediction. npj Computational Materials, 10(1): 254, 2024.

Malgrange, C., Ricolleau, C., and Schlenker, M. Symmetry and physical properties ofcrystals. Springer, 2014.

Miller, B. K., Chen, R. T., Sriram, A., and Wood, B. M. FlowMM: Generating Materials with Riemannian Flow Matching. ICML 2024; arXiv preprint arXiv:2406.04713, 2024.

Moller, J. J., K¨ orner, W., Krugel, G., Urban, D. F.,¨ and Elsasser, C. Compositional optimization of hard-¨ magnetic phases with machine-learning models. Acta Materialia, 153:53–61, 2018.

Newnham, R. E. Thermal conductivity. In Properties of Materials: Anisotropy, Symmetry, Structure. Oxford University Press, 11 2004. ISBN 9780198520757. doi: 10.1093/oso/9780198520757.003. 0020. URL https://doi.org/10.1093/oso/ 9780198520757.003.0020.

Nong, W., Zhu, R., and Hippalgaonkar, K. CrySPR: A Python interface for implementation of crystal structure pre-relaxation and prediction using machine-learning interatomic potentials. ChemRxiv, 2024. doi: https://doi.org/10.26434/ chemrxiv-2024-r4wnq. URL https://chemrxiv. org/engage/chemrxiv/article-details/ 66b308a501103d79c5fd9b91.

Ong, S. P., Richards, W. D., Jain, A., Hautier, G., Kocher, M., Cholia, S., Gunter, D., Chevrier, V. L., Persson, K. A., and Ceder, G. Python materials genomics (pymatgen): A robust, open-source python library for materials analysis. Computational Materials Science, 68:314–319, 2013.

Perdew, J. P., Burke, K., and Ernzerhof, M. Generalized gradient approximation made simple. Phys. Rev. Lett., 77:3865–3868, Oct 1996. doi: 10.1103/PhysRevLett. 77.3865. URL https://link.aps.org/doi/10. 1103/PhysRevLett.77.3865.

Pyzer-Knapp, E. O., Pitera, J. W., Staar, P. W., Takeda, S., Laino, T., Sanders, D. P., Sexton, J., Smith, J. R., and Curioni, A. Accelerating materials discovery using artificial intelligence, high performance computing and robotics. npj Computational Materials, 8(1):84, 2022.

Riebesell, J., Goodall, R. E., Jain, A., Benner, P., Persson, K. A., and Lee, A. A. Matbench discovery–an evaluation framework for machine learning crystal stability prediction. arXiv preprint arXiv:2308.14920, 2023.

Sinha, A., Jia, S., and Fung, V. Representation-space diffusion models for generating periodic materials. arXiv preprint arXiv:2408.07213, 2024.

Sommer, T., Willa, R., Schmalian, J., and Friederich, P. 3DSC-a dataset of superconductors including crystal structures. Scientific Data, 10(1):816, 2023.

Vaswani, A. Attention is all you need. Advances in Neural Information Processing Systems, 2017.

Wang, A. Y.-T., Kauwe, S. K., Murdock, R. J., and Sparks, T. D. Compositionally restricted attention-based network for materials property predictions. Npj Computational Materials, 7(1):77, 2021.

Wang, Y., Elhag, A. A., Jaitly, N., Susskind, J. M., and Bautista, M. A. Swallowing the bitter pill: Simplified<sup>´</sup> scalable conformer generation. In Forty-first Interna tional Conference on Machine Learning, 2023.

Wang, Z., Chen, A., Tao, K., Han, Y., and Li, J. Matgpt: A vane of materials informatics from past, present, to future. Advanced Materials, 36(6):2306733, 2024.

Wyckoff, R. W. G. The Analytical Expression of the Results of the Theory of Space-groups, volume 318. Carnegie institution of Washington, 1922.

Xie, T. and Grossman, J. C. Crystal graph convolutional neural networks for an accurate and interpretable prediction of material properties. Physical review letters, 120 (14):145301, 2018.

Xie, T., Fu, X., Ganea, O.-E., Barzilay, R., and Jaakkola, T. Crystal diffusion variational autoencoder for periodic material generation. ICLR 2022, arXiv preprint arXiv:2110.06197, 2021.

Yamazaki, S., Nong, W., Zhu, R., Novoselov, K. S., Ustyuzhanin, A., and Hippalgaonkar, K. Multi-property directed generative design of inorganic materials through Wyckoff-augmented transfer learning. arXiv preprint arXiv:2503.16784, 2025.

Yang, J. et al. An introduction to the theory ofpiezoelectricity, volume 9. Springer, 2005.

Yang, M., Cho, K., Merchant, A., Abbeel, P., Schuurmans, D., Mordatch, I., and Cubuk, E. D. Scalable diffusion for materials generation, 2023. URL http://arxiv. org/abs/2311.09235.

Yang, R., Yue, S., Quan, Y., and Liao, B. Crystal symmetry based selection rules for anharmonic phonon-phonon scattering from a group theory formalism. Phys. Rev. B, 103:184302, May 2021. doi: 10.1103/PhysRevB.103. 184302. URL https://link.aps.org/doi/10. 1103/PhysRevB.103.184302.

Zeni, C., Pinsler, R., Zugner, D., Fowler, A., Horton, M.,¨ Fu, X., Wang, Z., Shysheya, A., Crabbe, J., Ueda, S.,´ Sordillo, R., Sun, L., Smith, J., Nguyen, B., Schulz, H., Lewis, S., Huang, C.-W., Lu, Z., Zhou, Y., Yang, H., Hao, H., Li, J., Yang, C., Li, W., Tomioka, R., and Xie, T. A generative model for inorganic materials design. Nature, 639(8055):624–632, Mar 2025. ISSN 1476-4687. doi: 10.1038/s41586-025-08628-5. URL https:// doi.org/10.1038/s41586-025-08628-5.

Zhu, R., Nong, W., Yamazaki, S., and Hippalgaonkar, K. WyCryst: Wyckoff inorganic crystal generator framework. Matter, 2024. ISSN 2590- 2385. doi: https://doi.org/10.1016/j.matt.2024.05.

042. URL https://www.sciencedirect.com/ science/article/pii/S2590238524003059.

## A. Wyckoff representation with fractional coordinates

A crystal can be represented as a space group, a set of WPs and chemical elements occupying them, the fractional coordinates of the WP degrees of freedom, and free lattice parameters. Such representation reduces the number of parameters by an order of magnitude without information loss. For example, see Figure 6.

```txt
Group: I4/mmm (139)
Lattice: a = b = 8.9013, c = 5.1991, α = 90.0, β = 90.0, γ = 90.0
Wyckoff sites:
Nd @ [0.0000 0.0000 0.0000], WP [2a] Site [4/m2/m2/m]
Al @ [0.2788 0.5000 0.0000], WP [8j] Site [mm2.]
Al @ [0.6511 0.0000 0.0000], WP [8i] Site [mm2.]
Cu @ [0.2500 0.2500 0.2500], WP [8f] Site [..2/m]
```

Figure 6. Wyckoff representation of Nd(Al<sub>2</sub>Cu)<sub>4</sub> (mp-974729), variable parameters in bold. If represented as a point cloud, the structure has 13[atoms] × 3[coordinates] + 6[lattice] = 42 parameters; if represented using WPs, it has just 4 continuous parameters (WPs 8i and 8j each have a free parameter, and the tetragonal lattice has two), and 5 discrete parameters (space group number, and WPs for each atom).

## B. WyFormer Description

Structure generation is shown in Figure 7 and described in Algorithm 1; training in Algorithm 2; model itself in Algorithm 3.

## C. Structure generation details

The process of obtaining crystal structures from Wyckoff representations using PyXtal (Fredericks et al., 2021) begins by specifying a space group and defining WPs. PyXtal allows users to input atomic species, stoichiometry, and symmetry preferences. Based on these parameters, PyXtal generates a random crystal structure that respects the symmetry requirements of the space group. Once the initial structure is generated, we then perform energy relaxation using CHGNet. CHGNet is a neural network-based model designed to predict atomic forces and energies, significantly speeding up calculations that would traditionally require density functional theory (DFT). We repeat the process for six random initializations and pick the structure with the lowest energy. Energy distribution among the initializations is presented in Figure 8. Energy relaxation involves optimizing the atomic positions to reach a minimum energy configuration, which represents the most stable form of the material. CHGNet, trained on vast DFT datasets, can efficiently relax crystal structures by adjusting atomic positions to reduce the total energy. This approach ensures that the final structure is not only symmetrical but also physically realistic in terms of energy stability.

For the 2nd structure generation method, DiffCSP++ is a diffusion-based crystal structure prediction model that focuses on generating purportedly stable crystal structures by sampling from an energy landscape in a physically consistent manner. DiffCSP++ generation also starts with PyXtal sampling.

## D. Training computational requirements

Our tests were done on a single NVIDIA RTX 6000 Ada, 24 CPU cores and MP-20 dataset. The results are present in Figure5. We have also tried batched training for next token prediction training, but it just becomes slower without improved

Table 5. WyFormer training resources requirements on the MP-20 dataset.

<table><tr><td>Prediction target</td><td>Time</td><td>Batch size</td><td>Number of epochs</td><td>GPU memory, MiB</td><td>GPU load</td></tr><tr><td>Next token</td><td>11h</td><td>27136</td><td>900k</td><td>2000</td><td>50%</td></tr><tr><td>Formation energy</td><td>26m</td><td>1000</td><td>5.2k</td><td>1700</td><td>45%</td></tr><tr><td>Band gap</td><td>10m</td><td>1000</td><td>3k</td><td>1700</td><td>25%</td></tr></table>

quality. The reason might be that we choose a random known sequence length and part of the token, token permutation, and

![](images/4cb5069010e7119a3725edf9e5cdde66f308237d08cd9d84e8fd972e41699cb1.jpg)  
Figure 7. High-level flowchart of structure generation with WyFormer. In step 1 space group which is sampled from the training data distribution and used as the initial token for WyFormer; in step 2 WyFormer autoregressively generates tokens; in step 3 the Wyckoff representation is converted to JSON and stored. Finally, in step 4, the Wyckoff representation is passed to $\mathrm { D i f f C S P + + / C r y S P R }$ for structure generation as described in Section 2.4

```txt
Algorithm 1 Generation of Crystal Structure using Wyckoff Transformer Model
1: Load Trained Wyckoff Transformer Model
2: Select or sample a space_group
3: Initialize sequence = [space_group]
4: loopShouldEnd ← false
5: current_token_count ← length(sequence)
6: repeat
7: if current_token_count ≥ max_length then
8: loopShouldEnd ← true
9: end if
10: if not loopShouldEnd then
11: Predict element using Model(sequence)
12: if element == STOP then
13: loopShouldEnd ← true
14: else
15: append element to sequence
16: current_token_count ← current_token_count + 1
17: if current_token_count ≥ max_length then
18: loopShouldEnd ← true
19: end if
20: end if
21: end if
22: if not loopShouldEnd then
23: Predict site_symmetry using Model(sequence)
24: if site_symmetry == STOP [Less likely, but possible] then
25: loopShouldEnd ← true
26: else
27: append site_symmetry to sequence
28: current_token_count ← current_token_count + 1
29: if current_token_count ≥ max_length then
30: loopShouldEnd ← true
31: end if
32: end if
33: end if
34: if not loopShouldEnd then
35: Predict enumeration using Model(sequence)
36: if enumeration == STOP [Less likely, but possible] then
37: loopShouldEnd ← true
38: else
39: append enumeration to sequence
40: current_token_count ← current_token_count + 1
41: if current_token_count ≥ max_length then
42: loopShouldEnd ← true
43: end if
44: end if
45: end if
46: until loopShouldEnd = true
47: Convert generated sequence of (element, site_symmetry, enumeration) tokens into a list of {element, Wyckoff position letter} pairs for the chosen space_group.
48: Use pyXtal library with the Wyckoff representation to create an initial 3D crystal structure.
49: Relax the structure a MLIP (CHGNet, etc.), DiffCSP++, or DFT
50: return the crystal structure.
```

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 Wyckoff Transformer Training Algorithm
Require: Training dataset $D_{\text{train}}$ (crystal structures represented as sequences of tokens: space_group + list of [element, site_symmetry, enumeration])
1: Initialize Wyckoff Transformer Model M with random weights
2: Initialize Optimizer O (e.g., SGD)
3: for epoch = 1 to MaxEpochs do
4:    for each crystal structure sequence S in $D_{\text{train}}$ do
5:    $S_{\text{aug}} \leftarrow S$
6:    Randomly shuffle the order of [element, site_symmetry, enumeration] tokens within $S_{\text{aug}}$ {A}ugmentation for permutation invariance
7:    Randomly choose one of the equivalent Wyckoff representations for $S_{\text{aug}}$
8:    pos$_{\text{target}}$ ← Randomly pick a position in $S_{\text{aug}}$ to predict
9:    part$_{\text{target}}$ ← Randomly pick which part of the token (element, site_symmetry, or enumeration) to predict at pos$_{\text{target}}$
10:    Replace part$_{\text{target}}$ at pos$_{\text{target}}$ in $S_{\text{aug}}$ with a MASK token
11:    Also mask any subsequent parts of the token at pos$_{\text{target}}$, remove the tokens after it
12:    $P_{\text{pred}} \leftarrow M(S_{\text{aug}})$ {Forward Pass: Model predicts the masked part}
13:    $V_{\text{actual}} \leftarrow$ the true value of part$_{\text{target}}$ at pos$_{\text{target}}$ in the original $S_{\text{aug}}$
14:    $L \leftarrow$ CrossEntropyLoss($P_{\text{pred}}, V_{\text{actual}}$) {Use multi-class variant if part$_{\text{target}}$ is element}
15:    Calculate gradients ∇L based on the loss L w.r.t. M's parameters
16:    Update M's weights using O(∇L)
17:    end for
18:    Optional: Validate model M's performance on a separate validation dataset D$_{\text{val}}$ periodically.
19:    Optional: Adjust learning rate or implement early stopping based on validation performance.
20: end for
21: return Wyckoff Transformer Model M.
</div>

![](images/95fbe171c6115e0f68684c76a230081ce2fea6db633a54936dd68aabda765fbc.jpg)  
Figure 8. Distribution of CHGNet-predicted energy standard deviation across six random pyXtal initializations for 1000 Wyckoff representations.

## Algorithm 3 Model Forward Pass Algorithm 3 Model Forward Pass

1: Define element embedding layer (lookup table) 2: Define site symmetry embedding layer (lookup table) 3: Define enumeration embedding layer (lookup table) 4: Define space group embedding layer (special encoding + linear layer) 5: Define embedding mixer (linear layer) {Mixes concatenated [element, site symmetry, enumeration] embeddings} 6: Define transformer encoder block (standard Transformer Encoder layers, NO positional encoding) 7: Define element prediction head (Fully-connected Neural Network) 8: Define site symmetry prediction head (Fully-connected Neural Network) 9: Define enumeration prediction head (Fully-connected Neural Network) 10: 11: Function Model Forward (space group token, sequence of wyckoff tokens) 12: space group embedding ← space group embedding layer(space group token) 13: wyckoff embeddings list ← [] 14: for each token in sequence of wyckoff tokens do 15: element emb ← element embedding layer(token.element) 16: site sym emb ← site symmetry embedding layer(token.site symmetry) 17: enum emb ← enumeration embedding layer(token.enumeration) 18: concatenated emb ← concaternate(element emb, site sym emb, enum emb) 19: mixed wyckoff emb ← embedding mixer(concatenated emb) 20: append mixed wyckoff emb to wyckoff embeddings list 21: end for 22: full sequence embeddings ← concatenate(space group embedding, wyckoff embeddings list) 23: transformer output sequence ← transformer encoder block(full sequence embeddings) 24: target scores ← transformer output sequence.last {the masked token is the last one} 25: Optional: target embedding ← concatenate(target embedding, presence vector) 26: if predicting element then 27: predicted probabilities ← element prediction head(target embedding) 28: else if predicting site symmetry then 29: predicted probabilities ← site symmetry prediction head(target embedding) 30: else if predicting enumeration then 31: predicted probabilities ← enumeration prediction head(target embedding) 32: end if 33: return predicted probabilities

\*enumerations\* variant on every batch; this can help to avoid a sharp minimum even when gradients are computed over the whole dataset.

For comparison, training DiffCSP++ took 19.5 hours and 32000 MiB of GPU memory.

## E. Inference speed

We conducted experiments on a machine with NVIDIA RTX 6000 Ada and 24 physical CPU cores. For baselines, we used source code, model hyperparameters and weights published by the authors. Assuming that the downstream costs of structure relaxation by DFT or machine-learning interaction potential are fixed, the inference cost per S.U.N. structure is present in the Figure6.

Table 6. Inference time per S.U.N. structure. When a GPU is running, it also occupies a CPU core, which is taken into account. S.U.N. rates are measured according to DFT stability estimation. CHGNet is not used anywhere, for WyFormerRaw we sample a structure with pyXtal and use it directly as an input for DFT.

<table><tr><td rowspan="2">Method</td><td rowspan="2">S.U.N. (%)</td><td colspan="2">GPU ms per</td><td colspan="2">CPU s per</td></tr><tr><td>structure</td><td>S.U.N.</td><td>structure</td><td>S.U.N.</td></tr><tr><td>WyFormerRaw</td><td>4.8</td><td>0.05</td><td>1.0</td><td>0.105</td><td>2.2</td></tr><tr><td>WyForDiffCSP++</td><td>12.8</td><td>840</td><td>5957</td><td>0.940</td><td>6.7</td></tr><tr><td>DiffCSP</td><td>19.7</td><td>360</td><td>1731</td><td>0.360</td><td>1.73</td></tr><tr><td>DiffCSP++</td><td>7.6</td><td>1250</td><td>14705</td><td>1.35</td><td>15.9</td></tr></table>

Generating a batch of Wyckoff representations takes 25 seconds, of which 5 seconds are spent generating PyTorch tensors, and 20 seconds on decoding them into Python dictionaries containing Wyckoff representations. The latter part has not been optimized. In total, generation takes 0.05 GPU ms and 4.8 CPU ms per structure.

Obtaining unrelaxed structures using pyXtal takes 100 CPU ms / structure.

Relaxing the structure is the most expensive step. DiffCSP++ takes 14 minutes to produce 1000 structures at 840 GPU ms / structure. Note that we modified the code to remove the inference of atom types, so it runs faster compared to the original version. CHGNet: 112 GPU s / structure for MP-20 on NVIDIA A40

## Baselines

• DiffCSP: the authors don’t report speed. On our machine, generating 10000 structures on GPU took 1 hour, at 360 GPU ms per structure.

• DiffCSP++: the authors don’t report speed. On our machine, generating 27135 structures took 6 hours, at 1.25 CPU+GPU seconds per structure

• CrystalFormer; Cao et al. (2024): “It takes 520 seconds to generate a batch size 13,000 crystal samples on a single A100 GPU”, which translates to a generation speed of 40 ms per sample.

• FlowMM: The authors also do not publish inference time or model weights. They claim to be 3x faster than DiffCSP in terms of integration steps.

• WyCryst; Zhu et al. (2024): “Latent space sampling 1 CPU second/2000 structures; PyXtal generation 2 CPU core seconds/structure”

## F. Plots

Figure 10 contains the number of unique elements per structure for MP-20 and novel generated structures.

## G. Energy above hull calculations

For CHGNet, to obtain the $E _ { \mathrm { h u l l } }$ , we firstly constructed the reference convex hull data by querying all 153235 structures from the Materials Project (MP); then, using the pymatgen.analysis.phase diagram sub-module the $E _ { \mathrm { h u l l } }$ for

(a) stable  
![](images/7f615cf68577682a96dcdddce969025aa96ce464bd0da43c5eecbb362bcb1e8d.jpg)  
${ \sf K } _ { 2 } { \sf A s A u S } _ { 3 } ,$ C2 (5)

![](images/9d7683c08287eceb5194a39d84e4fe310236d7651b935686447ffb63bbcccb30.jpg)  
${ \mathsf { C e } } _ { 5 } { \mathsf { B i } } _ { 3 } ,$ P6<sub>3</sub>/mcm (193)

![](images/ab9f155e1b8a0d083098f3e6520ce47f3a9d58b395077ccbc44584326ee84f09.jpg)  
NdSb S  
NdSbS, P4/nmm (129)

![](images/57333f148d6002fc904bea0cfccb85ad8a296237ad57b063a5b2c6a3fb74d828.jpg)  
NdBi<sub>3</sub>, Pm-3m (221)

(b) unstable  
![](images/5789d0a11e96c8b46dbfc161b69bd3241072e475cdba02e8792cb3fca0eacb23.jpg)  
Li<sub>6</sub>Mn<sub>3</sub>O<sub>8</sub>, P1 (1)

![](images/53d0795f1f09deb654a66273e4a3ab9ce09c0428aa93ecb5e578344b4f8d60a4.jpg)

![](images/e43f0d7775b7e360284739e1204f4143f8d37b46754c1962fddb44408f91f35e.jpg)  
$\mathsf { E u C o S i } _ { 3 } ,$ , I4mm (107) ${ \mathsf { C e T } } | { \mathsf { S } } _ { 2 } ,$ R-3m (166)

![](images/0fdceeb012c71ae88929724e04614fe8a0d7c5dc4d34640ea9702f3b6114d1bf.jpg)

![](images/c429d0e90c30d469f1c289139c1d7048d3253645411bd2412c9ef61eaebe31b1.jpg)  
DySeBr, Pnma (62) ${ \mathsf { K } } _ { 2 } { \mathsf { N a A g F } } _ { 6 } ,$ Fm-3m (225)

![](images/f013fac1a42e3e8c73d34ad0121cf3c779724f177f23c45d3301f18d1d90f038.jpg)  
${ \sf N d } _ { 2 } { \sf C l } _ { 3 } ,$ R-3c (167)  
Figure 9. 10 structures generated from WyFormerDiffCSP++ and presented without additional relaxation. The labels contain the chemical formula, followed by the space group symbol in the short Hermann-Mauguin notation, and space group number. To the left 8 structures were randomly chosen from 15 stable structures as validated by DFT calculations, to the right 2 from unstable structures. The solid box lines represent the primitive cell.

![](images/ab2518446996a0438aeaa3ba3b666f39d5028c141e6c43511a02208422e09158.jpg)  
Figure 10. Distribution of the number of unique elements per structure for MP-20 and novel generated structures.

![](images/af4c47a95240bd3b3020cb68fd8c2138a2fa30735f5fccc2e85a49968d05c299.jpg)  
Figure 11. The empirical cumulative density function (ECDF) for root mean squared deviation (RMSD) of DFT-unrelaxed structures from DFT-relaxed counterparts. RMSD is calculated using pymatgen.analysis.StructureMatcher, in which only the RMSD of matched structure pairs is reported. WyFormer/CHGNet and WyCryst/CHGNet refer to the models that use CHGNet-relaxed structures as inputs for DFT relaxations, while WyFormerRaw refers to WyFormer directly using pyxtal-generated unrelaxed structures (Section C).

each entry of generated structure was computed by referencing to the MP convex hull, $E _ { \mathrm { h u l l } } = \operatorname* { m a x } \{ \Delta E _ { i } \}$ , where $\Delta E _ { i }$ is the decomposition energy of any possible path for a structure decomposing into the reference convex hull. For the DFT data we used the MP convex hull $2 0 2 3 - 0 2 \mathrm { - } 0 7 \mathrm { - p p d - m p \cdot p k 1 }$ .gz distributed by matbench-discovery (Riebesell et al., 2023) was used as the reference hull.

## H. DFT details

We use DFT settings from Materials Project https://docs.materialsproject.org/ methodology/materials-methodology/calculation-details/gga+u-calculations/ parameters-and-convergence for structure relaxation and energy computation. In particular, we do GGA and GGA+U calculations with atomate2.vasp.flows.mp. MPGGADoubleRelaxStaticMaker (Ganose et al., 2025), which in turn relies on pymatgen.io.vasp.sets.MPRelaxSet and pymatgen.io.vasp.sets.MPStaticSet (Ong et al., 2013). Computations themselves were done with VASP (Kresse & Furthmuller¨ , 1996) version 5.4.4. with the plane-wave basis set (Kresse & Furthmuller¨ , 1996). The electron-ion interaction is described by the projector augmented wave (PAW) pseudo-potentials (Kresse & Joubert, 1999). The exchange-correlation of valence electrons is treated with the Perdew-Burke-Ernzerhof (PBE) functional within the generalized gradient approximation (GGA) (Perdew et al., 1996).

For a small fraction (1 – 15%) of the generated structures, the DFT failed to converge. We consider such structures to be unstable for the purposes of S.U.N. computation. The effect is especially strong for CrystalFormer, as 13% of the structures it generates are structurally invalid, that is have atoms closer than 0.5 A.<sup>˚</sup>

The 105-sample relaxations used structures as produced by the ML models. For the 10 000-sample run we used CHGNet pre-relaxation to speed up the computations.

The raw total energies computed by DFT were corrected with MaterialsProject2020Compatibility before putting into the PhaseDiagram to obtain the DFT $E _ { \mathrm { h u l l } }$ .

## H.1. DFT setting difference between Materials Project and (Miller et al., 2024)

The settings used by Miller et al. (2024) are not entirely the same as the ones used by the Materials Project, us, and Zeni et al. (2025). Both in the paper (section A.7.) and in the code https://github.com/facebookresearch/ flowmm/blob/6a96aec3b6eba89f6fa07436f0c8837979abb285/scripts\_analysis/dft\_create\_ inputs.py#L43, Miller et al. (2024) refer to using pymatgen.io.vasp.sets.MPRelaxSet, and doing so only once. The Materials Project procedure consists of relaxing all cell and atomic positions two times in consecutive runs, followed by a more precise static calculation https://docs.materialsproject.org/methodology/ materials-methodology/calculation-details.

To estimate the effect and make a direct comparison, in Figure1 we report the S.U.N. obtained from structures relaxed with single MPRelaxSet in (brackets) and our more accurate MPGGADoubleRelaxStaticMaker result without.

## I. Legacy metrics

For completeness sake, in Figure7 we present the metrics computed following the protocol set up by Xie et al. (2021). We would like to again reiterate the issues with it. Firstly, the metrics are negatively correlated with structure novelty, the raison d’etre for material generative models. Secondly, filtering by charge neutrality aka compositional validity means discardingˆ viable structures.

Table 7. Method comparison according the protocol set up by Xie et al. (2021). COV-P depends on the generated sample size, so to compute it we uniformly subsample 1k structures.

(a) Directly using structures produced by the methods, without additional relaxation. Note that CHGNet is an integral part of generating structures with Wyckoff Transformer and WyCryst, so it’s used.

<table><tr><td rowspan="2">Method</td><td colspan="2">Validity (%) ↑</td><td colspan="2">Coverage (%) ↑</td><td colspan="3">Property EMD ↓</td></tr><tr><td>Struct.</td><td>Comp.</td><td>COV-R</td><td>COV-P</td><td> $\rho$ </td><td>E</td><td> $N_{elem}$ </td></tr><tr><td>WyckoffTransformer</td><td>99.60</td><td>81.40</td><td>98.77</td><td>95.94</td><td>0.39</td><td>0.078</td><td>0.081</td></tr><tr><td>WyFormerDiffCSP++</td><td>99.80</td><td>81.40</td><td>99.51</td><td>95.81</td><td>0.36</td><td>0.083</td><td>0.079</td></tr><tr><td>DiffCSP++</td><td>99.94</td><td>85.13</td><td>99.67</td><td>95.71</td><td>0.31</td><td>0.069</td><td>0.399</td></tr><tr><td>CrystalFormer</td><td>93.39</td><td>84.98</td><td>99.62</td><td>94.56</td><td>0.19</td><td>0.208</td><td>0.128</td></tr><tr><td>SymmCD</td><td>100.00</td><td>86.27</td><td>99.50</td><td>94.82</td><td>0.06</td><td>0.160</td><td>0.402</td></tr><tr><td>WyCryst</td><td>99.90</td><td>82.09</td><td>99.63</td><td>96.16</td><td>0.44</td><td>0.330</td><td>0.322</td></tr><tr><td>DiffCSP</td><td>100.00</td><td>83.20</td><td>99.82</td><td>96.84</td><td>0.35</td><td>0.095</td><td>0.347</td></tr><tr><td>FlowMM</td><td>96.87</td><td>83.11</td><td>99.73</td><td>95.59</td><td>0.12</td><td>0.073</td><td>0.094</td></tr></table>

(b) All structures have been relaxed with CHGNet. Note that for some models we didn’t compute CHNet relaxation for all the structures, so the sample size is smaller.

<table><tr><td rowspan="2">Method</td><td colspan="2">Validity (%) ↑</td><td colspan="2">Coverage (%) ↑</td><td colspan="3">Property EMD ↓</td></tr><tr><td>Struct.</td><td>Comp.</td><td>COV-R</td><td>COV-P</td><td>ρ</td><td>E</td><td> $N_{\text{elem}}$ </td></tr><tr><td>WyckoffTransformer</td><td>99.60</td><td>81.40</td><td>98.77</td><td>95.94</td><td>0.39</td><td>0.078</td><td>0.081</td></tr><tr><td>WyTransDiffCSP++</td><td>99.70</td><td>81.40</td><td>99.26</td><td>95.85</td><td>0.33</td><td>0.070</td><td>0.078</td></tr><tr><td>DiffCSP++</td><td>100.00</td><td>85.80</td><td>99.42</td><td>95.48</td><td>0.13</td><td>0.036</td><td>0.453</td></tr><tr><td>CrystalFormer</td><td>89.92</td><td>84.88</td><td>99.87</td><td>95.45</td><td>0.19</td><td>0.139</td><td>0.119</td></tr><tr><td>SymmCD</td><td>95.49</td><td>85.86</td><td>99.19</td><td>96.05</td><td>0.32</td><td>0.095</td><td>0.392</td></tr><tr><td>WyCryst</td><td>99.90</td><td>82.09</td><td>99.63</td><td>96.16</td><td>0.44</td><td>0.330</td><td>0.322</td></tr><tr><td>DiffCSP</td><td>100.00</td><td>82.50</td><td>99.64</td><td>95.18</td><td>0.46</td><td>0.075</td><td>0.321</td></tr><tr><td>FlowMM</td><td>100.00</td><td>82.83</td><td>99.71</td><td>95.83</td><td>0.17</td><td>0.046</td><td>0.093</td></tr></table>

## J. Template Novelty and Diversity

To asses the impact of template novelty on the diversity of the generated data can be assessed by evaluating the number of unique structures as the function of the total dataset size. We sampled 118k examples from the model with the lowest template novelty, DiffCSP++, and the highest, WyFormer. We present the number of unique samples as a function of th generated sample size in Figure 12. DiffCSP++ uniqueness is clearly lower; due to its high inference costs (see Appendix 6), we were unable to prepare a larger sample.

![](images/c8e454b89f9ca1ed23a9c4c08e7d33a3165a53ee7f757ac917c9de812694849e.jpg)

![](images/129567670062f99104ecdd845d6b3c4fee5f4d3f3527e2bd5e07c1831e8681a6.jpg)  
Figure 12. Fraction of unique structures and total number of unique structures as a function of sample size. For Wyckoff Transformer we used only the Wyckoff representations for uniqueness assessment, meaning that the uniqueness is likely to be slightly underestimated.

## K. Evaluation on MP-20 binary & ternary

Comparison of WyFormer to WyCryst is presented in tables 8 and 9. Both models were trained on a subset of MP-20 training data containing only binary and ternary structures, and similarly selected subset of MP-20 testing dataset is used as the reference for property distributions. All generated structures were relaxed with CHGNet.

WyFormer outperforms WyCryst across the board. S.U.N. values are close, but this is achieved by WyCryst sacrificing sample diversity and property similarity metrics, with about half of the generated structures already existing in the training dataset.

Table 8. Evaluation of the methods according to the symmetry metrics. Aside from Template Novelty, metrics are computed only using novel structurally valid structures. Stability estimated with CHGNet.

<table><tr><td>Method</td><td>Template Novelty (%) ↑</td><td>P1 (%) ref = 1.7</td><td>Space Group  $\chi^2 \downarrow$ </td><td>S.S.U.N. (%) ↑</td></tr><tr><td>WyFormer</td><td>25.63</td><td>1.43</td><td>0.224</td><td>37.9</td></tr><tr><td>WyCryst</td><td>18.51</td><td>4.79</td><td>0.815</td><td>35.2</td></tr></table>

Table 9. Evaluation of the methods according to validity and property distribution metrics. Following the reasoning in Section 3.1.2, we apply filtering by novelty and structural validity, and do not discard structures based on compositional validity. Validity is also computed only for novel structures. Stability estimated with CHGNet.

<table><tr><td rowspan="2">Method</td><td rowspan="2">Novelty(%)↑</td><td colspan="2">Validity (%) ↑</td><td colspan="2">Coverage (%) ↑</td><td colspan="3">Property EMD ↓</td><td rowspan="2">S.U.N.(%) ↑</td></tr><tr><td>Struct.</td><td>Comp.</td><td>COV-R</td><td>COV-P</td><td>ρ</td><td>E</td><td> $N_{elem}$ </td></tr><tr><td>WyFormer</td><td>91.19</td><td>99.89</td><td>77.28</td><td>98.90</td><td>96.75</td><td>0.83</td><td>0.064</td><td>0.084</td><td>38.4</td></tr><tr><td>WyCryst</td><td>52.62</td><td>99.81</td><td>75.53</td><td>98.85</td><td>89.27</td><td>1.35</td><td>0.128</td><td>0.003</td><td>36.6</td></tr></table>

## L. Hyperparameters

L.1. Next token prediction MP-20

Model:

• WP representation: Site symmetry + enumeration

• Element embedding size: 16

• Site symmetry embedding size: 16

• Site enumerations embedding size: 8

• Number of fully-connected layers: 3

• Number of attention heads: 4

• Dimension of feed–forward layers inside Encoder: 128

• Dropout inside Encoder: 0.2

• Number of Encoder layers: 3

Optimizer:

• Loss function: Cross Entropy, multi-class for element, single-class for other token parts, no averaging

• Batch size: 27136 (full MP-20 train)

• Optimizer: SGD

• Initial learning rate: 0.2

• Scheduler: ReduceLROnPlateau

• Scheduler patience: $2 \times 1 0 ^ { 4 }$ epochs

• Early stopping patience: 10<sup>5</sup> epochs of no improvement in validation loss

• clip grad norm: max norm=2

## L.2. Energy prediction MP-20

Model:

• WP representation: Site symmetry + harmonics

• Element embedding size: 32

• Site symmetry embedding size: 64

• Harmonics vector size: 12

• Embedding dropout: 0.03

• Number of fully-connected layers: 3

• Fully-connected dropout: 0

• Number of attention heads: 4

• Dimension of feed–forward layers inside Encoder: 128

• Dropout inside Encoder: 0.1

• Number of Encoder layers: 4

## Optimizer:

• Loss function: Mean squared error (MSE), averaged over batch

• Batch size: 1000

• Optimizer: Adam

• Initial learning rate: 0.001

• Scheduler: ReduceLROnPlateau

• Scheduler patience: 200 epochs

• Scheduler factor: 0.5

• Early stopping patience: 10<sup>3</sup> epochs of no improvement in validation loss

• clip grad norm: max norm=2

## L.3. Band gap prediction MP-20

## Model:

• WP representation: Site symmetry + harmonics

• Element embedding size: 32

• Site symmetry embedding size: 64

• Harmonics vector size: 12

• Embedding dropout: 0.05

• Number of fully-connected layers: 3

• Fully-connected dropout: 0.03

• Number of attention heads: 4

• Dimension of feed–forward layers inside Encoder: 128

• Dropout inside Encoder: 0.2

• Number of Encoder layers: 1

## Optimizer:

• Loss function: Mean squared error (MSE), averaged over batch

• Batch size: 1000

• Optimizer: Adam

• Initial learning rate: 0.001

• Scheduler: ReduceLROnPlateau

• Scheduler patience: 200 epochs

• Scheduler factor: 0.5

• Early stopping patience: 10<sup>3</sup> epochs of no improvement in validation loss

• clip grad norm: max norm=2

## M. Fine-tuning LLM with Wyckoff representation

To challenge Wyckoff Transformer’s architecture, we compared it with pre-trained language models that were used in vanilla mode as well as after fine-tuning, essentially combining approach by Gruver et al. (2024) with Wyckoff representation. We explored two different textual representations of crystals corresponding to a given space group:

• Naive, which contains the specifications of atoms at particular symmetry groups encoded by Wyckoff symmetry labels: Na at a, Na at a, Na at a, Mn at a, Co at a, Ni at a, O at a, O at a, O at a, O at a, O at a, O at a

• Augmented, which contains the specifications of atom types with its’ symmetries and site enumerations: Na @ m @ 0, Na @ m @ 0, Na @ m @ 0, Mn @ m @ 0, Co @ m @ 0, Ni @ m @ 0, O @ m @ 0, O @ m @ 0, O @ m @ 0, O @ m @ 0, O @ m @ 0, O @ m @ 0, where the set of valid symmetries is: [’2.22’, ’4/mmm’, ’1’, ’-3..’, ’6mm’, ’m-3m’, ’2’, ’3mm’, ’.m’, ’-6mm2m’, ’4mm’, ’.32’, ’322’, ’.2/m.’, ’-1’, ’.m.’, ’..m’, ’m.2m’, ’.3m’, ’3m’, ’m2m.’, ’2mm’, ’-32/m.’, ’2..’, ’..2’, ’.3.’, ’2/m’, ’-43m’, ’4/mm.m’, ’.2.’, ’2/m2/m.’, ’23.’, ’222’, ’m..’, ’mm.’, ’-3.’, ’m-3.’, ’3.’, ’4/m..’, ’.-3m’, ’2m.’, ’-32/m’, ’-42m’, ’m.mm’, ’4..’, ’m.m2’, ’422’, ’32.’, ’22.’, ’-622m2’, ’3m.’, ’.-3.’, ’mmm..’, ’222.’, ’mm2..’, ’-4m2’, ’2/m..’, ’mm2’, ’-3m2/m’, ’-4m.2’, ’2mm.’, ’3..’, ’-42.m’, ’..2/m’, ’4m.m’, ’-4..’, ’6/mm2/m’, ’m2m’, ’m2.’, ’2.mm’, ’mmm.’, ’mmm’, ’32’, ’m’, ’-6..’]

We fine-tuned the OpenAI chatGPT-4o-mini-2024-07-18 model using different representations and compared it with the vanilla OpenAI gpt-4o-2024-08-06 model. For each of the cases prompt looked like: Provide example of a material for spacegroup number X. The table below contains details of the model training:

<table><tr><td>Model</td><td>Base Model</td><td>Representation</td><td>Hyperparameters</td><td>Training Time</td><td>Inference Time</td><td>Number of Parameters</td></tr><tr><td>WyLLM-vanilla</td><td>gpt-4o-2024-08-06</td><td>Naive</td><td>-</td><td>-</td><td>74m</td><td>≈ 200B</td></tr><tr><td>WyLLM-naive</td><td>gpt-4o-mini-2024-07-18</td><td>Naive</td><td>epochs: 1, batch: 24, learning rate multiplier: 1.8</td><td>51m</td><td>51m</td><td>≈ 8B</td></tr><tr><td>WyLLM-site-symmetry</td><td>gpt-4o-mini-2024-07-18</td><td>Site Symmetry</td><td>epochs: 1, batch: 24, learning rate multiplier: 1.8</td><td>95m</td><td>37m</td><td>≈ 8B</td></tr></table>

Table 10. Comparison of different models and their characteristics. Number of parameters is not known exactly and is taken from public sources as an approximate estimation. For reference, WyFormer has 150k parameters.

Both training and inference times were measured using batch job execution on OpenAI’s cloud. The fine-tuned model returned a JSON string that was easy to parse, while the vanilla model required additional parsing of its output.

Comparison the WyFormer to WyLLM is present in Figure11. When fine-tuned, an LLM using Wyckoff representations shows similar performance to WyFormer – at a much greater computational cost. Using site symmetries instead of Wyckoff letters doesn’t unequivocally increase the LLM performance, a possible explanation is that since this representation is our original proposition, the LLM is less able to take advantage of pre-training that contained letter-based Wyckoff representations. Without fine-tuning, the majority of LLM outputs are formally invalid, and the distribution of the valid ones doesn’t match MP-20.

## N. Ablation study: letters vs site symmetries

To evaluate the effect of using a representation based on site symmetry, as opposed on Wyckoff letters, we trained a WyFormer model with the same hyperparameters, but using a Wyckoff letters, and not site symmetry + enumeration representation. The letter-based variant underperforms, as show in Figure12.

Table 11. Comparison for WyFormer to different variant of WyLLM. All structures have been relaxed with DiffCSP++. Sample size is 1000 structures per model. The metrics described in Section 3.1.2. nan is placed where the generated structures contained a rare element that crashed the property computation code. Wyckoff Validity refers to the percentage of the generated outputs that are valid Wyckoff representations. Aside from LLM-specific problems, such as non-existent elements, a Wyckoff representation can be invalid if it places several atoms at Wyckoff position without degrees of freedom, or refers to Wyckoff positions that do not exist in the space group. Stabilit computed with DFT.

<table><tr><td rowspan="2">Method</td><td rowspan="2">Novelty(%) ↑</td><td colspan="2">Validity (%) ↑</td><td colspan="2">Coverage (%) ↑</td><td colspan="3">Property EMD ↓</td></tr><tr><td>Struct.</td><td>Comp.</td><td>COV-R</td><td>COV-P</td><td>ρ</td><td>E</td><td> $N_{elem}$ </td></tr><tr><td>WyFormer</td><td>89.50</td><td>99.66</td><td>80.34</td><td>99.22</td><td>96.79</td><td>0.67</td><td>0.050</td><td>0.098</td></tr><tr><td>WyLLM-naive</td><td>94.67</td><td>99.79</td><td>82.89</td><td>98.72</td><td>94.97</td><td>0.39</td><td>0.067</td><td>0.015</td></tr><tr><td>WyLLM-vanilla</td><td>95.59</td><td>99.82</td><td>88.75</td><td>94.46</td><td>59.67</td><td>2.23</td><td>0.234</td><td>0.253</td></tr><tr><td>WyLLM-site-symmetry</td><td>89.58</td><td>99.89</td><td>83.89</td><td>99.44</td><td>96.32</td><td>0.29</td><td>nan</td><td>0.039</td></tr></table>

<table><tr><td>Method</td><td>Wyckoff Validity (%) ↑</td><td>Novel Unique Templates (#) ↑</td><td>P1 (%) ref = 1.7</td><td>Space Group  $\chi^2 \downarrow$ </td><td>S.U.N. % ↑</td><td>S.S.U.N. % ↑</td></tr><tr><td>WyFormer</td><td>97.8</td><td>186</td><td>1.46</td><td>0.212</td><td>22.2</td><td>21.3</td></tr><tr><td>WyLLM-naive</td><td>94.9</td><td>237</td><td>1.38</td><td>0.167</td><td>11.7</td><td>11.7</td></tr><tr><td>WyLLM-vanilla</td><td>28.7</td><td>87</td><td>2.03</td><td>0.621</td><td></td><td></td></tr><tr><td>WyLLM-site-symmetry</td><td>89.6</td><td>191</td><td>2.24</td><td>0.158</td><td></td><td></td></tr></table>

<table><tr><td>Method/Metric</td><td>Novel Unique Templates (#) ↑</td><td>P1 (%) ref = 1.7</td><td>Space Group  $\chi^2 \downarrow$ </td><td>S.U.N. % ↑</td><td>S.S.U.N. % ↑</td></tr><tr><td>WyFormerDiffCSP++</td><td>186</td><td>1.46</td><td>0.21</td><td>22.2</td><td>21.1</td></tr><tr><td>WyFormer-letters-DiffCSP++</td><td>250</td><td>1.16</td><td>0.21</td><td>16.0</td><td>16.0</td></tr></table>

Table 12. WyFormer using Wyckoff letters (WyFormer-letters-DiffCSP++) vs WyFormer using site symmetry+enumeration (WyFormerDiffCSP++)

## O. Performance analysis of encoding WPs with spherical harmonics

To assess the impact of spherical harmonics we compare the performance of models with the same set of hyperparameters for the property prediction task on MP-20, leaving generative performance comparison for the future work. The results are presented in Figure13, hyperparameters in Figure14.

Table 13. Performance of WyFormer with different representation. The values are slightly different from Figure3, as there we have tuned hyperparameters.

<table><tr><td>Representation</td><td>Energy MAE, meV</td><td>Band Gap MAE, meV</td></tr><tr><td>Site symmetry only</td><td>31.7</td><td>247.8</td></tr><tr><td>Wyckoff letter</td><td>30.5</td><td>234.0</td></tr><tr><td>Site symmetry &amp; Enumeration</td><td>30.7</td><td>244.1</td></tr><tr><td>Site symmetry &amp; Harmonics</td><td>29.7</td><td>238.7</td></tr><tr><td colspan="3"></td></tr><tr><td colspan="2">Parameter</td><td>Value</td></tr><tr><td colspan="2">Element embedding size</td><td>16</td></tr><tr><td colspan="2">Wyckoff letter embedding size</td><td>27</td></tr><tr><td colspan="2">Site symmetry embedding size</td><td>16</td></tr><tr><td colspan="2">Site enumerations embedding size</td><td>7</td></tr><tr><td colspan="2">Harmonic vector length</td><td>12</td></tr><tr><td colspan="2">Batch size</td><td>500</td></tr><tr><td colspan="2">Number of fully-connected layers</td><td>3</td></tr><tr><td colspan="2">Number of attention heads</td><td>4</td></tr><tr><td colspan="2">Dimension of feed-forward layers inside Encoder</td><td>128</td></tr><tr><td colspan="2">Dropout inside Encoder</td><td>0.2</td></tr><tr><td colspan="2">Number of Encoder layers</td><td>3</td></tr></table>

Table 14. Hyperparameters used in the ablation study.

## P. Sampling harmonic-encoded WPs

WP harmonic representation is a real-valued vector. But for each space group it can only take up to 8 possible values, so learning the full distribution of such vectors is not necessary. We tried the following procedure:

1. Take the harmonic representations of all the WPs in all space group

2. Use K-means clustering to find 8 cluster centers.

3. Separately for each space group, assign harmonic labels to each enumeration:

(a) Compute the Euclidean distances between all cluster centers and all WPs in the SG

(b) Choose the smallest distance. Assign the WP to the corresponding cluster, remove WP and the cluster center from consideration.

(c) Repeat until all WPs are assigned

This way all we obtain a discrete prediction target with one-to-one mapping with enumerations, but where physically-similar values are grouped together. Experimentally, however, this modification reduces performance. When predicting spherical harmonics clusters, S.U.N. based on 1k CHGNet-relaxed structures was 34.0% as compared to 36.6% for enumerations-based model; S.U.N. based on 105 DFT structures S.U.N. was 19.1% vs 22.2%.

## Q. Superconductor critical temperature prediction

We used WyFormer to predict the critical temperature in superconductors on the 3DSC dataset (Sommer et al., 2023); obtained test MLSE of 0.81

## R. Token analysis

## R.1. WyFomer tokens

Tokens are formed from three parts: (element, site symmetry, enumeration), for example: (O, .m., 0). Considering all choices of space group Euclidean normalizer, there are 10904 unique tokens in MP-20. The distribution for MP-20 is present in Figure 13; for MPTS-52 in Figure 14.

![](images/c3a1111fcb674e1c4a9099ccd9cac48aefb43a29e567fd71a29918e1b3d5d876.jpg)

Token frequency distribution in MP-20 for 10901 tokens with frequency < 0.  
![](images/d6cb3775293fecd2ac5aa426c9dcc2cda73d6a16cd085991470cd5b623cc4275.jpg)  
Figure 13. Distribution of tokens in MP-20

![](images/15b9bfc97af0657dc7e31bcbaa0c3999db5147ab5e97eff63a76be20108ad0f6.jpg)

Token frequency distribution in MPTS-52 for 11066 tokens with frequency < 0  
![](images/8f599540b340712694a37895634b690d178ea94bea4a5f39f94161cd446c0979.jpg)  
Figure 14. Distribution of tokens in MPTS-52

## R.2. Template tokens

In this section, we consider a different token structure (space group number, site symmetry, enumeration) , which we will call template token. It does not correspond to token structure inside WyFormer, but the analysis of such tokens is interesting from the template novelty point of view. Considering all choices of space group Euclidean normalizer, there are 1047 unique template tokens in MP-20. The distribution is plotted in Figure 15. Wyckoff Transformer generates templates tokens not present in the training and validation datasets. For sample size of 9046 it produced 20 new template tokens; for comparison, the similarly-sized test dataset contains 21 new template tokens.

![](images/2c1c59f21ed94e60ff77d2f242549b050d62602d81038531e7250761f6ec6997.jpg)

Template token frequency distribution in MP-20 for 1033 tokens with frequency < 0.01  
![](images/afc41e6f6ef72e08a3b44d6d259ebc476be631db9a24420698606257494bb317.jpg)  
Figure 15. Distribution of template tokens in MP-20

## S. Comparison of enumerations for full Space groups

Figure 16.

Wyckoff Positions: Groups 3 & 84 (P4₂/m) with Enumeration

<table><tr><td rowspan="2">Wyckoff Letter</td><td colspan="4">Group 3 (P2)</td><td colspan="4">Group 84 ( $P4_2/m$ )</td></tr><tr><td>Mult.</td><td>Site Sym.</td><td>Enum.</td><td>Coordinates</td><td>Mult.</td><td>Site Sym.</td><td>Enum.</td><td>Coordinates</td></tr><tr><td>a</td><td>1</td><td>2</td><td>0</td><td>(0,y,0)</td><td>2</td><td>2/m..</td><td>0</td><td>(0,0,0), (0,0,1/2)</td></tr><tr><td>b</td><td>1</td><td>2</td><td>1</td><td>(0,y,1/2)</td><td>2</td><td>2/m..</td><td>1</td><td>(1/2,1/2,0), (1/2,1/2,1/2)</td></tr><tr><td>c</td><td>1</td><td>2</td><td>2</td><td>(1/2,y,0)</td><td>2</td><td>2/m..</td><td>2</td><td>(0,1/2,0), (1/2,0,1/2)</td></tr><tr><td>d</td><td>1</td><td>2</td><td>3</td><td>(1/2,y,1/2)</td><td>2</td><td>2/m..</td><td>3</td><td>(0,1/2,1/2), (1/2,0,0)</td></tr><tr><td>e</td><td>2</td><td>1</td><td>0</td><td>(x,y,z), (-x,y,-z)</td><td>2</td><td>-4..</td><td>0</td><td>(0,0,1/4), (0,0,3/4)</td></tr><tr><td>f</td><td>-</td><td>-</td><td>-</td><td>-</td><td>2</td><td>-4..</td><td>1</td><td>(1/2,1/2,1/4), (1/2,1/2,3/4)</td></tr><tr><td>g</td><td>-</td><td>-</td><td>-</td><td>-</td><td>4</td><td>2..</td><td>0</td><td>(0,0,z), (0,0,z+1/2), (0,0,-z), (0,0,-z+1/2)</td></tr><tr><td>h</td><td>-</td><td>-</td><td>-</td><td>-</td><td>4</td><td>2..</td><td>1</td><td>(1/2,1/2,z), (1/2,1/2,z+1/2), (1/2,1/2,-z), (1/2,1/2,-z+1/2)</td></tr><tr><td>i</td><td>-</td><td>-</td><td>-</td><td>-</td><td>4</td><td>2..</td><td>2</td><td>(0,1/2,z), (1/2,0,z+1/2), (0,1/2,-z), (1/2,0,-z+1/2)</td></tr><tr><td>j</td><td>-</td><td>-</td><td>-</td><td>-</td><td>4</td><td>m..</td><td>0</td><td>(x,y,0), (-x,-y,0), (-y,x,1/2), (y,-x,1/2)</td></tr><tr><td>k</td><td>-</td><td>-</td><td>-</td><td>-</td><td>8</td><td>1</td><td>0</td><td>(x,y,z), (-x,-y,z), (-y,x,z+1/2), (y,-x,z+1/2), (-x,-y,-z), (x,y,-z), (y,-x,-z+1/2), (-y,x,-z+1/2)</td></tr></table>

Figure 16. Different WPs can have a common site symmetry. In this case, they differ in coordinates. The corresponding column indicates the triples of coordinates of all the included atoms, where x, y, and z are the unfixed parameters that change from 0 to 1. Such collisions could be resolved using letters. However, as seen in the table, letters are not connected to symmetries and differ significantly between space groups. Therefore, we use an approach that numbers positions within a group of WPs with the same site symmetry. The ordering is performed in accordance with (Aroyo et al., 2006).