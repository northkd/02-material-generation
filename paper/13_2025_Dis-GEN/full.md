# Dis-GEN: Disordered crystal structure generation

Martin Hofmann Petersen<sup>1</sup>\*, Ruiming Zhu<sup>2</sup>, Haiwen Dai<sup>2,3</sup>, Savyasanchi Aggarwal<sup>3,4</sup>, Nong Wei<sup>2</sup>, Andy Paul Chen<sup>2</sup>, Arghya Bhowmik<sup>1</sup>, Juan Maria Garcia Lastra<sup>1</sup> and Kedar Hippalgaonkar<sup>2,3</sup>\*

1 Technical University of Denmark, Department of Energy Conversion and Storage, Lyngby, 2800, Denmark

2 School of Materials Science and Engineering, Nanyang Technological University, 50 Nanyang Avenue, Singapore, 639798, Singapore

3 Institute of Materials Research and Engineering, A\*STAR, 2 Fusionopolis Way, Singapore, 138634, Singapore

4 Department of Chemistry, University College London, 20 Gordon St, London, WC1H 0AJ, United Kingdom

E-mail: mahpe@dtu.dk,kedar@ntu.edu.sg

Abstract. A wide range of synthesized crystalline inorganic materials exhibit compositional disorder, where multiple atomic species partially occupy the same crystallographic site. As a result, the physical and chemical properties of such materials are dependent on how the atomic species are distributed among the corresponding symmetrical sites, making them exceptionally challenging to model using computational methods. For this reason, existing generative models cannot handle the complexities of disordered inorganic crystals. To address this gap, we introduce Dis-GEN, a generative model based on an empirical equivariant representation, derived from theoretical crystallography methodology. Dis-GEN is capable of generating symmetry-consistent structures that accommodate both compositional disorder and vacancies. The model is uniquely trained on experimental structures from the Inorganic Crystal Structure Database (ICSD) - the world’s largest database of identified inorganic crystal structures. We demonstrate that Dis-GEN can efectively generate disordered inorganic materials while preserving crystallographic symmetry throughout the generation process. This approach provides a critical check point for the systematic exploration and discovery of disordered functional materials, expanding the scope of generative modeling in materials science.

## 1. Introduction

The discovery of new materials plays a vital role in numerous fields of science and is crucial to develop the next generation of materials. As crystals are the foundation of various materials, crystal structure prediction (CSP) greatly influences future discovery of new materials. Traditionally, the idea of CSP is to return a 3D structure of a compound based on its composition[1]. The ability to accurately and eficiently generate these structures paves the way for the discovery and design of new materials, thereby having considerable impact in many scientific fields[2]. Recent advances in CSP within the inorganic crystal domain has encouraged the use of generative models for exploring this vast material space. Various strategies have been utilized, such as Variational autoencoders (VAE)[3], difusion models[4, 5, 6, 7], transformer models[8, 9], flow-based crystal generative models[10, 11], and generative adversarial networks (GAN)[12]. All of these have shown promising results in the inverse design of inorganic crystalline materials.

Despite the relative success of these models, they all rely on graph-based or invertible feature representations of atoms occupying symmetry-defined sites in the unit cell (the repeating periodic unit) of a crystalline solid. Such representations are unfeasible when describing inorganic crystal structures with site disorder, where (1) either certain sites are occupied randomly by diferent atomic species, or (2) some atomic sites are unoccupied (vacancies) causing imperfections in the crystal. Such disordered inorganic crystals are a crucial consideration as they are very common in functional materials, with ion-mixing or doping strategies being widely applied to enhance functional properties and stability in materials. Examples include solid solutions like the famous Mas/Oregon blue pigment $\mathrm { Y I n } _ { 1 - x } \mathrm { M n } _ { x } \mathrm { O } _ { 3 } [ 1 3 ]$ , many perovskite-structured materials with cation substitutions[14, 15], fast-ion conductors (e.g. α-AgI where the mobile ions occupy multiple sites within the lattice)[16], doped thermoelectric materials like $( \mathrm { P b } \mathrm { T e } ) _ { 1 - x } ( \mathrm { P b } \mathrm { S e } ) _ { x } [ 1 7 ]$ , as well as electrodes for batteries[18, 19].

To describe such ubiquitous disordered inorganic crystals computationally, it is often necessary to use multiple repetitions of the unit cell, called ”supercells”. This approach enables the partial occupation of atoms to be distributed among the corresponding symmetrical sites. However, this method, due to inherent randomness in assigning the partial occupancy to the symmetrical sites of the finite-sized supercell, fails to accurately capture the true nature of the disorder in the crystal structure. To account for issue, traditionally, disordered inorganic crystals are modeled with linear clustering methods, along with Monte-Carlo methods[20, 21]. This approach aims to sample the entire configurational space of the supercell, generating a representative set of supercells with various assignments of the partial occupancy to the symmetrical sites. These sampled configurations approximate the nature of the disordered crystal structure.

Two primary challenges associated with using this method, especially when aligned with generative models, are: (1) the need to generate hundreds of supercells to describe a single disordered crystal structure, and (2) the breakdown of symmetry in the crystal structure upon assigning partial occupancy to specific sites, complicating the cell’s representation. For smaller cases, it is possible to train a generative model on a sample set of supercells, as demonstrated in[22] and[6]. However, generalizing such models to encompass the diverse range of inorganic disordered crystals is impractical.

A more appropriate approach is to cluster all symmetry-equivalent atomic sites in the crystal structure together, and treat each group of sites independently. This approach enables the explicit modeling of partial occupancies while preserving the sitesymmetry associated with each group of crystallographically-equivalent positions, known as Wyckof sites. In this work, we present Dis-GEN, a framework for representing disordered inorganic crystals based on Wyckof sites. Our framework enables the training of a VAE model to achieve CSP for disordered crystals. This representation explicitly incorporates partial occupancies of atomic species by encoding both space group symmetries and Wyckof site symmetries. In our framework, equivariance is defined empirically: any spatial operation—such as rotation or translation—that alters the Wyckof-based encoding is efectively captured by the symmetry and reflected in the model’s reconstruction behavior. Additionally, the model exhibits invariance in predictive tasks, as global spatial operations do not change the physical properties or symmetry information of the crystal structure. In this paper, we start by introducing the representation of disordered crystal structures, followed by the VAE used for generating the structures, and finally the reconstruction and evaluation error.

## 2. Crystal representation

## 2.1. Crystal description

Crystals are highly structured solid materials defined by a repeated arrangement of atoms in space[23]. The atomic pattern that periodically repeats itself is called a motif. The parallelepiped containing the motif, which defines each periodicity in the 3D space of the motif, is called a unit cell. A $( u \times v \times w ) | u , v , w \in \mathbb { N }$ repetition of the unit cell is called a supercell. Theoretical crystallography has developed methods to systemically describe the endless combinations of crystals using lattice parameters, space groups and Wyckof sites.

A lattice Λ is an infinite set of points defined by the sum of a set of linearly independent primitive lattice vectors, $\begin{array} { r } { \vec { \mathbf { a } } _ { i } \in \mathbb { R } ^ { n } \colon \Lambda = \{ R _ { [ m _ { i } ] } ^ { n } = \sum _ { i } ^ { n } m _ { i } \vec { \mathbf { a } } _ { i } \} } \end{array}$ , where $m _ { i } \in \mathbb { Z }$ In 3D, the lattice can be described by the repeated motif and $6$ parameters: $a , b , c$ determines the length of each dimension and $\alpha , \beta , \gamma$ determines the angle between each dimension[24].

Space groups describe the symmetry operations that the crystal can undergo while preserving the motif within the crystal lattice. This is described as a tuple $( \mathbf { S } , \vec { \mathbf { t } } )$ , with $\mathbf { S } \in \mathbb { R } ^ { n \times n }$ being the symmetry matrix and $\vec { \mathbf { t } } \in \mathbb { R } ^ { n }$ being the translation vector. An atomic position maps ${ \vec { \mathbf { x } } } \in \mathbb { R } ^ { n }$ a vector to $\mathbf { S } \vec { \mathbf { x } } + \vec { \mathbf { t } } .$ In 3D, all space groups are numbered into 230 types, with the first group considered the unsymmetrical group[23, 25].

The complete crystal pattern can be reconstructed from the motif and the unit cell, and thus it is suficient to focus on the atoms inside a restricted space[25].

Definition 1 For a space group $\mathcal { G }$ acting on three-dimensional space, $\mathbb { E } ^ { 3 }$ the (infinite) set:

$$
\mathcal {O} = \mathcal {G} (X) := \{g (X) | g \in \mathcal {G} \}
$$

is called the orbit of X under G. The orbit of point X is the smallest subset of $\mathbb { E } ^ { 3 }$ that contains X and is closed under the action of G.

Every point in $\mathbb { E } ^ { 3 }$ belongs to exactly one orbit within the space group. The orbit partitions the direct space into disjoint subsets, meaning that an orbit is completely defined by its point in the unit cell, as translating the unit cell by the space group symmetry covers $\mathbb { E } ^ { 3 }$ . To account for the case where two symmetry operations map X into the same point, we define subsets within the space group, termed site-symmetry groups ${ \mathcal { S } } \in { \mathcal { G } }$ , which define symmetry operations for X within the space group. The sitesymmetry group of a point X is a finite subset of the space group, which is isomorphic to a subset of the point group $\mathcal { P }$ of the space group. The relation between site-symmetry groups of points in the same orbit is the definition of the Wyckof site[25]:

Definition 2 Two points X and Y in $\mathbb { E } ^ { 3 }$ belong to the same Wyckof site with respect to G if their site-symmetry groups $\boldsymbol { \mathcal { S } _ { \boldsymbol { X } } }$ and $S _ { Y }$ are conjugate subsets of G. In particular, the Wyckof site containing a point X also contains the full orbit $\mathcal G ( X )$ of X under G.

Note that it is the definition of Wyckof sites that any points related by symmetry operations of the space group belong to the same site. The Wyckof sites themselves are defined using three parameters:

• Wyckof letter, which defines the site-symmetry group for a Wyckof site. It is labeled in alphabetical order, starting with $\ ' a '$ for a position with a site-symmetry group of highest site-symmetry.

• Wyckof multiplicity, which defines the number of points in an orbit for a Wyckof site.

• Fractional coordinates, which define the real position in the crystal lattice for which symmetry operations can be acted upon.

Each Wyckof site is occupied with a number of atoms equal to the Wyckof multiplicity. If a Wyckof site is occupied with one type of atom, it is considered ordered, and if the Wyckof site is occupied with several types of atoms, it is considered disordered. In this work, an inorganic material is termed disordered if one or more Wyckof sites are disordered and we do not consider amorphous materials in this work.

## 2.2. Representation of disordered inorganic crystals

From the crystallography description provided in a Crystallographic Information File (CIF), a disordered inorganic crystal is represented by a matrix A and a vector ${ \vec { \mathbf { c } } } ,$ as illustrated in Fig. 1. The atomic configuration is represented by A, while the crystal itself is represented by ⃗c.

Each column in A represents the diferent Wyckof sites in the crystal, while the rows describe diferent properties within the Wyckof sites. The first set of rows describes the partial occupancy; the second set describes the Wyckof multiplicity; the third set describes (1) an indicator for a disordered sites and (2) the fractional coordinates; the last set of rows describes the Wyckof letter. The partial occupancy, Wyckof multiplicity and Wyckof letter are all One-hot encoded with the row number equal to their respective value, while the fractional coordinates are divided into the x, y and z components for each row. The disordered site indicator is a binary term; 1 if a Wyckof site is disordered and 0 if not. Zero padding is added as additional columns to allow matching of crystals with fewer Wyckof sites to those with the highest number of Wyckof sites, such that A is the same size for all crystals. A corresponding zero padding indicator is added to the representation for the partial occupancy, the Wyckof multiplicity and the Wyckof letter, such that it can identify whenever a Wyckof site exists. The first 6 entries in ⃗c consist of the 6 lattice parameters a, b, c and α, β, γ, while the last 230 entries consist of the One-hot encoded space group.

![](images/f1caba52d379bbe920aced6466f8838e3b7c57127f33e7416cb08798f5dad32f.jpg)  
Figure 1: Structural representation of crystals. A Crystallographic information file of a crystal is transformed into a matrix A describing the atomic representation and a vector ⃗c describing the crystal representation. The bold numbers and letters represents One-hot encoding in the representation. The highlighted colors in the representations denote the labels for each rows.

The use of Wyckof sites and space groups to represent materials for CSP has previously been done for VAE[26] and transformer models[8, 9]. However, to the best of our knowledge, no generalized representation has been developed to account for disordered Wyckof sites with partial occupancy. Recently, Ref. 6 demonstrated an approach for disordered structures, but this is limited to a singular type of disorder where two atoms swap positions during the generation of the crystal structure. Their representation does not incorporate partial occupancy of atoms, rendering an incomplete investigation of important ion-mixing and doping practices. By contrast, our representation, combined with the VAE model, provides a novel and previously unexplored framework for the generation of the vast majority of disordered materials, enabling a more comprehensive analysis of disordered crystals.

![](images/25b5928839c691c0617e01a4b1a531fbe4a7cf18d862522b52ff0489f0cd15f1.jpg)

![](images/5e522a3aadcaf7269ec8536610a7adc8337f6b96cbfbf18b1f64bec4e6a0fd54.jpg)

![](images/177fbd033965be1b6cc5a4b6d2f6b2bd51a5c511334fd12a6290168229d93f73.jpg)

![](images/594e35c20d425af4d0cb2d2d40d5e927f0e7b47cefc3e86136580c260f144604.jpg)

![](images/a14bf556df840dffd30fbffd579d9482e4a085f7c54766e54bd82f6ac64c773f.jpg)

![](images/e9fd8e7ff1ef6530288b842a26ec2b659178f6d46caa00cbe9a74167d5daa69f.jpg)

![](images/46fd6978880aaba5e87c26160864bf90b75247a5d7383e0af15dc13e29352f34.jpg)

![](images/9c44b1737523270dfcb0872f3acce809307a3d05bf03a1b3d2e089b0f9df0836.jpg)

![](images/d6109f908595a6691fe3602acca91cd2865d813c7777e7e6e59773c07f80e9a6.jpg)

![](images/53b1d013174a5cc079a966f9e8131859620300cbacdfa06a69fe6e6c423db8f8.jpg)  
Figure 2: The data distribution after filtering 138,692 structures from the Inorganic Crystal Structure Database (ICSD), with 72,855 structures having partial occupied Wyckof sites and 65,837 structures having no partial occupied Wyckof sites. a) Number of unique atoms per structure. b) Space group per structure. c) Number of Wyckof sites per structure. d) All Wyckof letters. e) All Wyckof multiplicities. f) Partial occupancy of disordered Wyckof sites. g) Number of disordered Wyckof sites per structure. h) Number of atoms per Wyckof site. i) The atoms partially occupying the disordered Wyckof sites. j) All atoms presented in the Wyckof sites.

## 3. Disordered VAE

## 3.1. Data

The Inorganic Crystal Structure Database (ICSD)[27] consists of around 229,487 precise experimental inorganic crystal structure entries, all of which are experimental inputs and verified, with 106,970 (45.6%) of the entries as disordered inorganic crystals, 122,517 (52.2%) as ordered inorganic crystals, and 4966 (2.2%) of the entries being infeasible structures not able to be read using Pymatgen[28]. Being an extensive collection of synthesized disordered inorganic crystals, the ICSD represents an ideal dataset for training generative models aimed at disordered Wyckof sites, even in the absence of computed physical or chemical properties. To date, the disordered crystals presented in ICSD have only been utilized as validation measures for rougher generative models, instead of being actively used as training data[29, 6].

To ensure stable training of Dis-GEN, we reduce the complexity of the crystal structures, by considering experimental practice for doing simpler experimental synthesis. We exclude all structures belonging to the first symmetry group (P1) (536 structures), since these are crystals are assigned a unit cell without any symmetrical operations, making it infeasible to consider using a Wyckof notation. We also exclude structures that contain: (a) rare atoms with a periodic number higher than 100 (7,515), (b) more than nine Wyckof sites (53,586 structures), (c) greater than 50 in singular Wyckof multiplicity (2,756 structures), (d) more than six disordered Wyckof sites (25,671 structures), (e) instances where a Wyckof site is occupied by more than six distinct atom types (82 structures), and (f) structures with atomic charge state as the partial occupancy (649 structures). We do not exclude duplicated entries from ICSD, as doing so would introduce a diferent form of bias by favoring one experimental report over another. Although such duplicates may skew representation toward certain structures, retaining them preserves the diversity and integrity of the experimental record.

![](images/dee23cdcdf3665afe5f8964eb8ab1f78b6d067c8b701abe4acfa05aaff8efe8c.jpg)  
Figure 3: Schematic of the Variational auto-encoder (VAE) used in this work. All the materials gathered from ICSD are represented using the representation from Fig. 1. This representation is encoded in batches and a Gaussian-based latent space is created, from which the decoding is based upon. The decoding returns a structural representation, from which the disordered structure is reconstructed.

The data distribution after filtering (138,692 structures) is explored in Fig. 2, where we see a bias towards ordered Wyckof sites and fewer total Wyckof sites - as expected due to the higher number of simpler crystals in the data set. In this subset, 72,855 of the crystal structures contain one or more Wyckof sites with partial occupancy, while 65,837 of the crystal structures have no Wyckof sites with partial disorder. The bias toward crystals with fewer total Wyckof sites justifies our decision to reduce the data set based on the total number of Wyckof sites. Additionally, the use of extra zero padding would increase the complexity of the representation, which is not worthwhile since it would only accommodate a minor subset of crystals - this argument also holds for most of the other choices.

The ICSD is the most comprehensive and reliable experimental database of inorganic crystal structures to date, with all entries curated and verified by human experts. Leveraging this dataset allows us to generate structures that more closely reflect experimental observations, as our model is trained on experimentally measured unit cell parameters and site occupancies, rather than on values derived from density functional theory (DFT). In contrast, existing generative models[6, 3, 4, 5] typically assume full site occupancy (i.e., site occupancy = 1), which is incorrect for many entries in the Materials Project[30] and rely on DFT-optimized unit cell parameters that often deviate from experimental measurements.

## 3.2. Model

The main objective of the VAE is to learn the distribution of disordered inorganic crystals from the dataset, to eventually enable crystal structure generation. This procedure is illustrated in Fig. 3. Firstly, the VAE needs to encode the representation from Fig. 1 into the latent space. This is done through a convolution neural network (CNN) with three convolution layers for the atomic representation, and an Multilayer Perceptron (MLP) with two linear layers for the crystal representation. The output of the two networks are combined into $Z _ { m e a n } \in \mathbb { R } ^ { n }$ and $Z _ { v a r } \in \mathbb { R } ^ { n }$ , which parameterize the Multivariate Gaussian distribution in the latent space. Secondly, the decoder is trained to generate samples from the latent space and reconstruct them into the structural representation. This is done through another CNN for the atomic representation and an MLP for the crystal representation. At the end layer of the CNN, the output is divided into the parameters, partial occupation of atoms, Wyckof multiplicity, disordered site indicator, fractional coordinates and Wyckof letter, each of which have their own loss function. At the end layer of the MLP for the crystal representation, the output is divided into the lattice parameters and the space group, which similarly have their own loss function.

In total, 7 loss functions are used for the reconstruction of the inorganic crystal, representing the 7 properties constructed during decoding (lattice parameters, space group, disordered site indicator, Wyckof letter, Wyckof multiplier, fractional coordinates and partial occupancy at each atomic site). This loss, along with a Kullback-Leiber (KL) divergence loss $\mathcal { L } _ { K L } .$ , constructs the total reconstruction loss. The total reconstruction loss encourages the model to generate the output data as closely as possible to the input data. A detailed description of the loss function is presented in Section A

To illustrate the capability of Dis-GEN, the filtered ICSD, as represented in Fig. 1, is used to train a VAE model. The dataset (138,692 structures) is randomly split into a validation set (10%) and test set (20%). The specifics of the VAE model are shown in Section A.

## 4. Generation of disordered inorganic crystals

## 4.1. Reconstruction error

Table 1: Reconstruction error of the test set for the lattice parameters (MAE), space group (Accuracy) and disordered site indicator (Accuracy).

<table><tr><td>Parameters</td><td>Dis-GEN</td></tr><tr><td>(a,b,c) [Å]</td><td>(0.06, 0.06, 0.10)</td></tr><tr><td>(α,β,γ) [°]</td><td>(0.02, 0.05, 0.28)</td></tr><tr><td>Space group</td><td>99.4%</td></tr><tr><td>Disordered site</td><td>99.8%</td></tr></table>

From the test set, we assess the reconstruction errors associated with the encoding and decoding of Dis-GEN. As shown in Table 1, the reconstruction error of the lattice parameters, in mean absolute error (MAE), is small - as are the errors related to the space group and the disordered site indicator. Notably, the reconstruction losses for the lattice parameters c and γ are higher than those for the other parameters, which is consistent with their greater variability across ICSD.

Table 2: Reconstruction errors of the test set for the parameters directly related to the disordered and ordered Wyckof sites. The partial occupancy is presented with a MAE for the disordered sites, and an accuracy for the ordered sites. Accuracy is also used for the Wyckof letter and Wyckof multiplicity, while MAE is used for the fractional coordinate.

<table><tr><td>Parameters</td><td>Disordered Wyckoff sites</td><td>Ordered Wyckoff sites</td></tr><tr><td>Partial occupancy</td><td>0.06 (MAE)</td><td>98.6%</td></tr><tr><td>Wyckoff multiplicity</td><td>99.6%</td><td>99.8%</td></tr><tr><td>Wyckoff letter</td><td>99.5%</td><td>99.7%</td></tr><tr><td>Frac. coordinate [Å]</td><td>0.07</td><td>0.07</td></tr></table>

Regarding the Wyckof site parameters presented in Table 2, we achieve high accuracy for both the Wyckof letter and Wyckof multiplicity, for both the ordered and disordered Wyckof sites. Similarly, the reconstruction error of the fractional coordinates remains small. For the partial occupancy, we use two diferent error metrics for the ordered and disordered cases. For the ordered structures, we can report an accuracy score - a single atomic species occupies any Wyckof site, making it a classification problem (correctly or wrongly occupied). However, for the disordered structures, several atom species can occupy the same Wyckof sites, making it a regression problem and hence why we report a corresponding MAE. We achieve a satisfactory result considering that the majority of inorganic structures exhibit occupancies greater than 5%, as illustrated in Fig. 2. In future training of the model, a higher accuracy would be a valuable improvement, as experimental studies have demonstrated that even incorporating low concentrations of elements can enhance the functional properties of materials[31, 32]. Remarkably, the model does not overfit to either disordered or ordered Wyckof sites, despite the bias present in the dataset as shown in Fig. 2. This is a significant achievement, as it demonstrates that the model is not biased towards any specific group of Wyckof sites. Instead, it maintains a balanced representation, allowing for accurate predictions across the entire range of Wyckof site configurations.

The Wyckof site is determined by the site-symmetry and space group. Consequently, for a given Wyckof letter and space group, the corresponding Wyckof multiplicity is uniquely defined. The Wyckof letters are also uniquely determined by the space group. Leveraging this, we evaluate the representations throughout the VAE by comparing the predicted Wyckof multiplicity with the reference values determined by the space group and Wyckof letter, along with comparing the predicted Wyckof letter with the reference letter determined by the sapce group. This evaluation defines the symmetry-matching accuracy (SMA), and it was found that 98.4% of the reconstructed test set predicted Wyckof multiplicity and Wyckof letter following the reference values. This SMA remains similar to the reconstructed accuracy of the Wyckof multiplicity value in Table 2, implying the symmetry is preserved throughout the VAE.

A visualized representation of the reconstruction error can be considered in Section B.

## 4.2. Crystal structure generation

Crystal structure generation inherently carries the risk of generating physically meaningless structures. However, our representation is grounded in both crystal and site-symmetry, which allows us to minimize this issue during the reconstruction process. Specifically, by leveraging symmetry constraints, we can efectively avoid the formation of unreasonable inorganic crystal structures. For this reason, the SMA is determined during the reconstruction process and non-symmetry-validated structures are removed. Unreasonable structures containing close to zero lattice constants or zero Wyckof multiplicities are also removed during reconstruction. The reconstruction process begins by identifying the crystal lattice and space group. The empty Wyckof sites are then identified using the reconstructed Wyckof letter - from which the partial occupancy, fractional coordinates and Wyckof sites can additionally be determined for the nonempty Wyckof sites. From this, we have all the information needed to generate the symmetrized structure.

Even though the reconstruction errors of the fractional coordinates are found to be minor in Table 2, it can still cause an overlap of atoms when the symmetry operations, given by the Wyckof sites and space groups, are considered. To avoid this error, we use PyXtal[35] to refine the fractional coordinates, to align to the nearest fractional coordinate given by the Wyckof sites and space group. This approach is performed similarly to the procedure used by SymmCD[36].

![](images/597a6c1abde01c4099bd9ad14d29c84ed85584598536303cd41bda24a0366418.jpg)  
Figure 4: The latent space of the test set compared to a Multivariate Gaussian sampling, along with a KDE[33] sampling and a GMM[34] sampling, which are both trained on the latent space of the training set. The sample set for all three models are of the same size as the test set, consisting of 27,008 structures.

Because some Wyckof sites exhibits a large Wyckof multiplicity (as shown in Fig. 2), some of the generated structures becomes quite large. This increased structural size makes the direct use of PyXtal[35] impractical for post-processing. Instead, we generate the symmetrized structures directly in CIF format, enabling eficient and scalable structure generation.

To perform crystal structure generation from the latent space of Dis-GEN, it is vital to accurately characterize its posterior distribution. The KL divergence loss encourages the formation of a smooth Multivariate Gaussian distribution; however, this comes at the cost of an increased reconstruction loss. Given the complexity of representing disordered crystals, achieving a perfectly Gaussian latent space is inherently challenging. To further analyze the latent space, we use t-SNE[37] to reduce the dimensionality of the latent space to two dimensions, facilitating visual comparisons of the test-set latent space.

To sample beyond the train and test sets, it is crucial to estimate parts of the latent space using diferent estimators. Beyond the conventional Multivariate Gaussian sample, the Kernel Density Estimation (KDE)[33] and the Gaussian Mixture Model (GMM)[34] are trained on the training dataset to estimate the overall latent space. These are visualized along with the latent space of the test set in Fig. 4. Visually, the KDE model ofers the most accurate approximation of the latent space, providing a reasonable representation of its diverse distribution, while the GMM[34] and the Multivariate Gaussian distribution show less satisfactory results. This observation is further supported in Table 3, where the generation error (defined as the percentage of sampled structures discarded during the reconstruction process) and SMA highlights the diferences between the three models.

## 4.3. Evaluating generated structures

Evaluating disordered structures is inherently challenging due to their partial occupancies, which makes direct structural comparisons infeasible. Comparing structures with difering partial occupancies is efectively equivalent to comparing diferent compositions within the same crystal family, rendering traditional structural similarity metrics imprecise. Furthermore, the presence of partial occupancies significantly complicates the computation of functional properties, such as the formation energy and/or the energy above the hull, as it necessitates the sampling and averaging of over hundreds of possible configurations. As a result, commonly used metrics such as the stable-unique-novel (S.U.N) metric[3, 9, 6] are not directly applicable to disordered inorganic materials.

Table 3: Evaluation of the three latent space estimators using four metrics: generation error, SMA, structural validity metric (validity), and the charge neutrality filter. All estimators are evaluated using a dataset of the same size as the test set, consisting of 27,008 structures. The reported values for the generation error and SMA correspond to the accuracy, defined as the fraction of structures that passed each respective filter over all generated structures. In contrast the validity, and charge neutrality is computed over all structures not removed during the reconstruction process.

<table><tr><td>Latent space</td><td>Generation error</td><td>SMA</td><td>Validity</td><td>Charge neutrality</td></tr><tr><td>KDE</td><td>99.94%</td><td>98.79%</td><td>96.44%</td><td>55.28%</td></tr><tr><td>GMM</td><td>98.17%</td><td>20.44%</td><td>94.03%</td><td>50.67%</td></tr><tr><td>Gaussian</td><td>97.32%</td><td>8.42%</td><td>95.03%</td><td>55.61%</td></tr><tr><td>Test set</td><td>99.99%</td><td>98.39%</td><td>97.53%</td><td>55.06%</td></tr></table>

While the S.U.N metric is not applicable to disordered structures, the structural validity criterion metric by Ref. 3—which requires that no two atoms be closer than 0.5<sup>˚</sup>A—can still be employed to evaluate disordered materials. Similarly, a charge neutrality filter proposed by Ref. 38 can be applied to ensure chemical plausibility. However, enforcing charge neutrality is more complex in the context of disordered structures, as some entries in the ICSD contain atomic species with multiple charge states, adding an additional source of error as the approach only considers the most likely charge state. Thus, the generation error, SMA, structural validity criterion, and charge neutrality filter are used as appropriate evaluation metrics to screen the generated structures. These filters ensure that only chemically reasonable and physically plausible structures are retained for further analysis.

The evaluation metrics are summarized in Table 3 for both the test set and the three latent space estimators. While the generation error remains relatively consistent across all estimators and the test set, the SMA is notably highest for KDE, even slightly exceeding the value observed for the test set. This result suggests that sampling from the KDE-estimated latent space promotes empirical symmetry equivariance in the generated structures. The validity is similar for all estimators, indicating a consistent generation when the structures are parsed through the SMA filter. As expected, the charge neutrality filter remains consistently low across all estimators due to the presence of atomic species with multiple oxidation states, which complicates formal charge balancing in disordered structures.

In general, by using KDE to estimate the latent space, a stable sampling methodology is ensured, making exploration of the latent space more robust.

## 4.4. Unconditional structure generation

Using the KDE estimation of the latent space, we can generate disordered structures, with four representative generations illustrated in Fig. 5. Given the stochastic nature of our sampling process, the generated structures appear reasonable. The leftmost crystal, $\mathrm { M g _ { 0 . 3 8 } T i _ { 0 . 6 4 } N b _ { 0 . 8 8 } P b _ { 2 } O _ { 6 } }$ , suggests a doping strategy involving Mg, Ti, and Nb, elements commonly used to enhance functional materials for catalysis and biomedical applications[39, 40]. The generated $\mathrm { N a _ { 7 . 9 2 } M g _ { 8 } H _ { 3 . 7 6 } F _ { 1 0 . 8 8 } }$ and $\mathrm { L i _ { 3 6 } T i _ { 3 0 . 9 6 } S n _ { 4 . 6 8 } P _ { 3 6 } O _ { 7 2 } }$ structures resemble electrode materials for batteries. The latter in particular closely aligns with known lithium-ion battery anode or cathode materials, featuring doping at the metallic (Ti) site, although Sn may not be an appropriate dopant[41]. Additionally, the generated $\mathrm { Z r _ { 2 } N b _ { 3 . 9 6 } Z n _ { 2 } O _ { 8 } }$ structure is structurally related to the $\mathrm { Z r N b O _ { 4 } }$ alloy[28], with Zn partially occupying the Zr site, suggesting a potential doping strategy for this material.

![](images/2d7932f9558ee537f2ea5f556758d4a4b0ff6b5ea647207880667d113ec1a2d9.jpg)  
Figure 5: Four generated disordered inorganic crystal structures, using Dis-GEN. All crystals are viewed along the b-axis of the crystal.

Despite the promising nature of the generated structures, certain compositions, such as $\mathrm { N a _ { 7 . 9 2 } M g _ { 8 } H _ { 3 . 7 6 } F _ { 1 0 . 8 8 } }$ , appear chemically unreasonable. This indicates the necessity of incorporating chemically intuitive filtering into the generation process to eliminate unrealistic structures. Currently, no established chemical intuition filters exist for disordered crystals. However, we are actively developing such methods, which will assess the likelihood of partial occupations of atoms at symmetrical sites based on factors such as atomic charge and chemical bonding characteristics.

A limitation of using a VAE model for structure generation and CSP is that the latent space is constrained by the distribution of the training set. While KDE is highly efective at interpolating within known distributions, it struggles with extrapolation, which could be addressed by using difusion models or transformers. This explains why the generated structures in Fig. 5 closely resemble battery electrodes and alloys, since they are among the most investigated materials, particularly in the context of disordered inorganic crystals.

Despite this, the ICSD dataset encompasses a vast and diverse range of experimentally verified inorganic crystals. This extensive coverage suggests that numerous potential crystal structures remain unexplored in the ICSD distribution, presenting significant opportunities for the discovery of novel functional materials. This is particularly true for disordered crystals, where possible doping configurations are virtually limitless. However, blindly searching through this vast chemical space is ineficient. To guide the search towards promising candidates, a property-oriented approach incorporating physical and chemical constraints is necessary.

However, computing physical or chemical properties of disordered materials presents significant challenges. Accurate modeling of partial occupancies typically requires the construction of large supercells, which are necessary to approximate the configurational ensemble. However, assigning partial occupancy to symmetry-equivalent sites inherently breaks the crystal symmetry, making such calculations computationally expensive and more complex. Furthermore, to generate a property distribution that is comparable to experimental measurements, one must sample a suficient number of configurations at suficiently large supercell sizes. Even then, the resulting comparisons may remain inaccurate, as illustrated in Section C.

Such configuration-dependent property distributions are rarely captured in theoretical materials databases such as the Materials Project(MP)[30], which limits the applicability of universal machine learning interatomic potentials[42, 43, 44] for disordered systems. Instead, external methods are required to accurately map the configurational space and derive meaningful averaged properties[45]. For these reasons, property-oriented searches remain largely unexplored for disordered inorganic crystal structures.

## 4.5. Conditional structure generation

While it is not possible to condition our generation based on desired properties yet, it is possible to condition based on composition. In our approach, the latent space of the VAE model allows tuning our search to specific compositions, space groups, or even to target certain partial occupations of atoms. By defining specific terms for the desired configurations, we employ gradient descent to optimize the latent sampling z with respect to the target configuration, as illustrated in Section D. This is feasible because Dis-GEN reconstructs multiple parameters related to both crystal symmetry and atomic representation.

Although it is not feasible to compute physical or chemical properties for a large number of disordered materials, such evaluations are possible for specific compositions of interest. Here, we consider the chemical system Zn-V-O as an example, a recently trending oxide of promise for battery application [46] that has been found to favor disordered phases over ordered ones[47]. While the $\mathrm { A B O _ { 3 } }$ chemical space has been extensively studied, the Zn-V-O system is underrepresented in the ICSD, making it an ideal case study for testing Dis-GEN and its ability to propose plausible dopants and discover stable configurations within the phase space.

Using Dis-GEN, we generated several promising candidate structures for the Zn-V-O system, by conditioning our search in latent space to these specific atomic species. The candidates we found are structurally optimized to a maximum force of $0 . 1 \mathrm { e V } / \mathrm { \AA }$ using a multi-atomic cluster expansion (MACE) model[48] pretrained on the Open Materials 2024 (OMat24) dataset[49]. For ordered phases, a single geometry optimization was suficient to assess stability. However, for disordered structures, we constructed large supercells and sampled 400 random atomic configurations per candidate in order to reliably estimate the property distribution.

Fig. 6 illustrates the phase space of the Zn-V-O system, constructed using structures from MP dataset and those generated by Dis-GEN. In comparing Fig. 6a) and Fig. 6b), it is clear that Dis-GEN predominantly samples compositions rich in Zn-O - compositions which are underrepresented in the MP database. Notably, the MP dataset contains no disordered phases, whereas Dis-GEN successfully generates several such candidates. As shown in Fig. 6c), the generated disordered phases generally lie above the convex hull, indicating thermodynamic instability.

Both the ordered and disordered phases generated by Dis-GEN are found to be thermodynamically unstable. This may be attributed to the absence of an explicit property-based conditioning in the Dis-GEN model. This example highlights two key challenges in modeling disordered systems: 1) the need for more comprehensive property data for disordered phases, and 2) the development of eficient machine learning interatomic potentials capable of accurately describing such systems. Addressing these challenges will significantly enhance the robustness and predictive power of Dis-GEN, enabling more efective and accurate exploration of the vast and underexplored space of disordered inorganic materials.

![](images/9ce765547311c27f77d0a07157eafd69ec8a84fe47cac30971303c977cb1c12b.jpg)  
C

![](images/ce121b42b9b90efe6b133d370942c54fcbd5e9f7e808d403c0f82af792babba6.jpg)

![](images/c912f4483c1f4aa9b1ca4d785c96371aeac98e6cc5f457522440e990568cd0ec.jpg)  
Figure 6: Phase space of the Zn–V–O chemical system, combining structures from the MP[30] and those generated by Dis-GEN. a) Phase space constructed using only MP structures. b) Phase space including both MP structures and highlighted Dis-GEN generated structures. c) Convex hull for the Zn–O binary system.

## 5. Conclusion

In this work we introduce Dis-GEN: Disordered crystal structure generation, the world’s first generative model designed for disordered inorganic crystal structures, leveraging a novel representation for disordered crystals to incorporate partial occupancy at symmetrical sites. To demonstrate the capabilities of Dis-GEN, we utilize the Inorganic Crystal Structure Database (ICSD) - the largest collection of experimentally inorganic crystals - to train a generative model, enabling crystal structure prediction for disordered crystals. Due to the empirical equivariant representation of crystal structures, Dis-GEN inherently filters out symmetry-violating structures, ensuring a symmetry-consistent approach to generating valid structures. Moreover, Dis-GEN ofers a promising alternative framework to the practically-infeasible property-oriented search, instead targeting compositional similarity for latent space exploration of disordered inorganic structures. With Dis-GEN, we initiate the systematic exploration of disordered inorganic crystals, aiming to discover novel structures with potential applications across various scientific fields.

Acknowledgements A.B., J.M.G.L., and M.H.P. acknowledge support from the Det Frie Forskningsr˚ad under Project “Data-driven quest for TWh scalable Naion battery (TeraBatt)” (Ref. Number 2035-00232B) as well as support from the Novo Nordisk Foundation Data Science Research Infrastructure 2022 Grant: A highperformance computing infrastructure for data-driven research on sustainable energy materials, Grant no. NNF22OC0078009. A.B. also acknowlegde ADANA project (Grant No. 3164-00297B). S.A. acknowledges support by the UCL-A\*STAR Collaborative Programme via the Centre for Doctoral Training in Molecular Modelling and Materials Science (M3S CDT) at UCL. K.H. acknowledges funding from the MAT-GDT Program at A\*STAR via the AME Programmatic Fund by the Agency for Science, Technology and Research under Grant No. M24N4b0034. K.H. and A.P.C acknowledges funding from Ministry of Education Tier 1 Award Number: RG138/23.

Data and code accessibility The data and code based used for this work, will be public upon release. Early access can be permitted by writing to the authors.

## References

[1] Desiraju G R 2002 Nature materials 1 77–79 URL https://arxiv.org/abs/2110. 06197

[2] Oganov A R, Pickard C J, Zhu Q and Needs R J 2019 Nature Reviews Materials 4 331–348 ISSN 2058-8437 URL http://dx.doi.org/10.1038/s41578-019-0101-8

[3] Xie T, Fu X, Ganea O E, Barzilay R and Jaakkola T 2022 ICLR URL https: //arxiv.org/abs/2110.06197

[4] Jiao R, Huang W, Lin P, Han J, Chen P, Lu Y and Liu Y 2023 Advances in Neural Information Processing Systems 36 17464–17497 URL https://arxiv.org/abs/ 2309.04475

[5] Jiao R, Huang W, Liu Y, Zhao D and Liu Y 2024 ICLR URL https://arxiv. org/abs/2402.03992

[6] Zeni C, Pinsler R, Z¨ugner D, Fowler A, Horton M, Fu X, Wang Z, Shysheya A, Crabb´e J, Ueda S, Sordillo R, Sun L, Smith J, Nguyen B, Schulz H, Lewis S, Huang C W, Lu Z, Zhou Y, Yang H, Hao H, Li J, Yang C, Li W, Tomioka R and Xie T 2025 Nature 639 624–632 ISSN 1476-4687 URL http://dx.doi.org/10.1038/ s41586-025-08628-5

[7] Cornet F, Bergamin F, Bhowmik A, Garcia Lastra J M, Frellsen J and N Schmidt M 2025 Kinetic langevin difusion for crystalline materials generation AI for Accelerated Materials Design - ICLR 2025 URL https://openreview.net/forum? id=Mttf1RoKKM

[8] Antunes L M, Butler K T and Grau-Crespo R 2024 Nature Communications 15 ISSN 2041-1723 URL http://dx.doi.org/10.1038/s41467-024-54639-7

[9] Kazeev N, Nong W, Romanov I, Zhu R, Ustyuzhanin A, Yamazaki S and Hippalgaonkar K 2025 Wyckof transformer: Generation of symmetric crystals (arXiv) URL https://arxiv.org/abs/2503.02407

[10] Miller B K, Chen R T, Sriram A and Wood B M 2024 Flowmm: Generating materials with riemannian flow matching Forty-first International Conference on Machine Learning URL https://arxiv.org/abs/2406.04713

[11] Sriram A, Miller B, Chen R T and Wood B 2024 Advances in Neural Information Processing Systems 37 46025–46046 URL https://arxiv.org/abs/2410.23405

[12] Kim S, Noh J, Gu G H, Aspuru-Guzik A and Jung Y 2020 ACS Central Science 6 1412–1420 ISSN 2374-7951 URL http://dx.doi.org/10.1021/acscentsci. 0c00426

[13] Smith A E, Mizoguchi H, Delaney K, Spaldin N A, Sleight A W and Subramanian M A 2009 Journal of the American Chemical Society 131 17084–17086 ISSN 1520- 5126 URL http://dx.doi.org/10.1021/ja9080666

[14] Ning C, Ji Q, Wu Y, Wang J and Ju M G 2023 The Journal of Physical Chemistry Letters 14 8034–8042 ISSN 1948-7185 URL http://dx.doi.org/10.1021/acs. jpclett.3c02043

[15] Chu K, Zong W, Xue G, Guo H, Qin J, Zhu H, Zhang N, Tian Z, Dong H, Miao Y E, Roefaers M B J, Hofkens J, Lai F and Liu T 2023 Journal of

the American Chemical Society 145 21387–21396 ISSN 1520-5126 URL http: //dx.doi.org/10.1021/jacs.3c06402

[16] Funke K, Banhatti R, Grabowski P, Nowinski J, Wrobel W, Dinnebier R and Magdysyuk O 2015 Solid State Ionics 271 2–9 ISSN 0167-2738 URL http: //dx.doi.org/10.1016/j.ssi.2014.09.033

[17] Wang H, LaLonde A D, Pei Y and Snyder G J 2012 Advanced Functional Materials 23 1586–1596 ISSN 1616-3028 URL http://dx.doi.org/10.1002/ adfm.201201576

[18] Zhong P, Gupta S, Deng B, Jun K and Ceder G 2024 ACS Energy Letters 9 2775–2781 ISSN 2380-8195 URL http://dx.doi.org/10.1021/acsenergylett. 4c00799

[19] Wang Z, Du Z, Wang L, He G, Parkin I P, Zhang Y and Yue Y 2024 Nano Energy 121 109250 ISSN 2211-2855 URL http://dx.doi.org/10.1016/j.nanoen.2023. 109250

[20] Chang J H, Kleiven D, Melander M, Akola J, Garcia-Lastra J M and Vegge T 2019 Journal of Physics: Condensed Matter 31 325901 ISSN 1361-648X URL http://dx.doi.org/10.1088/1361-648X/ab1bbc

[21] Su T, Blankenau B J, Kim N, Krogstad J A and Ertekin E 2024 Acta Materialia 276 120088 ISSN 1359-6454 URL http://dx.doi.org/10.1016/j.actamat.2024. 120088

[22] Yong A X B, Su T and Ertekin E 2024 Digital Discovery 3 1889–1909 ISSN 2635- 098X URL http://dx.doi.org/10.1039/D4DD00100A

[23] AI4Science M, Hernandez-Garcia A, Duval A, Volokhova A, Bengio Y, Sharma D, Carrier P L, Benabed Y, Koziarski M and Schmidt V 2023 arXiv preprint arXiv:2310.04925 URL https://arxiv.org/abs/2310.04925

[24] Simon S H 2013 The Oxford solid state basics (OUP Oxford)

[25] Souvignier B, Wondratschek H, Aroyo M I, Chapuis G and Glazer A M 2016 Space groups and their descriptions (International Union of Crystallography) p 42–74 ISBN 9780470974230 URL http://dx.doi.org/10.1107/97809553602060000922

[26] Zhu R, Nong W, Yamazaki S and Hippalgaonkar K 2024 Matter 7 3469–3488 ISSN 2590-2385 URL http://dx.doi.org/10.1016/j.matt.2024.05.042

[27] Hellenbrandt M 2004 Crystallography Reviews 10 17–22 ISSN 1476-3508 URL http://dx.doi.org/10.1080/08893110410001664882

[28] Peyret D, Kaczorowski D, Skocic M, Tribollet B and Vivier V 2023 Corrosion Science 224 111505 ISSN 0010-938X URL http://dx.doi.org/10.1016/j. corsci.2023.111505

[29] Zhu R, Tian S I P, Ren Z, Li J, Buonassisi T and Hippalgaonkar K 2023 ACS Omega 8 8210–8218 ISSN 2470-1343 URL http://dx.doi.org/10.1021/ acsomega.2c04856

[30] Jain A, Ong S P, Hautier G, Chen W, Richards W D, Dacek S, Cholia S, Gunter D, Skinner D, Ceder G and Persson K A 2013 APL Materials 1 ISSN 2166-532X URL http://dx.doi.org/10.1063/1.4812323

[31] Ahaliabadeh Z, Kong X, Fedorovskaya E and Kallio T 2022 Journal of Power Sources 540 231633 ISSN 0378-7753 URL http://dx.doi.org/10.1016/j. jpowsour.2022.231633

[32] Chen J, Yang H, Li T, Liu C, Tong H, Chen J, Liu Z, Xia L, Chen Z, Duan J and Li L 2019 Frontiers in Chemistry 7 ISSN 2296-2646 URL http://dx.doi.org/10. 3389/fchem.2019.00500

[33] Chen Y C 2017 Biostatistics and Epidemiology 1 161–187 ISSN 2470-9379 URL http://dx.doi.org/10.1080/24709360.2017.1396742

[34] Reynolds D 2009 Gaussian Mixture Models (Springer US) p 659–663 ISBN 9780387730035 URL http://dx.doi.org/10.1007/978-0-387-73003-5\_196

[35] Fredericks S, Parrish K, Sayre D and Zhu Q 2021 Computer Physics Communications 261 107810 ISSN 0010-4655 URL http://dx.doi.org/10.1016/ j.cpc.2020.107810

[36] Levy D, Panigrahi S S, Kaba S O, Zhu Q, Lee K L K, Galkin M, Miret S and Ravanbakhsh S 2025 arXiv preprint arXiv:2502.03638 URL https://arxiv.org/ abs/2502.03638

[37] van der Maaten L and Hinton G 2008 Journal of Machine Learning Research 9 2579–2605 URL http://jmlr.org/papers/v9/vandermaaten08a.html

[38] Davies D, Butler K, Jackson A, Skelton J, Morita K and Walsh A 2019 Journal of Open Source Software 4 1361 ISSN 2475-9066 URL http://dx.doi.org/10. 21105/joss.01361

[39] Cui J, Liu J, Wang H, Ouyang L, Sun D, Zhu M and Yao X 2014 J. Mater. Chem. A 2 9645–9655 ISSN 2050-7496 URL http://dx.doi.org/10.1039/C4TA00221K

[40] Li Z, Xu H, Dong A, Qiu J, He L, Zhang T, Du D, Xing H, Zhu G, Wang D and Sun B 2021 Materials Characterization 173 110953 ISSN 1044-5803 URL http://dx.doi.org/10.1016/j.matchar.2021.110953

[41] Weng G M, Simon Tam L Y and Lu Y C 2017 Journal of Materials Chemistry A 5 11764–11771 ISSN 2050-7496 URL http://dx.doi.org/10.1039/C7TA00482F

[42] Batatia I, Benner P, Chiang Y, Elena A M, Kov´acs D P, Riebesell J, Advincula X R, Asta M, Avaylon M, Baldwin W J, Berger F, Bernstein N, Bhowmik A, Blau S M, C˘arare V, Darby J P, De S, Della Pia F, Deringer V L, Elijoˇsius R, El-Machachi Z, Falcioni F, Fako E, Ferrari A C, Genreith-Schriever A, George J, Goodall R E A, Grey C P, Grigorev P, Han S, Handley W, Heenen H H, Hermansson K, Holm C, Jaafar J, Hofmann S, Jakob K S, Jung H, Kapil V, Kaplan A D, Karimitari N, Kermode J R, Kroupa N, Kullgren J, Kuner M C, Kuryla D, Liepuoniute G, Margraf J T, Magd˘au I B, Michaelides A, Moore J H, Naik A A, Niblett S P, Norwood S W, O’Neill N, Ortner C, Persson K A, Reuter K, Rosen A S, Schaaf L L, Schran C,

Shi B X, Sivonxay E, Stenczel T K, Svahn V, Sutton C, Swinburne T D, Tilly J, van der Oord C, Varga-Umbrich E, Vegge T, Vondr´ak M, Wang Y, Witt W C, Zills F and Cs´anyi G 2024 arXiv URL https://arxiv.org/abs/2401.00096

[43] Deng B, Zhong P, Jun K, Riebesell J, Han K, Bartel C J and Ceder G 2023 Nature Machine Intelligence 5 1031–1041 ISSN 2522-5839 URL http://dx.doi.org/10. 1038/s42256-023-00716-3

[44] Chen C and Ong S P 2022 Nature Computational Science 2 718–728 ISSN 2662- 8457 URL http://dx.doi.org/10.1038/s43588-022-00349-3

[45] Xie J Z, Zhou X Y, Jin B and Jiang H 2024 Journal of Chemical Theory and Computation 20 6207–6217 ISSN 1549-9626 URL http://dx.doi.org/10.1021/ acs.jctc.4c00463

[46] D¨ohn J and Gross A 2023 URL http://dx.doi.org/10.26434/ chemrxiv-2023-vj973

[47] Dai H, McDermott M J, Chen A P, Recatala-Gomez J, Nong W, Zhu R, Thway M, Morris S, Sch¨urmann C, Pethe S D, Zhang C, Saw W G, Tran B N, Mishra P, Wei F, Handoko A D, Hachmioune S, Shao H, Lin M, Liew C W, Persson K A and Hippalgaonkar K 2025 Data-driven design-test-make-analyze paradigm for inorganic crystals: Ultrafast synthesis of ternary oxides URL https://arxiv. org/abs/2506.18542

[48] Batatia I, Kovacs D P, Simm G, Ortner C and Cs´anyi G 2022 Advances in Neural Information Processing Systems 35 11423–11436 URL https://arxiv.org/abs/ 2206.07697

[49] Barroso-Luque L, Shuaibi M, Fu X, Wood B M, Dzamba M, Gao M, Rizvi A, Zitnick C L and Ulissi Z W 2024 URL https://arxiv.org/abs/2410.12771

[50] Kingma D P and Welling M 2013 URL https://arxiv.org/abs/1312.6114

[51] Kullback S and Leibler R A 1951 The Annals of Mathematical Statistics 22 79–86 ISSN 0003-4851 URL http://dx.doi.org/10.1214/aoms/1177729694

[52] Kingma D P and Ba J 2014 arXiv preprint arXiv:1412.6980 URL https://arxiv. org/abs/1412.6980

[53] Abdelghany A, Elsayed S, Abdelwahab D, El Ela A and Mousa N 1996 Materials Chemistry and Physics 44 277–280 ISSN 0254-0584 URL http://dx.doi.org/10. 1016/0254-0584(96)80069-1

[54] Wu H j, Chen S w, Ikeda T and Jefrey Snyder G 2012 Acta Materialia 60 6144–6151 ISSN 1359-6454 URL http://dx.doi.org/10.1016/j.actamat.2012.07.057

[55] Chen C, Ye W, Zuo Y, Zheng C and Ong S P 2019 Chemistry of Materials 31 3564–3572 ISSN 1520-5002 URL http://dx.doi.org/10.1021/acs.chemmater. 9b01294

## A. VAE Model specifics

The total reconstruction loss function consists of $7$ loss functions $\mathcal { L } _ { \mathit { r e c o n } }$ , along with a Kullback-Leiber (KL) divergence loss $\mathcal { L } _ { K L }$

For the reconstruction loss, two diferent loss functions are used:

The cross entropy loss function, which calculates the likelihood of getting the reconstructed distribution $\hat { Q } ,$ given the input distribution $Q \mathrm { { : } }$ :

$$
\mathcal {H} (\hat {Q} | Q) = - \sum_ {i} Q (i) \log (\hat {Q} (i))\tag{1}
$$

The mean square error (MSE) loss function compares the diference between the input values Y and the reconstructed values $\hat { Y }$ :

$$
M S E (Y, \hat {Y}) = \frac {1}{n} \sum_ {i = 1} ^ {n} (Y _ {i} - \hat {Y}) ^ {2}\tag{2}
$$

![](images/981e237c9edeccbf3a4e07eb50ca7fabae14c52a7d199ab2d1590caad61ec6da.jpg)  
Figure 7: The architecture of the VAE model used for Dis-GEN with a batch size of 64. In the schematic representation, green blocks denote individual layers within the VAE, while blue blocks represent groups of layers. The model accepts two inputs: (1) matrix A, which encodes the atomic representation and (2) a vector $\vec { \mathbf { c } }$ , which encodes the crystal representation. These inputs are processed separately by the encoder, then concatenated in the latent space and then separated in the decoder. The atomic representation produces five outputs, while the crystal representation yields two two outputs. The ReLU activation function is utilized for the CNN, while the sigmoid activation function is utilized for the disordered site indicator and the softmax activation function is utilized for the partial occupancy, Wyckof multiplicity, Wyckof letter and space group.

For the parameters in the atomic representation, the loss functions are taken per Wyckof site and the total loss is a sum of all individual losses. The Wyckof letter loss $\mathcal { L } _ { l e t t e r }$ 2 the Wyckof multiplicity loss $\mathcal { L } _ { m u l t }$ and disordered site indicator loss $\mathcal { L } _ { d i s o r d e r }$ use the cross entropy loss function, while the fractional coordinates loss $\mathcal { L } _ { c o o r d }$ and the partial occupancy loss $\mathcal { L } _ { o c c }$ use the MSE loss function. Note that for partial occupancy, the loss is defined by the diference between the distributions of atoms at a Wyckof site.

For the parameters in the crystal representation, the loss functions are used directly on the representation. The lattice parameter loss $\mathcal { L } _ { l a t t i c e }$ uses the MAE loss function, while the space group loss $\mathcal { L } _ { s p g }$ uses the cross entropy loss function.

The KL divergence loss $\mathcal { L } _ { K L }$ is used to shape the latent space into a Multivariate Gaussian distribution. The KL divergence loss calculates the diference between $q ( z | X )$ the learned distribution of latent points z given input data X, and $p ( z )$ , the desired Gaussian distribution for the latent points,[50, 51]:

$$
\mathcal {L} _ {K L} = K L (q (z | X) | | p (z))\tag{3}
$$

During the optimization step of the VAE model, the total loss function

$$
\begin{array}{r l} & {\mathcal {L} = \lambda_ {K L} \mathcal {L} _ {K L} + \lambda_ {s p g} \mathcal {L} _ {s p g} + \lambda_ {l a t t i c e} \mathcal {L} _ {l a t t i c e} + \lambda_ {o c c} \mathcal {L} _ {o c c}} \\ & {\qquad + \lambda_ {m u l t} \mathcal {L} _ {m u l t} + \lambda_ {l e t t e r} \mathcal {L} _ {l e t t e r} + \lambda_ {d i s o r d e r} \mathcal {L} _ {d i s o r d e r} + \lambda_ {c o o r d} \mathcal {L} _ {c o o r d}} \end{array}\tag{4}
$$

is optimized, with $\lambda _ { i }$ as the coeficient for each loss contribution.

Fig. 7 illustrates the architecture of the VAE model used for generating disordered inorganic crystals. The VAE takes two inputs: (1) a matrix A describing the atomic representation and (2) a vector ⃗c describing the crystal representation. The model produces seven outputs: partial occupancy, Wyckof multiplicity, disordered site indicator, fractional coordinates, Wyckof letter, lattice parameters and space group. To optimize the model architecture, hyperparameter tuning was conducted for the CNN to determine the optimal number of layers, channel dimensions and signal dimensions. Similarly, for the MLP, hyperparameter tuning was performed to optimize the number of hidden layers and nodes.

Table 4: Loss coeficients used for training the VAE model used in this paper.

<table><tr><td>Coefficients</td><td>Optimal value</td></tr><tr><td> $\lambda_{KL}$ </td><td>1.0</td></tr><tr><td> $\lambda_{spg}$ </td><td>10.0</td></tr><tr><td> $\lambda_{lattice}$ </td><td>3.0</td></tr><tr><td> $\lambda_{occ}$ </td><td>2000</td></tr><tr><td> $\lambda_{mult}$ </td><td>1.0</td></tr><tr><td> $\lambda_{letter}$ </td><td>1.0</td></tr><tr><td> $\lambda_{disorder}$ </td><td>0.1</td></tr><tr><td> $\lambda_{coord}$ </td><td>1.0</td></tr></table>

![](images/6763c2e57320223ccc5d8535f6376006e12c3ea45ede4926bd0f91f89b7cec98.jpg)  
Figure 8: The VAE training curves, with curves color-coded uniformly across the plots.

For the training, the coeficients in the total loss function (Eq. (4)) were optimized to ensure robust performance on the test set while preventing overfitting, as assessed by validation loss. The final coeficients, presented in Table 4, were determined to provide the most efective balance. Notably, partial occupancy was the most challenging parameter to optimize, resulting in a higher loss coeficient to improve accuracy. In contrast, the diference between the other coeficients are relatively small. The disordered site was the easiest parameter to predict, which justifies its assignment as the lowest coeficient.

Training was conducted using the Adam optimizer[52] with a learning rate of $5 \times 1 0 ^ { - 6 }$ and a batch size of 64. The model was trained for 2500 epochs, with the final VAE model selected based on the lowest validation loss, which occurred at epoch 2349.

Fig. 8 visualizes the training process, where it is evident that the KL loss dominates among the eight loss functions. This behavior is anticipated, as the KL loss must balance the combined efect of all reconstruction-related loss terms. Some variations are observed in specific loss functions that could potentially be avoided by using a lower learning rate. However, these variations are minimal and can be considered negligible.

## B. Visualization of the reconstruction error

By plotting the reconstructed representation against the target representation for the test set, obvious outliers can be identified, providing insight into the quantitative results presented in Table 1 and Table 2.

In Fig. 9, the reconstructed lattice parameters, space group and disordered site indicators are compared to their target values. No obvious outliers are detected in the lattice parameters or space groups, and the Receiver Operating Characteristic (ROC) curve for the disordered site indicator does not indicate significant errors.

![](images/2142b5d658370ee0f877bd24c049b8bc6b6051d1b9b4fcd91323d71999fe5a9b.jpg)

![](images/c05b07ad08fa6e69441adf9d20bb94a1e5b173ec69e2e1de29a2a976d15c27bc.jpg)

![](images/51b836228ea95628f3c1a713df14c44699a3bc59ef93cc9376c233f5da404080.jpg)

![](images/2d39944a6a6f0e658267fada6ea9052a48b65cca68fbe3c50b797bdcfef55d17.jpg)  
Figure 9: The lattice parameter prediction of the test set along with the disordered site prediction. Note the perfect ROC curve stems from the fact that only 1% of the Wyckof sites were misclassified.

![](images/52f4cdce35aa427d7908508044111d6ca8be216631dcad518605f61282a14b78.jpg)

![](images/6131eefe9567a9731f66387bea42a46dfdfc95679db2e7dd194987f5a049562b.jpg)

![](images/cdd92900227ffbce9d4aa3dea4bf87b33b36b382d17cb7ade68d413f176b48ff.jpg)

![](images/33519f9b9a93859b041f417ce013bc4ab730697b4dc1e02b54e27841107517af.jpg)

![](images/1c333f853c1ca331890d855845a6a6f164b0778ac73b79b8dc96a7edc60c6231.jpg)

![](images/a35007cb92650ba21a8b4d6dde4fdcc6984bd64f0bb9c2620eebad3350abe15d.jpg)

![](images/b95d38be96b0bca2c224ba68847bb5ee75c1e21e02ada66e7fded54af4e8c072.jpg)

![](images/1de3ffee6b4b17a621e7a26ce6aa58683b0273de0244e5c6ced50de6db1a35c8.jpg)  
Figure 10: The ordered and disordered Wyckof site predictions of the test set along the respected color bars. Top: The disordered Wyckof sites, with partial occupation of atoms along with its other characteristics. Bottom: The ordered Wyckof sites with an occupation of a single atom along with its other characteristics.

In Fig. 10, the partial occupancy, Wyckof letter, Wyckof multiplicity and fractional coordinates are compared to the target values, with a distinction between disordered and ordered Wyckof sites. For the Wyckof letter and Wyckof multiplicity, no obvious outliers are detected. The fractional coordinates exhibit noise around the 1:1 line, consistent with the error rate in Table 2, and this noise does not difer significantly between the disordered and ordered Wyckof sites. The partial occupancy also displays noise around the 1:1 line in both cases, although it is more pronounced for the disordered Wyckof sites. This observation aligns with the quantitative results in Table 2 and suggests that higher accuracy may be required in future training of the VAE model. However, achieving this improvement is challenging due to the high diversity in partial occupancy per Wyckof site within the dataset. To enhance accuracy, additional filtering strategies may be necessary to refine the dataset, or other training strategies may be needed.

![](images/101bf968a18c4e8f5c36b00193e9eed22e027ac2d1dfaf0a3b61fcb14265d4a7.jpg)  
Figure 11: Comparison between the symmetry required and the reconstructed Wyckof multiplicity of the test set, showing an SMA of 98.4%.

Moreover, the SMA can be visualized by plotting the reconstructed Wyckof multipliers, with the one required given the reconstructed Wyckof letter and space group, as illustrated in Fig. 11

C. Distribution of properties

![](images/7857e7daf01a0c383ef77ea686c15409860c75251f298e7cf24408d7f7b7a2f1.jpg)  
Figure 12: Statistical distributions of selected properties of 1000 virtual cells of sitedisordered $\mathrm { A g S b T e _ { 2 } }$ . The efect of supercell size (doubled vs. tripled) is compared. In cases where the distribution is approximately normal, the mean (mu) and standard deviation (sigma) are specified. For comparison, the experimental band gap of $\mathrm { A g S b T e _ { 2 } }$ is 0.71 eV[53] and the experimental density of $\mathrm { A g S b T e _ { 2 } }$ is $7 . 0 1 2 ~ \mathrm { g / c m ^ { 3 } }$ (marked with asterisk)[54].

Computed properties of disordered inorganic crystals with partial occupancy are not directly accessible by current first-principles methods or machine-learned force fields. Rather, we estimate these properties by generating a set of virtual cells, based on the crystal representation. By using a suficiently large size of the virtual cell (measured in terms of supercell size) and suficiently large number of virtual cells used to sample the configurational space, one can approximate the physical properties of the disordered inorganic crystal. Specifically, given a temperature T and using Maxwell-Boltzmann statistics, we can recover the expectation value ⟨P⟩ of a certain property P from the

Li8P8O27.68I0.48F0.48 Space Group: 62

Li4O17.12P8Cu1.04Ge1.84Rh0.72I0.8 Space Group: 62

calculated or predicted values $p _ { i }$ of each virtual cell (of energy $E _ { i } )$ in the sample set.

$$
\langle P \rangle = \sum_ {i} \frac {p _ {i} e ^ {\frac {- E _ {i}}{k _ {B} T}}}{\sum_ {j} e ^ {\frac {- E _ {j}}{k _ {B} T}}}\tag{5}
$$

Ignoring the efects of temperature, the properties are better represented as distributions, rather than single number figures. We give an example of the properties of disordered $\mathrm { A g S b T e _ { 2 } }$ (Fig. 12), with $\mathrm { A g }$ and Sb being partially occupied at the same Wyckof site. Total energies and densities are calculated using CHGNET[43], and band gaps are predicted using the GLLB-SC model in MEGNet[55]. We note that generating virtual cells from the doubled cell creates skewed or bimodal distributions of density and band gap that deviate from those of the tripled supercell, indicating the role of interference from the periodic boundary.

## D. Conditioned crystal structure generation

It is possible to condition crystal structure generation based on the framework of Dis-GEN. Thus, it is possible to choose any target value within our representation of the crystal structure. As an example, we utilize gradient descent to explore the latent space, enabling the generation of structures with a space group of 62, a single disordered site, and with the elements Li, P, and O positioned at one of the Wyckof sites. The gradient descent is utalized by defining a loss function for each condition, as well as use the Adam optimizer[52] to optimize the latent space according to the specified criteria. Generation based on area of the latent space following this conditioning is illustrated in Fig. 13 . If we want to apply further conditions, we use the representation and the loss as described in Section 3.2.

![](images/810f730cb161fac4fdf996ee48010cbc45cb6243b4c1c86421e2c50ffc1c66a1.jpg)

![](images/ce7451927212a0b2a25c11c79375ad3d0295f40d20807754e2b4bf67e053a80b.jpg)

![](images/3075b3c45f79cca3bd6e2dc82b9f58f1831214ce1112456f8048cfd00718477c.jpg)  
Li8P8O10.24Tl1.12Fe0.88Au0.48F0.4 Space Group: 62

Figure 13: Three generated disordered inorganic crystal structures with space group 62, 1 disordered Wyckof site and the elements Li, P and O. All crystals are viewed along the b-axis of the crystal.