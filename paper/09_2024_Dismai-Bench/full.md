ARTICLE TYPE

Cite this: DOl: 00.0000/xxxxxxxxxx

# Dismai-Bench: Benchmarking and designing generative models using disordered materials and interfaces

Adrian Xiao Bin Yong,∗<sup>ab</sup> Tianyu Su,<sup>ab</sup> and Elif Ertekin∗<sup>bc</sup>

Received Date

Accepted Date

DOI:00.0000/xxxxxxxxxx

Generative models have received significant attention in recent years for materials science applications, particularly in the area of inverse design for materials discovery. However, these models are usually assessed based on newly generated, unverified materials, using heuristic metrics such as charge neutrality, which provide a narrow evaluation of a model’s performance. Also, current eforts for inorganic materials have predominantly focused on small, periodic crystals ( 20 atoms), even though the capability to generate large, more intricate and disordered structures would expand the applicability of generative modeling to a broader spectrum of materials. In this work, we present the Disordered Materials & Interfaces Benchmark (Dismai-Bench), a generative model benchmark that uses datasets of disordered alloys, interfaces, and amorphous silicon (256-264 atoms per structure). Models are trained on each dataset independently, and evaluated through direct structural comparisons between training and generated structures. Such comparisons are only possible because the material system of each training dataset is fixed. Benchmarking was performed on two graph difusion models and two (coordinate-based) U-Net difusion models. The graph models were found to significantly outperform the U-Net models due to the higher expressive power of graphs. While noise in the less expressive models can assist in discovering materials by facilitating exploration beyond the training distribution, these models face significant challenges when confronted with more complex structures. To further demonstrate the benefits of this benchmarking in the development process of a generative model, we considered the case of developing a point-cloud-based generative adversarial network (GAN) to generate low-energy disordered interfaces. We tested diferent GAN architectures and identified reasons for good/poor performance. We show that the best performing architecture, CryinGAN, outperforms the U-Net models, and is competitive against the graph models despite its lack of invariances and weaker expressive power. This work provides a new framework and insights to guide the development of future generative models, whether for ordered or disordered materials.

## 1 Introduction

Generative modeling has emerged as a powerful tool for tackling problems in materials science <sup>1,2</sup>. Initially limited to simpler molecules <sup>3,4</sup> and proteins <sup>5</sup>, generative modeling has since advanced to include inorganic materials <sup>6–8</sup> as well. The primary interest in generative modeling has been its promise for inverse materials design <sup>9–11</sup>, where the primary objective is to create new materials tailored to specific properties rather than screening known materials for desired characteristics. Generative models are distinguished from discriminative models, as the latter learns the conditional probability p(y  x) of observing a property (y) given a material representation (x). Instead, a generative model learns the joint probability distribution p(x, y) of the data that it was trained on, and samples from the distribution of structures.

While generative modeling efforts for inorganic materials <sup>9,11,12</sup> have primarily centered around simpler bulk crystals, there has been comparatively less emphasis on disordered systems, despite their relevance across a wide spectrum of applica tions<sup>13–15</sup>. Disordered systems usually have complex and irregular structures, necessitating large atomic representations and requiring more powerful generative models than those developed for simple crystals. They include structures that completely lack crystal lattices such as amorphous materials, as well as structures beyond bulk materials such as surfaces and interfaces. In direct physical modeling, disordered materials are most typically represented by large so-called “supercells” that (spuriously) introduce periodicity at larger length scales. Databases of disordered materials are growing <sup>16–18</sup>, offering compelling prospects for the inverse design of metal-organic frameworks, porous amorphous materials, amorphous battery materials, and more. Beyond materials discovery, generative modeling can be used to generate amorphous structures of arbitrarily large sizes upon training on smaller samples that capture material correlation lengths<sup>19</sup>. This capability enables more thorough investigations into properties that are influenced by size effects, such as thermal conductivity and mechanical properties. Generative modeling can also be used to refine atomic structures to align with experimental observations <sup>20</sup>, typically focusing on the refinement of disordered structures <sup>21,22</sup>. Yet, the application of generative modeling to disordered systems remains limited, such as generating 2D morphology rather than precise atomic structures<sup>19</sup>. Moreover, generative models have been reported to fail when applied to large systems<sup>11,23</sup>. To reap the benefits of generative modeling for disordered systems, better generative models need to be developed and evaluated on disordered systems.

When building a generative model, two major design decisions are the type of generative model and the material representation (i.e., the input used to describe the material). The compatibility of these two choices is important as well. The types of generative models that have been used for materials include variational autoencoders (VAEs) <sup>6,7,9,11</sup>, generative adversarial networks (GANs) <sup>8,10,24,25</sup>, diffusion models <sup>26–30</sup>, and language models <sup>31–33</sup>. Generative models were initially developed with two main types of material representations: (1) voxels <sup>6,7,11,12</sup> and (2) point clouds <sup>8–10,25</sup>. Voxel representation is memory intensive, resulting in limitations in the voxelization resolution and thus number of atoms (e.g., Court et al. <sup>11</sup> restricted the number of atoms to < 40 atoms per cell). Reconstruction issues were also reported<sup>11</sup> for non-cubic cells. On the other hand, point clouds directly represent structures using their atomic coordinates and lattice parameters, making them highly scalable with the number of atoms. However, the design of point cloud architectures that are symmetry-invariant is not trivial, as the commonly used PointNet architecture<sup>34</sup> does not include the desired symmetry invariances. More recently, other representations such as graphs <sup>26,30</sup>, coordinate-based representations (e.g., UniMat <sup>29</sup>, CrysTens<sup>28</sup>), and text-based representations<sup>31–33</sup> have also been explored. Graphs are particularly attractive due to their symmetry invariances and strong expressive power, capturing both geometrical features and neighbor information. However, graph convolutions become computationally and memory intensive as the number of atoms increases.

To compare different generative models and make design choices, it is necessary to sufficiently evaluate the generated structures for their validity. Training generative models for materials discovery inherently makes the evaluation of the models’ performance difficult. In more conventional problems such as image generation or speech synthesis, it is relatively easy to discern if the model has learned to generate realistic images or speech from the training data. However, it is much more difficult to determine if a newly generated material is realistic, or if the model is simply generating noise. Recent generative models<sup>26,27,29,33</sup> have relied on limited and heuristic metrics (e.g., charge neutrality, material space coverage) to evaluate and compare between models, making it difficult to meaningfully assess model performance. One approach to circumventing the issues of evaluating on new, unknown materials is to instead train the model on a fixed set of materials (e.g., perovskites). Restricting the material space allows for easier determination of whether the correct structure is being generated, and direct comparison of the properties between the generated and training structures can be performed. In this scenario, however, the materials on which the model is trained should be sufficiently challenging to provide meaningful evaluation of the model’s performance. In this regard, disordered materials are good candidates for the task, given that generative models can fail to generate even a single type of disordered material (e.g., amorphous silicon <sup>23</sup>).

In this work, we present the Disordered Materials & Interfaces Benchmark (Dismai-Bench), a generative model benchmark that uses datasets of an Fe Ni<sub>20</sub>Cr<sub>20</sub> austenitic stainless steel, a disordered $\mathrm { L i } _ { 3 } S \mathrm { c C l } _ { 6 } ( 1 0 0 ) \mathrm { - L i C o O } _ { 2 } ( 1 1 0 )$ battery interface, and amorphous silicon. Dismai-Bench evaluates generative models on a wide range of material disorder ranging from structural to configurational (see Fig. 1). Structural disorder increases from left to right, and configurational disorder increases from right to left, in Fig. 1. The composition of each dataset is fixed, and each structure has 256-264 atoms. We selected four recent diffusion models to be benchmarked on Dismai-Bench, including two models that use graph representations (CDVAE<sup>26</sup> & DiffCSP<sup>27</sup>) and two models that use coordinate-based representations (CrysTens<sup>28</sup> & Uni-Mat <sup>29</sup>). The models were trained on one dataset at a time, and the generated structures were compared with the training structures to obtain structural similarity metrics. These metrics quantify the model’s ability to learn complex structural patterns found in disordered materials. We show that the graph models outperform the coordinate-based models due to the higher expressive power of graphs. The success of the less expressive models in materials discovery<sup>29,33</sup> suggest that noisy models are better for discovering small crystals, but face challenges when tasked with generating larger, more complex structures.

To demonstrate the application of Dismai-Bench in the development of a generative model, we further considered the design of a GAN to generate low-interface-energy Li<sub>3</sub>ScCl<sub>6</sub>(100)- LiCoO<sub>2</sub>(110) interface structures. We chose the simple point cloud representation, and tested multiple different GAN architectures for which we included bond distance information explicitly in the GANs, instead of just atomic coordinates. Direct comparison between the generated and training structures identified the architecture that best achieved the intended goal, along with explanations for why the other architectures were less successful. We demonstrate that the best architecture, Crystal Interface Generative Adversarial Network (CryinGAN), can generate the disordered interfaces with low interface energy, and similar structural features to the training structures. Despite its design simplicity, CryinGAN outperforms the more recent coordinate-based diffusion models on Dismai-Bench. It does not outperform the graph diffusion models across all datasets, however, possibly as a result of its weaker expressive power and lack of invariances. Through this work, we present a novel framework for conducting meaningful comparisons between models, providing valuable insights into model weaknesses and failures to inform the design of future generative models.

![](images/f5996978b1c9701663d048dd83390a42a3b15c19c98aac04a29a083946a17ea6.jpg)  
Fig. 1 Datasets used in Dismai-Bench, consisting of a disordered $\mathsf { F e } _ { 6 0 } \mathsf { N i } _ { 2 0 } \mathsf { C r } _ { 2 0 }$ austenitic stainless steel system, a disordered $\mathsf { L i } _ { 3 } \mathsf { S c C l } _ { 6 } ( 1 0 0 ) \mathsf { - L i C o O } _ { 2 } ( 1 1 0 )$ battery interface system, and an amorphous silicon system.

## 2 Results and discussion

## 2.1 Datasets and interatomic potentials

An overview of the dataset curation is outlined here; further details are found in the Methods section. A total of six datasets are used in Dismai-Bench, consisting of four alloy datasets, one interface dataset, and one amorphous silicon dataset. Each dataset contains a total of 1,500 structures, split into 80 % training and 20 % validation data. Test sets are not needed since model performance is measured using the benchmark metrics.

## 2.1.1 $\mathbf { F e } _ { 6 0 } \mathbf { N i } _ { 2 0 } \mathbf { C r } _ { 2 0 }$ austenitic stainless steel

The stainless steel datasets consist of face-centered cubic (FCC) crystals that are structurally simple, but configurationally complex (refer to Fig. 1). Atoms of various species occupy the lattice sites with different ordering tendencies. The generative models are challenged with generating structures that not only have well-defined FCC lattices, but also the correct degrees of ordering. The stainless steel datasets were created using a cluster expansion Monte Carlo (CEMC) approach<sup>35,36</sup>. The cluster expansion (CE) potential was adapted from ref. 36 , where pair interactions up to the $7 ^ { \mathrm { t h } }$ neighbor shell were included. The composition of the structures is $\mathrm { F e } _ { 6 0 } \mathrm { N i } _ { 2 0 } \mathrm { C r } _ { 2 0 }$ , and each structure contains 256 atoms. Monte Carlo (MC) simulations were carried out in the canonical ensemble at 300 K and 1,500 K, such as to obtain datasets with different degrees of short-range order (SRO). The SRO is quantified using the Warren-Cowley SRO parameter<sup>37</sup>,

$$
\alpha_ {l} ^ {A B} = 1 - \frac {P _ {l} ^ {A B}}{C _ {A} C _ {B}} = 1 - \frac {p _ {l , A} ^ {B}}{C _ {B}},\tag{1}
$$

where $P _ { l } ^ { A B }$ is the probability of finding AB pairs in the l-th neighbor shell, and $p _ { l , A } ^ { B } = { P _ { l } ^ { A B } } / { C _ { A } }$ is the conditional probability of finding atom B in the l-th coordination shell of atom A. $C _ { A }$ and $C _ { B }$ are the concentration of A and B atoms respectively. SRO parameter α = 0 indicates zero correlation between atoms (as in a random solution), while $\alpha < 0$ indicates an attractive interaction and α > 0 indicates a repulsive interaction. Note that the A and B atoms can be of the same atomic species.

The SRO distributions of the 300 K and 1500 K alloy training datasets are shown in ESI Fig. S1 for the 1st and 2nd nearest neighbor interactions. The 300 K dataset shows more prominent SRO than the 1500 K dataset. The SRO parameter tends to distribute away from zero at 300 K, and consistently distribute near zero at 1500 K. We also created two additional datasets by filtering the CEMC-generated structures such that the SRO parameters have narrow distributions within 0.1 of the average values (see ESI Fig. S2). Sufficiently large number of structures were generated to obtain 1,500 structures for each dataset. We refer to the unfiltered and filtered datasets as the wide SRO and narrow SRO datasets respectively. This SRO filtering was performed to enable comparison of generative model performance when trained on structures with noisy SRO distribution (wide SRO dataset) and structures with less noisy SRO distribution (narrow SRO dataset).

## 2.1.2 Amorphous silicon

Amorphous silicon can be thought of as the polar opposite of the FCC alloys. Amorphous silicon consists of a single atomic species only, but completely lack ordering in the form of a crystalline lattice. The generative models are not assessed on any ability to learn ordering relationships between different atomic species. Instead, they are assessed on their abilities to learn the complex structural patterns found in amorphous silicon, such as neartetrahedral local environments and pair distribution functions. The amorphous silicon dataset was adapted from ref. 38. The original data consists of a $^ { 1 0 0 , 0 0 0 }$ -atom amorphous silicon structure generated through melt-quench molecular dynamics simula-$\tan ^ { 3 8 }$ . The structure was sliced into smaller blocks with lattice parameters corresponding to 256-atom amorphous silicon structures. The blocks were sliced at different locations to obtain a total of 1,500 blocks. Blocks with < 256 atoms had atoms added at random to low density regions, and blocks with > 256 atoms had atoms removed at random from high density regions, so that all blocks have 256 atoms. The $^ { 1 , 5 0 0 }$ structures were relaxed using a pre-trained ${ \tt S O A P - G A P ^ { 3 9 } }$ machine learning interatomic potential for Si. The resulting structures have a higher concentration of defects compared to the original 100,000-atom structure (refer to ESI Fig. S3) due to the slicing and atom addition/removal, but the Si coordination geometry remains predominantly tetrahedral.

## 2.1.3 Li<sub>3</sub>ScCl<sub>6</sub>(100)-LiCoO<sub>2</sub>(110) battery interface

The disordered interface dataset assesses the generative models on structures that exhibit a mixture of structural and configurational disorder (refer to Fig. 1). Atoms in the disordered interface region are not arranged in well-defined lattices, and coordinate with each other in a range of motifs. The models have to learn to generate these complex heterogeneous interfaces, where they need to construct the crystalline slabs and disordered interface region correctly. The interface considered in this work is a solidstate battery interface between the $\mathrm { L i C o O } _ { 2 }$ (LCO) cathode and the $\mathrm { L i } _ { 3 } \mathrm { S c C l } _ { 6 }$ (LSC) solid electrolyte. LCO is one of the most commonly used cathode materials in commercial Li-ion batteries<sup>40</sup>. $\mathrm { L S C ^ { 4 1 } }$ belongs to the class of halide solid electrolytes, which can achieve both high ionic conductivity and high-voltage stability, enabling the use of high-voltage cathodes in all-solid-state bat-$\mathrm { t e r i e s } ^ { 4 2 , 4 3 }$ . In previous $\mathrm { w o r k } ^ { 4 4 }$ , a similar disordered interface structure was observed between LCO and a different halide solid electrolyte, $\mathrm { L i } _ { 3 } \mathrm { Y C l } _ { 6 }$ , despite the different compositions and crystal structures of the halide solid electrolytes. Disordered interfaces have been observed experimentally across diverse material systems. They arise for a variety of reasons including elemental segregation to the interface <sup>45,46</sup>, intermixing across the interface <sup>47</sup>, and ion irradiation <sup>48</sup>. For the oxide-chloride interface system, we found that chlorides have an innate tendency to form disordered interfaces with oxides; further details are documented in ESI Supplementary Note 1.

The $\mathrm { L i } _ { 3 } S \mathrm { c C l } _ { 6 } ( 1 0 0 ) { \ - } \mathrm { L i C o O } _ { 2 } ( 1 1 0 )$ interface dataset was created by generating random interface structures and relaxing them.

Each structure was first constructed by randomly generating 3 formula units of LSC atoms in the interface region between the LSC and LCO slabs. For each structure, the thickness of the interface region was randomly selected between 4 and $6 \mathring { \mathrm { A } } ,$ and a random lateral displacement was applied to the LSC slab (translation allowed along the full range of both lateral directions). The randomly generated structures were relaxed using density functional theory (DFT) calculations.

To perform relaxations faster, we trained from scratch a machine learning interatomic potential, $\mathrm { M } 3 \mathrm { G N e t } ^ { 4 9 }$ , for the LSC-LCO interfaces. A total of 15,484 training structures consisting of optimized structures and intermediate ionic steps of the DFT relaxations were used to train the M3GNet interatomic potential. The M3GNet model achieved low test set mean absolute errors (MAEs) of 2.70 mev/atom, 20.9 meV/Å, and 0.0146 GPa for energy, force, and stress respectively. Machine learning interatomic potentials with similar (or higher) MAEs showed good performance in relaxations and molecular dynamics simulations when applied to other Li-ion conductors<sup>49,50</sup>. We then relaxed randomly generated interface structures using the M3GNet interatomic potential. The M3GNet-relaxed structures were found to be near DFT convergence (refer to Table 5 in the Methods section). The interface energies of the relaxed structures were distributed across a wide range (approximately $1 . 4 \ : \mathrm { J } / \mathrm { m } ^ { 2 } )$ as shown in ESI Fig. S4. We define structures with interface energies no higher than $0 . 4 \ : \mathrm { J } / \mathrm { m } ^ { 2 }$ relative to the lowest energy structure to be low-interface-energy structures. For reference, the observation frequency of a grain boundary in aluminum metal decreases by 95 % when the grain boundary energy increases by around 0.35 $J / \mathbf { m } ^ { 2 5 1 }$ . We assembled 1,500 low-interface-energy structures (all relaxed by M3GNet only) as the disordered interface dataset.

## 2.2 Generative models

Five generative models were benchmarked on Dismai-Bench. Four of these (CDVAE<sup>26</sup>, DiffCSP<sup>27</sup>, CrysTens<sup>28</sup>, $\mathrm { U n i M a t } ^ { 2 9 } )$ are existing models, and one (CryinGAN) was developed as part of this work to demonstrate the application of Dismai-Bench in model development. An overview of the first four models is outlined here, whereas CryinGAN will be presented in detail in Section 2.4.

CDVAE<sup>26</sup> is a VAE that uses equivariant graph neural networks for its encoder and decoder. The encoder is a graph convolutional network that encodes material structures into latent representations (z). Three multilayer perceptrons (MLPs) are used to predict the composition, lattice parameters, and number of atoms from z. These predictions are used to initialize structures (corresponding to the sampled z), where the atoms are initialized at random positions. The decoder is a graph diffusion model that denoises both the atomic coordinates and atomic species of the atoms.

In our early tests of training CDVAE on Dismai-Bench datasets, CDVAE was found to fail in generating structures with the correct compositions (see ESI Fig. S5). Although CDVAE was able to predict the compositions correctly from z, the compositions became incorrect after the atomic species of the atoms were denoised. Therefore, we modified CDVAE such that the atomic species denoising becomes an optional feature, and all CDVAE benchmarking was performed without atomic species denoising. We also tested the effect of atomic species denoising when CD-VAE is trained on the MP-20 dataset<sup>26</sup>, which includes structures from the Materials Project<sup>52</sup> of various compositions. Here, denoising the atomic species was found to increase the composition accuracy of reconstructed structures from around 24 % to 54 %. However, denoising the atomic species appears to be detrimental for larger structures (such as those in the Dismai-Bench datasets), and fails even when all structures have the same composition.

DiffCSP<sup>27</sup> is another graph diffusion model. The main feature introduced in DiffCSP is the ability to jointly denoise the atomic coordinates and lattice parameters. In contrast, CDVAE predicts the lattice parameters first, and they remain fixed throughout the diffusion steps. Note that DiffCSP does not denoise the atomic species. To better capture periodicity, DiffCSP also uses fractional instead of Cartesian coordinates (as in CDVAE), and uses periodic translation invariant Fourier transformations in its message passing. However, DiffCSP does not include bond angle information in its graphs, whereas CDVAE does.

When DiffCSP was trained on the disordered interface dataset allowing joint atomic coordinate and lattice parameter diffusion, the generated structures were found to be of poor quality (refer to ESI Fig. S6a). We modified DiffCSP to allow teacher forcing of lattice parameters during the initial training epochs, where the ground truth lattice parameters are used as input, and lattice cost is not used to update the model (only coordinate cost is used). The quality of the generated structures improved when trained with teacher forcing (see ESI Fig. S6b). However, structures with the best quality were still obtained when DiffCSP was trained without any lattice diffusion, using the ground truth lattice parameters as input (see ESI Fig. S6c). Therefore, all benchmarking of DiffCSP presented in Section 2.3 was performed without lattice denoising. This choice also provides a consistent comparison between DiffCSP and CDVAE, since CDVAE also does not perform lattice denoising. For reference, the Dismai-Bench metrics of DiffCSP trained with lattice denoising and teacher forcing are listed in ESI Table S1. DiffCSP performance drops with lattice denoising across the metrics (see Section 2.3 for benchmarking details).

CrysTens<sup>28</sup> is an image-like representation for materials. The pixel values of a CrysTens image are filled with information of the structure such as lattice parameters, fractional coordinates, and atomic number. Each CrysTens image has four channels, analogous to the RGB color channels of an image. The first channel includes a pairwise distance matrix between all atom pairs, and the remaining three channels include the pairwise ∆x, ∆y, and ∆z matrices respectively. CrysTens is used with a 2D U-Net diffusion model for image generation, and the generated CrysTens images are reconstructed back into material structures. We made no major modifications to the baseline implementation. The dimensions of the CrysTens images were increased to fit Dismai-Bench structures (original implementation only allowed up to 52 atoms). Refer to the Methods section for more details.

UniMat<sup>29</sup> is a video-like representation for materials. Each frame of a UniMat video represents a single atom in the structure, and has three channels corresponding to the x, y, and z coordinates. The atomic species of the atom is indicated by the pixel location in the frame (e.g., top left pixel is H), where those pixel values correspond to the coordinates of the atom, and all other pixel values are set to -1. UniMat is used with a 3D U-Net diffusion model for video generation, and the generated UniMat videos are reconstructed back into materials. Despite the lack of any geometrical information beyond atomic coordinates, Uni-Mat was shown to outperform CDVAE in discovering materials with lower formation energy (upon DFT relaxation of the generated structures). As the UniMat code is currently not openly available, we used an open-access implementation<sup>53</sup> of the 3D U-Net model <sup>54</sup> that the UniMat model was repurposed from. Besides this change, no major modifications were made to UniMat. The dimensions of the UniMat frames were decreased, since each Dismai-Bench structure has only five atomic species at most.

## 2.3 Dismai-Bench

Benchmarking was performed by training all generative models on each dataset separately from scratch, such that the models only generate one type of structure at a time. 1,000 structures were generated using each model, and post-processed as described in the Methods section. The disordered interface structures were relaxed using the M3GNet <sup>49</sup> interatomic potential, and the amorphous Si structures were relaxed using the SOAP-GAP<sup>39</sup> interatomic potential. No relaxations were performed on the alloy structures. These final structures were used to calculate the benchmark metrics. For each generative model architecture, three separate models were trained for each dataset, and the metrics were averaged across the three models.

Although the benchmark metrics for all five generative model architectures are listed in this section, only the results for CD-VAE, DiffCSP, CrysTens, and UniMat will be discussed here, since the CryinGAN architecture has not been presented yet (see Section 2.4). The benchmark results for CryinGAN will be discussed in Section 2.6, along with an overall comparison of the general performance of all architectures.

## 2.3.1 Disordered LSC-LCO interface

Examples of interface structures generated by the models are shown in Fig. 2. The structures shown are as-generated without any post-processing or relaxation. Visually, the structures generated by CryinGAN, CDVAE, and DiffCSP are similar to the training structures. The coordinate-based U-Net diffusion models gener ated the most noisy structures.

The generated structures were relaxed, and the benchmark metrics were calculated by analyzing the local coordination environment (motifs) of the atoms. The CrystalNNFingerprint<sup>55</sup>, which contains the coordination likelihoods and local structure order parameters of a given atom, was averaged across the structures generated by each model, and separately obtained for the training dataset as well. We calculated the fingerprints of the cations (Li, Co, and Sc) coordinated to the anions (Cl and O). We also appended the fraction of Cl and O neighbors in each motif to the fingerprints, so that the fingerprints contain both chemical and coordination information. For each model, the Euclidean distance between the average fingerprint of the training structures and the generated structures was calculated.

Table 1 Dismai-Bench metrics for the disordered LSC-LCO interfaces. Each metric is represented by the average value over 3 separately trained models. The minimum and maximum values are shown in brackets. For all metrics, lower is better.

<table><tr><td>Model</td><td> $d_{\text{Li}}$  (min, max)</td><td> $d_{\text{Co}}$  (min, max)</td><td> $d_{\text{Sc}}$  (min, max)</td><td> $d_{\text{all}}$  (min, max)</td><td>% struc failed (min, max)</td></tr><tr><td>CDVAE</td><td>0.0664(0.0601, 0.0697)</td><td>0.0427(0.0372, 0.0504)</td><td>0.201(0.186, 0.214)</td><td>0.0547(0.0508, 0.0589)</td><td>0.00(0.00, 0.00)</td></tr><tr><td>DiffCSP</td><td>0.0439(0.0414, 0.0474)</td><td>0.0272(0.0240, 0.0298)</td><td>0.0954(0.0909, 0.102)</td><td>0.0370(0.0353, 0.0388)</td><td>7.17(6.00, 8.90)</td></tr><tr><td>CrysTens</td><td>0.0202(0.0160, 0.0244)</td><td>0.0141(0.00707, 0.0239)</td><td>0.0972(0.0888, 0.106)</td><td>0.0213(0.0164, 0.0257)</td><td>55.3(50.6, 61.7)</td></tr><tr><td>UniMat</td><td>0.131(0.0966, 0.154)</td><td>0.235(0.165, 0.292)</td><td>0.101(0.0891, 0.111)</td><td>0.151(0.111, 0.181)</td><td>64.6(60.6, 68.3)</td></tr><tr><td>CryinGAN</td><td>0.0538(0.0466, 0.0600)</td><td>0.0274(0.0210, 0.0359)</td><td>0.0888(0.0838, 0.0963)</td><td>0.0426(0.0379, 0.0451)</td><td>9.00(7.20, 10.2)</td></tr></table>

![](images/e24968bfa7e0906c9979efb2f6a9a3eb66dd2abf146707d86a917f009cdef702.jpg)  
Fig. 2 Example disordered LSC-LCO interface structures generated by the generative models. The structures shown are as-generated by the models (i.e., no post-processing or relaxation). An example structure from the training dataset is also included for reference.

The benchmark metrics for the disordered interfaces are shown in Table 1. Parameters $d _ { \mathrm { L i } } , d _ { \mathrm { C o } } , d _ { \mathrm { S c } } ,$ , and $d _ { \mathrm { a l l } }$ represent the fingerprint Euclidean distance of $\operatorname { L i } , \operatorname { C o } , \operatorname { S c } ,$ and all cations respectively. The percentages of structures that failed to be post-processed or relaxed are also listed. Notably, CDVAE is the only model that generates structures close to being fully relaxed, requiring only an average of 10 relaxation steps per structure (see ESI Table S2). All other models required at least 68 relaxation steps on average, and the U-Net models have > 50 % failed structures. UniMat exhibited the highest % failed structures and $d _ { \mathrm { a l l } } .$ , likely because it uses a less expressive material representation (atomic coordinates only). CrysTens, despite the inclusion of bond distances, also has high % failed structures. Although its Euclidean distance metrics are small, the low values are only achieved after relaxation (refer to Fig. 2 and Table S2 for unrelaxed structures). On the other hand, the graph diffusion models perform significantly better than the U-Net diffusion models due to the higher expressive power of graphs. Comparing between CDVAE and DiffCSP, CDVAE generates interface structures closer to convergence than DiffCSP, but upon relaxation, DiffCSP achieves lower distance metrics than CDVAE.

## 2.3.2 Amorphous silicon

Examples of amorphous Si structures generated by the models are shown in Fig. 3. Only the graph diffusion models (CDVAE & DiffCSP) were able to generate the structures successfully. The other models generated random-looking structures with large voids and little bonding between atoms. Therefore, further detailed benchmarking of amorphous Si was only performed for CDVAE and DiffCSP. Similar to the disordered interfaces, we determined the coordination motif fingerprints of Si, and the Euclidean distance between the average fingerprint of the training and generated structures. We also determined the radial distribution functions (RDFs) and bond angle distributions of the structures, and compared them to that of the training set.

The benchmark metrics for amorphous Si are shown in Table 2. Parameters $d _ { \mathrm { m o t i f } } , d _ { \mathrm { r d f } } ,$ and $d _ { \mathrm { a n g l e } }$ represent the Euclidean distance for motif fingerprint, RDF, and bond angle distribution respectively. Both CDVAE and DiffCSP had 0 % failed structures, but CDVAE-generated structures were significantly closer to being fully relaxed than DiffCSP-generated structures. CDVAE only required an average of 23 relaxation steps per structure, whereas DiffCSP required an average of 140 steps per structure (see ESI Table S3). Similarly, all distance metrics of CDVAE are lower

Table 2 Dismai-Bench metrics for amorphous Si. Each metric is represented by the average value over 3 separately trained models. The minimum and maximum values are shown in brackets. For all metrics, lower is better.

<table><tr><td>Model</td><td> $d_{\text{motif}}$  (min, max)</td><td> $d_{\text{rdf}}$  (min, max)</td><td> $d_{\text{angle}}$  (min, max)</td><td>% struc failed (min, max)</td></tr><tr><td>CDVAE</td><td>0.0402(0.0396, 0.0412)</td><td>0.392(0.381, 0.408)</td><td>0.00332(0.00312, 0.00353)</td><td>0.00(0.00, 0.00)</td></tr><tr><td>DiffCSP</td><td>0.0647(0.0462, 0.0908)</td><td>1.39(1.03, 1.69)</td><td>0.0103(0.00797, 0.0133)</td><td>0.00(0.00, 0.00)</td></tr></table>

![](images/51008b4f64443d0954309762170f3193872648f4be738f525b7440cedb1b2be2.jpg)  
Fig. 3 Example amorphous Si structures generated by the generative models. The structures shown are as-generated by the models $( \mathsf { i . e . }$ , no post-processing or relaxation). An example structure from the training dataset is also included for reference.

than DiffCSP. The lack of bond angle information in DiffCSP’s graphs is likely one main contributor to these trends. The RDFs and bond angle distributions of CDVAE and DiffCSP are shown in ESI Fig. S7. DiffCSP and CDVAE encode distance information in their graphs, and both show similar RDFs to the training dataset. However, there is a clear difference when comparing the bond angle distributions, where DiffCSP shows a larger discrepancy with the training dataset than CDVAE. These results indicate that bond angle information is particularly beneficial for helping generative models learn amorphous structures, since amorphous structures have more complicated arrangements of atoms that do not locate on lattice sites.

## 2.3.3 Disordered stainless steel alloy

Examples of disordered alloy structures generated by the models are shown in Fig. 4. CryinGAN, CDVAE, and DiffCSP were able to generate the FCC alloy structures successfully, whereas CrysTens and UniMat were unable to reproduce the underlying FCC lattice. Therefore, detailed alloy benchmarking was only performed for CryinGAN, CDVAE, and DiffCSP. Interestingly, CD-VAE was prone to generating rotated structures (since graphs are rotationally invariant), but all DiffCSP-generated structures were unrotated. Some CDVAE-generated structures had noisy lattices, where atoms exhibited relatively large deviations from pristine FCC lattice sites (see ESI Fig. S8a), whereas all DiffCSPgenerated structures had well-defined lattices. A fraction of CDVAE-generated structures had slightly shorter lattice spacing, creating additional sites that were vacant since the total number of atoms was fixed (see ESI Fig. S8b). DiffCSP’s stronger ability to learn the FCC lattice is likely due to the use of fractional coordinates and Fourier transformations in its message passing to capture periodicity<sup>27</sup>.

The generated structures were post-processed to remove atoms not on lattice sites. Any structure with > 50 atoms removed ( 20 % of all atoms) was considered a failed structure and rejected. Then, the fingerprint of each structure was calculated using a vector of conditional probabilities of observing each cluster (monomer/dimer) in the structure, up to the $7 ^ { \mathrm { t h } }$ neighbor shell. The Euclidean distance between the average cluster fingerprint of the training and generated structures, d<sub>cluster</sub>, was calculated for each model.

Benchmark metrics for the disordered alloys are shown in Table 3. The percentage of failed structures is 0 % for DiffCSP and CryinGAN, while CDVAE exhibits a tiny percentage of failed structures. However, the percentage of structures with site vacancies is 90-100 % for DiffCSP and CryinGAN. In comparison, CDVAE has significantly lower percentages of structures with vacancies, around roughly 40 % for 300 K structures and 60 % for 1500 K structures. Although DiffCSP-generated structures had more well-defined lattices than CDVAE-generated structures, almost all structures had overlapping atoms on lattice sites, resulting in site vacancies in the structures.

For the 300 K structures with narrow SRO, the $d _ { \mathrm { c l u s t e r } }$ values of CDVAE and DiffCSP are similar. However, for the 300 K structures with wide SRO, CDVAE has lower $d _ { \mathrm { c l u s t e r } }$ than DiffCSP. The wide SRO structures have less consistent SRO distributions, so DiffCSP had more difficulty in learning the wide SRO structures than the narrow SRO structures. On the other hand, $d _ { \mathrm { c l u s t e r } }$ only increased slightly for CDVAE between the wide and narrow SRO structures, indicating CDVAE’s stronger ability to learn different degrees of SRO. For the 1500 K structures, which more resemble random solid solutions, there is little difference in $d _ { \mathrm { c l u s t e r } }$ between the narrow and wide SRO structures. Here, $d _ { \mathrm { c l u s t e r } }$ is lower for DiffCSP than CDVAE. Some factors contributing to DiffCSP’s better performance in generating random solid solutions may be its stronger ability in learning the FCC lattice, weaker ability in learning SRO patterns, and low number of site vacancies ( 1.5 vacancies per structure). The Warren-Cowley SRO parameter distributions for the 1st and 2nd nearest neighbor interactions are shown in ESI Fig. S9-11 for reference. Overall, the models were able to generate structures with similar SRO distributions to the training structures.

![](images/09811ebc21a324c13d69a3a614df1d0d180a64880489812e9607a381998fbdfa.jpg)  
Fig. 4 Example alloy structures (300 K, narrow SRO) generated by the generative models. The structures shown are as-generated by the models (i.e., no post-processing). An example structure from the training dataset is also included for reference.

Table 3 Dismai-Bench metrics for the disordered stainless steel alloy. Each metric is represented by the average value over 3 separately trained models. The minimum and maximum values are shown in brackets. For all metrics, lower is better.

<table><tr><td>Model</td><td> $d_{cluster}$ (min, max)</td><td>% struc w/ vac(min, max)</td><td>% struc failed(min, max)</td></tr><tr><td colspan="4">300 K, narrow SRO</td></tr><tr><td>CDVAE</td><td>0.0604(0.0540, 0.0675)</td><td>35.8(32.0, 41.2)</td><td>0.13(0.00, 0.40)</td></tr><tr><td>DiffCSP</td><td>0.0645(0.0566, 0.0792)</td><td>94.3(91.8, 96.5)</td><td>0.00(0.00, 0.00)</td></tr><tr><td>CryinGAN</td><td>0.117(0.106, 0.126)</td><td>100(100, 100)</td><td>0.00(0.00, 0.00)</td></tr><tr><td colspan="4">300 K, wide SRO</td></tr><tr><td>CDVAE</td><td>0.0658(0.0598, 0.0742)</td><td>37.4(34.0, 43.4)</td><td>0.07(0.00, 0.10)</td></tr><tr><td>DiffCSP</td><td>0.103(0.0831, 0.121)</td><td>95.8(95.4, 96.2)</td><td>0.00(0.00, 0.00)</td></tr><tr><td>CryinGAN</td><td>0.125(0.119, 0.129)</td><td>100(100, 100)</td><td>0.00(0.00, 0.00)</td></tr><tr><td colspan="4">1500 K, narrow SRO</td></tr><tr><td>CDVAE</td><td>0.0621(0.0589, 0.0665)</td><td>54.8(51.9, 56.8)</td><td>0.37(0.20, 0.50)</td></tr><tr><td>DiffCSP</td><td>0.0308(0.0304, 0.0313)</td><td>91.7(91.5, 91.8)</td><td>0.00(0.00, 0.00)</td></tr><tr><td>CryinGAN</td><td>0.0643(0.0629, 0.0659)</td><td>100(100, 100)</td><td>0.00(0.00, 0.00)</td></tr><tr><td colspan="4">1500 K, wide SRO</td></tr><tr><td>CDVAE</td><td>0.0618(0.0549, 0.0694)</td><td>61.3(55.9 68.2)</td><td>0.27(0.20, 0.30)</td></tr><tr><td>DiffCSP</td><td>0.0338(0.0332, 0.0342)</td><td>92.3(89.2, 94.4)</td><td>0.00(0.00, 0.00)</td></tr><tr><td>CryinGAN</td><td>0.0650(0.0609, 0.0691)</td><td>100(100, 100)</td><td>0.00(0.00, 0.00)</td></tr></table>

## 2.4 CryinGAN development

We present here a case study of developing a generative model with the help of Dismai-Bench, demonstrating how meaningful feedback about model performance is obtained through direct comparisons between generated and training structures. We considered the case of a point-cloud-based GAN to generate lowinterface-energy LSC-LCO interface structures. We chose to focus on the interface structures during development for simplicity, and subsequently benchmarked CryinGAN on other datasets to evaluate its generalizability. The disordered interfaces were also the only structures where all four diffusion models were able to generate successfully, hence providing the most informative model comparison. We show that, given the correct architecture, a coordinate-based representation can still perform well on Dismai-Bench (unlike CrysTens and UniMat), and that more complicated architectures do not necessarily outperform simpler architectures.

A typical GAN consists of two neural networks: a generator and a discriminator. The role of the generator is to generate material structures from input noise, whereas the role of the discriminator is to distinguish between the real (training) structures and the fake (generated) structures. The generator and discriminator compete with each other during training to progressively improve the quality of the generated structures. The point cloud representation was used for the GANs, and since all of the structures in the dataset share the same lattice parameters, each structure was represented by the fractional coordinates of its atoms only. We tested a couple of different GAN architectures as summarized in Fig. 5.

![](images/afaf345bd5e9a0530a0388ca33103af6017b21dad357c76eee275844f9debadd.jpg)  
Fig. 5 Schematic of GAN architectures tested. The discriminator either uses 1D convolutions (PointNet) or graph convolutions (CGCNN). For the 1D-convolution-based discriminators, the primary CryinGAN design consists of a fractional coordinate discriminator and a separate bond distance discriminator, where the output of the latter is weighted by λ. Alternate pooling choices were tested (CryinGAN-max and CryinGAN-mix). Graph convolution and diferent types of pooling afect the sampling sensitivity of the discriminator. CryinGAN-comb combines the two discriminators into a single discriminator.

The base GAN model (CryinGAN) was adapted from the Composition-Conditioned Crystal GAN (CCCGAN) presented by Kim et al. <sup>25</sup>, which was used to generate Mg-Mn-O ternary materials. One-dimensional (1D) convolutions were used in the discriminator to extract the latent features of structures, an inspiration taken from PointNet <sup>34</sup>, a 3D object classification and segmentation network. These 1D convolutions have been similarly implemented in other point-cloud-based crystal generative models such as FTCP-VAE<sup>9</sup> and CubicGAN<sup>10</sup>. We simplified and generalized CCCGAN to be used for any periodic system with fixed lattice, composition, and number of atoms. We did not include any conditional generation capability in CryinGAN for simplicity. The discriminator of the original CCCGAN relied solely on atomic coordinates and lattice parameters to distinguish between real and fake structures. To further provide explicit bond distance information to the discriminator, we added a second discriminator to the CryinGAN model that has the same architecture, but accepts bond distances as input instead of coordinates.

The CryinGAN model architecture is shown in Fig. 6. The generator accepts random gaussian noise as input, and produces fractional coordinates of structures as output. Of the two discriminators, one accepts fractional coordinates as input, and the other accepts bond distances (6 nearest-neighbors of each atom) as input. In the first convolutional layer of the discriminators, the fractional coordinates/bond distances are convoluted along each row separately (i.e., separate 1D convolutions for each atom). Note that CryinGAN is permutationally invariant to atom ordering within each atomic species block (e.g., order of the 72 Li atoms does not matter). CryinGAN implements the Wasserstein loss, which was shown to provide more stable training by preventing the vanishing gradients of the traditional GAN <sup>56,57</sup>. The discriminator loss function with a gradient penalty term for improved stability<sup>57</sup> is:

$$
L _ {\text { disc }} = \underset {\tilde {x} \sim \mathbb {P} _ {g}} {\mathbb {E}} [ D (\tilde {x}) ] - \underset {x \sim \mathbb {P} _ {r}} {\mathbb {E}} [ D (x) ] + \mu \underset {\hat {x} \sim \mathbb {P} _ {\hat {x}}} {\mathbb {E}} [ (\| \nabla_ {\hat {x}} D (\hat {x}) \| _ {2} - 1) ^ {2} ],\tag{2}
$$

where D is the discriminator output, x˜ and x are the inputs for generated and real structures respectively. The distribution $\mathbb { P } _ { \hat { x } }$ is taken over interpolated samples between the distribution of real structures $\mathbb { P } _ { r } ,$ and the distribution of generated structures $\mathbb { P } _ { g } .$ In the code implementation, xˆ is obtained by interpolating between the fractional coordinates/bond distances of training structures and generated structures. The interpolation point between any two data points is chosen randomly. The parameter $\mu$ is the gradient penalty coefficient set to 10 similar to past Wasserstein GANs <sup>10,25,57</sup>. The total discriminator loss, to be minimized, is a weighted sum of the losses from both discriminators

$$
L _ {\text { disc,total }} = L _ {\text { disc,coord }} + \lambda L _ {\text { disc,bond }}.\tag{3}
$$

Here, $L _ { \mathrm { d i s c , c o o r d } }$ and $L _ { \mathrm { d i s c , b o n d } }$ are the losses from the fractional coordinate discriminator and bond distance discriminator respectively, and $\lambda$ is the weight of the bond distance discriminator loss. The total generator loss, to be maximized, is computed similarly according to:

$$
L _ {\text { gen }} = \underset {\tilde {x} \sim \mathbb {P} _ {g}} {\mathbb {E}} \left[ D (\tilde {x}) \right]  ,\tag{4}
$$

$$
L _ {\mathrm{gen,total}} = L _ {\mathrm{gen,coord}} + \lambda L _ {\mathrm{gen,bond}}.\tag{5}
$$

Note that the base CryinGAN model uses only the fractional coordinate discriminator (λ = 0), which we use as the baseline reference model.

![](images/6749a3f7e8a80dd83e2b682420be172b4acd7e3ccbfa342e917141b4222cc850.jpg)  
Fig. 6 CryinGAN architecture. The generator takes in random Gaussian noise as input and produces fractional coordinates as output. There are two discriminators with the same architecture, but with diferent inputs (fractional coordinates or bond distances). D is the discriminator output used to calculate the losses. The numbers in brackets represent the dimensions of tensors before/after a layer, where the batch dimension is omitted. Note that 264 corresponds to the number of atoms in each interface structure. The size of the layers shown in the figure do not reflect the tensor dimensions.

We developed the GAN models with the intention of evaluating the best performing model by comparing between DFT-relaxed training and generated structures. The training dataset was curated from structures relaxed with the M3GNet interatomic potential followed by DFT calculations (refer to Methods section). Note that the CryinGAN Dismai-Bench metrics shown in Section 2.3 were calculated using the same procedure as described previously. To study the effect of λ on CryinGAN model performance, we trained CryinGAN models on the (DFT-relaxed) dataset of interface structures with varying λ. A visualization of the training process is shown in ESI Movie S1, where CryinGAN progressively learns to generate low interface energy structures over training epochs. Due to noise in the models, the generated structures often have a small fraction of atoms that are too close to each other. As λ increases, we found that the number of pairs of atoms generated too close together quickly decreases and then levels off around $\lambda \ : = \ : 0 . 0 5  – 0 . 1$ (see ESI Fig. S12). This observation is an indicator that including the bond distance discriminator is helpful for training the generator to create structures with more reasonable atom-atom distances. The generated structures were then relaxed using M3GNet, refer to ESI Fig. S13 for examples of structures before and after relaxation.

The objective was to obtain a model with the lowest interface energy distribution. Fig. 7 shows the interface energy distribution for the models trained with different λ. For each λ, three separate models were trained and the spread of the interface energy distributions is indicated by the shading (the distribution of all trained models without shading is provided in ESI Fig. S14). The results indicate that as λ increases from 0 to 0.05, the interface energy distribution shifts to lower energies. However, as λ further increases to 0.1, the interface energy distribution shifts to higher energies. The coordination motif fingerprint distance between the generated and training structures also shows the same trend (see ESI Fig. S15), where it decreases between λ = 0 and λ = 0.05, then increases when $\lambda > 0 . 0 5$ . These observations show that optimal values of λ improve model performance, but excessive weight on the bond distance discriminator causes the generator to prioritize the bond distances too much over positioning the atoms correctly. The use of a second discriminator does slow down training compared to using only a single discriminator, requiring around twice as long to train the model for the same number of epochs. However, we found that two discriminators still outperform a single discriminator given the same amount of training time (see ESI Fig. S16), justifying the benefits of the bond distance discriminator. Whereas around 34 % of the generated structures failed to converge during M3GNet relaxation for λ = 0, only around 11 % did not converge for $\lambda = 0 . 0 5$ . These results show that with an appropriately tuned λ, the bond distance discriminator improves model performance.

We further considered a couple of alternative GAN architectures (refer to Fig. 5). CryinGAN-comb combines both discriminators into a single discriminator, circumventing the need to tune λ. CryinGAN-max uses max pooling in the discriminator, instead of average pooling as in CryinGAN. CryinGAN-mix uses the mix pooling operation proposed by Wang et al.<sup>58</sup>, where both max and average pooling operations are used together. The type of pooling operation affects the sampling sensitivity of the discriminator and the overall performance of the GAN. The sampling sensitivity describes how sensitive the discriminator is to changes in point density or the sampling pattern of the input point cloud. Max pooling was reported to cause lower sampling sensitivity than average pooling <sup>58</sup>. Overall, CryinGAN was found to outperform all of these alternative architectures, see ESI Supplementary Note 2 for further details.

![](images/afdeea00f4a21602f1f979abdd50b157074774216f752084230ea7627debd2ac.jpg)  
Fig. 7 Normalized interface energy distributions of structures generated using CryinGAN trained with diferent λ values (0, 0.01, 0.05, and 0.1). The generated structures were relaxed using M3GNet, and the interface energies shown are based on M3GNet-calculated energies. For each λ value, three separate models were trained, and the spread of the interface energy distributions is indicated by the shading. As λ increases, the interface energy distribution initially shifts to lower energies, then shifts to higher energies.

The superior performance of CryinGAN over CryinGAN-max and CryinGAN-mix shows that higher sampling sensitivity is beneficial for learning atomic configurations. The sampling sensitivity can be further increased through the use of graph convolutions, where each atom is convoluted with its surrounding atoms and bonds. We attempted a graph convolutional discriminator by adapting the commonly used Crystal Graph Convolutional Neural Networks (CGCNN)<sup>59</sup>. However, the training losses diverged and it was not possible to train a GAN that could generate useful structures (see ESI Fig. S17). This result is consistent with the findings of Wang et al. <sup>58</sup>, whose graph convolutional GAN also failed to produce point clouds of 3D objects. Graph convolutions are highly sensitive to sampling, making them prone to overfocus on the sampling pattern of a point cloud instead of the overall structure. This overfocus bears similarity to the behavior observed here for CryinGAN at high λ values. For graph convolutions to be implemented in point-cloud-based GANs, we expect that a carefully designed architecture will be required to take advantage of its sampling sensitivity without destabilizing training.

## 2.5 Detailed evaluation of CryinGAN-generated interfaces

Here, we further evaluate CryinGAN to demonstrate that the generated structures are energetically and structurally similar to the training structures. We trained a CryinGAN model $( \lambda = 0 . 0 5 )$ for a higher number of epochs with a shorter interval between generator trainings (see Methods section for more details). Fig. 8 shows the interface energy distribution of the relaxed CryinGAN structures, compared to randomly generated structures (also relaxed). The shift of the interface energy distribution to the left shows that CryinGAN has learnt to generate low-interface-energy structures. With random generation, only around 48 % of the structures had low interface energy, whereas with CryinGAN, the percentage is around 85 %.

![](images/159eaba5f2c8ea6625223ff6cf91aa3b60c737d17e52647716a895cdb73c30b7.jpg)  
Fig. 8 Normalized interface energy distribution of structures generated using CryinGAN (green), compared against structures that were randomly generated (brown). All structures shown were relaxed using M3GNet followed by DFT calculations, and the energies shown are with respect to DFT-calculated energies. Randomly generated structures with (relaxed) normalized interface ene $\mathbf { g } \mathbf  \} \leq 0 \mathbf { \ J } / \mathbf { m } ^ { 2 }$ were used as the CryinGAN training dataset (yellow).

We filtered CryinGAN structures with low interface energy ( $0 \ J / \mathrm { m } ^ { 2 } )$ for structural comparison with the training structures. We also compared the CryinGAN structures to a dataset of high interface-energy structures $( > 0 ~ \mathrm { J / m } ^ { 2 } )$ that were randomly generated and relaxed. We analyzed the coordination motif fingerprints of the cations (Li and Sc) in the interface region coordinated to the anions (Cl and O), to determine the structural similarities/differences. The comparison for Li motifs showed smaller differences (see ESI Supplementary Note 3 for more details), so we focus the discussion here on Sc motifs. Table 4 shows the Euclidean distance and cosine similarity between the average interface Sc fingerprint of the CryinGAN/high energy dataset and the training dataset. The CryinGAN dataset has a lower Euclidean distance and higher cosine similarity than the high energy dataset. These results indicate that the interface Sc atoms in the CryinGAN structures are more similar to the low-interface-energy training structures, than the high-interface-energy structures.

Table 4 Euclidean distance and cosine similarity between the average interface Sc site fingerprint of the training structures and the CryinGAN/high-interface-energy structures. The 95 % bootstrap confidence intervals are shown in brackets.

<table><tr><td>Dataset</td><td>Euclidean distance (95 % CI)</td><td>Cosine similarity (95 % CI)</td></tr><tr><td>CryinGAN</td><td>0.2791(0.2500 to 0.3077)</td><td>0.9905(0.9886 to 0.9926)</td></tr><tr><td>High energy</td><td>0.7074(0.6734 to 0.7429)</td><td>0.9316(0.9250 to 0.9380)</td></tr></table>

Fig. 9 shows the distribution of selected Sc coordination motifs, focusing on the motifs that show the largest differences across the datasets. Each motif is further subdivided based on the number of O atoms in the coordination shell of Sc (the distribution of all coordination motifs is provided in ESI Fig. S18b for reference). Compared to the training dataset, the high energy dataset shows significantly higher percentages of motifs with no O atoms present, and lower percentages of motifs with O atoms. This finding indicates that the lower frequency of bonding between O (in LCO) and Sc leads to weaker interface binding and higher interface energy. In contrast, the CryinGAN dataset shows a higher frequency of Sc-O bonding than the training dataset, with higher percentages of motifs with 2 O atoms (trigonal bypyramidal and pentagonal pyramidal), and lower percentages of motifs with no O atoms (trigonal bypyramidal and octahedral). The average O bond count per Sc atom provided in ESI Fig. S19b also shows that the high energy structures have fewer Sc-O bonds, whereas the CryinGAN structures have higher number of Sc-O bonds. This analysis shows that although the Sc coordination environments of the CryinGAN structures differ from the training structures due to a higher frequency of Sc-O bonding, the Sc-O bonds are still a feature of the low-interface-energy structures. We also analyzed the RDFs of the interface Li and Sc atoms. The RDFs confirm the trends revealed by the coordination motif analysis, in which the CryinGAN dataset shows higher similarity to the training dataset than the high energy dataset (see ESI Supplementary Note 4 for more details).

## 2.6 Overall generative model comparisons and insights

The Dismai-Bench metrics of CryinGAN across all datasets are listed in Section 2.3. For the disordered interfaces, CryinGAN outperforms both U-Net diffusion models, despite that all three models use coordinate-based representations, and diffusion models are often reported to outperform GANs in image synthesis<sup>28,60,61</sup>. CryinGAN performs competitively with the graph diffusion models for the disordered interfaces, which is unexpected considering the lack of invariances and graph convolutions in Cryin-

![](images/7f2d87f926b3da359f6f7f047532110c0cc1895f2185c64fb9887fbf04669e4c.jpg)  
Fig. 9 Percentages of selected coordination motifs for Sc in the interface region. The motifs are subdivided based on the number of O atoms in the motif as indicated in brackets in the y-labels. The percentages of coordination motifs not shown are similar across the three datasets. Error bars represent 95 % bootstrap confidence intervals.

GAN. Nonetheless, the limited expressive power of point clouds does introduce challenges when CryinGAN is tasked with generating amorphous Si structures. However, CryinGAN is still able to generate the disordered alloy structures and reproduce the SRO distributions, while the other coordinate-based diffusion models struggled with this task. Apart from the 300 K dataset with narrow SRO, CryinGAN demonstrated similar metrics to the graph diffusion models (refer to Table 3). The results of this simple point-cloud-based GAN highlights the benefits and importance of robust generative model evaluation.

An overall ranking of all generative models based on their general performance on each Dismai-Bench dataset is visualized using a spider chart as shown in Fig. 10. The U-Net diffusion models struggled with most tasks in Dismai-Bench, while performing the best on the disordered interface dataset. Between the two, Crys-Tens performed marginally better on the disordered interfaces, probably as a result of the inclusion of distance matrices (albeit at a memory cost that scales with O(N<sup>2</sup>), N being the number of atoms). Also, both UniMat and CrysTens require data augmentation to compensate for their lack of all invariances, further increasing their memory requirements by orders of magnitude. We expect that the reason for the better performance on the disordered interface dataset is that the interface structures have sorted atom orderings that make learning easier for these models with image-/video-like representation. For example, the first 72 atoms are always Li, with the first 9 Li atoms always in the interface region, the next 9 Li atoms in the top layer of LCO, etc. In contrast, the other datasets do not have such well-sorted atom orderings. When CrysTens and UniMat were trained on disordered interface structures with randomized atom orderings, they were unable to generate the interface structures (see ESI Fig. S20). On the other hand, CryinGAN is permutationally invariant, so it does not rely on the sorted atom orderings to perform well on the interface dataset, and was able to generate the crystalline alloy structures.

![](images/0ace366999840d02ba8caa1e4bce451db15330953b8b7a7054be25d78f403900.jpg)  
Fig. 10 Spider chart of generative model ranking based the models’ general performance on each dataset. The models are ranked 1-5, where the outermost ring corresponds to rank 1 (best), and the center of the chart corresponds to rank 5 (worst).

The graph diffusion models demonstrated the best performance overall. Comparing the two models, CDVAE performed better on the amorphous Si and the 300 K alloy datasets, whereas DiffCSP performed better on the 1500 K alloy and interface datasets. CDVAE stands out as the only model that is able to generate structures that are nearly fully relaxed. In use cases where relaxation/post-processing is not feasible/practical (e.g., high-throughput materials discovery), CDVAE may show some advantages here. Although the graph models were successful in performing diffusion on atomic coordinates alone, they suffered when performing joint diffusion with atomic species or lattice parameters. When using atomic species diffusion, CDVAE was not able to generate the compositions correctly even though all Dismai-Bench datasets have fixed compositions. When using lattice diffusion, DiffCSP generated structures of lower quality. Such issues may be less severe when training on datasets with smaller number of atoms or lattice lengths, but future models can still improve upon their joint diffusion performance. To this end, Dismai-Bench provides a means for testing and evaluating different features/architectures (e.g., training DiffCSP with teacher forcing of the lattice parameters; see ESI Fig. S6).

Despite the superior performance of graph models on Dismai-Bench, there are also reports that less expressive generative models (e.g., UniMat<sup>29</sup>, language models<sup>31–33</sup>) can show comparable or even better performance in discovering novel materials than graph models. These seemingly conflicting observations suggest a need to reconsider material discovery strategies. Materials discovery can be formulated as an exploration-exploitation problem. Graph models are superior at learning structural patterns, and should likely learn and exploit more of the training distribution during generation. On the other hand, less expressive models learn more noisy distributions, and can readily explore outside of the training distribution during generation. Considering the relatively small size of training datasets ( 10<sup>4</sup> for the MP-20 dataset<sup>26</sup>) vs. the material space of possible compounds $( \sim 1 0 ^ { 1 2 }$ possible combinations of quaternary compounds <sup>62</sup>), it is arguable that exploration is more important that exploitation in materials discovery. However, good performance for materials discovery should not be confused with the ability to learn from training structures. While less expressive models may do well for the discovery of small structures, they may struggle when the size/complexity of the structures increases, as suggested here.

As the number of atoms and/or structural complexity of train ing samples increases, the importance of symmetry invariances and the expressive capability of generative models also grows. Graphs serve as one type of invariant representation among alter natives like smooth overlap of atomic positions (SOAP) vectors<sup>63</sup> and atom-centered symmetry functions (ACSFs)<sup>64</sup>. Exploring these invariant representations further is crucial, even if reconstruction back to atomic coordinates is necessary. Importantly, reconstruction does not necessarily pose a fundamental barrier, as demonstrated by Fung et al. <sup>65</sup>, who achieved it through gradientbased optimization using automatic differentiation. The Dismai-Bench findings underscore the need for higher expressive power to model more complex structures, despite potential increases in computational and memory requirements. As generative modeling advances towards larger datasets and more complex structures, the development of models capable of parallelization will be a critical research direction.

In this work, we introduced Dismai-Bench as a novel method for assessing generative models and obtaining valuable insights into their performance. The development of generative models, and machine learning models in general, is iterative and often counterintuitive, as evidenced by the development of CryinGAN. Surprising findings include instances where an older generation GAN architecture has outperformed newer diffusion architec tures, and that using two separate discriminators has yielded better results than using a single discriminator. Dismai-Bench proves effective in evaluating a generative model’s capability to learn intricate structural patterns, particularly those present in disordered materials. Consequently, Dismai-Bench may contribute to improving generative models not only for ordered materials but also for disordered ones. However, Dismai-Bench’s scope is limited in that it primarily assesses the accuracy of atomic positions, and does not evaluate a model’s proficiency in learning compositions or lattice parameters, because Dismai-Bench operates by fixing the composition and lattice while varying atomic positions. Moreover, generative models incorporating symmetry constraints <sup>66,67</sup> may not leverage Dismai-Bench for evaluation unless these constraints can be disabled. Dismai-Bench marks a significant initial stride towards robustly evaluating generative models, and we anticipate that new complementary benchmarks and datasets will emerge in the future.

## 3 Conclusions

We developed a new benchmark for generative models, Dismai-Bench, which evaluates models on datasets of large, disordered materials exhibiting different degrees of structural and configurational disorder. Instead of training across different compositions and space groups, models are trained on datasets with fixed composition and structure type. By fixing the material system, Dismai-Bench circumvents the challenges of evaluating models based on newly generated materials that cannot be verified. Graph diffusion models (CDVAE & DiffCSP) were found to outperform coordinate-based diffusion models (CrysTens & UniMat) on Dismai-Bench, due to the invariant nature and higher expressive power of graphs. Additionally, we introduced CryinGAN, a novel GAN based on point clouds, that was developed by evaluating candidate architectures through direct comparisons between training and generated structures. Despite its simple architecture without symmetry invariances or complex components, Cryin-GAN outperformed the coordinate-based diffusion models and demonstrated competitiveness with the graph diffusion models. Dismai-Bench provides meaningful evaluation for comparing between architectures, understanding model strengths and weaknesses, and ultimately informing design choices. Building the next generation of generative models will rely on not only developing better architectures and representations, but also adopting better evaluation methods. We hope that this work will help advance future generative models for both ordered and disordered materials, and inspire the development of other new innovative benchmarks.

## 4 Methods

## 4.1 Dismai-Bench datasets

Dismai-Bench uses a total of six datasets. Each dataset contains a total of 1,500 structures, split into 80 % training and 20 % validation data.

## 4.1.1 $\mathbf { F e } _ { 6 0 } \mathbf { N i } _ { 2 0 } \mathbf { C r } _ { 2 0 }$ austenitic stainless steel

A cluster expansion Monte Carlo approach<sup>35,36</sup> was used to generate the datasets of FCC $\mathrm { F e } _ { 6 0 } \mathrm { N i } _ { 2 0 } \mathrm { C r } _ { 2 0 }$ austenitic stainless steels. The CE model operates as a generalized Ising model<sup>68</sup> to describe the formation energy as a function of configuration. We adapted the CE model from ref. 36. A CE model with seven chemical dimers and three spin dimers was used to fit a dataset of FCC Fe-Ni-Cr alloys that were generated from spin-polarized DFT calculations. The CE model was fit using the least absolute shrinkage and selection operator (LASSO) and 10-fold cross-validation (CV) to determine the effective cluster interactions (ECI) values of the clusters. A comparison between the CE-calculated and DFTcalculated formation energies is shown in ESI Fig. S21a, and the ECI values obtained by the LASSO CV fit are shown in ESI Fig. S21b.

To generate the Dismai-Bench alloy structures, only the chemical terms of the CE model were used to obtain structures in a non-magnetic state. A 4 4 4 conventional FCC supercell, containing 256 atoms (154 Fe atoms, 51 Ni atoms, 51 Cr atoms), was used. We performed MC simulations in the canonical ensemble based on the Metropolis-Hastings algorithm<sup>69</sup>. Kawasaki dynamics <sup>70</sup> for atom swaps was applied to ensure that the composition of the system remained fixed. The alloy structures were sampled at temperatures of 300 K and 1,500 K, where 10 independent MC simulations were initialized for each temperature. For every MC simulation, $5 0 { , } 0 0 0$ passes were performed, and a MC snapshot was saved every 10 passes. For each temperature, 1,500 structures were assembled (without any restriction on SRO distribution) as the wide SRO dataset. Another 1,500 structures with SRO distribution $\mathrm { w i t h i n } \pm 0 . 1$ of the average SRO values were filtered as the narrow SRO dataset. Comparisons of the SRO between the $\mathrm { F e } _ { 6 0 } \mathrm { N i } _ { 2 0 } \mathrm { C r } _ { 2 0 }$ alloy modelled in Dismai-Bench and the original $\mathrm { F e } _ { 5 6 } \mathrm { C r } _ { 2 1 } \mathrm { N i } _ { 2 3 }$ alloy modelled in ref. 36 is shown in ESI Fig. S21c. The Dismai-Bench alloy shows qualitatively similar SRO trends to the original alloy that was modelled with magnetism and a larger set of clusters.

## 4.1.2 Amorphous silicon

We adapted the amorphous silicon dataset from ref. 38. The original data consists of a 100,000-atom amorphous silicon structure generated through melt-quench molecular dynamics simulation <sup>38</sup>. We sliced the structure into smaller blocks with lattice parameters corresponding to 256-atom amorphous silicon structures. The lattice lengths of the blocks were calculated by linearly scaling the lattice lengths of the 100,000-atom structure to 256 atoms. The blocks were sliced at different locations to obtain a total of 1,500 blocks. Blocks with < 256 atoms had atoms added at random to low density regions, and blocks with > 256 atoms had atoms removed at random from high density regions, until all blocks had 256 atoms. Atoms were added/removed to the boundary of the blocks only (where they were sliced). The density was calculated by dividing each face of a block into 2 2 regions and counting the number of atoms in each region. The 1,500 blocks were relaxed using a pre-trained ${ \tt S O A P - G A P ^ { 3 9 } }$ machine learning interatomic potential for Si. The structures were optimized using a conjugate gradient algorithm<sup>71</sup> through the atomic simulation environment (ASE) package<sup>72</sup>. Only the atomic positions were allowed to relax, and the relaxations were stopped when the force on each atom was below 0.05 eV/Å.

## 4.1.3 Li<sub>3</sub>ScCl<sub>6</sub>(100)-LiCoO<sub>2</sub>(110) battery interface

To construct the interface structures, we chose the orientations of LCO(110), a Li fast-diffusing plane<sup>73</sup>, and LSC(100), a representative plane. The surfaces of the LSC(100) slab are polar, so half of the Cl atoms were moved from one surface to the other to neutralize the polarity (resulting in ‘Tasker Type 2b’ surfaces <sup>74,75</sup>). Lattice matching between the two slabs was carried out using the MPInterfaces package<sup>76</sup>, which implements the lattice matching algorithm proposed by Zur et al. $\cdot ^ { 7 7 } .$ . The configuration of the lattice-matched interface is given in ESI Table ${ \cal S } 4 ,$ where the average lattice mismatch is 2.17 %.

In a preliminary test calculation, the interface was constructed by simply placing the LCO(110) and LSC(100) slabs in contact with each other, and we obtained a DFT-relaxed structure similar to that depicted in Fig. 1. An interface region with disordered LSC atoms formed with a thickness of around 5 Å. Using this structure as reference, we then generated random interface structures using the CALYPSO package<sup>78–80</sup>. We used LCO(110) and LSC(100) slabs with 4 and 7 layers respectively. For each structure, an interface region thickness was randomly chosen between 4 and $6 \mathring { \mathrm { A } } ,$ then the region was randomly populated with 3 formula units of LSC (9 Li, 3 Sc, and 18 Cl atoms). A random lateral displacement (in-plane direction parallel to the interface) was also applied to the LSC slab. A vacuum spacing of 14 $\mathring \mathrm { A }$ was included in all the interface structures. Each interface structure has a total of 264 atoms.

We relaxed the randomly generated interface structures with the M3GNet interatomic potential. Only the atom positions were allowed to relax, where the lateral lattice vectors were fixed to the optimized values of the LCO slab (the elastic moduli of $\mathrm { L C O } ^ { 8 1 }$ is significantly larger than $\mathrm { L S C } ^ { 8 2 } $ ). Similar to the amorphous Si dataset, the structures were optimized using a conjugate gradient algorithm through the ASE package, and the relaxations were stopped when the force on each atom was below 0.05 eV/Å. The normalized interface energies, $\tilde { \gamma } _ { \mathrm { i n t : } }$ , of the relaxed structures were calculated using the following equation:

$$
\tilde {\gamma} _ {\mathrm{int}} = \frac {E _ {\mathrm{int}} - N (- 4 . 7 8 \mathrm{eV/atom})}{A} \times (1. 6 0 2 1 8 \times 1 0 ^ {- 1 9} \mathrm{J/eV})\tag{6}
$$

where $E _ { \mathrm { i n t } }$ is the total energy of the interface in eV, N = 264 is the total number of atoms, and A is the interface area. The interface energies are normalized such that structures with interface energy $\leq 0 ~ \mathrm { J } / \mathrm { m } ^ { 2 }$ are considered to be low-interface-energy structures. 1,500 low-interface-energy structures were filtered from the relaxed structures to form the dataset.

## 4.2 Generative models

## 4.2.1 CDVAE

We modified CDVAE such that atomic species denoising becomes an optional feature, since atomic species denoising caused CDVAE to generate incorrect compositions when trained on Dismai-Bench datasets. All CDVAE models were trained without atomic species denoising. The same hyperparameters, optimizer, and learning rate scheduler as those used for the MP-20 dataset<sup>26</sup> were applied. All models were trained using a batch size of 8 for 1,000 epochs. Disordered interface and alloy structures were generated by running Langevin dynamics using 100 steps per noise level. For the amorphous Si structures, we were able to match the energy distribution of generated structures to the training structures (refer to example in ESI Fig. S22), so we used 6-7 steps per noise level based on whichever setting gave the best match.

## 4.2.2 DiffCSP

We used 4 layers and 256 hidden states for all DiffCSP mod els. The exponential noise scheduler parameter, $\sigma { _ T } ^ { 2 7 }$ , was set to 0.05 for amorphous ${ \mathrm { s i } } ,$ and 0.1 for disordered interfaces and alloys. The weight of the lattice cost was set to 0 for all models (i.e., no lattice diffusion). All other hyperparameters were set to the default values, and we used the same optimizer and learning rate scheduler as the original implementation <sup>27</sup>. All models were trained using a batch size of 4 for 1,000 epochs. All structures were generated using step size $\gamma = 1 \times 1 0 ^ { - 5 }$ and 1000 time steps. Although we added the option to train DiffCSP with teacher forcing of the lattice parameters, this feature was not used for the DiffCSP models benchmarked in Section 2.3, which did not use any lattice diffusion.

## 4.2.3 CrysTens

CrysTens uses the Imagen<sup>83</sup> model, a cascaded diffusion model consisting of a base U-Net that generates a lower resolution image, followed by a super-resolution U-Net that upsamples the lower resolution image to a higher resolution. We used 64 base channels for both U-Nets, where the first U-Net generates 64 64 images and the second U-Net upsamples them to the full-size CrysTens images. The optimizer and all other hyperparameters were set to be the same as the original CrysTens implementation<sup>28</sup>. Each U-Net was trained using a batch size of 8 for 150,000 training steps. Structures were generated using 100 time steps, where the energy distribution of the generated structures had already converged at this setting (refer to ESI Fig. S23). The CrysTens images were reconstructed into atomic structures using the ground truth lattice parameters. Althought the generated lattice lengths and angles from the CrysTens images were not used, their MAEs were small, around 0.02 Å and $0 . 0 2 ^ { \circ }$ respectively. The composition accuracy of the generated structures was 100 %. The atomic coordinates of each atom was determined by constructing directional graphs using the coordinate pixels and the pairwise ∆x, ∆y, and ∆z pixels, as described in ref. 28. Then, the coordinate predictions from the directional graphs were averaged. However, unlike the original implementation, we did not perform k-means clustering on the averaged atomic coordinates (and atomic species), since this was a post-processing step intended to manually "denoise" the reconstructed structures using an arbitrary choice of k.

For CrysTens, we augmented the disordered interface dataset by applying random permutations (shuffling) to the atoms in the interface region. CrysTens was found to perform poorly when data augmentation was performed by permutating all atoms (see ESI Fig. S20). Each structure in the interface dataset was constructed with the same LSC and LCO slabs, as well as three formula units of LSC randomly generated in the interface region. As a result, the ordering of the atoms in the slabs is consistent across all structures, making it easier for CrysTens to learn these structures. Therefore, we only shuffled the ordering of the atoms in the interface region, where each structure was augmented 49 times. For amorphous Si and the alloys, which have no consistent atom orderings in their datasets, CrysTens was unable to generate meaningful structures even with data augmentation (see Fig.

3 and Fig. 4).

## 4.2.4 UniMat

The original UniMat <sup>29</sup> code is unfortunately not openly available, so we used an open-access implementation<sup>53</sup> of the 3D U-Net $\mathrm { m o d e l } ^ { 5 4 }$ that the UniMat model was repurposed from. We used the hyperparameters as listed in ESI Table S5 for the U-Net. 4 4 video frames were used for the UniMat representation, which is the smallest frame size compatible with U-Net model configuration. The Adam optimizer<sup>84</sup> was used with learning rate = $1 \times 1 0 ^ { - 4 } , \beta _ { 1 } = 0 . 9 _ { : }$ and $\beta _ { 2 } = 0 . 9 9$ . The U-Net was trained using a batch size of 8 for 150,000 training steps. Structures were generated using 100 time steps, where the energy distribution of the generated structures had already converged at this setting (refer to ESI Fig. S24). We did not include the lattice parameters in the UniMat representation, and simply used the ground truth lattice parameters to reconstruct the structures $( \mathrm { i . e . , }$ , no lattice diffusion). The average composition accuracy of the generated structures was 99.5 %. Structures with incorrect compositions were considered failed structures and rejected. Similar to CrysTens, we augmented the disordered interface dataset by shuffling the atoms in the interface region, augmenting 49 times per structure. For amorphous Si and the alloys, UniMat was unable to generate meaningful structures even with data augmentation (see Fig. 3 and Fig. 4).

## 4.2.5 CryinGAN

The CryinGAN architecture is as shown in Fig. 6. CryinGAN was developed using a different interface dataset from the Dismai-Bench interface datatset, consisting of 1,500 low-interface-energy structures relaxed using M3GNet followed by DFT calculations. This is to facilitate evaluation of the best performing model through comparisons between DFT-relaxed training and generated structures. Benchmarking of CryinGAN was still carried out by training models on the Dismai-Bench datasets. During model development, CryinGAN models were trained with different λ values to study the effect of λ on model performance. The models were trained with a batch size of 32 for 100,000 epochs. Adam optimizers with learning rate of $5 \times 1 0 ^ { - 5 }$ were used for the generator and discriminator(s). The generator was trained only once every 5 batches to help stabilize the training. CryinGAN-comb, CryinGAN-max, and CryinGAN-mix models were trained using the same procedure. CryinGAN-comb uses only a single combined discriminator, so no λ testing was required. CryinGAN-max and CryinGAN-mix were trained using λ = 0 and 0.05. For $\lambda = 0 ,$ max pooling and mix pooling were used for the fractional coordinate discriminator of CryinGAN-max and CryinGAN-mix respectively. For $\lambda = 0 . 0 5 ,$ , max pooling and mix pooling were used for the bond distance discriminator of CryinGAN-max and CryinGAN-mix respectively, whereas average pooling was used for the fractional coordinate discriminator of both models. The various GAN models were compared using 1,000 structures generated from each model.

We also tested a graph convolutional neural network architecture by adapting CGCNN <sup>59</sup> as the discriminator. Instead of predicting material properties, the output of CGCNN was used to estimate the Wasserstein distance between the training and generated structures. Default values for the hyperparameters were used, as provided in the code repository of CGCNN. The GAN was optimized using the Adam optimizer and a batch size of 32, where we tested learning rates of $1 0 ^ { - 2 } , \ 1 0 ^ { - 3 } , \ 1 0 ^ { - 4 }$ , and $1 0 ^ { - 5 }$ We found that the losses diverged and the GAN was unable to generate meaningful structures. We did not further pursue the development of graph convolutional neural networks as discrimi nators, considering similar failures reported in literature for point cloud GANs<sup>58</sup>.

The best GAN architecture was found to be CryinGAN using both discriminators. For the disordered interface, $\lambda = 0 . 0 5$ was found to be optimum (see ESI Fig. S15). For the alloys, $\lambda = 0 . 1$ was found to be optimum (see ESI Fig. S25). For amorphous Si, CryinGAN was unable to generate meaningful structures (see Fig. 3), so it was not benchmarked for amorphous Si. Benchmark models were trained on the Dismai-Bench disordered interface and alloy datasets using $\lambda \ : = \ : 0 . 0 5$ and 0.1 respectively. For the disordered interface dataset, we did not perform any data augmentation. CryinGAN is permutationally invariant, and the model does not need to learn to generate rotated interface structures. Each structure in the dataset was originally generated with the LCO slab fixed and the LSC slab randomly displaced laterally (parallel to the interface). Training models on a dataset with lateral translation augmentations was found to slow down Cryin-GAN’s learning, since it had to learn to generate structures with displaced LCO (and LSC) slabs. Therefore, we did not apply any translation augmentation as well. For the alloy datasets, we performed data augmentation by translating the structures by integer multiples of the unit cell lattice constant (3.6 Å). Each structure is a 4 4 4 supercell, giving $4 ^ { 3 } - 1 = 6 3$ unique translations, so we augmented each structure 63 times. The disordered interface and alloy benchmark models were trained for 100,000 and 1,500 epochs respectively, and models from the last epoch were used for benchmarking. All models were trained with a batch size of 32.

## 4.3 Dismai-Bench benchmarking

Benchmarking was performed by training all generative models on each dataset separately from scratch, such that the models only generate one type of structure at a time. For each generative model architecture, three separate models were trained for each dataset, and the benchmark metrics were averaged. 1,000 structures were generated for each model to calculate the benchmark metrics.

## 4.3.1 Disordered LSC-LCO interface

The generated interface structures were first post-processed by moving apart atoms that were too close together using an iterative algorithm. In each iteration, the algorithm determines all unique pairs of atoms too close together, and increases the magnitude of their bond vectors. The algorithm repeats itself until all atomic distances are > 1.5 Å. We set a maximum of 100 iterations, and any structure that still had atoms too close together after 100 iterations was rejected. The structures were then relaxed using the M3GNet interatomic potential, allowing only the atom positions to relax. The relaxations were stopped when the force on each atom was below 0.05 $\mathrm { e V / \mathring A . }$ . The percentage of failed structures was calculated.

For each successfully relaxed structure, the CrystalNNFingerprint <sup>55</sup> was calculated for the cations (Li, Co, and Sc), allowing only the anions (Cl and O) to be considered as neighbors. We also appended the fraction of Cl and O neighbors in each motif to the fingerprints, so that the fingerprints contain both chemical and coordination information. Average fingerprints were calculated by averaging the site fingerprints of each structure, then averaging across all structures. The Euclidean distances between the average fingerprint of the generated structures and the training structures were calculated.

## 4.3.2 Amorphous Si

The generated amorphous Si structures were post-processed to move apart atoms too close together, using the same procedure described for the disordered interfaces. The structures were then relaxed using the SOAP-GAP interatomic potential, allowing only the atom positions to relax. The relaxations were stopped when the force on each atom was below 0.05 $\mathrm { e V / \mathring A }$ . The percentage of failed structures was calculated.

For each successfully relaxed structure, the CrystalNNFingerprint <sup>55</sup> was calculated for all Si atoms. The Euclidean distances between the average fingerprint of the generated structures and the training structures were calculated. The RDF of each structure was calculated using the vasppy <sup>85</sup> package. The RDFs were calculated between 0.0 Å and 10.0 Å using a bin width of 0.02 Å. The RDFs were averaged across structures, and the Euclidean distances between the average RDF of the generated structures and the training structures were calculated. The bond angles of each structure was also calculated. The neighbors of each atom were determined using the CrystalNN<sup>55</sup> algorithm. The bond angle distribution was calculated by binning the bond angles using a bin width of $0 . 5 ^ { \circ }$ . The bond angle distributions were averaged across structures, and the Euclidean distances between the average bond angle distribution of the generated structures and the training structures were calculated.

## 4.3.3 Disordered stainless steel alloy

The generated alloy structures were post-processed to remove atoms not on lattice sites. An atom was considered to be on a lattice site if it was within a 0.8 Å radius of the lattice site. If a lattice site already had an atom assigned to it, no other atom can be assigned to the site. Any structure with > 50 atoms removed ( 20 % of all atoms) was considered a failed structure and rejected. The percentages of failed structures and accepted structures with site vacancies were calculated.

The clusters (1 monomer and 7 dimers) of each structure were counted, where we considered up to the $7 ^ { \mathrm { t h } }$ neighbor shell. A fingerprint was constructed for each structure using the vector of conditional probabilities of observing each cluster (e.g., the probability of observing a 1st nearest neighbor Cr-Fe dimer given two nearest neighbor sites). The Euclidean distances between the average cluster fingerprint of the generated structures and the training structures were calculated.

## 4.4 Detailed evaluation of CryinGAN-generated interfaces

We further evaluated the disordered interface structures generated by CryinGAN. We trained a CryinGAN model on the dataset of DFT-relaxed interface structures with $\lambda = 0 . 0 5$ . The generator was trained once every 2 batches to speed up the training. We found the training to be stable at this frequency as shown by the Wasserstein distance plot in ESI Fig. S26a. Although the Wasserstein distance plateaued early in the training, the percentage of (relaxed) low-interface-energy structures continued to gradually increase (see ESI Fig. S26b and c). We stopped the training when the energy improvements have mostly plateaued. Structures were generated using the model from the last epoch, and relaxed using M3GNet followed by DFT calculations. Low-interface-energy structures were filtered from the relaxed structures.

Three datasets were used to perform the structural analysis: (1) CryinGAN-generated structures with low interface energy $( \leq 0 . \mathrm { J } / \mathrm { m } ^ { 2 } )$ , (2) randomly generated structures with low interface energy (i.e., the training structures), and (3) randomly generated structures with high interface energy $( > 0 ~ \mathrm { J / m } ^ { 2 } )$ . Each dataset contains 1,500 structures that were relaxed using M3GNet followed by DFT calculations. The coordination environment of atoms in the interface region was compared between the datasets. The coordination motif fingerprints of Li and Sc atoms in the interface region were calculated for each dataset and averaged. The Euclidean distance and cosine similarity between the average fingerprint of the CryinGAN/high energy dataset and the training dataset were calculated. To visualize the coordination motif distribution of the datasets, the most likely coordination motif of each interface Li/Sc atom was identified by first selecting the coordination number with the highest likelihood, then selecting the coordination motif of this coordination number with the highest local structure order parameter (LoStOP)<sup>55</sup>. We only plotted coordination motifs that appeared in > 1 % of the interface Li/Sc atoms in the training structures. 95 % bootstrap pivotal confidence intervals<sup>86</sup> were calculated using 1,000 bootstrap samples with 1,500 structures in each sample.

## 4.5 DFT calculations

All DFT calculations were performed using the Vienna Ab initio Simulation Package (VASP) <sup>87–90</sup>, with the projector augmentedwave (PAW) method<sup>91,92</sup>. The Li $( 1 s ^ { 2 } 2 s ^ { 1 } ) , \mathrm { S c } ( 3 s ^ { 2 } 3 p ^ { 6 } 3 d ^ { 2 } 4 s ^ { 1 } )$ Co $( 3 d ^ { 8 } 4 s ^ { 1 } ) , \mathrm { C l } ( 3 s ^ { 2 } 3 p ^ { 5 } )$ , and ${ \mathrm { ~ O ~ } } ( 2 s ^ { 2 } 2 p ^ { 4 } )$ electrons were treated as valence electrons in the pseudopotentials. The generalized gradient approximation (GGA) with the Perdew-Burke-Ernzerhof (PBE) exchange-correlation functional <sup>93</sup> was used. The orbitals were expanded using a plane wave basis with cutoff energy of 520 eV for bulk structures, and 450 eV for interface structures (to lower computational cost). The DFT+U approach<sup>94</sup> was used to account for the electron localization of the Co-3d states, and we selected a U value of 4 eV as reported in other literature<sup>95</sup>.

We first performed structural relaxations on unit cells of LCO (R3m) and LSC $( C 2 / m ^ { 4 1 } )$ , allowing the cell shapes, cell volumes, and atom positions to rela $\mathbf { \delta } \mathbf { u } _ { \mathbf { \delta } }$ until the force on each atom was below 0.001 $\mathrm { e V / \mathring A . }$ The Brillouin zone was sampled using a (9×9×1) gamma-centered k-point grid for LCO, and a (6×4×6)

Monkhorst-Pack k-point grid for LSC. The relaxed unit cells were used to construct the LCO(110) and LSC(100) slabs as described in Section 4.1.3.

To generate the dataset for training the M3GNet interatomic potential, LSC(100)-LCO(110) interfaces were randomly generated as described in Section 4.1.3. A total of 350 structures were generated without mutual exchanges, and 600 structures were generated with mutual exchanges. Random mutual exchanges were performed between atoms in the interface region and the top layer of LCO, where we allowed up to $3 \mathrm { ~ } S \mathrm { c }  \mathrm { C o } ,$ , 3 Li $\mathrm { C o } ,$ and $6 \mathrm { C l }  0$ exchanges per structure. Structural relaxations were performed on all interface structures with the cell shapes and cell volumes fixed. The relaxations were performed in two stages. In the first stage, a kinetic energy cutoff of 374.3 eV was used, and only the atoms in the interface region were allowed to relax for 50 ionic steps. In the second stage, a kinetic energy cutoff of 450 eV was used, and all atoms were allowed to relax until the force on each atom was below 0.1 eV/Å. The Brillouin zone was sampled at the gamma point only for both stages.

For structures that have been pre-relaxed using M3GNet (after the M3GNet model was trained), DFT relaxations were performed without the first stage relaxation (second stage only). The interface dataset for Dismai-Bench was created by relaxing randomly generated structures with M3GNet only. The interface dataset for developing CryinGAN was created by relaxing randomly generated structures with M3GNet followed by DFT calculations. No mutual ion exchanges were performed when the structures were generated since the exchanges mostly led to high-interface-energy structures. The initial 950 structures that were relaxed using DFT calculations only were just used for training the M3GNet model, but not any generative model.

## 4.6 M3GNet

We trained the M3GNet interatomic potential<sup>49</sup> on the LSC-LCO interface structures to allow us to perform relaxations quickly. The dataset used for M3GNet training and evaluation included the 950 relaxed interface structures and 14,534 intermediate ionic steps from the DFT relaxations (second stage only). The intermediate steps were sampled starting from the 5th ionic step of every relaxation with an interval of 10 steps. The dataset was split into 80 % training, 10 % validation, and 10 % test data. We used the Adam optimizer to optimize the loss function, L, as follows:

$$
L = \mathrm{MSE} _ {\mathrm{E}} + \mathrm{MSE} _ {\mathrm{F}} + 0. 1 (\mathrm{MSE} _ {\mathrm{S}})\tag{7}
$$

where MSE , MSE , and ${ \mathrm { M S E } } _ { \mathrm { S } }$ are the mean squared error of energy, force and stress respectively. We tested different learning rates and batch sizes, and trained M3GNet models for 24 hours each. We found that the losses plateaued within the given training time, and there was little difference in errors between the different hyperparameters (see ESI Table S6). We chose the model with the smallest loss (learning rate = 0.001, batch size = 4) as the working interatomic potential of this work (see ESI Fig. S27 for the loss curves). The test set mean absolute errors for energy, force, and stress are 2.70 meV/atom, 20.9 meV/Å, and 0.0146 GPa respectively.

We compared interface structures that were pre-relaxed with M3GNet with their final structures after subsequent DFT relaxation. Table 5 shows the errors between the M3GNet- and DFT calculated total energies. The errors are generally low even when compared to the final DFT-relaxed structures, showing that the M3GNet relaxations are able to give accurate predictions of the energy, and yield structures close to DFT convergence.

Table 5 Performance of M3GNet relaxations in reaching DFT convergence. Interface structures are first optimized using M3GNet relaxations followed by DFT relaxations. nsteps is the number of DFT ionic steps required to fully relax the M3GNet-optimized structures. $| \Delta E _ { \mathrm { M - o p t } } |$ is the absolute energy diference between the M3GNet and DFT energies of the M3GNet-optimized structure. $| \Delta E _ { \mathrm { D - o p t } } |$ is the absolute energy diference between the M3GNet energy of the M3GNet-optimized structure and the DFT energy of the final DFT-optimized structure. The mean and standard deviation for each quantity are listed.

<table><tr><td rowspan="2">Structure type</td><td colspan="2"> $n_{\text{steps}}$ </td><td colspan="2"> $|\Delta E_{\text{M-opt}}|$ (meV/atom)</td><td colspan="2"> $|\Delta E_{\text{D-opt}}|$ (meV/atom)</td></tr><tr><td>mean</td><td>std</td><td>mean</td><td>std</td><td>mean</td><td>std</td></tr><tr><td>low energy</td><td>17.6</td><td>25.7</td><td>3.14</td><td>3.41</td><td>2.15</td><td>1.42</td></tr><tr><td>high energy</td><td>56.1</td><td>51.8</td><td>11.0</td><td>15.3</td><td>4.75</td><td>4.51</td></tr><tr><td>all</td><td>31.7</td><td>41.8</td><td>6.03</td><td>10.4</td><td>3.10</td><td>3.21</td></tr></table>

## Data Availability

The datasets and interatomic potentials used are available openly at https://doi.org/10.5281/zenodo.12710372. The Dismai-Bench benchmarking and generative model code used in this work are available at https: //github.com/ertekin-research-group/Dismai-Bench. The CryinGAN code is available separately at https: //github.com/ertekin-research-group/CryinGAN.

## Author Contributions

A.X.B.Y. and E.E conceived the idea. A.X.B.Y. designed the benchmark, wrote the code, carried out the calculations/experiments, and performed the analysis. T.S. assisted with the alloy dataset preparation and code for cluster counting. E.E. supervised and guided the project. The manuscript was prepared by A.X.B.Y. and T.S. All authors reviewed and edited the manuscript.

## Conflicts of interest

There are no conflicts to declare.

## Acknowledgements

This work was supported by the Defense Advanced Research Projects Agency (DARPA) HR00112220028. We also acknowledge partial financial support from the U.S. Army CERL, awarded under Grant No. W9132T-19-2-0008. This work made use of the Illinois Campus Cluster, operated by the Illinois Campus Cluster Program (ICCP) in conjunction with the National Center for Supercomputing Applications (NCSA) and supported by the University of Illinois at Urbana-Champaign. This work also utilized the Hardware-Accelerated Learning (HAL) cluster <sup>96</sup>, supported by the National Science Foundation’s Major Research Instrumentation program, grant #1725729, as well as the University of Illinois at Urbana-Champaign. This work also used Bridges-2<sup>97</sup> at Pittsburgh Supercomputing Center through allocation MAT220011 from the Advanced Cyberinfrastructure Coordination Ecosystem: Services & Support (ACCESS) program, which is supported by National Science Foundation grants #2138259, #2138286, #2138307, #2137603, and #2138296.

## Notes and references

1 D. M. Anstine and O. Isayev, Journal of the American Chemical Society, 2023, 145, 8736–8750.

2 A. S. Fuhr and B. G. Sumpter, Frontiers in Materials, 2022, 9, 1–13.

3 A. Kadurin, A. Aliper, A. Kazennov, P. Mamoshina, Q. Vanhaelen, K. Khrabrov and A. Zhavoronkov, Oncotarget, 2017, 8, 10883–10890.

4 A. Kadurin, S. Nikolenko, K. Khrabrov, A. Aliper and A. Zhavoronkov, Molecular Pharmaceutics, 2017, 14, 3098–3104.

5 S. Sinai, E. Kelsic, G. M. Church and M. A. Nowak, Variational auto-encoding of protein sequences, 2018.

6 J. Hoffmann, L. Maestrati, Y. Sawada, J. Tang, J. M. Sellier and Y. Bengio, Data-Driven Approach to Encoding and Decoding 3-D Crystal Structures, 2019.

7 J. Noh, J. Kim, H. S. Stein, B. Sanchez-Lengeling, J. M. Gregoire, A. Aspuru-Guzik and Y. Jung, Matter, 2019, 1, 1370– 1384.

8 A. Nouira, N. Sokolovska and J.-C. Crivello, CrystalGAN: Learning to Discover Crystallographic Structures with Generative Adversarial Networks, 2019.

9 Z. Ren, S. I. P. Tian, J. Noh, F. Oviedo, G. Xing, J. Li, Q. Liang, R. Zhu, A. G. Aberle, S. Sun, X. Wang, Y. Liu, Q. Li, S. Jayavelu, K. Hippalgaonkar, Y. Jung and T. Buonassisi, Matter, 2022, 5, 314–335.

10 Y. Zhao, M. Al-Fahdi, M. Hu, E. M. D. Siriwardane, Y. Song, A. Nasiri and J. Hu, Advanced Science, 2021, 8, 2100566.

11 C. J. Court, B. Yildirim, A. Jain and J. M. Cole, Journal of Chemical Information and Modeling, 2020, 60, 4518–4535.

12 T. Long, N. M. Fortunato, I. Opahle, Y. Zhang, I. Samathrakis, C. Shen, O. Gutfleisch and H. Zhang, npj Computational Materials, 2021, 7, 66.

13 M. F. Thorpe and L. Tichy, Properties and applications of amorphous materials, Springer Dordrecht, 2001, vol. 9.

14 T. Yang, Y. L. Zhao, W. P. Li, C. Y. Yu, J. H. Luan, D. Y. Lin, L. Fan, Z. B. Jiao, W. H. Liu, X. J. Liu, J. J. Kai, J. C. Huang and C. T. Liu, Science, 2020, 369, 427–432.

15 Y. Xie, J. Cai, Y. Wu, X. Hao, Z. Bian, S. Niu, X. Yin, Z. Pei, D. Sun, Z. Zhu, Z. Lu, D. Niu and G. Wang, ACS Materials Letters, 2021, 3, 1738–1745.

16 Y. G. Chung, J. Camp, M. Haranczyk, B. J. Sikora, W. Bury, V. Krungleviciute, T. Yildirim, O. K. Farha, D. S. Sholl and R. Q. Snurr, Chemistry of Materials, 2014, 26, 6185–6192.

17 R. Thyagarajan and D. S. Sholl, Chemistry of Materials, 2020, 32, 8020–8033.

18 H. Zheng, E. Sivonxay, M. Gallant, Z. Luo, M. McDermott, P. Huck and K. A. Persson, The ab initio amorphous materials database: Empowering machine learning to decode

diffusivity, 2024.

19 M. Kilgour, N. Gastellu, D. Y. T. Hui, Y. Bengio and L. Simine, The Journal of Physical Chemistry Letters, 2020, 11, 8532– 8537.

20 V. S. C. Kolluru, D. G. Unruh, J. T. Paul and M. K. Chan, APS March Meeting, 2023.

21 J. Guo, A. Mannodi-Kanakkithodi, F. G. Sen, E. Schwenker, E. S. Barnard, A. Munshi, W. Sampath, M. K. Y. Chan and R. F. Klie, Applied Physics Letters, 2019, 115, 1–5.

22 E. Schwenker, V. S. C. Kolluru, J. Guo, R. Zhang, X. Hu, Q. Li, J. T. Paul, M. C. Hersam, V. P. Dravid, R. Klie, J. R. Guest and M. K. Y. Chan, Small, 2022, 18, 2102960.

23 M. Comin and L. J. Lewis, Physical Review B, 2019, 100, 094107.

24 B. Kim, S. Lee and J. Kim, Science Advances, 2020, 6, eaax9324.

25 S. Kim, J. Noh, G. H. Gu, A. Aspuru-Guzik and Y. Jung, ACS Central Science, 2020, 6, 1412–1420.

26 T. Xie, X. Fu, O.-E. Ganea, R. Barzilay and T. Jaakkola, International Conference on Learning Representations, 2022.

27 R. Jiao, W. Huang, P. Lin, J. Han, P. Chen, Y. Lu and Y. Liu, Crystal Structure Prediction by Joint Equivariant Diffusion, 2024.

28 M. Alverson, S. G. Baird, R. Murdock, S.-H. Ho, J. Johnson and T. D. Sparks, Digital Discovery, 2024, 3, 62–80.

29 M. Yang, K. Cho, A. Merchant, P. Abbeel, D. Schuurmans, I. Mordatch and E. D. Cubuk, Scalable Diffusion for Materials Generation, 2023.

30 C. Zeni, R. Pinsler, D. Zügner, A. Fowler, M. Horton, X. Fu, S. Shysheya, J. Crabbé, L. Sun, J. Smith, B. Nguyen, H. Schulz, S. Lewis, C.-W. Huang, Z. Lu, Y. Zhou, H. Yang, H. Hao, J. Li, R. Tomioka and T. Xie, MatterGen: a generative model for inorganic materials design, 2024.

31 D. Flam-Shepherd and A. Aspuru-Guzik, Language models can generate molecules, materials, and protein binding sites directly in three dimensions as XYZ, CIF, and PDB files, 2023.

32 L. M. Antunes, K. T. Butler and R. Grau-Crespo, Crystal Structure Generation with Autoregressive Large Language Modeling, 2024.

33 N. Gruver, A. Sriram, A. Madotto, A. G. Wilson, C. L. Zitnick and Z. Ulissi, Fine-Tuned Language Models Generate Stable Inorganic Materials as Text, 2024.

34 C. R. Qi, H. Su, K. Mo and L. J. Guibas, Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2017.

35 N. Kim, B. J. Blankenau, T. Su, N. H. Perry and E. Ertekin, Computational Materials Science, 2022, 202, 110969.

36 T. Su, B. J. Blankenau, N. Kim, J. A. Krogstad and E. Ertekin, Acta Materialia, 2024, 276, 120088.

37 J. M. Cowley, Physical Review, 1965, 138, A1384–A1389.

38 V. L. Deringer, N. Bernstein, G. Csányi, C. Ben Mahmoud, M. Ceriotti, M. Wilson, D. A. Drabold and S. R. Elliott, Nature, 2021, 589, 59–64.

39 A. P. Bartók, J. Kermode, N. Bernstein and G. Csányi, Physical

Review X, 2018, 8, 041048.

40 Y. Lyu, X. Wu, K. Wang, Z. Feng, T. Cheng, Y. Liu, M. Wang, R. Chen, L. Xu, J. Zhou, Y. Lu and B. Guo, Advanced Energy Materials, 2021, 11, 2000982.

41 J. Liang, X. Li, S. Wang, K. R. Adair, W. Li, Y. Zhao, C. Wang, Y. Hu, L. Zhang, S. Zhao, S. Lu, H. Huang, R. Li, Y. Mo and X. Sun, Journal of the American Chemical Society, 2020, 142, 7012–7022.

42 X. Li, J. Liang, X. Yang, K. R. Adair, C. Wang, F. Zhao and X. Sun, Energy & Environmental Science, 2020, 13, 1429– 1461.

43 C. Wang, J. Liang, J. T. Kim and X. Sun, Science Advances, 2022, 8, eadc9516.

44 B. Zahiri, A. Patra, C. Kiggins, A. X. B. Yong, E. Ertekin, J. B. Cook and P. V. Braun, Nature Materials, 2021, 20, 1392– 1400.

45 T. Yang, Y. L. Zhao, W. P. Li, C. Y. Yu, J. H. Luan, D. Y. Lin, L. Fan, Z. B. Jiao, W. H. Liu, X. J. Liu, J. J. Kai, J. C. Huang and C. T. Liu, Science, 2020, 369, 427–432.

46 G. H. Balbus, J. Kappacher, D. J. Sprouster, F. Wang, J. Shin, Y. M. Eggeler, T. J. Rupert, J. R. Trelewicz, D. Kiener, V. Maier-Kiener and D. S. Gianola, Acta Materialia, 2021, 215, 116973.

47 D. Hudry, R. Popescu, D. Busko, M. Diaz-Lopez, M. Abeykoon, P. Bordet, D. Gerthsen, I. A. Howard and B. S. Richards, Journal of Materials Chemistry C, 2019, 7, 1164–1172.

48 S. R. Spurgeon, T. C. Kaspar, V. Shutthanandan, J. Gigax, L. Shao and M. Sassi, Advanced Materials Interfaces, 2020, 7, 1901944.

49 C. Chen and S. P. Ong, Nature Computational Science, 2022, 2, 718–728.

50 B. Deng, P. Zhong, K. Jun, J. Riebesell, K. Han, C. J. Bartel and G. Ceder, Nature Machine Intelligence, 2023, 5, 1031–1041.

51 E. A. Holm, G. S. Rohrer, S. M. Foiles, A. D. Rollett, H. M. Miller and D. L. Olmsted, Acta Materialia, 2011, 59, 5250– 5256.

52 A. Jain, S. P. Ong, G. Hautier, W. Chen, W. D. Richards, S. Dacek, S. Cholia, D. Gunter, D. Skinner, G. Ceder and K. A. Persson, APL Materials, 2013, 1, 1–11.

53 P. Wang, imagen-pytorch, 2024, https://github.com/ lucidrains/imagen-pytorch.

54 J. Ho, T. Salimans, A. Gritsenko, W. Chan, M. Norouzi and D. J. Fleet, Video Diffusion Models, 2022.

55 N. E. R. Zimmermann and A. Jain, RSC Advances, 2020, 10, 6063–6081.

56 M. Arjovsky, S. Chintala and L. Bottou, Proceedings of the 34th International Conference on Machine Learning, 2017.

57 I. Gulrajani, F. Ahmed, M. Arjovsky, V. Dumoulin and A. Courville, Proceedings of the 31st International Conference on Neural Information Processing Systems, 2017.

58 H. Wang, Z. Jiang, L. Yi, K. Mo, H. Su and L. J. Guibas, Rethinking Sampling in 3D Point Cloud Generative Adversarial Networks, 2020.

59 T. Xie and J. C. Grossman, Physical Review Letters, 2018, 120, 145301.

60 P. Dhariwal and A. Nichol, Advances in Neural Information Processing Systems, 2021, pp. 8780–8794.

61 G. Müller-Franzes, J. M. Niehues, F. Khader, S. T. Arasteh, C. Haarburger, C. Kuhl, T. Wang, T. Han, T. Nolte, S. Nebelung, J. N. Kather and D. Truhn, Scientific Reports 2023, 13, 12098.

62 D. Davies, K. Butler, A. Jackson, A. Morris, J. Frost, J. Skelton and A. Walsh, Chem, 2016, 1, 617–627.

63 S. De, A. P. Bartók, G. Csányi and M. Ceriotti, Physical Chemistry Chemical Physics, 2016, 18, 13754–13769.

64 J. Behler, The Journal of Chemical Physics, 2011, 134, 1–13.

65 V. Fung, S. Jia, J. Zhang, S. Bi, J. Yin and P. Ganesh, Machine Learning: Science and Technology, 2022, 3, 045018.

66 Y. Zhao, E. M. D. Siriwardane, Z. Wu, N. Fu, M. Al-Fahdi, M. Hu and J. Hu, npj Computational Materials, 2023, 9, 38.

67 R. Jiao, W. Huang, Y. Liu, D. Zhao and Y. Liu, Space Group Constrained Crystal Generation, 2024.

68 J. M. Sanchez, F. Ducastelle and D. Gratias, Physica A: Statistical Mechanics and its Applications, 1984, 128, 334– 350.

69 N. Metropolis, A. W. Rosenbluth, M. N. Rosenbluth, A. H. Teller and E. Teller, The Journal of Chemical Physics, 1953, 21, 1087–1092.

70 K. Kawasaki, Physical Review, 1966, 145, 224.

71 Conjugate Gradient Methods, ed. J. Nocedal and S. J. Wright, Springer New York, New York, NY, 2006, pp. 101–134.

72 A. Hjorth Larsen, J. Jørgen Mortensen, J. Blomqvist, I. E. Castelli, R. Christensen, M. Dułak, J. Friis, M. N. Groves, B. Hammer, C. Hargus, E. D. Hermes, P. C. Jennings, P. Bjerre Jensen, J. Kermode, J. R. Kitchin, E. Leonhard Kolsbjerg, J. Kubal, K. Kaasbjerg, S. Lysgaard, J. Bergmann Maronsson, T. Maxson, T. Olsen, L. Pastewka, A. Peterson, C. Rostgaard, J. Schiøtz, O. Schütt, M. Strange, K. S. Thygesen, T. Vegge, L. Vilhelmsen, M. Walter, Z. Zeng and K. W. Jacobsen, Journal of Physics: Condensed Matter, 2017, 29, 273002.

73 P. J. Bouwman, B. A. Boukamp, H. J. M. Bouwmeester and P. H. L. Notten, Journal of The Electrochemical Society, 2002, 149, A699.

74 P. W. Tasker, Journal of Physics C: Solid State Physics, 1979, 12, 4977–4984.

75 J. D. Gale and A. L. Rohl, Molecular Simulation, 2003, 29, 291–341.

76 K. Mathew, A. K. Singh, J. J. Gabriel, K. Choudhary, S. B. Sinnott, A. V. Davydov, F. Tavazza and R. G. Hennig, Computational Materials Science, 2016, 122, 183–190.

77 A. Zur and T. C. McGill, Journal of Applied Physics, 1984, 55, 378–386.

78 Y. Wang, J. Lv, L. Zhu and Y. Ma, Physical Review B, 2010, 82, 094116.

79 Y. Wang, J. Lv, L. Zhu and Y. Ma, Computer Physics Communications, 2012, 183, 2063–2070.

80 B. Gao, P. Gao, S. Lu, J. Lv, Y. Wang and Y. Ma, Science Bulletin, 2019, 64, 301–309.

81 E. J. Cheng, N. J. Taylor, J. Wolfenstine and J. Sakamoto, Journal of Asian Ceramic Societies, 2017, 5, 113–117.

82 M. Jiang, S. Mukherjee, Z. W. Chen, L. X. Chen, M. L. Li, H. Y. Xiao, C. Gao and C. V. Singh, Physical Chemistry Chemical Physics, 2020, 22, 22758–22767.

83 C. Saharia, W. Chan, S. Saxena, L. Li, J. Whang, E. Denton, S. K. S. Ghasemipour, B. K. Ayan, S. S. Mahdavi, R. G. Lopes, T. Salimans, J. Ho, D. J. Fleet and M. Norouzi, Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding, 2022.

84 D. P. Kingma and J. Ba, International Conference on Learning Representations, 2015.

85 B. J. Morgan, vasppy, 2021, https://pypi.org/project/ vasppy/.

86 L. Wasserman, in The Bootstrap, ed. L. Wasserman, Springer New York, New York, NY, 2004, pp. 107–118.

87 G. Kresse and J. Hafner, Physical Review B, 1993, 47, 558– 561.

88 G. Kresse and J. Hafner, Physical Review B, 1994, 49, 14251– 14269.

89 G. Kresse and J. Furthmüller, Physical Review B, 1996, 54,

11169–11186.

90 G. Kresse and J. Furthmüller, Computational Materials Science, 1996, 6, 15–50.

91 P. E. Blöchl, Physical Review B, 1994, 50, 17953–17979.

92 G. Kresse and D. Joubert, Physical Review B, 1999, 59, 1758– 1775.

93 J. P. Perdew, K. Burke and M. Ernzerhof, Physical Review Letters, 1996, 77, 3865–3868.

94 S. L. Dudarev, G. A. Botton, S. Y. Savrasov, C. J. Humphreys and A. P. Sutton, Physical Review B, 1998, 57, 1505–1509.

95 C. Wang, J. Liang, M. Jiang, X. Li, S. Mukherjee, K. Adair, M. Zheng, Y. Zhao, F. Zhao, S. Zhang, R. Li, H. Huang, S. Zhao, L. Zhang, S. Lu, C. V. Singh and X. Sun, Nano Energy, 2020, 76, 105015.

96 V. Kindratenko, D. Mu, Y. Zhan, J. Maloney, S. H. Hashemi, B. Rabe, K. Xu, R. Campbell, J. Peng and W. Gropp, Practice and Experience in Advanced Research Computing, New York, NY, USA, 2020, p. 41–48.

97 S. T. Brown, P. Buitrago, E. Hanna, S. Sanielevici, R. Scibek and N. A. Nystrom, Practice and Experience in Advanced Research Computing, New York, NY, USA, 2021.

# Supplementary Information

# Dismai-Bench: Benchmarking and designing generative models using disordered materials and interfaces

Adrian Xiao Bin Yong<sup>\*1,</sup> <sup>2</sup>, Tianyu Su<sup>1,</sup> <sup>2</sup>, and Elif Ertekin<sup>\*2,</sup> <sup>3</sup>

<sup>1</sup>Department of Materials Science and Engineering, University of Illinois Urbana-Champaign, 1304 West Green Street, Urbana 61801 IL, USA

<sup>2</sup>Materials Research Laboratory, University of Illinois Urbana-Champaign, 104 South Goodwin Avenue, Urbana 61801 IL, USA

<sup>3</sup>Department of Mechanical Science and Engineering, University of Illinois Urbana-Champaign, 1206 West Green Street, Urbana 61801 IL, USA

Corresponding authors; Emails: axyong2@illinois.edu, ertekin@illinois.edu

![](images/878aac8ea605bed5253bdac19cbaeb5a7a353ac8150c53dac0209a6c0ccf9628.jpg)

![](images/ab3ab99faaa47b2c0a77e65d2e3a863c53c120f3b897b37caa97ca2f248ccb8a.jpg)  
Figure S1: Warren-Cowley short-range order (SRO) parameter distributions of 300 K and 1500 K alloy training datasets (no SRO filtering). The SRO distributions are shown for the (a) 1st and (b) 2nd nearest neighbor interactions.

![](images/4a14d0091a6d68bbdd1c886e9c4094dc18ea847533747af496902dffe44d228a.jpg)

![](images/b44f68814bb6d7436dee2782ff812d4e4c412f2dd41504dfe37ce3c68b35edb1.jpg)  
Figure S2: Warren-Cowley SRO parameter distributions of 300 K and 1500 K alloy training datasets (with SRO filtering). The SRO distributions are shown for the (a) 1st and (b) 2nd nearest neighbor interactions.

![](images/ae047ab3677dcd6e78b4f838c2a3e6d40d3af74526b37d7fc3edb98353c4af2e.jpg)  
Figure S3: Coordination motif distribution of amorphous silicon, showing the comparison between the original 100,000-atom structure and the sliced 256-atom structures.

![](images/33bfb33e07e93771c5807e90bfc57a56a823ec88f6e5e2421cb054c1fd977718.jpg)  
Figure S4: Normalized interface energy distribution of randomly generated interface structures. All structures were relaxed using M3GNet.

![](images/484e220c74521d1ed857c83c05482dd2d0f66625d3560d9d578f1dc87d134b06.jpg)  
Figure S5: Phase diagram of the alloy structures generated by CDVAE (with atomic species denoising). The correct composition, $\mathrm { F e _ { 6 0 } N i _ { 2 0 } C r _ { 2 0 } }$ , is indicated by the green square. The composition of 100 CDVAEgenerated structures are indicated by the red squares.

(a) With lattice denoising (no teacher forcing)  
![](images/fa9809fd89a0f85ca25ed868a1f57bd2a9a3fc368ebcff140e2bee8ccb175c36.jpg)

(b) With lattice denoising (with teacher forcing)

![](images/cca8ba8e5d3378618dc5684d73bc516ca71b736f77dd6fa3b11e5d8647545206.jpg)  
(c) No lattice denoising

![](images/8fdd3ebb4a7483bc90cfb67dcc9c4983e45758dbee8f8427b9079139830b9da1.jpg)  
Figure S6: Example DifCSP-generated interface structures (a) with lattice denoising but no teacher forcing, (b) with lattice denoising and teacher forcing, and (c) without lattice denoising.

We trained DifCSP models with lattice denoising (and teacher forcing) to compare with DifCSP models without lattice denoising. For the disordered interface and alloy datasets, teacher forcing was applied for the first 150 epochs. For the amorphous Si dataset, teacher forcing was applied for the first 500 epochs. The weight of the lattice cost was set to 1 for all models. All other hyperparameters were set to be the same as the DIfCSP models without lattice denoising.

Table S1: Dismai-Bench metrics for DifCSP with lattice denoising and teacher forcing. Each metric is represented by the average value over 3 separately trained models. The minimum and maximum values are shown in round brackets. The diference in the metric value between DifCSP with lattice denoising and without lattice denoising is shown in square brackets. DifCSP performs worse with lattice denoising than without lattice denoising.

<table><tr><td colspan="5">Disordered interface</td></tr><tr><td> $d_{\text{Li}}$  (min, max)</td><td> $d_{\text{Co}}$  (min, max)</td><td> $d_{\text{Sc}}$  (min, max)</td><td> $d_{\text{all}}$  (min, max)</td><td>% struc failed (min, max)</td></tr><tr><td>0.215 [+0.171] (0.0853, 0.297)</td><td>0.273 [+0.245] (0.0905, 0.420)</td><td>0.317 [+0.222] (0.240, 0.407)</td><td>0.192 [+0.155] (0.0671, 0.278)</td><td>43.8 [+36.7] (11.9, 79.3)</td></tr><tr><td colspan="5">Amorphous Si</td></tr><tr><td> $d_{\text{motif}}$  (min, max)</td><td> $d_{\text{rdf}}$  (min, max)</td><td> $d_{\text{angle}}$  (min, max)</td><td colspan="2">% struc failed (min, max)</td></tr><tr><td>0.863 [+0.798] (0.405, 1.11)</td><td>9.70 [+8.31] (8.70, 10.6)</td><td>0.0492 [+0.0390] (0.0260, 0.0621)</td><td colspan="2">8.7 [+8.7] (6.0, 12.6)</td></tr><tr><td colspan="5">Alloy (300 K, narrow SRO)</td></tr><tr><td> $d_{\text{cluster}}$  (min, max)</td><td colspan="2">% struc w/ vac (min, max)</td><td colspan="2">% struc failed (min, max)</td></tr><tr><td>0.0824 [+0.0179] (0.0621, 0.102)</td><td colspan="2">99.5 [+5.13] (98.4, 100)</td><td colspan="2">0.00 [+0.00] (0.00, 0.00)</td></tr></table>

Table S2: M3GNet relaxation results of disordered interfaces generated by the generative models. $n _ { \mathrm { s t e p s } }$ is the number of M3GNet relaxation steps required to relax the generated structures. $E _ { \mathrm { i n i t i a l } }$ and $E _ { \mathrm { f i n a l } }$ are the M3GNet-calculated energies of the unrelaxed and relaxed structures respectively. The mean and standard deviation for each quantity are listed. For each architecture, 3 separate models were trained and the results were averaged.

<table><tr><td rowspan="2">Model</td><td colspan="2"> $n_{\text{steps}}$ </td><td colspan="2"> $E_{\text{initial}} - E_{\text{final}}$ (meV/atom)</td></tr><tr><td>mean</td><td>std</td><td>mean</td><td>std</td></tr><tr><td>CDVAE</td><td>10.3</td><td>8.71</td><td>3.30</td><td>1.46</td></tr><tr><td>DiffCSP</td><td>68.2</td><td>53.9</td><td>12.3</td><td>9.68</td></tr><tr><td>CrysTens</td><td>171</td><td>74.3</td><td>640</td><td>137</td></tr><tr><td>UniMat</td><td>257</td><td>116</td><td>989</td><td>70.0</td></tr><tr><td>CryinGAN</td><td>147</td><td>72.4</td><td>234</td><td>67.3</td></tr></table>

Table S3: SOAP-GAP relaxation results of amorphous Si generated by CDVAE and DifCSP. $n _ { \mathrm { s t e p s } }$ is the number of SOAP-GAP relaxation steps required to relax the generated structures. $E _ { \mathrm { i n i t i a l } }$ and $E _ { \mathrm { f i n a l } }$ are the SOAP-GAP-calculated energies of the unrelaxed and relaxed structures respectively. The mean and standard deviation for each quantity are listed. For each architecture, 3 separate models were trained and the results were averaged.

<table><tr><td rowspan="2">Model</td><td colspan="2"> $n_{\text{steps}}$ </td><td colspan="2"> $E_{\text{initial}} - E_{\text{final}}$ (meV/atom)</td></tr><tr><td>mean</td><td>std</td><td>mean</td><td>std</td></tr><tr><td>CDVAE</td><td>22.5</td><td>16.3</td><td>8.64</td><td>45.3</td></tr><tr><td>DiffCSP</td><td>140</td><td>39.0</td><td>275</td><td>21.6</td></tr></table>

(a)  
![](images/d2b67146320a91e09dca23b825f6f7bd0f4a9e16c18c10613d78f59a06a35080.jpg)

(b)  
![](images/7be5dfaeb1d5bc5bacec5eb27e737bfbb8cf4d0f36ef1e4d1368d82f050d7a52.jpg)  
Figure S7: (a) Radial distribution functions (RDFs) and (b) bond angle distributions of amorphous Si structures generated by CDVAE and DifCSP. The distributions of the training dataset are also shown for reference.

(a)  
![](images/929a568864c7f8fd9cc6e1f9336e55edef2df9cad08184a536a331de3fef940f.jpg)

(b)  
![](images/fae89f4823a6998f0e5e47e8921d998463faa68fae10f26beb0ad4bd5d8c81ee.jpg)  
Figure S8: Examples of CDVAE-generated alloy structures with (a) noisy lattice and (b) vacancies.

## CDVAE

(a) 300 K, wide SRO:  
![](images/7d677a8b3bdc43f275a35759fa025576d0290cc97bea53ecf902e79c5192ec94.jpg)

![](images/d479ae50baa89e6dad8ebea145e7efaf80f166ff936ef23367336456783be8a2.jpg)

(b) 1500 K, wide SRO:  
![](images/c4e03e2790e60982386cef269082e7dd1c7c8352c2787ec4fb1b14552ed319b3.jpg)

![](images/d61370fa78e1a0b851871a77b8ce5190e611f637ab3cc5c9ee02b04978a42b64.jpg)  
Figure S9: Warren-Cowley SRO parameter distributions of (a) 300 K and (b) 1500 K alloy structures (wide SRO) generated by CDVAE. The SRO distributions are shown for the 1st and 2nd nearest neighbor interactions.

## DiffCSP

(a) 300 K, wide SRO:  
![](images/e7decf761fef227d9284128d697e7891493a61ca82aaa7fcbeac4df5dc3c2e82.jpg)

![](images/2ac1bfc6e71d53fe0fa6247a7c7e127c08602c8453901c072fffc78eb11620e8.jpg)

(b) 1500 K, wide SRO:  
![](images/1c76d94efa2964d061e549acc6214bd530cdf755ebab28bdc15e90b587dd2c44.jpg)

![](images/37cab7791aad9660fdfd709c9a70c3a3c98fadc85cfd0d24a4ba477df486b80b.jpg)  
Figure S10: Warren-Cowley SRO parameter distributions of (a) 300 K and (b) 1500 K alloy structures (wide SRO) generated by DifCSP. The SRO distributions are shown for the 1st and 2nd nearest neighbor interactions.

## CryinGAN

(a) 300 K, wide SRO:  
![](images/6639583795910285823a96730a3115baa9eeda75a13dcc29528ad374e0916f85.jpg)

![](images/8e78b03c84da4fadf0e873622fabdb0fabcaa1d6eb8bdd5256b13222fe53f393.jpg)

(b) 1500 K, wide SRO:  
![](images/ed15290375e8f6cb20f0e32cc5349b29db9688aa3921f4b442b1131e0efd8b40.jpg)

![](images/53ff3abf249aeb4c81a5f3f3d72c0595c483588a72d25290132cfc38e8a55a1e.jpg)  
Figure S11: Warren-Cowley SRO parameter distributions of (a) 300 K and (b) 1500 K alloy structures (wide SRO) generated by CryinGAN. The SRO distributions are shown for the 1st and 2nd nearest neighbor interactions.

![](images/6a9f8188c78457218a3cb68e0ecfb54f3dba8f69a7506ef677796b563caefb41.jpg)  
Figure S12: Average number of unique pairs of atoms with bond distance 1.5 <sup>˚</sup>A for interface structures generated using CryinGAN trained with diferent λ values. As λ increases, fewer atoms are generated too close to each other. For each λ value, 3 separate models were trained, 1000 structures were generated using each model, and the counts were averaged across the models.

![](images/4cb76908f9a5301fc0a175b07f51cc9272593ede681838b7e9d78a3dd7d3e8f3.jpg)  
Figure S13: Examples of CryinGAN-generated structures before relaxation (as-generated) and after M3GNet relaxation.

![](images/c14ce6f6e1556ecf17c3bf83da3e2b0a7862c140c2a2dd37105f00eca35adbc6.jpg)  
Figure S14: Normalized interface energy distributions of structures generated using CryinGAN trained with diferent λ values (0, 0.01, 0.05, and 0.1). For each λ value, 3 separate models were trained. The generated structures were relaxed using M3GNet, and the interface energies shown are based on M3GNet-calculated energies.

![](images/d865a2450e965d5b1b90ad1427c1853c75f5934f1214cfa607d6abaabd413764.jpg)  
Figure S15: Euclidean distance of the coordination motif fingerprint of all cations for interface structures generated using CryinGAN trained with diferent λ values.

![](images/1c052470ffb82f9c5e286d508915610bc6d6a6b009d856b30531478c767b206b.jpg)  
Figure S16: Normalized interface energy distributions of structures generated using CryinGAN trained with λ = 0 (200,000 epochs) and λ = 0.05 (100,000 epochs). The generated structures were relaxed using M3GNet, and the interface energies shown are based on M3GNet-calculated energies. CryinGAN runs approximately two times faster when the bond distance discriminator is not used (λ = 0), but the use of the bond distance discriminator still yields a lower interface energy distribution for the same amount of training time.

![](images/3a587acff7ccbae10c79a71a5a80767c6eea573f80c12c681f5ea1515ee596f1.jpg)  
Figure S17: Example generated structure of a GAN model using Crystal Graph Convolutional Neural Networks (CGCNN) as the discriminator. The GAN was unable to learn to generate meaningful interface structures.

(a)  
![](images/3faff47591df1062f5b1ee255876bdfb04f04242e220be4a2db260c90856e44c.jpg)

(b)  
![](images/2f2d19ef86972704da2ea4821ca310db2427de5cac867fab88cd6269334d3645.jpg)  
Figure S18: Coordination motif distributions of (a) Li and (b) Sc in the interface region, where each coordination motif is further subdivided based on the number of Cl bonds. The distributions of three datasets are shown: (1) training structures with low interface energy, (2) CryinGAN-generated structures, and (3) structures with high interface energy. All structures were relaxed using M3GNet followed by DFT calculations. Error bars represent 95 % bootstrap confidence intervals.

![](images/fa9fdd8f5d4a90a74d998441d3fb4a66cb9e1906faf68e99e43e927f4b69f8b4.jpg)

(b)  
Sc in interface region  
![](images/417394064448df40c50b5cd8d5b36ba264f6a35515128742871957646830d0d3.jpg)  
Figure S19: Histograms of the average number of O and Cl bonds for (a) Li and (b) Sc in the interface region. Error bars represent 95 % bootstrap confidence intervals.

![](images/0d8df0aa181106011e8113694b1aadbf385555090410f060918640a160ce48ae.jpg)  
Figure S20: Example interface structures generated by CrysTens and UniMat when trained on structures with randomized atom orderings.

![](images/8930df6631d7225eacea714e2c7a2248542de75e84e7d2b4bd7b0c5e6a2b7cf0.jpg)

![](images/28fae04f3c831b1fac5ec1fa60c23f2419a7050934f505fe3316e25ff0e5827a.jpg)

![](images/df8a03c429971d83c05b570be322798eb5e041362f635423cde4245507cba98a.jpg)

Non-magnetic CE  
![](images/e26a20645495e3c8c7cad3f4f3e06d6a9829e59bd00bf56260bdbe16a7072459.jpg)

![](images/b6c07d37a36c959e4ffbf9508e2e9af11d909c37382603792a1c0cecf3420a84.jpg)  
T (K)

![](images/167710093c73c4ecd57be4241691f004839651e5b60386275b27594bf27b90dc.jpg)  
T (K)  
Figure S21: (a) Plot of cluster expansion (CE) energies against DFT energies. The root mean square error (RMSE) of the CE fit is 16.97 meV/atom. (b) All efective cluster interactions (ECI) values of the CE fit. (c) Plots of the Warren-Cowley SRO parameter against temperature. Plots on the left are adapted from ref. ? and correspond to an alloy with composition $\mathrm { F e _ { 5 6 } C r _ { 2 1 } N i _ { 2 3 } }$ and 4000 atoms. Plots on the right correspond to the alloy of this work, with composition $\mathrm { F e _ { 6 0 } N i _ { 2 0 } C r _ { 2 0 } }$ and 256 atoms. Plots on the left use the full CE model with magnetic terms as described in ref. ? , whereas plots on the right use only terms corresponding to the seven chemical dimers (non-magnetic). The top and bottom plots correspond to the 1st and 2nd nearest neighbor interactions respectively. The Dismai-Bench alloy shows qualitatively similar SRO trends to the larger magnetic alloy.

Table S4: Configurations of the interfaces calculated. The slab orientation, number of layers, and average lattice mismatch between any given two slabs are listed. M represents the transformation matrix used to transform the lattice vectors of a given slab surface $( \vec { u } , \vec { v } )$ into the superlattice vectors of the interface $( \vec { u } _ { s } , \vec { v } _ { s } )$ according to the relation $( \vec { u } _ { s } , \vec { v } _ { s } ) = M \cdot ( \vec { u } , \vec { v } )$ . Note that the number of layers of the $\mathrm { L i _ { 3 } S c C l _ { 6 } ( 1 0 0 ) }$ slab is indicated for the randomly generated $\mathrm { L i C o O _ { 2 } ( 1 1 0 )  – H _ { 3 } S c C l _ { 6 } ( 1 0 0 ) }$ structures, and does not include the atoms randomly generated in the interface region.

<table><tr><td>Slab 1</td><td>number of layers</td><td>M</td><td>Slab 2</td><td>number of layers</td><td>M</td><td>average mismatch (%)</td></tr><tr><td> $LiCoO_{2}(110)$ </td><td>4</td><td> $\begin{pmatrix} 1 & 2 \\ -3 & 3 \end{pmatrix}$ </td><td> $Li_{3}ScCl_{6}(100)$ </td><td>9</td><td> $\begin{pmatrix} 1 & 1 \\ -2 & 1 \end{pmatrix}$ </td><td>2.17</td></tr><tr><td> $Li_{2}O(100)$ </td><td>9</td><td> $\begin{pmatrix} 1 & 2 \\ -4 & 2 \end{pmatrix}$ </td><td>LiCl(100)</td><td>4</td><td> $\begin{pmatrix} 2 & 0 \\ 0 & 4 \end{pmatrix}$ </td><td>0.545</td></tr><tr><td> $Li_{2}O(110)$ </td><td>4</td><td> $\begin{pmatrix} 1 & 0 \\ 0 & 3 \end{pmatrix}$ </td><td>Li(100)</td><td>6</td><td> $\begin{pmatrix} 1 & 0 \\ 0 & 3 \end{pmatrix}$ </td><td>3.00</td></tr><tr><td> $Li_{2}O(110)$ </td><td>4</td><td> $\begin{pmatrix} -2 & 1 \\ 3 & 2 \end{pmatrix}$ </td><td>LiCl(100)</td><td>4</td><td> $\begin{pmatrix} 2 & 1 \\ -2 & 3 \end{pmatrix}$ </td><td>2.13</td></tr><tr><td> $Li_{2}O(110)$ </td><td>4</td><td> $\begin{pmatrix} -2 & 1 \\ 3 & 2 \end{pmatrix}$ </td><td>MgS(100)</td><td>4</td><td> $\begin{pmatrix} 2 & 1 \\ -2 & 3 \end{pmatrix}$ </td><td>2.17</td></tr></table>

![](images/930c6fb674738a933c41ec4423beff784b6f5606d857694e448079dd77e1b70a.jpg)  
Figure S22: Normalized energy distributions of (relaxed) CDVAE-generated amorphous Si structures, compared to the training structures. The structures were generated using 6, 7, or 8 steps per noise level.

![](images/597891550609023da20b6430d10e4a7bc758d94fc0203cc673d74f696629194e.jpg)  
Figure S23: Normalized interface energy distributions of (relaxed) CrysTens-generated interface structures, compared to the training structures. The structures were generated using 50, 100, or 150 time steps.

Table S5: Hyperparameters used for the UniMat 3D U-Net model. The hyperparameter names correspond to those defined in ref. ? . Default values were used for all other hyperparameters.

<table><tr><td>Hyperparameter</td><td>Value</td></tr><tr><td>dim</td><td>64</td></tr><tr><td>dim_mults</td><td>(1, 2, 4)</td></tr><tr><td>num_resnet_blocks</td><td>3</td></tr><tr><td>layer_attns</td><td>(False, True, True)</td></tr><tr><td>layer_cross_attns</td><td>(False, True, True)</td></tr></table>

![](images/51df8488e3ae32aafcb534debb1539ec2e20b87a6d200976ceff8c210189de42.jpg)  
Figure S24: Normalized interface energy distributions of (relaxed) UniMat-generated interface structures, compared to the training structures. The structures were generated using 50, 100, or 150 time steps.

![](images/e574c942ecb123c0bf9ee224438aa7727c403a763db1798729775c71c6c35fd0.jpg)  
Figure S25: Euclidean distance of the cluster probability fingerprint for alloy structures (300 K, narrow SRO) generated using CryinGAN trained with diferent λ values.

(a)  
![](images/60cce3553cd7c246665c2d57ac07cecb42ef807ba729a5fe89425dcb13ef2a39.jpg)

(b)  
![](images/2397853a828d6355320d1e593db7043e48296de0507f3c7a4fe421625b6cf4e0.jpg)

(c)  
![](images/67be84b03958bccb58891fe0f73084018bc09ee04887b49db4ecde793c5a92c9.jpg)  
Figure S26: (a) Wasserstein distance as a function of epoch for CryinGAN trained with $\lambda = 0 . 0 5$ . Note that the Wasserstein distance shown here does not include the gradient penalty term of the Wasserstein loss function. (b) Percentage of relaxed structures with normalized interface energy $\leq 0 ~ \mathrm { J / m ^ { 2 } }$ as a function of epoch. (c) Percentage of relaxed structures with normalized interface energy $\leq - 0 . 2 \ \mathrm { J / m ^ { 2 } }$ as a function of epoch. Structures were generated using a CryinGAN model (trained for a certain number of epochs) and relaxed using the M3GNet interatomic potential. Each data point was calculated using 1,000 relaxed structures.

Table S6: Validation set mean absolute errors (MAEs) and losses of M3GNet models trained with diferent learning rates and batch sizes. The loss, L, is as defined in the main text. For each model, the epoch with the smallest L is shown. The model with the smallest L is highlighted in bold font. Note that we also trained a model with a learning rate of 0.005 and a batch size of 4, but we found the training to be unstable so the results are omitted here.

<table><tr><td>Learning rate</td><td>Batch size</td><td>Energy MAE (meV/atom)</td><td>Force MAE (meV/Å)</td><td>Stress MAE (GPA)</td><td>Loss, L</td></tr><tr><td>0.001</td><td>4</td><td>2.75</td><td>20.9</td><td>0.0151</td><td>0.0251</td></tr><tr><td>0.0005</td><td>4</td><td>2.82</td><td>22.2</td><td>0.0179</td><td>0.0268</td></tr><tr><td>0.001</td><td>2</td><td>3.45</td><td>21.9</td><td>0.0203</td><td>0.0273</td></tr><tr><td>0.001</td><td>6</td><td>2.88</td><td>21.3</td><td>0.0156</td><td>0.0257</td></tr></table>

(a)  
![](images/27a6b623c122a77101a6bf418155abf4b140de9fd9f6612e0cb2a543f5b1cc92.jpg)

(b)  
![](images/2ed890a0fd63c92450f2d6a9d1e44c4133525b598068168b6cb8723a601c2013.jpg)

![](images/00df8265fa58c2ef82ef9875a350f855f1db06f4045cd4ed2131eb2214947ea6.jpg)

![](images/3392580d2e464ce80c7b905ba517d7126473458059c1d3f87bf90b3cea7f1d42.jpg)

![](images/64861f416790b0140e667b54096d85bc79a4c9cecf77e7075a26a34ed0acee71.jpg)

![](images/35ae71284b2b7719a06e0009a635ea04363fba7a9cc4dd5ad0fc0617f5cae9d5.jpg)

![](images/3ece6c02f702cb6d6050a0b3032777acf5e047a85d9ca84352c3191a7ea3a005.jpg)

![](images/9d4e57e37c9bf63290b971ebc9a0029921bd886fd933d51bdfde9fafe60dd066.jpg)  
Figure S27: M3GNet training curves of the (a) training set and (b) validation set for the model trained with a learning rate of 0.001 and a batch size of 4. The mean absolute errors (MAEs) for energy, force, and stress, as well as the loss function are plotted against training epoch.

## Supplementary Note 1: Oxide-chloride interface disorder mechanism

To investigate the origin of the interfacial disorder observed for oxide-chloride interfaces, interfaces of binary materials $\mathrm { ( \bar { L i } _ { 2 } O - L i , \bar { L i } _ { 2 } O - L i C l }$ , and $\mathrm { L i _ { 2 } O - M g S ) }$ were studied. All DFT calculations were performed using the same procedure as described in the main text. The Li $( 1 s ^ { 2 } 2 s ^ { 1 } )$ , Cl $( 3 s ^ { 2 } 3 p ^ { 5 } )$ O $( 2 s ^ { 2 } ~ 2 p ^ { 4 } )$ , Mg $( 2 p ^ { 6 } 3 s ^ { 2 } )$ , and S $( 3 s ^ { 2 } ~ 3 p ^ { 4 } )$ electrons were treated as valence electrons in the pseudopotentials. Structural relaxations were first performed on unit cells of $\mathrm { L i _ { 2 } O } \ ( F m \overline { { { 3 } } } m )$ , Li (Im3m), LiCl (Fm3m), and MgS (Fm3m). The cell shapes, cell volumes, and atom positions were allowed to relax, until the force on each atom was below 0.001 $\mathrm { e V / \AA }$ . The Brillouin zone was sampled using a $( 8 \times 8 \times 8 )$ Monkhorst-Pack k-point grid for Li, and a $( 6 \times 6 \times 6 )$ Monkhorst-Pack k-point grid for $\mathrm { L i _ { 2 } O }$ , LiCl, and MgS. The interface structures were constructed using the MPInterfaces package<sup>?</sup> , which implements the lattice matching algorithm proposed by Zur et al. <sup>?</sup> . The configurations of interfaces constructed and their lattice mismatches are listed in Table S4. All interfaces were constructed with vacuum spacings of at least 14 <sup>˚</sup>A. We chose the (100) orientation as a representative plane for Li, LiCl, and MgS.

To study the efect of diferent terminations of $\mathrm { L i _ { 2 } O }$ surfaces on the interfacial structure with $\mathrm { L i C l }$ we chose the $\mathrm { L i _ { 2 } O ( 1 0 0 ) }$ orientation which can either be Li-terminated of O-terminated. The surfaces of the $\mathrm { L i _ { 2 } O ( 1 0 0 ) }$ slabs are polar, so half of the Li/O atoms were moved from one surface to the other to neutralize the polarity (resulting in ‘Tasker Type 2b’ surfaces <sup>?</sup> <sup>?</sup> ). Structural relaxations were performed on $\mathrm { L i _ { 2 } O ( 1 0 0 ) – L i C l ( 1 0 0 ) }$ interfaces for both terminations, allowing the cell shapes, cell volumes, and atom positions to relax until the force on each atom was below 0.05 $\mathrm { e V / \AA }$ . The Brillouin zone was sampled using a $( 3 \times 2 \times 1 )$ gamma-centered k-point grid. To study the efect of mechanical stifness on interfacial structure, we chose the $\mathrm { L i _ { 2 } O ( 1 1 0 ) }$ orientation, which exposes both Li and O at its surface, and paired it with Li(100), LiCl(100), and MgS(100). Structural relaxations were performed on these interfaces using the same procedure. The Brillouin zone was sampled using a $( 8 { \times } 2 { \times } 1 ) , ~ ( 3 { \times } 2 { \times } 1 )$ , and $( 3 { \times } 2 { \times } 1 )$ gamma-centered k-point grid for $\mathrm { L i _ { 2 } O ( 1 1 0 ) }$ $\mathrm { L i } ( 1 0 0 ) , \mathrm { L i _ { 2 } O ( 1 1 0 ) - L i C l ( 1 0 0 ) }$ , and $\mathrm { L i _ { 2 } O ( 1 1 \dot { 0 } ) { - } M g S ( \dot { 1 } 0 0 ) }$ respectively.

While many heterointerfaces can adopt regular epitaxial registries connecting two materials with well-defined crystalline orientations, other heterointerfaces show irregular, disordered interfacial patterns. We found that chlorides have an innate tendency to form disordered interfaces with oxides. As shown in Fig. S28, using binary instead of ternary materials, disordered interfacial structures are obtained with only the combination of $\mathrm { L i _ { 2 } O }$ and LiCl. We suggest two interdependent reasons for their occurrence. The first reason is the bond formation between O (in the oxide) and Li (in the chloride). Fig. S28a shows the interface structure of $\mathrm { L i _ { 2 } O ( 1 0 0 ) – L i C l ( \dot { 1 0 } 0 ) }$ for $\mathrm { L i _ { 2 } O ( 1 0 0 ) }$ slabs that are either Li-terminated or O-terminated. When $\mathrm { L i _ { 2 } O ( 1 0 0 ) }$ is Li-terminated, there is minimal rearrangement at the interface with only some Li-Cl bond formation. In contrast, when $\mathrm { L i _ { 2 } O ( 1 0 0 ) }$ is O-terminated, significant atomic rearrangement is observed with a combination of Li-O and Li-Cl bond formation. The stronger interaction between O and Li is likely due to the higher charge density of O compared to Cl. However, Li-O bond formation alone does not lead to highly disordered interfaces, since such degree of disorder is not observed in other O-containing interfaces such as oxide-oxide and oxide-sulfide interfaces <sup>?</sup> <sup>?</sup> .

The second reason that the chlorides can form disordered interfaces is due to their intermediate mechanical stifness. To form bonds with the O in the oxide slab, the other slab must distort it crystal structure to align its atoms with O, and the stifness of the material determines the extent of the distortion allowed. Fig. S28b shows the interface structure between $\mathrm { L i _ { 2 } O }$ and materials in increasing order of mechanical stifness (Li, LiCl, and MgS). MgS has the same rock salt crystal structure as LiCl but with higher stifness <sup>?</sup> <sup>?</sup> . Due to its higher stifness, it is unable to distort significantly to bond with O. On the other hand, LiCl is soft enough that it can distort itself, whilst maintaining some of its structure, resulting in a more distorted interface structure. For a very soft material like $\mathrm { L i } \mathrm { m e t a l } ^ { \mathrm { ? } }$ , the atoms can rearrange themselves relatively freely to bond with O, so large voids such as those observed for LiCl are less likely to form. The intermediate stifness of the chlorides, combined with bond formation with O, results in the chloride solid electrolytes’ ability to form highly disordered interface structures with the oxide cathode. The disordered nature of the $\mathrm { L i _ { 3 } S c C l _ { 6 } ( \bar { 1 0 0 ) - L i C o O _ { 2 } ( 1 1 0 ) } }$ interfaces is therefore understood from the two considerations above.

(a)  
Li-terminated Li2O(100)-LiCI(100)  
![](images/f4df26d5e7dad6513ae641ddeb569693cda1a394bfb3974aaa7aede05e3dd371.jpg)  
Li2O(110)-Li(100)  
(b)

O-terminated Li2O(100)-LiCI(100)  
![](images/30e12582a7a9e44df2f37dee60b5c3764c84594976a4f7c2a6fb0c9cb998a8f9.jpg)

![](images/12caf2812614e2c4a72e490d03af4c0fffc65287cbff999c6ae74d41e9919add.jpg)

Li2O(110)-LiCI(100)  
![](images/f0eea73c139800789dedb3ca552ba67886d493e5cf2dbf08aabcae801cdfd6b4.jpg)

Li2O(110)-MgS(100)  
![](images/eb2b592c9b5fea7eef678a197d32471e111dd0b04b065c83deca166d23ad750b.jpg)  
increasing stiffness

Figure S28: (a) Interface structures of $\mathrm { L i _ { 2 } O ( 1 0 0 ) – L i C l ( 1 0 0 ) }$ for Li-terminated and O-terminated $\mathrm { L i _ { 2 } O ( 1 0 0 ) }$ The dashed line indicates the termination layer of $\mathrm { L i _ { 2 } O ( 1 0 0 ) }$ . (b) Interface structures for $\mathrm { L i _ { 2 } O ( 1 1 0 ) – L i ( 1 0 0 ) }$ $\mathrm { L i _ { 2 } O ( 1 1 0 ) – H C l ( 1 0 0 ) }$ , and $\mathrm { L i _ { 2 } O ( 1 1 0 ) – M g S ( 1 0 0 ) }$ . The mechanical stifness of the bottom slab material in creases from left to right.

## Supplementary Note 2: Alternative CryinGAN architectures

We considered a diferent architecture that circumvents the need to tune λ in CryinGAN, where both fractional coordinate and bond distance discriminators were combined into a single discriminator, which we refer to as CryinGAN-comb (see Fig. S29). The outputs were combined after the pooling layer, and the model was allowed to learn the relative importance of the coordinate and bond distance latent features on its own through fully connected layers. For CryinGAN-comb, the bond distances were directly obtained using fractional coordinates (instead of Cartesian coordinates), to provide a more direct link to the atomic coordinates which are also represented in fractional coordinates. Structures were generated using CryinGAN-comb models and relaxed using M3GNet. Compared to CryinGAN trained with λ = 0, CryinGAN-comb generates structures with fewer atoms too close together (around 2 times fewer pairs of atoms 1.5 <sup>˚</sup>A). However, as shown in Fig. S30, the interface energy distribution of (relaxed) structures generated from CryinGAN-comb is significantly higher than CryinGAN. These results show that combining the discriminators in CryinGAN-comb leads to less useful discriminator gradients to train the generator, resulting in poor quality of structures being generated. In contrast, separating the discriminators as in CryinGAN helps the GAN to learn more efectively.

CryinGAN-comb discriminator  
![](images/ba2f8328c919d9ce20b1283357ccb64c65d7e045557747d74f079597b5bda449.jpg)  
Figure S29: Discriminator architecture of CryinGAN-comb. The output of the two discriminators of Cryin-GAN are combined after pooling.

![](images/90f209bf5453bac22c1bdc5193428b3cb0fa41177300369a967889899352045d.jpg)

![](images/82ab8296fe5b6d0c0da6e676b7aa81cae95895a484159bb32be803170f6e6902.jpg)  
Figure S30: Normalized interface energy distributions of structures generated using CryinGAN (λ = 0, 0.05) and CryinGAN-comb. For each model configuration, 3 separate models were trained. The energy distribution are shown as shaded in (a) and unshaded in (b). All structures were relaxed using M3GNet, and the interface energies shown are based on M3GNet-calculated energies.

Next, we considered diferent choices of the pooling layer for the discriminator. Wang et al. <sup>?</sup> found that the type of pooling operation afected the sampling sensitivity of the discriminator and the overall performance of the GAN. The sampling sensitivity describes how sensitive the discriminator is to changes in point density or the sampling pattern of the input point cloud. Their results suggest that max pooling produces a discriminator with lower sampling sensitivity than average pooling. The CryinGAN discriminators use average pooling, and we tested an architecture which uses max pooling instead, referred to as CryinGAN-max (see Fig. S31a). We also tested an architecture named CryinGAN-mix that uses the mix pooling operation proposed by Wang et al.<sup>?</sup> , where both max and average pooling operations are used together (see Fig. S31b). CryinGAN-max and CryinGAN-mix were trained using λ = 0 and 0.05. For λ = 0.05, only the pooling layer of the bond distance discriminator was changed, and we kept the average pooling for the fractional coordinate discriminator. This choice allows us to study the efect of the pooling choice on the two discriminators independently.

The interface energy distributions of relaxed structures generated using CryinGAN, CryinGANmax, and CryinGAN-mix are shown in Fig. S32. For λ = 0 (Fig. S32a-b), we observe that CryinGAN (average pooling) significantly outperforms CryinGAN-max and CryinGAN-mix. Although the use of max pooling was beneficial for the generation of 3D objects where the object shape is the most important aspect to capture <sup>?</sup> , it appears that a higher sampling sensitivity is needed for atomic configurations, for which the local coordination environment is the important aspect to capture. For λ = 0.05 (Fig. S32c-d), we observe that the distributions are more similar across the three architectures, but CryinGAN still has the lowest energy distribution. The pooling choice of the bond distance discriminator does not relate to the sampling sensitivity like the fractional coordinate discriminator, and the choice appears to have a smaller efect on model performance. Overall, we find that average pooling works best for both discriminators.

![](images/726ee2f4bbbac6d841edbe2c940f2d387cb0006f4d6f8a34dc4f631686a25c37.jpg)

(b) CryinGAN-mix discriminator  
![](images/c0b56ca0ddec01d19f956d9cc6d5ceb6df6b8245d8324ac28da2fbb7123b7232.jpg)  
Figure S31: Discriminator architectures of (a) CryinGAN-max and (b) CryinGAN-mix. When the bond distance discriminator is not used, max/mix pooling is applied to the fractional coordinate discriminator. When the bond distance discriminator is used, max/mix pooling is applied to the bond distance discriminator, and average pooling is applied to the fractional coordinate discriminator.

![](images/857c8f4697963d2a7130d56756d57f6f84ee79ecf90bed17b92ee388f9cb3dea.jpg)

![](images/e0a47b69ade3970234a59e8939cd3d767e465bbe71a5c0e669f99d2504bcf448.jpg)

![](images/264c49bdd09963934d82b385ed93b4a1a22ad1022e995d06034a9bdbe76a8f36.jpg)

![](images/f057addab96aaf2dafc2dff319b50451ad563d553e5a0956b0ff44f510f6fbdd.jpg)  
Figure S32: Normalized interface energy distributions of structures generated using CryinGAN (average pooling), CryinGAN-max (max pooling), and CryinGAN-mix (mix pooling). (a) and (b) show models without the bond distance discriminator $( \lambda = 0 )$ , where pooling is varied for the fractional coordinate discriminator. (c) and (d) show models with the bond distance discriminator $( \lambda = 0 . 0 5 )$ , where pooling is varied for the bond distance discriminator only (average pooling is used for the fractional coordinate discriminator). For each model configuration, 3 separate models were trained. The energy distribution are shown as shaded on the left, and unshaded on the right. All structures were relaxed using M3GNet, and the interface energies shown are based on M3GNet-calculated energies.

## Supplementary Note 3: Interface Li coordination motif analysis of CryinGAN-generated structures

Table S7 shows the Euclidean distance and cosine similarity between the average interface Li fingerprint of the CryinGAN/high energy dataset and the training dataset. Compared to the high energy dataset, the CryinGAN dataset has a slightly lower Euclidean distance to the low energy dataset, and similar cosine similarity. This small diference is better understood by examining the distribution of the most likely Li coordination motif as shown in Fig. S33. Compared to the coordination motif distribution of the training dataset, the distribution of the high energy dataset is shifted upwards towards motifs with lower coordination number, indicating that fewer bonds are leading to higher energies. On the other hand, the coordination motif distribution of the CryinGAN-generated structures shows a higher similarity to the training structures, reflecting the smaller motif fingerprint Euclidean distance seen in Table S7.

Table S7: Euclidean distance and cosine similarity between the average interface Li site fingerprint of the training structures and the CryinGAN/high-interface-energy structures. The 95 % bootstrap confidence intervals are shown in brackets.

<table><tr><td>Dataset</td><td>Euclidean distance (95 % CI)</td><td>Cosine similarity (95 % CI)</td></tr><tr><td>CryinGAN</td><td>0.1297(0.1106 to 0.1455)</td><td>0.9974(0.9968 to 0.9982)</td></tr><tr><td>High energy</td><td>0.1361(0.1226 to 0.1471)</td><td>0.9973(0.9969 to 0.9979)</td></tr></table>

Li in interface region  
![](images/884688ef5c13e9dbe3caf6a843d21d60447a9eedc54dda500d4bee5f659c1dc7.jpg)  
Figure S33: Coordination motif distributions of Li in the interface region for three datasets: (1) training structures with low interface energy, (2) CryinGAN-generated structures, and (3) structures with high interface energy. All structures were relaxed using M3GNet followed by DFT calculations. Error bars represent 95 % bootstrap confidence intervals. The coordination motifs are ordered in increasing coordination number from top to bottom.

Supplementary Note 4: RDF analysis of CryinGAN-generated interfaces The Sc-O, Sc-Sc, and Li-Li RDFs are shown in Fig. S34. For the Sc-O RDF (Fig. S34a), the high energy dataset exhibits peaks with lower magnitude, reflecting its reduced degree of Sc-O bonding. On the other hand, the Sc-Sc RDF (Fig. S34b) shows a higher peak around 4 <sup>˚</sup>A, indicating that the high energy structures have a higher proportion of Sc cations closer together. The associated Sc-Sc repulsion raises the energy of the structures. In the Li-Li RDF (Fig. S34c), a new peak appears around 2.5 <sup>˚</sup>A. This short Li-Li interatomic distance again raises the energy of the structures due to Li-Li repulsion. In contrast, the CryinGAN dataset does not show any of these high-energy features, and its RDFs are similar to the training dataset.

![](images/2f509408568b741147a03c5adf58b6c466d3bc91733c87770f4e26f8a10415d3.jpg)

![](images/219b9f3105f7fe4ffba40d98cd1293b4500bf99a04238d7fd8ce5819d1fecd9e.jpg)

(c)  
![](images/aba0a526b4572be459d3d8a79192f81c272804fbaa226df9117079c8125ecd7f.jpg)  
Figure S34: Radial distribution functions of atoms in the interface region for (a) Sc-O, (b) Sc-Sc, and (c) Li-Li. The thickness of each curve represents the 95 % bootstrap confidence interval.