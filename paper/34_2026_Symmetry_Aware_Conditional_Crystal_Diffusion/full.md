Graphical Abstract

# Symmetry-aware Conditional Generation of Crystal Structures Using Difusion Models

Takanori Ishii, Kaoru Hisama, Kohei Shinohara

![](images/c9ee679cee66dc6f24af298ab4498170253290dc6b962b0702a8cdf35625c6bf.jpg)

![](images/115fd02b040d25becad737ce7676c568b8e6138787778c7ca08a210302ce01e3.jpg)

## Highlights

Symmetry-aware Conditional Generation of Crystal Structures Using Difusion Models

Takanori Ishii, Kaoru Hisama, Kohei Shinohara

• Conditional generation of crystal structures using symmetry-aware Wyckof position-based architecture is realized.

• The proposed model improved the control of symmetry even after structure optimization.

• The zero-energy phase diagram task with given elements (Li–O) was successful.

• Some limitations of the method were also revealed.

# Symmetry-aware Conditional Generation of Crystal Structures Using Difusion Models

Takanori Ishii<sup>a,∗</sup>, Kaoru Hisama<sup>a,∗∗</sup>, Kohei Shinohara<sup>a</sup>

<sup>a</sup>Preferred Networks Inc., 1-6-1, Otemachi, Chiyoda-ku, Tokyo, 100-0004, Japan

## Abstract

The application of generative models in crystal structure prediction (CSP) has gained significant attention. Condi tional generation—particularly the generation of crystal structures with specified stability or other physical properties has been actively researched for material discovery purposes. Meanwhile, the generative models capable of symmetryaware generation are also under active development, because space group symmetry has a strong relationship with the physical properties of materials. In this study, we demonstrate that the symmetry control in the previous conditional crystal generation model may not be suficiently efective when space group constraints are applied as a condition. To address this problem, we propose the WyckofDif-Adaptor, which embeds conditional generation within a WyckofDif architecture that efectively difuses Wyckof positions to achieve precise symmetry control. We successfull generated formation energy phase diagrams while specifying stable structures of particular combination of elements, such as Li–O and Ti–O systems, while simultaneously preserving the symmetry of the input conditions. The proposed method with symmetry-aware conditional generation demonstrates promising results as an efective approach to achieving the discovery of novel materials with targeted physical properties.

Keywords:

Difusion model, Crystal structure prediction, Space group symmetry

## 1. Introduction

In materials discovery, crystal structure prediction (CSP), which is a computational method for finding new crystal structures, represents a fundamental and crit ical task that supports both upstream synthetic planning and experimental synthesis [1, 2]. When searching for experimentally unknown crystals, computational approaches such as CSP using theoretical calculations e.g., first-principles calculations, or empirical potentials have become increasingly important. In addition, methods for an autonomous exploration of new materials with a combination of theoretical prediction and laboratory automation have recently been reported remarkably [3, 4]. While CSP plays a vital role in predicting stable crystal structures, considering various polymorphic forms and compositional variations expands the search space exponentially, making computational methods essential for eficient exploration. Algorithms for generating novel crystal structures typically employ metaheuristic approaches, including random structure search, genetic algorithms, and Bayesian optimization, and many software packages have been developed for integrating these methods, such as USPEX [5], XtalOpt [6], CALYPSO [7], CrySPY [8] and others as one of the authors proposed recently [9]. However, there are still dificulties to overcome to search for novel and stable crystal structures from the vast degree of freedom of atom compositions, positions and shape of crystal lattice cells, and their symmetry with 230 space-groups.

Recent years have seen growing interest in alternative approaches using generative machine-learning models to predict candidate crystal structures, such as variational autoencoders (VAEs) and difusion models such as CDVAE [10], or DifCSP [11]. These methods aim to navigate the vast configurational spaces more eficiently by generating promising candidate structures. Those approaches are still under development [12], and benchmarking studies started to evaluate whether the models truly generate novel structures [13, 14]. Among these, MatterGen [15] was particularly notable as a model capable of conditional generation, which enables predictions of structures with desired properties provided with input labels (e.g., composition, energy as stability, band gap).

One key limitation of conventional approaches such as CDVAE or MatterGen is their inadequate treatment of crystal symmetry, particularly space-group symmetries. Because space groups are strongly linked to materials properties through structure–property relationships [16, 17, 18, 19], symmetry-aware generative models have been developed in recent years, including the difusion-based WyckofDif [20] and the flowmatching-based Space-Group Conditional Flow Matching (SGFM) [21]. These models incorporate symmetry by utilizing Wyckof positions—represented using fractional coordinates according to space group symmetry.

This study aims to clarify the limitations of conditional generation methods for crystal structure generation that incorporate space group symmetry, while simultaneously establishing a multiobjective conditional generation approach that integrates symmetry-aware modeling using the Wyckof positions. First, we evaluated the performance of a MatterGen-based model trained with space group constraints, finding that the built-in adapter module alone was insuficient for controlling symmetry. We then developed a WyckofDifbased model featuring an adapter module similar to MatterGen. This model is capable of both energycondition-based conditional generation and producing structures with specified space groups. The proposed WyckofDif-Adapter demonstrated the ability to preserve the symmetry specified during input. Furthermore, the model successfully reproduced the formation energy phase diagrams for binary systems (Li–O, Ti–O) with significantly faster computational times compared to the MatterGen-based model. The WyckofDif-Adapter approach presents a viable solution for achieving symmetry-aware conditional generation of novel crystals with desired symmetry, energy stability, and other physical properties. However, limitations were also identified, including the possibility of generating chemically unsound bond configurations and the inherent limitation that Wyckof position prediction becomes arbitrary in the WyckofDif-based architecture.

## 2. Computational Methods

## 2.1. WyckofDif-Adaptor architecture

To realize conditional generation of crystals under a symmetry-aware architecture, we implemented adaptor modules into the WyckofDif model. The fundamental concept of WyckofDif [20] involves first determining crystal symmetry before arranging atoms, which addresses the conventional crystal generation model’s tendency to produce structures with low symmetry space groups (specifically P1). By explicitly incorporating symmetry into the input, WyckofDif employs a discrete difusion model that directly processes the crystal’s symmetry information, including both space group and Wyckof positions. Since it explicitly uses symmetry as input and generates protostructures, i.e., elementby-Wyckof position occupancy information, WyckofDif difers from generation models like MatterGen that produce coordinate-based structures in that it guarantees the symmetry of generated crystal structures.

In WyckofDif, crystal structures are defined as a protostructure, $\pmb { M } = ( s , z ^ { \infty } , z ^ { 0 } )$ . Here, s represents the space group, $z ^ { \infty }$ denotes unconstrained Wyckof positions (general Wyckof positions in International Tables for Crystallography [22]) with degrees of freedom, and $z ^ { 0 }$ represents restricted Wyckof positions (special Wyckof positions in International Tables for Crystallography). The restricted Wyckof positions in this context refer to positions where some constraints are imposed on all coordinate axes $( x , y , z )$ , while all other Wyckof positions without such constraints are defined as general Wyckof positions. WyckofDif trains its model by performing discrete difusion inverse generation in the following manner. (1) For general Wyckof positions, it generates a matrix $z ^ { \infty }$ representing atom species × count. (2) For restricted Wyckof positions, it generates a vector $z ^ { 0 }$ representing atom species + 0 (vacant sites) (3) After (1) and (2), it uses these outputs to generate crystal structures through discrete difusion.

The original WyckofDif implementation does not support conditional generation using material property constraints. To enable this functionality through Mat terGen’s Adapter module, we implemented an Adapter module within WyckofDif itself. The WyckofDif-Adaptor is based on the MatterGen codebase. Figure 1 (a) shows the flow of the training and generation process. The training crystal structures are converted to Wyckof element matrices similar to the original WyckofDif, which denote the occupation of the element within the protostructure labels. The conditional properties such as chemical systems, and the energy above hull are also embedded to the WyckofGNN layers, the main neural network of this model. The WyckofGNN layer outputs the Wyckof element matrix. In the generation post-process, it is converted to a protostructure label [23, 24, 25, 26], which is available in Pymatgen [27] or Aflow [28] packages and converted to the conventional crystal structure with atom positions and the cell information using PyXtal. Figure 1 (b) shows the complete architecture diagram of the improved WyckofDif with integrated Adapter module. The conditional properties are embedded by the Adaptor modules during the n layers of the original WyckofGNN layer connections.

The difusion model architecture was configured with the following parameters. The maximum difusion time step T was set to 1000. For the compositional input, the maximum number of chemical elements is set to 100 (num\_elements = 100), with a maximum number of atoms per element set to 54 (max\_num\_atoms = 54). The core denoising network was configured with 3 GNN layers $\left( L = 3 \right)$ . The hidden dimension of the atomic feature vectors $h _ { i } ^ { l }$ was set to 256 (hidden\_dim = 256). The dimensionality of the position-specific embedding $h _ { i } ^ { \mathrm { p o s } }$ was 16 (dof\_pos\_sg\_emb\_size = 16). The SiLU (Sigmoid Linear Unit) was employed as the activation function throughout the network. Finally, the Adaptor module, responsible for processing compositional data, utilized a hidden layer dimension of 64 (adapter\_prop\_dim = 64).

## 2.2. Dataset, training and validation setup

The numerical experiment is performed by training both MatterGen and WyckofDif, specifying three conditions each: space group, energy above the hull, and atomic species. The training dataset utilizes the MP-20 dataset [29, 10], which was also employed in both MatterGen and WyckofDif. For the proposed WyckofDif-Adaptor, the learning rate of the base model and the finetuning model with the Adaptor module are set to $1 0 ^ { - 4 }$ , and $2 \times 1 0 ^ { - 4 }$ , respectively. The batch size of the training crystal structures are set to 32, and the epochs of the base model and the fine tuning model are 900, and 200, respectively.

The conditional fine-tuned models are tested for the tasks to explore the stable structures in formation energy phase diagrams of Li–O and Ti–O systems. The generated structures are optimized using MatterSim [30] to assess structural stability. The phase diagram tasks are executed under the input conditions are stable structure (energy above hull = 0), the chemical system (Li–O, and Ti–O) and the input set of space groups are specified based on the 20 most frequent space groups in the mp-20 dataset. Generation conditioned by larger numbers of elements is also performed for ternary Al-Mg-O, and quaternary Ba-Ta-In-O systems. The maximum number of post-processing attempts of the WyckofDif-Adaptor using PyXtal was set to 100, and if the protostructure of the generated crystal structure did not match the input protostructure, the structure generation was rejected.

The VESTA software [31] is used for visualization of the crystal structure in Figure 1, Figure 4, and 5. The Pymatgen phase diagram module [32, 33] is used for the visualization of the phase diagrams in Figure 3.

## 3. Results and Discussion

The stable structures are explored for the Li–O chemical system, generating total 1280 structures for each model (Mattergen/WyckofDif-Adaptor). Figure 2 (a) displays the heatmap of the crystal system corresponding to the specified space group from MatterGen conditioning generation and the subsequent structural opti mization using MatterSim. The vertical axis represents the space group specified during conditioning generation, while the horizontal axis indicates the resulting crystal system after structural optimization using Mat terSim. Structures where the diagonal elements of the heatmap exhibit darker colors indicate better results, as they maintain the specified space group classification even after structural optimization. The heatmap shows that while structures in the trigonal and mono clinic crystal systems somewhat preserve the specified space group classification after optimization, a macrolevel overview reveals that either the specified space group was never generated in the first place, or the structural optimization process resulted in structures that fall under crystal systems that cannot be classified using the specified space group. This suggests that controlling symmetry when generating crystal structures using MatterGen proves challenging. On the other hand, Figure 2 (b) shows the result using the proposed model of the WyckofDif-Adaptor. The diagonal components show darker colors, indicating that even when crystal structures are generated with specified space groups through conditional generation followed by structural optimization, they maintain the crystal system to which their specified space group belongs. This demonstrates that WyckofDif achieves better preservation of the specified symmetry than MatterGen in conditional generation.

The results suggest that MatterGen faces significant challenges in producing crystal structures that maintain symmetry if the target space group is given as input. To improve symmetry control capabilities, the symmetryaware architecture of the WyckofDif, which explicitly incorporates symmetry information such as Wyckof positions as input parameters, yielded better results.

Conditional generation of crystal structure not only controls the space groups but can also control the formation energy to explore stable phases for given element compositional space. Figure 3 (a) and 3 (b) show

(a)  
![](images/e61db3d35a30f0a2dcbe7810676218fbc32214cd4785314c61312a76a8db80f5.jpg)

![](images/dc94fc78dc8566869558cbdd360ecce674dbf77233990da90bc5ceb097747457.jpg)  
Figure 1: (a) Schematic diagram of the training and generation process of the WyckofDif-Adaptor, and (b) architecture of WyckofGNN model including the adaptor module.

(a)  
![](images/ad4a56a28ab1fcee6508744ce2db89a821d163b235e4ad7be2924681b22feb10.jpg)

(b)  
![](images/babff5d2d8ad3dfafb33e49cc920802d2c561484c0212054043be9e7128915ae.jpg)  
Figure 2: Heatmaps of the numbers of generated structure between input and generated structures, using (a) MatterGen and (b) WyckoffDiff-Adaptor, both conditioned by space group. The rows denote the space group of the input and the columns denote the crystal system of the generated structures after optimization using MatterSim. Note that the number of generated structure by WyckofDif-Adaptor for each input space group is less than the generation batch size 64, because the generated protostructure is duplicated.

Li–O phase diagrams plotted using diferent specifications for the energy above hull = 0, with Li–O as the system under study and the top 20 most frequently occurring space groups from the dataset categorized by space group. Red lines represent stable structures present in the Materials Project [29, 32, 34], while blue lines indicate the hull formed by connecting stable structures generated using MatterGen. Each diamond point corresponds to a single system generated by the model. Both of the Figures 3 (a) and 3 (b) show good agreement with the convex hull in the Materials Project data, clearly demonstrating that WyckofDif-Adaptor successfully explores a wide range of stable structures in the Li–O system. In addition, the generated structure by the WyckofDif-Adaptor reproduces the same configurations as the structure in the Materials Project database. Figure 4 (a) shows the structure of Li O crystal, which minimizes the formation energy in the phase diagram shown in Figure 3 (b), which is similar to mp-1960.

Figure 3 (c) and 3 (d) show the phase diagram of the formation energy for Ti–O systems generated using the MatterGen, and the WyckofDif-Adaptor, respectively. In these cases, both of the models can succeed in exploring the convex hull of the stable structures. However, the stable structures are not identical to those in Materials project. Figure 4 (b) shows the generated stable structure of TiO . It is diferent from the well-known rutile structure shown in Figure 4 (c), which appears in the convex hull in the Materials project (mp-390). The task of exhaustive search of the convex hull is still difficult, even if the specific element and energetic condi tions are given with the small number (1280 structures) of generated structures.

Although the chemical element, spacegroup, and energetic conditions are successfully controlled by the conditional generation by the Adaptor module, WyckofDif does have some limitations. Figure 5 (a) shows an example of these generated structures, under the space group conditioned with $F m \overline { { 3 } } m$ (No. 225), with energy above the hull = 0, for the Ba-Ta-In-O system. The expected structure in the Materials project is shown in Figure 5 (b), which is not in the training dataset (MP-20). The generated structures contain chemically unreasonable bond configurations with unnaturally neighboring O atoms around the Ta atoms. When these chemically implausible structures undergo structure optimization in MatterSim and subsequently phase diagram generation, they may exhibit higher energy values above the hull compared to those generated by MatterGen. Furthermore, in the heatmaps of space groups and crystal systems, the slightly increased occurrence of systems with lower symmetry when specifying a space group likely stems from the structure optimization in Matter-Sim with those inadequate initial generated structures, which significantly disrupted the structural symmetry after the optimization. The result suggests that the WyckofDif architecture may generate structures with insuficient assumption about the interaction among the atoms.

Another significant drawback is that the method loses information about the internal parameters in generalized positions. For generalized positions, the coordinate system becomes ambiguous due to the values of these internal parameters. Nevertheless, WyckofDif generates only protostructures based on the Wyckof Element Matrix, which do not contain any information about the internal parameters of generalized positions. Consequently, even in the original WyckofDif paper, the authors used PyXtal [35] to semirandomly determine internal parameters when generating crystal structures. This approach has the consequence that crystal structures containing important generalized positions tend to be dificult to generate. As an example, we demonstrate an attempt to generate the spinel-type structure $\mathrm { M g } \mathrm { A l } _ { 2 } \mathrm { O } _ { 4 }$ . Figures 5 (c) and (d) show the two structures with the same protostructure (A2BC4\_cF56\_227\_c\_b\_e: Al-Mg-O), but with diferent oxygen site internal parameters generated randomly using PyXtal, resulting in distinct structural configurations.

While the procedure of generating the protostructure can lead a problem of the arbitrary configurations with the protostructure, the computational cost for the generation is smaller, as it does not include the complete information on the coordinate and the lattice of the structure.

Table 1 presents the timing results for generating CIF files using MatterGen and WyckofDif. As a benchmark, Table 1 shows performance data for 16 samples in the Li–O system, generated under controlled condi tions using a V100 (16GB) GPU. MatterGen requires 366 seconds to generate cif files, whereas WyckofDif completes both prototype generation and the conversion from prototype to cif file in approximately 34 seconds and 26 seconds respectively, totaling about 60 seconds - roughly six times faster than MatterGen in cif file generation. This illustrates that while WyckofDif presents challenges in handling highly flexible positions like generalized positions, the procedure can ofer the advantage of rapid protostructure generation on the other hand.

(a)  
![](images/c16cb3a12899eb6d87be66fee89284fa7eb89cafe8a7e8d632e14d1c7026bf82.jpg)

(b)  
![](images/fbf7c105520400dd42d76da991b8fd877d831e4ddd6b9de54b417eb2f1fce3d6.jpg)

(c)  
![](images/308fcf20f91e70b4cb053250575bcfbad13f88cab315dac04341fef006940e89.jpg)

(d)  
![](images/47554716acb78260b52926c1eb473fe0df269b8c2f1ed017d6d6af8d192f0217.jpg)  
Figure 3: Predicted phase diagrams of (a) Li–O by MatterGen, (b) Li–O by WyckofDif-Adaptor, (c) Ti–O by MatterGen, (d) Ti–O by WyckofDif Adaptor, Red and blue lines represent the convex hull of formation energy drawn by Materials project data and generated structures by the model, respectively.

(a)  
![](images/2f17b313480ed6050dd960fc6b68ed2e212b8e339ac5fc16784f67da200cd33f.jpg)

(b)  
![](images/335bc4798eead6817e5e6cf3ae6f5568b97022f3524f51adc5b5d897b859a16d.jpg)

![](images/a70f7ef03f5dae89d076a941601db85aa175f52c71670a8795619a1a828ebbd9.jpg)  
Figure 4: (a) generated stable L $\mathbf { i } _ { 2 } \mathbf { O }$ structure in Li–O system shown in Figure 3 (b) , (b) generated stable TiO $\mathrm { T i O } _ { 2 }$ structure shown in Figure 4 (b), and (c) stable TiO structure in Materials project (mp-390).

(a)  
![](images/0df55e28eaa8ded97cb73b4e6c4c7a5c4d69f47fde69a5a0321abd985375b7a6.jpg)

(b)  
![](images/61b2344442e75c0be610d146108c1dffcf9424c814614c758fd1b60df30297ed.jpg)  
(d)

(c)  
![](images/7244d688dd435c8246639cf624717a47bfe0981de17884bdb598aa00104dfe37.jpg)

![](images/5c3c5c66822f7b10abe5a37097b5214dff08912928d22ca6c91a5ef7fe343180.jpg)  
Figure 5: (a) an example in Ba-Ta-In-O system generated using WyckofDif-Adaptor, compared to the (b) structure in the same system in the Materials Project, and (c,d) structures generated by the post processing using PyXtal from the same protostructure $( \mathrm { A 2 B C 4 \_ c F 5 6 \_ 2 2 7 \_ c \_ b \_ e : A l \mathrm { - } M g \mathrm { - } O ) }$

<table><tr><td></td><td>MatterGen</td><td>WyckoffDiff</td></tr><tr><td>Time [s]</td><td>366</td><td>60(34(prototype) + 26(structure))</td></tr></table>

Table 1: Comparison of CIF file generation times between MatterGen and WyckofDif.

## 4. Conclusion

In this study, we investigated the limitations of MatterGen and adopted WyckofDif as a model to address these limitations, enabling conditional generation and conducting experiments and analysis. The results revealed the following findings: Using WyckofDif enables the generation of structures that preserve the specified space group, resulting in structures with higher symmetry compared to MatterGen. WyckofDif can generate crystal structures significantly faster than MatterGen (approximately 6 times faster) while it cannot achieve the identical crystal structure with the degree of freedom of unconstrained Wyckof positions. In the Li–O system, we confirmed that it can produce stable structures comparable to those obtained using MP-20. In addition, we observed cases where the model generates structures with high symmetry but chemically un favorable bond configurations. Those structures may result in predictions of an unstable structure with symmetry lower than the input condition after the optimization of the structure.

## Declaration of competing interests

The authors declare that there is not any known competing financial interests or personal relationships that could have appeared to influence the work in this paper.

## Acknowledgments

The authors thank Akihide Hayashi and So Takamoto for fruitful discussions and helpful comments.

## Declaration of generative AI use

During the preparation of this work the author(s) used the Gemini Pro (https://gemini.google.com/) and the Plamo translation (https://translate. preferredai.jp/) in order to revise English expressions. After using this tool/service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the published article.

## Data Availability

The atomic structure data used for model training and comparative analysis are publicly and freely accessible. These structures were sourced from The Materials Project via its oficial API (https://next-gen. materialsproject.org/api) and specifically correspond to the contents of the MP-20 dataset [10]. All other data supporting the findings of this study are available from the corresponding author upon reasonable request.

## Code Availability

The implementation code for the difusion model and the associated materials science application is available in a public repository at: https://github.com/ pfnet-research/wyckoffdiff\_adaptor. The results are based on existing foundational libraries: the MatterSim library, which is available as detailed in [30], and the MatterGen framework is used for comparison of the model, which is available as detailed in [15].

## 4.1.

## References

[1] A. R. Oganov, C. J. Pickard, Q. Zhu, R. J. Needs, Structure prediction drives materials discovery, Nat. Rev. Mater. 4 (2019) 331–348. URL: http://dx. doi.org/10.1038/s41578-019-0101-8. doi:10.1038/s41578-019-0101-8.

[2] A. R. Oganov, Modern Methods of Crystal Structure Prediction, Wiley, 2010. URL: http: //dx.doi.org/10.1002/9783527632831. doi:10 1002/9783 27632831.

[3] A. Merchant, S. Batzner, S. S. Schoenholz, M. Aykol, G. Cheon, E. D. Cubuk, Scaling deep learning for materials discovery, Nature 624 (2023) 80–85. URL: http://dx.doi.org/ 10.1038/s41586-023-06735-9. doi:10.1038/ s41586-023-06735-9.

[4] N. J. Szymanski, B. Rendy, Y. Fei, R. E. Kumar, T. He, D. Milsted, M. J. McDermott, M. Gallant, E. D. Cubuk, A. Merchant, H. Kim, A. Jain, C. J. Bartel, K. Persson, Y. Zeng, G. Ceder, An autonomous laboratory for the accelerated synthesis of novel materials, Nature 624 (2023) 86–91. URL: http://dx.doi.org/ 10.1038/s41586-023-06734-w. doi:10.1038/ s41586-023-06734-w.

[5] A. O. Lyakhov, A. R. Oganov, H. T. Stokes, Q. Zhu, New developments in evolutionary structure prediction algorithm uspex, Comput. Phys. Commun. 184 (2013) 1172–1182. URL:https://www.sciencedirect.com/ science/article/pii/S0010465512004055. doi:https://doi.org/10.1016/j.cpc.2012. 12.009.

[6] D. C. Lonie, E. Zurek, Xtalopt: An opensource evolutionary algorithm for crystal structure prediction, Comput. Phys. Commun. 182 (2011) 372–387. URL: https://www.sciencedirect.com/ science/article/pii/S0010465510003140. doi:https://doi.org/10.1016/j.cpc.2010. 07.048.

[7] Y. M. YanChao WANG, Jian L, Calypso structure prediction method, Chin. Sci. Bull. 60 (2015) 2580–2587. URL: "http://www.sciengine. com/publisher/ScienceChinaPress/

journal/ChineseScienceBulletin/ 60/27/10.1360/N972015-00575. doi:10.1360/N972015-00575.

[8] T. Yamashita, S. Kanehira, N. Sato, H. Kino, K. Terayama, H. Sawahata, T. Sato, F. Utsuno, K. Tsuda, T. Miyake, T. Oguchi, Cryspy: a crystal structure prediction tool accelerated by machine learning, Sci. Technol. Adv. Mater. Method. 1 (2021) 87–97. URL: http://dx.doi.org/10. 1080/27660400.2021.1943171. doi:10.1080/ 27660400.2021.1943171.

[9] T. Shibayama, H. Imamura, K. Nishimra, K. Shinohara, C. Shinagawa, S. Takamoto, J. Li, Eficient crystal structure prediction using genetic algorithm and universal neural network potential, 2025. URL: https://arxiv.org/abs/2503. 21201. arXiv:2503.21201.

[10] T. Xie, X. Fu, O.-E. Ganea, R. Barzilay, T. Jaakkola, Crystal difusion variational autoencoder for periodic material generation, 2022. URL: https://arxiv.org/abs/2110.06197. arXiv:2110.06197.

[11] R. Jiao, W. Huang, P. Lin, J. Han, P. Chen, Y. Lu, Y. Liu, Crystal structure prediction by joint equivariant difusion, 2024. URL: https://arxiv. org/abs/2309.04475. arXiv:2309.04475.

[12] A. D. Handoko, R. I. Made, Artificial intelligence and generative models for materials discovery – a review, 2025. URL: https://arxiv.org/abs/ 2508.03278. arXiv:2508.03278.

[13] M. Negishi, H. Park, K. O. Mastej, A. Walsh, Continuous uniqueness and novelty metrics for generative modeling of inorganic crystals, in: AI for Accelerated Materials Design - NeurIPS 2025, 2025. URL: https://openreview.net/ forum?id=PiKMmLHbEH.

[14] A. Duval, S. Betala, S. P. Gleason, A. Xu, G. Channing, D. Levy, A. Ramlaoui, C. Fourrier, C. K. Joshi, N. Kazeev, S.-O. Kaba, F. Therrien, A. Hernández-García, R. Mercado, N. M. A. Krishnan, Lemat-genbench: Bridging the gap between crystal generation and materials discovery, in: AI for Accelerated Materials Design - NeurIPS 2025, 2025. URL: https://openreview.net/ forum?id=ZfPGcTfDWn.

[15] C. Zeni, R. Pinsler, D. Zügner, A. Fowler, M. Horton, X. Fu, Z. Wang, A. Shysheya, J. Crabbé,

S. Ueda, R. Sordillo, L. Sun, J. Smith, B. Nguyen, H. Schulz, S. Lewis, C.-W. Huang, Z. Lu, Y. Zhou, H. Yang, H. Hao, J. Li, C. Yang, W. Li, R. Tomioka, T. Xie, A generative model for inorganic materials design, Nature (2025). doi:10. 1038/s41586-025-08628-5.

[16] J. F. Nye, Physical properties of crystals, Oxford science publications, Oxford University Press, London, England, 1985.

[17] Y. Suzuki, T. Taniai, K. Saito, Y. Ushiku, K. Ono, Self-supervised learning of materials concepts from crystal structures via deep neural networks, Mach. Learn.: Sci. Technol. 3 (2022) 045034. URL: http://dx.doi.org/10.1088/ 2632-2153/aca23d. doi:10.1088/2632-2153/ aca23d.

[18] M. De Graef, M. E. McHenry, Structure of materials: an introduction to crystallography, difraction and symmetry, Cambridge University Press, 2012.

[19] W. D. Callister Jr, D. G. Rethwisch, Materials science and engineering: an introduction, John wiley & sons, 2020.

[20] F. E. Kelvinius, O. B. Andersson, A. S. Parackal, D. Qian, R. Armiento, F. Lindsten, Wyckofdif – a generative difusion model for crystal symmetry, 2025. URL: https://arxiv.org/abs/ 2502.06485. arXiv:2502.06485.

[21] O. Puny, Y. Lipman, B. K. Miller, Space group conditional flow matching, 2025. URL: https://arxiv.org/abs/2509.23822. arXiv:2509.23822

[22] I. C. on International Tables (Ed.), International Tables for Crystallography: International Tables Online, International Union of Crystallography, ???? URL: http://dx.doi. org/10.1107/97809553602060000001. doi:10.1107/97809553602060000001.

[23] M. J. Mehl, D. Hicks, C. Toher, O. Levy, R. M. Hanson, G. Hart, S. Curtarolo, The aflow library of crystallographic prototypes: Part 1, Comput. Mater. Sci. 136 (2017) S1–S828. URL: http://dx.doi. org/10.1016/j.commatsci.2017.01.017. doi:10.1016/j.commatsci.2017.01.017.

[24] D. Hicks, M. J. Mehl, E. Gossett, C. Toher, O. Levy, R. M. Hanson, G. Hart, S. Curtarolo, The aflow library of crystallographic

prototypes: Part 2, Computat. Mater. Sci. 161 (2019) S1–S1011. URL: http://dx.doi.org/ 10.1016/j.commatsci.2018.10.043. doi:10. 1016/j.commatsci.2018.10.043.

[25] D. Hicks, M. J. Mehl, M. Esters, C. Oses, O. Levy, G. L. Hart, C. Toher, S. Curtarolo, The aflow library of crystallographic prototypes: Part 3, Computat. Mater. Sci. 199 (2021) 110450. URL: http://dx.doi.org/ 10.1016/j.commatsci.2021.110450. doi:10. 1016/j.commatsci.2021.110450.

[26] H. Eckert, S. Divilov, M. J. Mehl, D. Hicks, A. C. Zettel, M. Esters, X. Campilongo, S. Curtarolo, The aflow library of crystallographic prototypes: Part 4, Comput. Mater. Sci. 240 (2024) 112988. URL: http://dx.doi.org/ 10.1016/j.commatsci.2024.112988. doi:10. 1016/j.commatsci.2024.112988.

[27] S. P. Ong, W. D. Richards, A. Jain, G. Hautier, M. Kocher, S. Cholia, D. Gunter, V. L. Chevrier, K. A. Persson, G. Ceder, Python materials genomics (pymatgen): A robust, open-source python library for materials analysis, Comput. Mater. Sci. 68 (2013) 314–319. URL: http://dx.doi.org/ 10.1016/j.commatsci.2012.10.028. doi:10. 1016/j.commatsci.2012.10.028.

[28] C. E. Calderon, J. J. Plata, C. Toher, C. Oses, O. Levy, M. Fornari, A. Natan, M. J. Mehl, G. Hart, M. Buongiorno Nardelli, S. Curtarolo, The aflow standard for high-throughput materials science calculations, Comput. Mat. Sci. 108 (2015) 233–238. URL: http://dx.doi.org/ 10.1016/j.commatsci.2015.07.019. doi:10. 1016/j.commatsci.2015.07.019.

[29] A. Jain, S. P. Ong, G. Hautier, W. Chen, W. D. Richards, S. Dacek, S. Cholia, D. Gunter, D. Skinner, G. Ceder, K. A. Persson, Commentary: The materials project: A materials genome approach to accelerating materials innovation, APL Mater. 1 (2013). URL: http://dx.doi.org/10.1063/ 1.4812323. doi:10.1063/1.4812323.

[30] H. Yang, C. Hu, Y. Zhou, X. Liu, Y. Shi, J. Li, G. Li, Z. Chen, S. Chen, C. Zeni, M. Horton, R. Pinsler, A. Fowler, D. Zügner, T. Xie, J. Smith, L. Sun, Q. Wang, L. Kong, C. Liu, H. Hao, Z. Lu, Mattersim: A deep learning atomistic model across elements, temperatures and pressures, arXiv preprint arXiv:2405.04967

(2024). URL: https://arxiv.org/abs/2405. 04967. arXiv:2405.04967.

[31] K. Momma, F. Izumi, Vesta 3for threedimensional visualization of crystal, volumetric and morphology data, J. Appl. Cryst. 44 (2011) 1272–1276. URL: http://dx. doi.org/10.1107/S0021889811038970. doi:10.1107/s0021889811038970.

[32] S. P. Ong, L. Wang, B. Kang, G. Ceder, Li-fe-p-o2 phase diagram from first principles calculations, Chem. Mater. 20 (2008) 1798–1807. URL: http://dx.doi.org/10.1021/cm702327g. doi:10.1021/cm702327g.

[33] S. P. Ong, A. Jain, G. Hautier, B. Kang, G. Ceder, Thermal stabilities of delithiated olivine mpo4 (m=fe, mn) cathodes investigated using first principles calculations, Electrochem. Commun. 12 (2010) 427–430. URL: http://dx. doi.org/10.1016/j.elecom.2010.01.010. doi:10.1016/j.elecom.2010.01.010.

[34] A. Jain, G. Hautier, S. Ong, C. Moore, C. Fischer, K. Persson, G. Ceder, Formation enthalpies by mixing gga and gga + u calculations, Phys. Rev. B 84 (2011) 045115. URL: http://link.aps. org/doi/10.1103/PhysRevB.84.045115. doi:10.1103/PhysRevB.84.045115.

[35] S. Fredericks, K. Parrish, D. Sayre, Q. Zhu, Pyxtal: A python library for crystal structure generation and symmetry analysis, Comput. Phys. Commun. 261 (2021) 107810. URL: http:// dx.doi.org/10.1016/j.cpc.2020.107810. doi:10.1016/j.cpc.2020.107810.