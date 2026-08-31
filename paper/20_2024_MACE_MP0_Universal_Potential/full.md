# A foundation model for atomistic materials chemistry

Ilyes Batatia<sup>†1</sup>, Philipp Benner<sup>†2</sup>, Yuan Chiang<sup>†3,4</sup>, Alin M. Elena<sup>†17</sup>, Dávid P. Kovács<sup>†1</sup>, Janosh Riebesell<sup>†4,13</sup>, Xavier R. Advincula<sup>12,13</sup>, Mark Asta<sup>3,4</sup>, Matthew Avaylon<sup>30</sup>, William J. Baldwin<sup>1</sup>, Fabian Berger<sup>12</sup>, Noam Bernstein<sup>11</sup>, Arghya Bhowmik<sup>25</sup>, Filippo Bigi<sup>32</sup>, Samuel M. Blau<sup>10</sup>, Vlad Cărare<sup>1,13</sup>, Michele Ceriotti<sup>32</sup>, Sanggyu Chong<sup>32</sup>, James P. Darby<sup>1</sup>, Sandip De<sup>18</sup>, Flaviano Della Pia<sup>12</sup>, Volker L. Deringer<sup>16</sup>, Rokas Elijošius<sup>1</sup>, Zakariya El-Machachi<sup>16</sup>, Fabio Falcioni<sup>31</sup>, Edvin Fako<sup>18</sup>, Andrea C. Ferrari<sup>26</sup>, John L. A. Gardner<sup>16</sup>, Mikołaj J. Gawkowski<sup>38</sup>, Annalena Genreith-Schriever<sup>12</sup>, Janine George<sup>2,6</sup>, Rhys E. A. Goodall<sup>15</sup>, Jonas Grandel<sup>6,2</sup>, Clare P. Grey<sup>12</sup>, Petr Grigorev<sup>27,36</sup>, Shuang Han<sup>18</sup>, Will Handley<sup>13,19</sup>, Hendrik H. Heenen<sup>9</sup>, Kersti Hermansson<sup>23</sup>, Christian Holm<sup>22</sup>, Cheuk Hin Ho<sup>5</sup>, Stephan Hofmann<sup>1</sup>, Jad Jaafar<sup>1</sup>, Konstantin S. Jakob<sup>9</sup>, Hyunwook Jung<sup>9</sup>, Venkat Kapil<sup>12,</sup> <sup>38</sup>, Aaron D. Kaplan<sup>4</sup>, Nima Karimitari<sup>20</sup>, James R. Kermode<sup>28</sup>, Panagiotis Kourtis<sup>24</sup>, Namu Kroupa<sup>13,19,1</sup>, Jolla Kullgren<sup>23</sup>, Matthew C. Kuner<sup>3,4</sup>, Domantas Kuryla<sup>12</sup>, Guoda Liepuoniute<sup>1,26</sup>, Chen Lin<sup>1,35</sup>, Johannes T. Margraf<sup>8</sup>, Ioan-Bogdan Magdău<sup>24</sup>, Angelos Michaelides<sup>12</sup>, J. Harry Moore<sup>1</sup>, Aakash A. Naik<sup>2,6</sup>, Samuel P. Niblett<sup>12</sup>, Sam Walton Norwood<sup>25</sup>, Niamh O’Neill<sup>12,13</sup>, Christoph Ortner<sup>5</sup>, Kristin A. Persson<sup>3,4,7</sup>, Karsten Reuter<sup>9</sup>, Andrew S. Rosen<sup>33</sup>, Louise A. M. Rosset<sup>16</sup>, Lars L. Schaaf<sup>1</sup>, Christoph Schran<sup>13</sup>, Benjamin X. Shi<sup>12</sup>, Eric Sivonxay<sup>10</sup>, Tamás K. Stenczel<sup>1</sup>, Viktor Svahn<sup>23</sup>, Christopher Sutton<sup>20</sup>, Thomas D. Swinburne<sup>27,37</sup>, Jules Tilly<sup>31</sup>, Cas van der Oord<sup>1</sup>, Santiago Vargas<sup>29</sup>, Eszter Varga-Umbrich<sup>1</sup>, Tejs Vegge<sup>25</sup>, Martin Vondrák<sup>8,9</sup>, Yangshuai Wang<sup>5</sup>, William C. Witt<sup>14</sup>, Thomas Wolf<sup>34</sup>, Fabian Zills<sup>22</sup>, and Gábor Csányi<sup>∗1</sup>

<sup>1</sup>Engineering Laboratory, University of Cambridge, Trumpington St and JJ Thomson Ave, Cambridge, UK

<sup>2</sup>Federal Institute of Materials Research and Testing (BAM), Berlin, Germany <sup>3</sup>Department of Materials Science and Engineering, University of California, Berkeley, CA 94720, USA

<sup>4</sup>Materials Sciences Division, Lawrence Berkeley National Laboratory, Berkeley, CA 94720, USA

<sup>5</sup>Mathematics Department, University of British Columbia, 1984 Mathematics Rd, Vancouver, BC V6T 1Z2, Canada

<sup>6</sup>Institute of Condensed Matter Theory and Solid State Optics, Friedrich Schiller University Jena, Germany

<sup>7</sup>Molecular Foundry, Lawrence Berkeley National Laboratory, Berkeley, California 94720, USA

<sup>8</sup>University of Bayreuth, Bavarian Center for Battery Technology (BayBatt), Bayreuth, Germany

<sup>9</sup>Fritz-Haber-Institute of the Max-Planck-Society, Berlin, Germany <sup>10</sup>Energy Technologies Area, Lawrence Berkeley National Laboratory, Berkeley, CA 94720, USA

<sup>11</sup>U. S. Naval Research Laboratory, Washington DC 20375, USA

<sup>12</sup>Yusuf Hamied Department of Chemistry, University of Cambridge, Lensfield Road, Cambridge, UK

<sup>13</sup>Cavendish Laboratory, University of Cambridge, J. J. Thomson Ave, Cambridge, UK

<sup>15</sup>Chemix, Inc., Sunnyvale, CA 94085, USA

<sup>16</sup>Inorganic Chemistry Laboratory, Department of Chemistry, University of Oxford, Oxford OX1 3QR, UK

<sup>17</sup>Scientific Computing Department, Science and Technology Facilities Council, Daresbury Laboratory, Keckwick Lane, Daresbury WA4 4AD, UK

<sup>18</sup>BASF SE, Carl-Bosch-Straße 38, 67056 Ludwigshafen, Germany

<sup>19</sup>Kavli Institute for Cosmology, University of Cambridge, Madingley Road, Cambridge CB3 0HA, UK

<sup>20</sup>Department of Chemistry and Biochemistry, University of South Carolina, South Carolina 29208, USA

<sup>22</sup>Institute for Computational Physics, University of Stuttgart, 70569 Stuttgart, Germany

<sup>23</sup>Department of Chemistry–Ångström, Uppsala University, Box 538, S-751 21, Uppsala, Sweden

<sup>24</sup>School of Natural and Environmental Science, Newcastle University, Newcastle upon Tyne, NE1 7RU, UK

<sup>25</sup>Department of Energy Conversion and Storage, Technical University of Denmark, Anker Engelunds Vej 301, 2800 Kgs. Lyngby, Denmark

<sup>26</sup>Cambridge Graphene Centre, University of Cambridge, Cambridge, CB3 0FA, UK

<sup>27</sup>Aix-Marseille Université, CNRS, CINaM UMR 7325, Campus de Luminy, 13288

<sup>28</sup>Warwick Centre for Predictive Modelling, School of Engineering, University of Warwick, Coventry CV4 7AL, United Kingdom

<sup>30</sup>Computing Sciences Area, Lawrence Berkeley National Laboratory, Berkeley, CA 94720, USA

<sup>31</sup>InstaDeep, London, W2 1AY, United Kingdom

<sup>32</sup>Laboratory of Computational Science and Modeling, Institute of Materials, École Polytechnique Fédérale de Lausanne, 1015 Lausanne, Switzerland

<sup>33</sup>Department of Chemical and Biological Engineering, Princeton University, Princeton, NJ 08544, USA

<sup>34</sup>Hugging Face Inc., Brooklyn, NY 11201, USA

<sup>35</sup>Information Engineering, University of Oxford, Oxford, OX1 3PA, UK

<sup>36</sup>CNRS, INSA Lyon, Universite Claude Bernard Lyon 1, MATEIS, UMR5510, 69621 Villeurbanne, France

<sup>37</sup>Department of Mechanical Engineering, University of Michigan, Ann Arbor, Michigan 48109, USA

<sup>38</sup>Department of Physics and Astronomy, University College London, London, WC1E 6BT, UK

Atomistic simulations of matter, especially those that leverage first-principles (ab initio) electronic structure theory, provide a microscopic view of the world, underpinning much of our understanding of chemistry and materials science. Over the last decade or so, machine-learned force fields have transformed atomistic modeling by enabling simulations of ab initio quality over unprecedented time and length scales. However, early ML force fields have largely been limited by: (i) the substantial computational and human efort of developing and validating potentials for each particular system of interest; and (ii) a general lack of transferability from one chemical system to the next. Here we show that it is possible to create a generalpurpose atomistic ML model, trained on a public dataset of moderate size, that is capable of running stable molecular dynamics for a wide range of molecules and materials. We demonstrate the power of the MACE-MP-0 model — and its qualitative and at times quantitative accuracy — on a diverse set of problems in the physical sciences, including properties of solids, liquids, gases, chemical reactions, interfaces and even the dynamics of a small protein. The model can be applied out of the box as a starting or “foundation” model for any atomistic system of interest and, when desired, can be fine-tuned on just a handful of application-specific data points to reach ab initio accuracy. Establishing that a stable force-field model can cover almost all materials changes atomistic modeling in a fundamental way: experienced users get reliable results much faster, and beginners face a lower barrier to entry. Foundation models thus represent a step towards democratising the revolution in atomic-scale modeling that has been brought about by ML force fields.

## 1 Introduction

An overarching goal in the field of atomistic modeling is to develop an interatomic potential (alternatively also called a “force field”) that quickly and accurately predicts the total energy and atomic forces for an arbitrary chemical structure. Existing methods are not capable of this feat: while ab initio methods such as density functional theory (DFT) (1–7) are widely applicable and accurate, their high computational cost prohibits their use in many important cases, including high-throughput workflows and those in which large (≫1000 atom) systems need to be simulated over long timescales. Conversely, empirical force-field models that use simple functional forms are extremely cheap and so quick to use, but fail to accurately capture the important subtleties of the many-body interactions between collections of atoms induced by quantum mechanics (8). Finally, modern machine-learning based interatomic potentials (MLIPs) are capable of faithfully approximating ab initio methods for orders of magnitude less cost, but typically require significant upfront investment and human efort when generating and labeling the training dataset (9–17). Furthermore, these datasets and models typically need to be re-developed from scratch for each new system of interest (18). As a remedy to these issues, and as a step towards a truly universal MLIP, we present MACE-MP-0, a foundation model for materials chemistry that displays an impressive out-of-the-box ability to model a wide variety of chemical systems. Crucially, we also demostrate that fine-tuning MACE-MP-0 using just a handful of new configurations leads to quantitatively accurate models, dramatically reducing the cost and barrier to entry for the modeling of novel chemical systems.

MACE-MP-0 uses the MACE architecture (19), which unified the atomic cluster expansion (ACE) (14, 20–22) and equivariant graph neural networks (16, 23). MACE was designed to keep only what appear to be essential components of the latter (23): the element embedding (12, 24) and the equivariant messages constructed through the symmetric tensor product operation. MACE’s unique innovations are that (i) it uses high body-order equivariant features in each layer (4-body in the present case), and consequently only two layers of message passing are suficient; (25) (ii) it is only mildly nonlinear, as the only nonlinear activations are in the radial basis and the final readout layer, hence its classification as a graph tensor network, (iii) it uses tensor decomposition (24) for eficient parameterization of high body-order features. The MACE architecture allows MACE-MP-0 to accurately model its training data while remaining competitively performant with other graph neural networks, presently allowing simulations of around a thousand atoms for nanoseconds per day on a GPU.

Despite training MACE-MP-0 on a dataset with a specific materials focus (MPtrj), the most striking finding is that our model shows remarkable out-of-distribution performance, and leads to stable molecular dynamics (MD) simulations for arbitrary systems over long timescales showing chemically sensible structures, reactions and transformations. In the main body of this paper, we showcase the generality of MACE-MP-0 by considering three disparate classes of chemical systems: solid and liquid water, heterogeneous catalysis, and metal-organic frameworks. In the Supplementary Information, we further demonstrate MACE-MP-0’s capabilities on an unprecedented range of qualitative and quantitative examples drawn from computational chemistry and materials science, including running molecular dynamics simulations for a wide variety of chemistries, predicting phonon spectra, calculating activation energies for point defect and dislocation motion, simulating solvent mixtures, combusting hydrogen gas, modeling a complete rechargeable battery cell, and many more.

There are several versions of the MACE-MP-0 model, all trained on the same data set, with minor variations in the model architecture. Unless otherwise stated, all results in this paper were obtained with the MACE-MP-0b3 version, and this is emphasized in figures and captions, while we retrain the simpler “MACE-MP-0” name in the text for readability. All model versions are publicly available.

## 2 Applications

## 2.1 Water and aqueous systems

![](images/8ca125c44d6dfd9345cbc083b597df26147e8df70971025bb46e79572abe210f.jpg)

c  
![](images/e6ea8e61da73fc8ac174fa54595cb74c2505d0c6ece0ebcc570a88b9558cf8d4.jpg)

Proton transfer in ice and water  
![](images/950e5a9c5aa40fce17a095c9cd90354e630cd2ec40345349db937ae70c01fc35.jpg)

![](images/0d0a38bf10489bfcd312cb6d622055eecb585f93580597a952f8b8c0928402a3.jpg)

![](images/0278c70ecf27b29623fe6da1759eb518d9a034dd34954377c1f1b31d204c810a.jpg)

![](images/e9695ad9725be01cc3e54325334fa730fc87a691c196a72a184e9eac7fd92835.jpg)

![](images/d4c23a1b0f3e893de286d645666dffa73144d80ede142011fb422caaae0697c7.jpg)

e  
![](images/82697401d3d3cb916947a1ed02b27ad869ea3918eafc0bdf547f92a18c2c278d.jpg)

f  
![](images/eed9eb904dbfe4f2220d20cda4812ce1e71e363943497684b0af5641b7ca1908.jpg)

![](images/f6687bb202d75a45c251b6e50b40fe717b772cd02ba761cac4022661b95e3053.jpg)  
Figure 1: Aqueous systems. (a) Oxygen–oxygen radial distribution function for bulk water (experimental result from Ref. (26)) and ice Ih. (b) Experimental (Ref. (27, 28)) and computed infrared spectra of bulk water and ice Ih. (c) Free energy profiles as a function of the proton transfer barrier for a hydroxide ion and excess proton in ice Ih at 250 K and bulk water at 330 K. Snapshots at the top show the simulation cells. (d) Performance of MACE-MP-0b3 (red squares) on the relative lattice energies of the DMC-ICE13 dataset, compared to the reference method, PBE-D3 (29) (black circles). (e) Dissolution of a $4 \times 4 \times 4$ unit-cell NaCl nanocrystal in water at 400 K, monitoring the extent of dissolution over the simulation time via the crystal size. Performance of the MACE-MP-0b3 (red lines) is compared to a neural network potential (30) trained explicitly to capture NaCl dissolution (black dashed lines). (f) $\mathrm { S i O _ { 2 } / }$ water interface simulation showing density modulations and dissociative water adsorption, with an inset highlighting the deprotonation of water as indicated by a shoulder in the water density plot. $\mathrm { H _ { 3 } O ^ { + } }$ defects in the liquid are highlighted in green. (g) The free energy profile of the O – H distance in the superionic phase of monolayer water in a confining potential. The inset shows a snapshot of the monolayer superionic phase with lines indicating the 50 ps-long trajectory of randomly chosen hydrogen atoms with $^ { 6 6 } \times ^ { 9 9 }$ indicating their initial positions.

Water is ubiquitous in nature and technology and has long been a major focus of computational work. Driven by the delicate balance between directional hydrogen bonding and primarily non-directional van der Waals interactions, aqueous systems remain a challenge for simulations (31). For example, the study of proton transfer in water, a fundamental process characterized by the continuous breaking and forming of covalent bonds, has long required using ab initio molecular dynamics for detailed atomistic insight (32–34). We demonstrate in this section how MACE-MP-0 describes various aqueous systems.

We start by examining the structure of liquid water and hexagonal ice (ice Ih). The oxygen–oxygen radial distribution function, depicted in Fig. 1a, shows reasonable agreement with reference simulations. The infrared vibrational spectra of both phases, shown in panel Fig. 1b, align well with experimental observations, albeit with a notable red shift in the stretching vibrations indicating a softer description of the O H bond as is well-known for PBE-D3 (29, 31). In panel Fig. 1d, the relative stabilities of 12 ice polymorphs with respect to ice Ih, used in a recent benchmark (35), show excellent agreement with respect to PBE-D3 with a MAE of around 5 meV. Proton defects (OH<sup>–</sup> and $\mathrm { H _ { 3 } O ^ { + } } )$ in ice Ih and liquid water were simulated, revealing robust descriptions of proton transfer, as shown in Fig. 1c. The proton transfer barrier for hydroxide is higher than for hydronium in liquid water, consistent with experimental difusion trends.

Next, we evaluate MACE-MP-0 for describing solid–liquid interfaces. First, we focus on NaCl in water in two cases: a NaCl(001) interface in contact with water and a small nanocrystal surrounded by water. Simulations were performed at 400 K to promote dissolution, and compared to simulations with a customtrained ML potential based on revPBE-D3 from Ref. (30). As expected, for the flat surface the model predicts no dissolution events on the timescale of the simulation (0.5 ns). Meanwhile, for the nanocrystal surrounded by water, MACE-MP-0 captures a dissolution mechanism resembling that in Ref. (30) as shown in Fig. 1e. The dissolution proceeds via a crumbling mechanism, where an initial steady loss of ions is followed by the rapid disintegration of the crystal. As ions dissolve from the crystal, they are hydrated by water. The dissolution process is stochastic, leading to an intrinsic variation between independent simulations, as shown by three examples. The final structure of the dissolved ions in water also displays the expected orientation of the water molecules with respect to the ions.

We then model the $\mathrm { S i O _ { 2 / } }$ /water interface, Fig. 1f, revealing the expected density modulations in the first few contact layers. As before, the liquid phase is found to be overstructured, a common characteristic of the PBE functional (31) used by MPTraj and therefore by MACE-MP-0. $\mathrm { S i O _ { 2 } }$ is known for its dissociative water adsorption, which we observe in our simulations. Deprotonation of water is evidenced by the shoulder in the water density plot and can also be seen in the inset of a snapshot of this system in Fig. 1f.

Finally, we investigate nanoconfined water in graphene-like nanocapillaries (36, 37), which exhibits dramatically diferent properties from bulk water. MACE-MP-0 proved robust in simulating nanoconfined water. Stable simulations were conducted at 4 GPa and 600 K, conditions under which a superionic phase with high ionic conductivity was previously predicted (38) using a custom-trained ML potential. The MACE-MP-0 model accurately captured the dynamical characteristics of this phase, including extensive proton transfer on the ten pico-seconds timescale, as illustrated in the inset of Fig. 1g. Comparing the free energy profile associated with the O – H distance [Fig. 1g] against the PBE-D3 reference, MACE-MP-0 shows near quantitative agreement and an overall very good description of nanoconfined water.

## 2.2 Catalysis

The study of heterogeneous (44–46) and electrocatalysis $( 4 7 - 4 9 )$ is another major area where DFT excels. It provides atomistic insight into the underlying reaction mechanisms and enables the prediction of the properties of new catalytic materials, (50) including reaction barriers and rates, which are in turn used to predict turnover frequencies (51). The latter is essential for the computational discovery of new solid catalysts for overcoming the dependence on rare and toxic elements and improving the eficiency of critical processes for energy conversion. However, the computational cost of DFT is a serious impediment. Empirical interatomic potentials are typically inadequate for catalysis applications as they rarely describe chemical reactions accurately. Machine learning has already had strong impact in computational catalysis (41,52,53), e.g., enabling fast screening of materials spaces $( 5 4 - 5 6 )$ , and free energy calculations beyond the harmonic approximation $( 4 1 , 5 7 , 5 8 )$ . However, developing such accurate potentials from scratch still requires significant human and computational efort. We now test the performance of MACE-MP-0 for diferent catalysis applications and summarise the results in Fig. 2.

![](images/4232de89ee9e0e03338b6991e2b00c2bba94dcffce58a5e268d2990feca51201.jpg)

![](images/491243ce724b7c7177282b848504482c3a98fd4a72e7aa28cd7b95a320d6ca31.jpg)

![](images/77adf7a32b196957abb9a5c313d23331e5e06d7d5afdf8fed8be1f45dff3de7b.jpg)

![](images/a1ca3061072b1edbda2a4a7c618e66e7b95aecea0ee1e825db08b0a1e6e868e9.jpg)

![](images/98ec0c1f9e08d0210451c27d69cb636107650d2b1751066e895c3220d1e583cf.jpg)

![](images/d2b2bb572e248a0cad97d5aed177e471e737509c1d3b725d08891d8535868a25.jpg)

![](images/202a7513ccb66065373902490beaef2acd70c7f21437f9d02743fdb23cd7aa58.jpg)

![](images/cff2946349cea1add770b792cbe4f83b67adb43bcd9492c4efd1838167988a67.jpg)

![](images/a0b60d0a70f889d0aed5e0f88072d0f3577b1b4bd9da24a60308b5ab702bae0a.jpg)  
Figure 2: Heterogeneous catalysis. (a) Pourbaix diagrams of CuO bulk systems constructed with MACE-MP-0b3 (left) and Materials Project reference data (right). (b) MACE-MP-0b3+D3-calculated Pt(111) surface Pourbaix diagram, in overall good agreement with the literature (39). (c) The relative adsorption energy scaling relation between O and OH on transition metal surfaces is captured correctly by MACE-MP-0b3+D3, as is the lack of linear scaling between C and O (40). Metals are colored according to rows in the Periodic Table as 3d, 4d and 5d. (d) Reaction profile of multistep electrochemical CO oxidation on Cu. CO – OH coupling and dehydrogenation reactions are characterised in the upper and lower panel, respectively. Energy profiles from MACE-MP-0b3+D3 and PBE+D3 nudged elastic band (NEB) calculations show significant deviations although the qualitative features agree. Fine-tuning (FT) yields a model that is in excellent agreement with the reference. (e) MACE-MP-0b3 reaction profile for a key reaction step $\mathrm { ( C H _ { 2 } O _ { 2 } \longrightarrow C H _ { 2 } + O ) }$ in the $\mathrm { C O } _ { 2 ^ { - } }$ -to-methanol conversion on $\mathrm { { I n } _ { 2 } \mathrm { { O } _ { 3 } \ ( 4 } }$ and the profile of an FT model. (f) Comparison of the atomic environments in the training data (blue) and in the $\mathrm { { I n } _ { 2 } \mathrm { { O } _ { 3 } } }$ NEB images (red) in the form of a UMAP plot $( 4 2 , 4 3 )$ . Insets show local environments with similar MACE features (inset frames in blue for training data and in red for NEB configurations), exemplifying which bulk training environments influence predictions for the out-of-domain catalytic test case.

Potential–pH Pourbaix diagrams are central to understanding the aqueous stability of solid materials in an electrochemical environment (59, 60), and thus allow predicting the active phase of an electrocatalyst under given conditions. Within the computational hydrogen electrode (CHE) framework (61), these diagrams can be computed without an explicit electrostatic model. Figure 2a–b show the Pourbaix diagrams for bulk CuO and a Pt(111) surface calculated with MACE-MP-0 using the D3 correction. The Pourbaix diagrams are constructed via the formalism described in (62, 63), where only the energies of the relevant solids are calculated while corrected experimentally-derived energies are used for the aqueous ions. In both cases, the MACE-MP-0 results show remarkably good agreement with DFT (39), predicting the correct sequence of stable phases (with the exception of a very narrow region of $\mathrm { { C u _ { 2 } O } }$ stability) and corresponding pH and potential ranges. While this accuracy may be expected for the bulk CuO system that is represented in the training set, the electrosorption at the Pt(111) surface is also well described despite being out of domain.

In Fig. 2c, adsorption energy scaling relations between atomic and hydrogenated adsorbates on transitionmetal surfaces are shown for MACE-MP-0 and PBE (see SI for more examples). Such scaling relations are central to understanding the activity of heterogeneous catalysts (64,65). MACE-MP-0 captures these trends well, and the slopes of the linear fits are in reasonable agreement with DFT (e.g. 0.71 for O vs. OH, compared to 0.64 for PBE). Importantly, the lack of correlation between O and C adsorption energies is also captured, indicating that the model is not merely sorting metals according to their general reactivity $( \ 4 0 , 6 6 )$ Figure 2d–e show reaction energy profiles for CO oxidation on Cu (67) and a key step in $\mathrm { C O } _ { 2 }$ conversion to methanol on $\mathrm { I n _ { 2 } O _ { 3 } } \left( 4 1 , 6 8 \right)$ , respectively. While these are not quantitatively accurate when compared to DFT, MACE-MP-0b3 nevertheless captures the location and magnitude of the barriers surprisingly well. To obtain quantitative agreement, MACE-MP-0b3 is fine-tuned with five single-point DFT calculations from each energy profile. NEB calculations with the fine-tuned (FT) model then yield excellent agreement with the DFT reference in almost all cases, with the exception of the energy of the final state of CO oxidation, which is slightly overestimated by the FT model. Here, describing the subtle non-covalent interactions between the surface and molecular $\mathrm { C O _ { 2 } }$ and $\mathrm { H _ { 2 } O }$ would require additional training. Nonetheless, this shows that finetuning with very small datasets is suficient to obtain quantitatively accurate potentials for heterogeneous catalysis.

Figure 2f illustrates how MACE-MP-0b3 generalizes to out-of-domain catalysis tasks from bulk training configurations. To this end, the high-dimensional MACE features are projected to 2D using a Uniform Manifold Approximation Projection (UMAP) (42), with local atomic environments in the training set shown in blue and those found in the $\mathrm { { I n } _ { 2 } \mathrm { { O } _ { 3 } } }$ transition path shown in red. Representative environments with similar features are highlighted, indicating that the internal representation of the atomic environments in the NEB configurations is similar to the representation of under-coordinated environments and metal–organic systems in the training set.

While MACE-MP-0b3 is not always quantitatively accurate for the most challenging catalysis applications, its stability in MD and exploring reactive pathways is remarkable and provides a starting point for further optimisations. Relevant configurations or phase space regions thus identified may subsequently be validated either by first-principles calculations or serve to initiate active-learning for refining the model, as demonstrated for the NEB calculations. Even at its current foundation level, MACE-MP-0b3 already allows a statistical sampling far beyond the present DFT-based state of the art which is still largely thermochemistry centered, whereas the foundational MACE model will pave the way for true kinetic modeling by explicit evaluations of reaction profiles and the reactive flux along them.

## 2.3 Metal–organic frameworks

Metal–organic frameworks (MOFs) are a class of nanoporous materials comprised of metal cations or clusters connected by organic linkers arranged in a periodic lattice (75). Due to their large surface areas, tunable building blocks, and permanent porosity, MOFs hold substantial promise for various applications, including but not limited to catalysis, energy storage, gas adsorption and separations, and optoelectronic devices (75). We tested our pre-trained model directly against version 14 of the Quantum MOF (QMOF) database, which contains DFT-computed properties at several levels of theory for 13,912 MOFs and structurally related coordination polymers (69, 70). MACE-MP-0b3 was not trained on any data from the QMOF database, making this a challenging test of its transferability to largely unseen chemistries.

As shown in Fig. 3a, MACE-MP-0b3 performs well out-of-box in predicting the PBE energies of MOFs, achieving an MAE of 0.040 eV/atom (with the full range of energies spanning nearly 4 $\mathrm { e V } _ { / }$ /atom, about 100 times larger), despite the pronounced diference between the inorganic crystals of the MPtrj training set and the MOF structures that make up the QMOF database. This accuracy spans most of the periodic table, after exclusion of elements with incompatible pseudopotentials and calculation parameters (see Appendix A.28 and Figure S41).

![](images/d47ef95161ab08192af59d8a5c014c39608a16770b86eae1df9d6b9c3b3b2358.jpg)

![](images/fc300673827027e7ad45d6f2af99d23a1d103441438e1053e2a15b1529e015c2.jpg)  
Figure 3: Metal–organic frameworks. (a) Comparison between MACE-MP-0b3 and DFT (PBE) energies on 13,912 relaxed structures with compatible GGA calculations (i.e. without the Hubbard-U correction) and pseudopotentials in the QMOF database (69,70). The inset presents the energy error distribution in relation with the atomic density (number of atoms per volume). The protocol for filtering incompatible calculations is provided in Appendix A.28. (b) Mg-MOF-74 structure with chemisorbed $\mathrm { C O _ { 2 } }$ optimized with MACE-MP-0b3. Color key: Mg (orange), O (red), C (brown), H (white). (c) Left: free energy landscape of $\mathrm { C O _ { 2 } }$ in $\mathrm { M g - M O F { - } 7 4 }$ . Middle: free energy landscape from Ref. (71) using a custom-trained DeePMD ML force field. Right: free energy landscape using the UFF classical force field (72) with DDEC6 charges (73) for the framework and TraPPE for $\mathrm { C O _ { 2 } } ~ ( 7 4 )$ . (d) Free energy maps of 91 hypothetical MOF-74 analogues, with the QMOF ID of the parent Mg-containing frameworks indicated at the bottom of each column and the transition metal to the left of each row.

To validate the use of MACE-MP-0b3 for capturing dynamic processes, we investigate $\mathrm { C O _ { 2 } }$ adsorption in a prototypical MOF known as Mg-MOF-74. The MOF-74 family, including the Mg-containing version, has been extensively studied for the selective adsorption of $\mathrm { C O _ { 2 } } \left( 7 6 \mathrm { - } 7 8 \right)$ . Of particular note, the coordinatively unsaturated metal sites (79) of Mg-MOF-74 enable chemical bonding interactions between the metal and $\mathrm { C O _ { 2 } }$ adsorbate (76) that cannot be captured from classical force fields alone. We directly compare the adsorption dynamics against the results presented in Ref. (80), which considered the same system using a custom-trained ML force field generated using DeePMD-Kit (71) and PBE-D3 calculations in CP2K (3).

MACE-MP-0b3 accurately and eficiently captures the $\mathrm { C O _ { 2 } }$ adsorption process in Mg-MOF-74. As shown in Fig. 3c, the $\mathrm { C O _ { 2 } }$ adsorbate favorably binds to the Mg center in a tilted configuration that is in agreement with both experimental neutron difraction data $( \gamma \gamma , 8 1 )$ and the previous custom-trained ML model (80). The mean bond distance between the Mg center and $\mathrm { C O _ { 2 } }$ adsorbate is predicted to be 2.27 Å from MACE-MP-0b3 (Figure S41a), in agreement with the experimental value of 2.27 Å (77) and the value of 2.23 Å from the custom ML model in Ref. (80). The mean $\mathrm { M g - O - C }$ bond angle is predicted to be $1 3 7 . 3 ^ { \circ }$ from MACE-MP-0b3 (Fig. S41a), substantially closer to the experimentally determined bond angle of $1 3 1 ^ { \circ } \ ( 7 7 )$ than the 118.6<sup>◦</sup> value from the ML model in Ref. (80). The projected density map for the $\mathrm { C O _ { 2 } }$ adsorption site (Fig. 3b) is, again, in excellent agreement with prior work $( 8 0 , 8 1 )$ and shows how the adsorbed $\mathrm { C O _ { 2 } }$ molecules are mobile but largely confined to the vicinity of the $\mathrm { M g }$ binding site due to chemisorption.

To showcase an example of how one might use the foundation model in a high-throughput setting, we considered 91 hypothetical MOF-74 analogues derived from those in Ref. (82) based on 13 (out of 58) diferent frameworks and seven diferent metal cations (M) that have been used to synthesize M-MOF-74 (77). Figure 3e shows the resulting free energy maps, comprising over 357 ns of simulation altogether, displaying diverse and dynamic behaviour of the $\mathrm { C O } _ { 2 }$ adsorbate across the range of hypothetical MOF-74 analogues.

Given the nature of our foundation model, we anticipate many additional application areas where MACE-MP-0 (or one of its future variants) could be of value in the MOF field. Based on the $\mathrm { C O _ { 2 } }$ adsorption example, we envision applications in capturing dynamic processes, particularly those that cannot be accurately mod eled using classical force fields and are prohibitively expensive to carry out with ab initio MD given the large unit-cell size required to describe most MOFs. Foundation models are promising for modeling competitive multi-component physisorption and chemisorption processes, especially across many families of compositionally diferent MOFs and combinations of gas mixtures, for which training a system-specific, on-the-fly active learning model would be expensive or even prohibitive. In addition to the compositional diversity relevant to high-throughput screening, not all MOFs can be described via a static picture and based on an ideal crystalline structure: in fact, there has been recent interest in liquid and amorphous MOFs (83, 84), and the dynamic behavior of crystalline frameworks (85) — such as in the so-called “flexible” and “breathing” MOFs — has been leveraged for highly selective separation processes (86). This dynamic behavior cannot be completely captured from static DFT calculations alone, and accurate and easily accessible interatomic potentials are expected to accelerate the modeling of spatio-temporal processes in future studies (87).

## 2.4 A wide range of applications and benchmarks

In the Supplementary Information in 32 subsections, we provide a rather wide ranging set of application examples to support the claim that the MACE-MP-0 is a robust modeling tool, and when fine-tuned can reach ab initio accuracy. We also give the results of a comprehensive set of benchmarks, including the performance on calculating phonon dispersions, bulk and shear moduli of crystals, atomisation energies and lattice constants of elemental solids, the cohesive energies of the S66 set (88) of molecular dimers and the X23 set (89) of molecular crystals, the CRBH20 set (90) of reaction barrier heights, and the homonuclear diatomic binding curves. The full set of heteronuclear diatomic curves is provided in the Supplementary Materials.

We also give more details on the training protocol, a graphical exploration of the data, including histograms of energies, forces, stresses, magnetic moments, and element and composition counts, and a discussion of the quantification of the uncertainty in the model predictions.

![](images/ca99ec60f567ec55c8744bca88e680b85e902cbdf7d8a5affd2388d616bf2681.jpg)  
Figure 4: Fine-tuning. A comparison of force RMS error on selected applications in the SI for which finetuning was performed. The MACE-MP-0b3 model is shown with pink diamonds and the fine-tuned model (MACE-MP-0b3-FT) for each application with red squares. For comparison, in each case we also show the results corresponding to a model trained “from scratch” only to the small amount of fine-tuning data (blue circles).

## 3 Fine-tuning

Although the multitude of applications demonstrates that MACE-MP-0 is a robust model, it is also clear that, in many cases, it is not accurate enough out of the box to rival or replace ab initio calculations. For a selection of examples, we performed fine-tuning on configurations generated using MACE-MP-0, typically via molecular dynamics or other downstream tasks appropriate for the application. We used approximately 100 new configurations for each application during fine-tuning. To prevent catastrophic forgetting (91) and retain the robustness of the foundation model, we introduce a new fine-tuning protocol: multi-head replay fine-tuning. This approach includes a subset of the foundation model training data in the loss function while fine-tuning on the new data (see Appendix C.2 for details). We train a separate model for each case using this multi-head fine-tuning protocol with replay. Figure 4 shows the resulting force errors, which decrease significantly in every case. For comparison, we also present the force errors of a MACE model trained just on the small fine-tuning dataset. In almost all cases, the force errors of the model trained from scratch are significantly worse than those of the fine-tuned model. In each corresponding subsection of the SI, we demonstrate the performance of the fine-tuned model on application-relevant observables, showing considerable improvement over the original model in every case.

## 4 Related work: general purpose MLIPs

The development of the MACE-MP-0 models as a foundation models for atomistic materials simulation follows more than a decade of intense activity and progress in making MLIPs for specific materials. General purpose MLIPs – i.e., models that aim to target a wide range of chemical systems spanning many possible combination of elements – are much more recent. Here, we summarise the brief history of such general purpose models as well as the culmination of this trend into the creation of true “foundation models”. Within this commentary, we seek to highlight the particular merits of MACE-MP-0 in comparison to existing alternatives. It is worth noting that the reason we call MACE-MP-0 “foundational” is because of how it can be used, as already mentioned in the introduction: the model is suitable for many diferent applications as a tool for initial exploration, but it likely requires fine-tuning for specific simulation tasks to achieve quantatively accurate predictions.

A key advance towards making general purpose MLIP models was made by MEGNet, introduced in 2019 (92). This model, which provides property prediction for inorganic crystals, was trained on minimum energy configurations in the Materials Project (MP) (93) that includes most elements of the periodic table (89).Subsequently, models that predict atomic forces were also trained on MP-based datasets, including M3GNet (94) and CHGNet (95), which were trained on snapshots of DFT relaxations of MP structures, with CHGNet using the MPtrj dataset introduced at the same time (95). The ALIGNN-FF model (96) was trained on a database of inorganic crystals, JARVIS-DFT (97), which covers 89 elements and uses the optB88vdW exchange-correlation functional (98). The proprietary GNoME (99) (based on the NequIP architecture (16)) model also starts from MP, but uses a complex active learning workflow to generate and train on a dataset of inorganic crystals nearly two orders of magnitude larger than MPtrj. The above models were created primarily for the purpose of “materials discovery”, i.e. predicting thermodynamic stability of hypothetical inorganic crystals. In addition, they were capable of molecular dynamics for such crystals, and indeed both CHGNet and GNoME were used to study alkali metal ion difusion in battery materials. More recently, the DPA models (DPA-1 (100) and DPA-2 (101)) were trained to a wide variety of datasets (with 56 and 73 elements, respectively), a combination of some previously available and some released with the models (altogether 4M configurations). The second paper reports MD results for versions of the baseline model fine-tuned separately to specific systems (e.g. water, solid-state electrolytes, ferroelectric oxide). To date, the most general and transferable force field for molecular dynamics is the PFP model (102) (TeaNet architecture (103)), also proprietary (including its training set that originally covered 45 elements, recently updated to 72 elements (104), and is significantly larger than MP and also covers molecules and surfaces). PFP was demonstrated for running simulations on solid-state ionic conductors, and a molecular adsorption and a heterogeneous catalysis example—systems that formed part of its training data set. There are also ML force fields specialized for organic molecules (with a much more limited number of elements) such as the ANI (and later AimNET) series of models (105–107) and the MACE-OFF models (108), as well as for metal alloys (109). However, there has yet to be a comprehensive demonstration that a single ML potential can describe solid, liquid, and gaseous systems of materials and molecules across the periodic table and well beyond the distribution of the underlying training set. <sup>1</sup>

## 5 Outlook

The stable MD propagation for a wide range of materials across the periodic table and the DFT-quality simulation (in some cases after fine-tuning) that we have shown here are landmark achievements for a single machine-learned interatomic potential. In this sense, we expect that the present study will have implications for the wider development of the field, beyond any specific model parameterisation. Yet there are a number of limitations of the current (“b3” and “MPA-0”) versions of the MACE-MP-0 foundation model.

The exchange–correlation functional used in the MPtrj dataset is PBE (118), which must be augmented with Hubbard U terms to improve electronic correlations for particular element combinations (introducing inconsistencies in the PES that must be compensated (6)), and dispersion corrections, such as D3 (29). Recent developments in DFT are beginning to supersede conventional GGA functionals by achieving improved accuracy at comparable computational cost (119, 120), and methods beyond DFT such as hybrid functionals (121) and the random phase approximation (122) improve upon this even further, but at much larger computational cost. Refitting or fine-tuning the model to a more modern functional is expected to increase its predictive power, and will reduce the need for system-dependent corrections such as the use of Hubbard U terms and dispersion. (Note that the above mentioned inconsistency is not present in the more recent MATPES dataset, (123) which removes the Hubbard U correction altogether.)

The MACE architecture that we used to fit the data presently does not contain explicit long-range interactions (beyond the 12 Å receptive field aforded by two steps of message passing), nor does it take into account magnetic or spin degrees of freedom. Despite the success in describing many diferent chemistries demonstrated herein, there will be observables, particularly in the context of dilute solutions and at interfaces, that cannot be calculated with a short-range model. There are several approaches to incorporating explicit electrostatic interactions into atomistic ML models in the literature (124–127), as well as spin degrees of freedom (95, 128, 129). In the future, foundation models could undoubtedly benefit from such an extension.

Considering the results for the diverse systems shown in the SI, a particular area where the model clearly needs improvement is describing intermolecular interactions. While the overarching goal of MD stability is achieved, for many systems there is room for improvement in a quantitative sense, for example in obtaining more accurate densities of molecular liquids, such as ethanol-water mixtures (section appendix A.17). The present version of the potential includes a repulsive pair potential (130) that helps describe the repulsive interaction of atoms at close range, the accuracy of the model (e.g., in predicting the equation of state) at high pressures is limited due to the absence of data in this regime. This can easily be remedied either by active learning (116) or a more systematic approach, e.g. replicating part of the MP dataset at lower and higher densities.

Although we have described an example of a model with wide generalisation, we expect that there will be considerable improvements possible both in the model architecture and in optimising the way in which data is assembled, and the model is fine-tuned. (101, 131, 132) It is an open question whether the biggest gains will be obtained by improving the underlying data (both the amount and the consistency) or by scaling the size and expressivity of the model. There is good evidence that reaching higher levels of electronic structure theory (such as improved XC functionals) from a DFT baseline and beyond requires significantly less data than fitting to DFT itself (106, 133, 134), and we show an example of this in the SI, where we fine-tune the model to data computed with the r2SCAN functional (135).

Finally, there is the tantalising possibility that with some improvements, it will be possible to make an ML force field model that achieves quantitative agreement with explicit electronic structure theory across the full range of chemistry and structure. If this turns out to be true, future foundation models may truly provide a universal model for carrying out atomistic simulations at scale.

## 6 Methods

MACE All models trained in the paper use the MACE (19) architecture implemented in PyTorch (136) and employing the e3nn library (137). The MACE training and evaluation codes are distributed via GitHub under the MIT license, available at https://github.com/ACEsuit/mace/. The models used in this paper are available at https://github.com/ACEsuit/mace-mp/. MACE is an equivariant message-passing graph tensor network where each layer encodes many-body information of atomic geometry. At each layer, manybody messages are formed using a linear combination of a tensor product basis (23, 24). This is constructed by taking tensor products of a sum of two-body permutation-invariant polynomials, expanded in a spherical basis. The final output is the energy contribution of each atom to the total potential energy. For a more detailed description of the architecture, see Refs. (19) and (138).

Model versions Diferent model versions have been released based on this work, including the models used in the first version of the manuscript, now named MACE-MP-0a, and the model used in the present version, named MACE-MP-0b3. All previous models can be found at https://github.com/ACEsuit/mace-mp/. Unless otherwise stated in the text, all models used in this paper correspond to MACE-MP-0b3. We use the label “MACE-MP-0” to refer to this model series generally.

Hyper-parameters The model referred to in this work uses two MACE layers, a spherical expansion of up to $l _ { \mathrm { m a x } } = 3$ , and 4-body messages in each layer (correlation order 3). The model uses a 128-channel dimension for tensor decomposition. We use a radial cutof of 6 Å and expand the interatomic distances into 10 Bessel functions multiplied by a smooth polynomial cutof function to construct radial features, in turn fed into a fully-connected feed-forward neural network with three hidden layers of 64 hidden units and SiLU non-linearities. We fit an $L = 1$ model, corresponding to a “medium sized” model, as it represents a good compromise. More eficient models that only pass invariants during the message passing step $( L = 0 )$ or those that pass higher order tensors $\left( L \geq 2 \right)$ are straightforward to train, and can form part of the accuracy/eficiency tradeof in selecting the optimal model in the future. The irreducible representations of the messages have alternating parity (in e3nn notation, 128x0e + 128x1o).

Distance transforms and pair repulsion Smooth behavior of the potential at close approach is essential for a broadly applicable model. We use a combination of Ziegler–Biersack–Littmark (ZBL) (139) core potential to the short-range repulsive forces, and distance transformation to smoothly connect this behavior to equilibrium interactions. The ZBL energy is given by,

$$
E _ {\mathrm{ZBL}} = \sum_ {j} \frac {1 4 . 3 9 9 6 \cdot Z _ {i} \cdot Z _ {j}}{r _ {i j}} \cdot \phi (r _ {i j} / a) \cdot \operatorname{Envelope} (r _ {i j}, r _ {\max}, p),\tag{1}
$$

$$
\phi (r / a) = c _ {0} e ^ {- 3. 2 (r / a)} + c _ {1} e ^ {- 0. 9 4 2 3 (r / a)} + c _ {2} e ^ {- 0. 4 0 2 8 (r / a)} + c _ {3} e ^ {- 0. 2 0 1 6 (r / a)}.\tag{2}
$$

where $Z _ { u }$ and $Z _ { v }$ are the atomic numbers of the interacting atoms, and $r _ { i j }$ is the interatomic distance between atoms i and j. The screening length a is given by $a = 0 . \breve { 5 } 2 9 \cdot a _ { \mathrm { p r e f a c t o r } } / \not ( Z _ { i } ^ { a _ { \mathrm { e x p } } } + Z _ { j } ^ { a _ { \mathrm { e x p } } } )$ . The coeficients are $c = \{ 0 . 1 8 1 8 , 0 . 5 0 9 9 , 0 . 2 8 0 2 , 0 . 0 2 8 1 7 \}$ . The maximum cutof radius is defined as $r _ { \mathrm { m a x } } ^ { \mathrm { ~ ~ } } = R _ { \mathrm { c o v } } ( Z _ { u } ) + R _ { \mathrm { c o v } } ( Z _ { v } )$ The envelope function Envelope $( r , r _ { \operatorname* { m a x } } , p )$ is a polynomial cutof function applied to smooth the potential. We use the same envelope as the radial basis. To smoothly transition from the the ZBL to the MACE energy, we use the Agnesi distance transform $( 1 \% 0 )$

$$
y _ {i j} = \left(1 + \frac {a \cdot (r _ {i j} / r _ {0}) ^ {q}}{1 + (r _ {i j} / r _ {0}) ^ {q - p}}\right) ^ {- 1}.\tag{3}
$$

where $y _ { i j }$ is the transformed distance, and the parameters $a , q ,$ and $p$ control the shape of the transformation, $\begin{array} { r } { r _ { 0 } = \frac { 1 } { 2 } ( \dot { R } _ { \mathrm { c o v } } ( Z _ { u } ) + R _ { \mathrm { c o v } } ( Z _ { v } ) ) , } \end{array}$ ). We then evaluate the radial basis in this transformed space instead of directly on the distances.

Normalization To ensure internal normalization of the weights and smooth extrapolation to high pressure systems, we divide the atomic basis in each layer by a learnable quantity called density normalization $e _ { i } { \mathrm { . } }$

$$
e _ {i} = 1 + \sum_ {j} \tanh \left(\mathrm{SiLU} \bigl (\bigl [ \sum_ {k} W _ {k} B _ {k} (r _ {i j}) \bigr ] \bigr) ^ {2}\right)\tag{4}
$$

where B denotes a set of Bessel basis and $W$ are learnable weights. The predicted density normalization varies between 1 and the number of neighbors of atom i, depending on the local environment. This normalization corresponds to a smooth version of the node degree normalization in graph neural networks $( 1 \% 1 )$ . The node energy $\epsilon _ { a }$ of atom a is shifted by the isolated atoms energies. Therefore, the prediction of the energy for the whole structure is constructed as

$$
\hat {E} = \sum_ {a = 1} ^ {N} \left[ \sigma \left(\sum_ {k = 1} ^ {K} \epsilon_ {a} ^ {(k)}\right) + \mu_ {Z _ {a}} \right]
$$

where K denotes the total number of message passing layers and $\epsilon _ { a } ^ { ( k ) }$ is the energy of atom a at layer k. $\mu$ and σ are the isolated atomic energies and the mean square of the atomic forces computed on the training set. The predicted forces and stresses are computed as derivatives of the total energy with respect to the atomic positions and the strain tensor, respectively.

Training loss The models were trained using a weighted sum of Huber losses of energy, forces, and stress:

$$
\begin{array}{l} \mathcal {L} = \frac {\lambda_ {E}}{N _ {b}} \sum_ {b = 1} ^ {N _ {b}} \mathcal {L} _ {\text {Huber}} \left(\frac {\hat {E} _ {b}}{N _ {a}}, \frac {E _ {b}}{N _ {a}}, \delta_ {E}\right) \\ \quad + \frac {\lambda_ {F}}{3 \sum_ {b = 1} ^ {N _ {b}} N _ {a}} \sum_ {b = 1} ^ {N _ {b}} \sum_ {a = 1} ^ {N _ {a}} \sum_ {i = 1} ^ {3} \mathcal {L} _ {\text {Huber}} ^ {\star} \left(- \frac {\partial \hat {E} _ {b}}{\partial r _ {b , a , i}}, F _ {b, a, i}, \delta_ {F}\right) \\ \quad + \frac {\lambda_ {\sigma}}{9 N _ {b}} \sum_ {b = 1} ^ {N _ {b}} \sum_ {i = 1} ^ {3} \sum_ {j = 1} ^ {3} \mathcal {L} _ {\text {Huber}} \left(\frac {1}{V _ {b}} \frac {\partial \hat {E} _ {b}}{\partial \varepsilon_ {b , i j}}, \sigma_ {b, i j}, \delta_ {\sigma}\right), \end{array}\tag{5}
$$

where $\lambda _ { E } , \lambda _ { F } , \lambda _ { \sigma }$ are predetermined weights of energy (E), forces $( F )$ , and stress $( \sigma )$ losses, the symbols under a hat correspond to predicted values, and $N _ { b }$ and $N _ { a }$ are the batch size and the number of atoms in each structure. In the last term involving the stress, $\varepsilon _ { b }$ and $\sigma _ { b }$ correspond to the strain and stress tensors, respectively. We used $( \lambda _ { E } , \lambda _ { F } , \lambda _ { \sigma } ) = ( 1 , 1 0 , 1 0 )$ and Huber deltas of $\delta _ { E } = 0 . 0 1 , \delta _ { F } = 0 . 0 1 , \delta _ { \sigma } = 0 . 0 1$ . We use a conditional Huber loss $\mathcal { L } _ { \mathrm { H u b e r } } ^ { \star }$ for forces, where the Huber delta $\delta _ { F }$ is adaptive to the force magnitude on each atom. The Huber delta $\delta _ { F }$ decreases step-wise by a factor from 1.0 to 0.1 as the atomic force increases from 0 to $3 0 0 \mathrm { e V } / \mathrm { \AA }$ . For more details, see the section C.1 in the SI.

Optimization The models are trained with the AMSGrad (142) variant of Adam (143) with default parameters $\beta _ { 1 } = 0 . 9 , \beta _ { 2 } = 0 . 9 9 9 , \mathrm { a n d } \epsilon = 1 0 ^ { - 8 }$ . We use a learning rate of 0.001 and a exponential moving average (EMA) learning scheduler with decaying factor of 0.99999. We employ a gradient clipping of 100. The training curves for the medium model is presented in Fig. S63 in the SI. Model is trained for 100 epochs on 40–80 NVIDIA H100 GPUs across 10–20 nodes. Training the medium-sized model took approx. 2,600 GPU hours. We find that MACE-MP-0 achieves an energy MAE of 18 meV/atom and a force MAE of 39 meV/Å for the medium model. After fine-tuning with higher weights for energies for an additional 50 epochs, the small model is able to achieve an energy MAE of 13 meV/atom (see SI C.1).

Performance The speed of evaluation of the MACE-MP-0 model depends on the atomic density, hardware, floating point precision, size of model, etc. (see section SI A.32 for details), but a rough guide is that on a single NVIDIA A100 GPU with 80GB of RAM, it can do several nanoseconds per day for 1000 atoms. When run in parallel using domain decomposition, weak scaling at 0.1 ns/day is perfect up to 32,000 atoms and 64 GPUs for a dense metallic alloy.

Training data The MACE-MP-0b3 model was trained on the MPtrj dataset which was compiled originally for CHGNet (95). This dataset consists of a large number of static calculations and structural optimization trajectories from the Materials Project (MP) (93). These include approx. 1.5M configurations (roughly ten times the approx. 150k unique MP structures), mainly small periodic unit cells (90% under 70 atoms) describing inorganic crystals with some molecular components. The DFT calculations use the PBE exchange-correlation functional with Hubbard U terms applied to some transition metal oxide systems, but no additional dispersion correction (144).

Since the potential we fit calculates the energy based only on structural information, ideally we would like to use consistent electronic calculation parameters and the lowest energy electronic state for each configuration. One significant source of inconsistency is the application of Hubbard U, which is used in MP calculations only when O or F are present together with any of 8 transition metals (Co, Cr, Fe, Mn, Mo, Ni, V, W) (145). The application of U leads to a shift in energy correlated with the value of U, i.e. a few eV, not explicitly accounted for in our fit. Thus, energies from calculations using those 8 elements with and without O or F are inconsistent (in the sense that the energy along a continuous deformation path that removes the O or F atoms from around these metals would be discontinuous). The pre-trained CHGNet fit to MPtrj used energies corrected to account for the presence or absence of U (146). In our fit, this shift only occurs between structures with diferent compositions and for any given composition the energies should be consistent. As a result, we expect configurations that include local regions of these metals with very diferent O or F content, e.g. an interface between a metal and an oxide, may be poorly described.

In addition, the current fitting database includes a variety of magnetic orders generated as part of a systematic search for the magnetic ground state (147), chosen from the full database only based on calculation type (“GGA Static” and “GGA Structure Optimization”) and energy-diference criteria (95). To quantify the efect of this additional and unaccounted-for degree of freedom, we classify the magnetic order associated with each calculation task into one of four categories: 1) no atomic magnetic moment listed, 2) moment converged to zero on all atoms, 3) converged to ferromagnetic order, and 4) converged to another magnetic order. Of the approx. 150k MP-IDs present, about 48k have more than one magnetic order present in the fitting database. In the vast majority of cases, this includes a calculation where the moments are unknown (i.e. not recorded) and a single other magnetic order, and we can hope that they are actually consistent. However, for 5186 MP-IDs we find multiple non-trivial magnetic orders. To quantify the efect on the fitting quantities, we calculate the minimum energies of each magnetic order for each material, and analyze the range of minima values seen for each material (distribution is plotted in SI Fig. S69). While the vast majority of materials have negligible variation, there are hundreds with variation >100 meV/atom (i.e. an order of magnitude larger than the energy error on the validation set), and a few that vary by <0.5 eV/atom.

Long-range dispersion corrections Dispersion interactions, sometimes called van der Waals interactions, are crucial for describing the weak, long-range interactions between electrons. Common approximations in DFT, such as PBE (118), cannot capture such long-ranged interactions, motivating the use of additive non-local corrections, such as DFT-D3 (29) or rVV10 (148). Inclusion of a dispersion correction to DFT is necessary to describe the dynamics of liquid water (149), the geometries and binding energies of layered solids (150), and stability of metal–organic frameworks (151), among many other examples.

Additive dispersion corrections typically employ a physical model for dispersion interactions with empirical parameters optimized to cut of the correction at interatomic distances where approximate DFT is reliable. DFT-D3 is an interatomic potential which uses tabulated values of atomic polarizabilities to describe two-body and, optionally, three-body Axilrod–Teller (152) dispersion interactions. As MACE-MP-0b3 is trained to PBE energies, forces, and stresses, it inherits PBE’s lack of long-range dispersion interactions. An optional, additive DFT-D3 dispersion correction can be applied to MACE-MP-0b3. The PyTorch implementation of DFT-D3 used in this work is described in Ref. (102). The same parameters used in PBE-D3(BJ), i.e., DFT-D3 with a Becke-Johnson damping function (153), are used in the D3 correction to MACE-MP-0b3.

## Author contributions

Model training: YC, PB, IB, CL; Data/Model analysis: PB, YC, JR, NB, RE, MCK, ES, IB; MACE code: IB, YC, SWN, DPK, PB, WCW, MA, SV, ES, CL; Application examples: WJB (CsPbI , appendix A.5); LLS (catalysis: $\mathrm { { I n } _ { 2 } O _ { 3 } , }$ section 2.2 and appendix A.24.4); IB (a-C quenches, appendix A.3.1); ZEM (a-C graphitisation, appendix A.3.2); NK (Si interstitials, appendix A.1); EVU, XRA, NON (aqueous interfaces, section 2.1 and appendix A.19); YC (molten salts, appendix A.20); CSc, VK, FDP, XRA (water and ice, section 2.1 and appendix A.16); SPN and AGS $\mathrm { ( L i N i O _ { 2 } , }$ appendix A.12); SWN (lithiated graphite, appendix A.11); AME (zeolites appendix A.10); JJ (transition metal dichalcogenides, appendix A.26); JHM (ethanol/water, appendix A.17, trialanine, appendix A.30); GL, LAMR (a-Si appendix A.2); DK (carborane, appendix A.25, ammonia-borane, appendix A.23); VC (S polymerisation, appendix A.9); JR, JaG, JoG and AAN (phonons, appendix B.1); JR, REAG (materials discovery: formation energy, appendix A.29.1); KSJ (materials discovery: stoichiometric substitutions, appendix A.29.2); ADK (materials discovery: highly coordinated structures, appendix A.29.3); ASR, YC and AME (MOFs, section 2.3 and appendix A.28); MV (solvent mixtures, appendix A.18); DPK, ES, SMB (hydrogen combustion, appendix A.8); NKa, CSu (HOIPs, appendix A.6); FF, JT (protein dynamics and stability appendix A.7); PG, YW, TDS, JRK and CO (point and extended defects in BCC metals, appendix A.13); BXS, FB (molecule-surface interactions, appendix A.31) ;WCW (HEA, appendix A.32); EF, SD (catalysis: linear scaling relationships, section 2.2 and appendix A.24.2); HJ, HHH (catalysis: CO oxidation on Cu, section 2.2 and appendix A.24.3); SH, SD (catalysis: Pourbaix diagrams, section 2.2 and appendix A.24.1); MCK (benchmarks: bulk and shear moduli, appendix B.2); FDP (benchmarks: cohesive energies and lattice constants of solids, appendix B.3, atomization energies appendix B.4, and reaction barrier heights, appendix B.5); TKS $( \mathrm { A l _ { 2 } O _ { 3 } } ,$ appendix A.14, diatomics, appendix B.6); JPD (Arsenic random structure search, appendix A.15); IBM (high-pressure hy drogen, appendix A.22); IBM, CvdO (electrode-electrolyte interface / battery system, appendix A.27); JK, VS and KH $( \mathrm { C e O _ { 2 } } ,$ appendix A.4); FZ (ionic liquids, appendix A.21); Fine-tuning: IB, NB, TW Uncertainty quantification: FBi, MC, SC, CHH, CO and YW (appendix D); Supervision of research: AB, ACF, AM, ASR, CH, CO, CPG, CSu, GC, HHH, JaG, JK, JTM, KAP, KH, KR, MA, MC, SD, SMB, TV, VLD, WH; Drafted manuscript: IB, NB, YC, GC, SD, HHH, MCK, JR, ASR, CSc, JTM; Edited manuscript: IB, NB, YC, GC, VLD, JaG, REAG, JR, MCK, KAP, ASR, LLS, JTM, AM, CO, AME, WCW, JLAG; Supervised manuscript writing: NB, GC, VLD, VK, JTM, CSc.

## Acknowledgments

Model training made use of resources of the National Energy Research Scientific Computing Center, a DOE Ofice of Science User Facility supported by the Ofice of Science of the U.S. Department of Energy under contract no. DE-AC02-05CH11231 using awards BES-ERCAP0023528 and BES-ERCAP0022838. Part of this work was performed using the Cambridge Service for Data-Driven Discovery (CSD3), part of which is operated by the University of Cambridge Research Computing on behalf of the STFC DiRAC HPC Facility (www.dirac.ac.uk). The DiRAC component of CSD3 was funded by BEIS capital funding via STFC capital grants ST/P002307/1 and ST/R002452/1 and STFC operations grant ST/R00689X/1. DiRAC is part of the National e-Infrastructure. The work of YC, JR, ADK, MCK, MA and KAP was supported by the US Department of Energy, Ofice of Science, Ofice of Basic Energy Sciences, Materials Sciences and Engineering Division, under contract no. DE-AC02-05-CH11231 (Materials Project program KC23MP). We could not have done this work without the DFT relaxation trajectories freely provided by the Materials Project and carefully curated into the MPtrj training set by Bowen Deng (95). JR acknowledges support from the German Academic Scholarship Foundation (Studienstiftung). YC acknowledges financial support from UC Berkeley and Taiwan-UC Berkeley Fellowship from the Ministry of Education in Taiwan. MCK acknowledges support by the National Science Foundation Graduate Research Fellowship Program under Grant No. DGE-2146752. Any opinions, findings, and conclusions or recommendations expressed in this work are those of the author(s) and do not necessarily reflect the views of the National Science Foundation. NB was supported by fundamental-research base-program funding from the U.S. Naval Research Laboratory. ASR acknowledges support via a Miller Research Fellowship from the Miller Institute for Basic Research in Science, University of California, Berkeley. LLS acknowledges support from the EPSRC Syntech CDT with grant reference EP/S024220/1. AM and XRA acknowledge support from the European Union under the “n-AQUA" European Research Council project (Grant no. 101071937). SWN, AB, TV acknowledge support from the European Union’s Horizon 2020 research and innovation program under the Marie Skłodowska-Curie Actions (Grant Agreement 945357) as part of the DESTINY PhD program. GC, CPG, TV, AB and SWN acknowledge support from the European Union’s Horizon 2020 research and innovation program under Grant Agreement 957189 (BIG-MAP). VK acknowledges support from the Ernest Oppenheimer Early Career Fellowship and the Sydney Harvey Junior Research Fellowship, Churchill College, University of Cambridge. V.K. acknowledges computational support from the Swiss National Supercomputing Centre under project s1209. ZEM acknowledges support from the EPSRC Centre for Doctoral Training in Theory and Modeling in Chemical Sciences (TMCS), under grant EP/L015722/1. VLD acknowledges support from UK Research and Innovation [grant number EP/X016188/1] and the John Fell OUP Research Fund. CH and FZ acknowledge support by the Deutsche Forschungsgemeinschaft (DFG, German Research Foundation) in the framework of the priority program SPP 2363, “Utilization and Development of Machine Learning for Molecular Applications - Molecular Machine Learning” Project No. 497249646 as well as further funding though the DFG under Germany’s Excellence Strategy - EXC 2075 - 390740016 and the Stuttgart Center for Simulation Science (SimTech). AME’s work used the DiRAC Extreme Scaling service (Tursa) at the University of Edinburgh, which is part of the STFC DiRAC HPC Facility (www.dirac.ac.uk) and scarf cluster (www.scarf.rl.ac.uk/) maintained by Scientific Computing Department STFC. AME’s access to DiRAC resources was granted through a Director’s Discretionary Time allocation in 2023/24, under the auspices of the UKRI-funded DiRAC Federation Project. AME’s work was also supported by Ada Lovelace centre at STFC (https://adalovelacecentre.ac.uk/), Physical Sciences Databases Infrastructure (https://psdi.ac.uk) and EPSRC under grants EP/W026775/1 and EP/V028537/1. IB, RE and NK were supported by the Harding Distinguished Postgraduate Scholarship. HJ gratefully acknowledges support from the Alexander von-Humboldt (AvH) Foundation. HHH, JTM and KR acknowledge support from the German Research Foundation (DFG) through DFG CoE e-conversion EXC 2089/1. FB acknowledges the Alexander von Humboldt Foundation for a Feodor Lynen Research Fellowship and the Isaac Newton Trust for an Early Career Fellowship. BXS acknowledges support from the EPSRC Doctoral Training Partnership (EP/T517847/1). IB, DPK, XRA, WJB, FDP, RE, VK, DK, GL, NON, LLS, CSc, TKS, CvdO, EVU, WCW acknowledge access to CSD3 GPU resources through a University of Cambridge EPSRC Core Equipment Award (EP/X034712/1). We acknowledge project/application support by the Max Planck Computing and Data Facility. KH, JK and VS acknowledge the Swedish Research Council (Vetenskapsrådet, project number 2021- 06757) and the National Strategic e-Science program eSSENCE for funding, as well as the Swedish Nationa Infrastructure for Computing (SNIC/NAISS) for providing computer resources used in this project. SW, AB and TV acknowledge the Pioneer Center for Accelerating P2X Materials discovery (CAPeX), DNRF Grant number P3. YW acknowledges support from the Shanghai Jiao Tong University. WCW acknowledges sup port from the EPSRC (Grant EP/V062654/1). CO and CHH acknowledges support from NSERC (Discovery Grant GR019381) and NFRF (Exploration Grant GR022937). JaG, JoG and AN would like to acknowledge the Gauss Centre for Supercomputing e.V. (https://www.gauss-centre.eu) for funding workflow-related developments by providing generous computing time on the GCS Supercomputer SuperMUC-NG at Leibniz Supercomputing Centre (www.lrz.de) (Project pn73da). JaG was supported by ERC Grant MultiBonds (grant agreement Nº 101161771; Funded by the European Union. Views and opinions expressed are however those of the author(s) only and do not necessarily reflect those of the European Union or the European Research Council Executive Agency. Neither the European Union nor the granting authority can be held responsible for them.) SH and JJ acknowledge funding from EPSRC (EP/T001038/1, EP/S022953/1 ). ADK acknowledges the Savio computational cluster resource provided by the Berkeley Research Computing program at the University of California, Berkeley (supported by the UC Berkeley Chancellor, Vice Chancellor for Research, and Chief Information Oficer). ACF acknowledges funding from EU Graphene Flagship, ERC grants Hetero2D, GIPT, EU grants Graph-X, CHARM, EPSRC grants EP/K01711X/1, EP/K017144/1, EP/N010345/1, EP/L016087/1, EP/V000055/1, EP/X015742/1. WB, CSu, and CG thank the US AFRL for partial funding of this project through grant FA8655-21-1-7010. JPD, JRK and GC acknowledge funding from the NOMAD Centre of Excellence (European Commission grant agreement ID 951786). PG and TDS acknowledge the support from the Cross-Disciplinary Program on Numerical Simulation of CEA, the French Alternative Energies and Atomic Energy Commission. PG and TDS used access to the HPC resources of IDRIS under the allocation A0120913455 attributed by GENCI. SC and MC acknowledge the support by the Swiss National Science Foundation (Project 200020\_214879). FB and MC acknowledge support from

NCCR–MARVEL, funded by the Swiss National Science Foundation (grant no. 182892). MC acknowledges funding from the European Research Council (ERC) under the European Union’s Horizon 2020 research and innovation programme (grant no. 101001890–FIAMMA). We acknowledge the Jean Zay cluster of access to compute as part of the Grand Challenge: GC010815458 (Grand Challenge Jean Zay H100). GC is grateful to Ágnes Borszéki for help with graphics.

## References

1. W. Kohn and L. J. Sham, “Self-consistent equations including exchange and correlation efects,” Phys. Rev., vol. 140, pp. A1133–A1138, Nov 1965.

2. P. Giannozzi, O. Baseggio, P. Bonfà, D. Brunato, R. Car, I. Carnimeo, C. Cavazzoni, S. de Gironcoli, P. Delugas, F. Ferrari Rufino, A. Ferretti, N. Marzari, I. Timrov, A. Urru, and S. Baroni, “Quantum ESPRESSO toward the exascale,” The Journal of Chemical Physics, vol. 152, p. 154105, 04 2020.

3. T. D. Kühne, M. Iannuzzi, M. Del Ben, V. V. Rybkin, P. Seewald, F. Stein, T. Laino, R. Z. Khaliullin, O. Schütt, F. Schifmann, et al., “Cp2k: An electronic structure and molecular dynamics software package-quickstep: Eficient and accurate electronic structure calculations,” The Journal of Chemical Physics, vol. 152, no. 19, 2020.

4. G. Kresse and J. Hafner, “Ab initio molecular dynamics for liquid metals,” Phys. Rev. B, vol. 47, p. 558, 1993.

5. P. J. Hasnip, K. Refson, M. I. J. Probert, J. R. Yates, S. J. Clark, and C. J. Pickard, “Density functional theory in the solid state,” Phil. Trans. R. Soc. A., vol. 372, p. 20130270, 2014.

6. A. Jain, Y. Shin, and K. A. Persson, “Computational predictions of energy materials using density functional theory,” Nat Rev Mater, vol. 1, p. 714, 2016.

7. J. Neugebauer and T. Hickel, “Density functional theory in materials science,” WIREs Comput Mol Sci, vol. 3, pp. 438–448, 2013.

8. M. Finnis, Interatomic forces in condensed matter, vol. 1. Oxford Series on Materials Mod, 2003.

9. J. Behler and M. Parrinello, “Generalized neural-network representation of high-dimensional potentialenergy surfaces,” Phys. Rev. Lett., vol. 98, p. 146401, Apr 2007.

10. A. P. Bartók, M. C. Payne, R. Kondor, and G. Csányi, “Gaussian approximation potentials: The accuracy of quantum mechanics, without the electrons,” Phys. Rev. Lett., vol. 104, p. 136403, Apr 2010.

11. A. Thompson, L. Swiler, C. Trott, S. Foiles, and G. Tucker, “Spectral neighbor analysis method for automated generation of quantum-accurate interatomic potentials,” Journal of Computational Physics, vol. 285, pp. 316–330, 2015.

12. K. T. Schütt, H. E. Sauceda, P.-J. Kindermans, A. Tkatchenko, and K.-R. Müller, “SchNet – A deep learning architecture for molecules and materials,” The Journal of Chemical Physics, vol. 148, p. 241722, 03 2018.

13. V. L. Deringer, M. A. Caro, and G. Csányi, “Machine Learning Interatomic Potentials as Emerging Tools for Materials Science,” Advanced Materials, vol. 31, no. 46, p. 1902765, 2019.

14. R. Drautz, “Atomic cluster expansion for accurate and transferable interatomic potentials,” Phys. Rev. B, vol. 99, p. 014104, Jan 2019.

15. O. A. von Lilienfeld and K. Burke, “Retrospective on a decade of machine learning for chemical discovery,” Nature Communications, vol. 11, no. 1, p. 4895, 2020.

16. S. Batzner, A. Musaelian, L. Sun, M. Geiger, J. P. Mailoa, M. Kornbluth, N. Molinari, T. E. Smidt, and B. Kozinsky, “E (3)-equivariant graph neural networks for data-eficient and accurate interatomic potentials,” Nature communications, vol. 13, no. 1, p. 2453, 2022.

17. T. W. Ko and S. P. Ong, “Recent advances and outstanding challenges for machine learning interatomic potentials,” Nature Computational Science, pp. 1–3, 2023.

18. V. L. Deringer, A. P. Bartók, N. Bernstein, D. M. Wilkins, M. Ceriotti, and G. Csányi, “Gaussian process regression for materials and molecules,” Chemical Reviews, vol. 121, no. 16, pp. 10073–10141, 2021. PMID: 34398616.

19. I. Batatia, D. P. Kovacs, G. Simm, C. Ortner, and G. Csányi, “Mace: Higher order equivariant message passing neural networks for fast and accurate force fields,” Advances in Neural Information Processing Systems, vol. 35, pp. 11423–11436, 2022.

20. G. Dusson, M. Bachmayr, G. Csányi, R. Drautz, S. Etter, C. van der Oord, and C. Ortner, “Atomic cluster expansion: Completeness, eficiency and stability,” Journal of Computational Physics, vol. 454, p. 110946, 2022.

21. Y. Lysogorskiy, C. v. d. Oord, A. Bochkarev, S. Menon, M. Rinaldi, T. Hammerschmidt, M. Mrovec, A. Thompson, G. Csányi, C. Ortner, et al., “Performant implementation of the atomic cluster expansion (pace) and application to copper and silicon,” npj computational materials, vol. 7, no. 1, p. 97, 2021.

22. W. C. Witt, C. van der Oord, E. Gelžinyt˙e, T. Järvinen, A. Ross, J. P. Darby, C. H. Ho, W. J. Baldwin, M. Sachs, J. Kermode, et al., “Acepotentials. jl: A julia implementation of the atomic cluster expansion,” The Journal of Chemical Physics, vol. 159, no. 16, 2023.

23. I. Batatia, S. Batzner, D. P. Kovács, A. Musaelian, G. N. C. Simm, R. Drautz, C. Ortner, B. Kozinsky, and G. Csányi, “The design space of E(3)-equivariant atom-centred interatomic potentials,” Nature Machine Intelligence, vol. 7, pp. 56–67, Jan. 2025.

24. J. P. Darby, D. P. Kovács, I. Batatia, M. A. Caro, G. L. W. Hart, C. Ortner, and G. Csányi, “Tensorreduced atomic density representations,” Phys. Rev. Lett., vol. 131, p. 028001, Jul 2023.

25. V. Delle Rose, A. Kozachinskiy, C. Rojas, M. Petrache, and P. Barceló, “Three Iterations of (d - 1)- WL Test Distinguish Non Isometric Clouds of d-dimensional Points,” Advances in Neural Information Processing Systems, vol. 36, pp. 9556–9573, Dec. 2023.

26. L. B. Skinner, C. Huang, D. Schlesinger, L. G. M. Pettersson, A. Nilsson, and C. J. Benmore, “Benchmark oxygen-oxygen pair-distribution function of ambient water from x-ray difraction measurements with a wide Q-range,” J. Chem. Phys., vol. 138, p. 074506, 02 2013.

27. J. E. Bertie and Z. Lan, “Infrared intensities of liquids xx: The intensity of the OH stretching band of liquid water revisited, and the best current values of the optical constants of H O(l) at 25<sup>◦</sup>c between 15,000 and 1 cm<sup>−1</sup>,” Appl. Spectrosc., vol. 50, no. 8, pp. 1047–1057, 1996.

28. D. R. Moberg, S. C. Straight, C. Knight, and F. Paesani, “Molecular Origin of the Vibrational Structure of Ice Ih,” J. Phys. Chem. Lett., vol. 8, no. 12, pp. 2579–2583, 2017. PMID: 28541703.

29. S. Grimme, J. Antony, S. Ehrlich, and H. Krieg, “A consistent and accurate ab initio parametrization of density functional dispersion correction (dft-d) for the 94 elements h-pu,” The Journal of chemical physics, vol. 132, no. 15, 2010.

30. N. O’Neill, C. Schran, S. J. Cox, and A. Michaelides, “Crumbling crystals: On the dissolution mechanism of nacl in water,” 2022.

31. M. J. Gillan, D. Alfe, and A. Michaelides, “Perspective: How good is dft for water?,” The Journal of chemical physics, vol. 144, no. 13, 2016.

32. D. Marx, M. E. Tuckerman, J. Hutter, and M. Parrinello, “The nature of the hydrated excess proton in water,” Nature, vol. 397, pp. 601–604, feb 1999.

33. M. E. Tuckerman, D. Marx, and M. Parrinello, “The nature and transport mechanism of hydrated hydroxide ions in aqueous solution,” Nature, vol. 417, pp. 925–929, jun 2002.

34. N. Agmon, H. J. Bakker, R. K. Campen, R. H. Henchman, P. Pohl, S. Roke, M. Thämer, and A. Hassanali, “Protons and Hydroxide Ions in Aqueous Systems,” Chem. Rev., vol. 116, pp. 7642–7672, jul 2016.

35. F. Della Pia, A. Zen, D. Alfè, and A. Michaelides, “DMC-ICE13: Ambient and high pressure polymorphs of ice from difusion Monte Carlo and density functional theory,” The Journal of Chemical Physics, vol. 157, p. 134701, 10 2022.

36. G. Algara-Siller, O. Lehtinen, F. C. Wang, R. R. Nair, U. Kaiser, H. A. Wu, A. K. Geim, and I. V. Grigorieva, “Square ice in graphene nanocapillaries,” Nature, vol. 519, pp. 443–445, mar 2015.

37. L. Fumagalli, A. Esfandiar, R. Fabregas, S. Hu, P. Ares, A. Janardanan, Q. Yang, B. Radha, T. Taniguchi, K. Watanabe, G. Gomila, K. S. Novoselov, and A. K. Geim, “Anomalously low dielectric constant of confined water,” Science, vol. 360, pp. 1339–1342, jun 2018.

38. V. Kapil, C. Schran, A. Zen, J. Chen, C. J. Pickard, and A. Michaelides, “The first-principles phase diagram of monolayer nanoconfined water,” Nature, vol. 609, no. 7927, pp. 512–516, 2022.

39. H. A. Hansen, J. Rossmeisl, and J. K. Nørskov, “Surface pourbaix diagrams and oxygen reduction activity of Pt, Ag and Ni(111) surfaces studied by DFT,” Phys. Chem. Chem. Phys., vol. 10, pp. 3722– 3730, July 2008.

40. S. Vijay, G. Kastlunger, K. Chan, and J. K. Nørskov, “Limits to scaling relations between adsorption energies?,” The Journal of Chemical Physics, vol. 156, June 2022.

41. L. L. Schaaf, E. Fako, S. De, A. Schäfer, and G. Csányi, “Accurate energy barriers for catalytic reaction pathways: an automatic training protocol for machine learning force fields,” npj Computational Materials, vol. 9, no. 1, p. 180, 2023.

42. L. McInnes, J. Healy, and J. Melville, “Umap: Uniform manifold approximation and projection for dimension reduction,” arXiv preprint arXiv:1802.03426, 2018.

43. R. Elijošius, “MACE-MP UMAP analysis,” github.com, 2023. 10.5281/zenodo.10426282 - https://github.com/RokasEl/mace-mp-umap.

44. J. K. Nørskov, T. Bligaard, J. Rossmeisl, and C. H. Christensen, “Towards the computational design of solid catalysts,” Nature Chem, vol. 1, pp. 37–46, 2009.

45. A. J. Medford, A. Vojvodic, J. S. Hummelshøj, J. Voss, F. Abild-pedersen, F. Studt, T. Bligaard, A. Nilsson, and J. K. Nørskov, “From the sabatier principle to a predictive theory of transition-metal heterogeneous catalysis,” Journal of Catalysis, vol. 328, pp. 36–42, 2015.

46. A. Bruix, J. T. Margraf, M. Andersen, and K. Reuter, “First-principles-based multiscale modelling of heterogeneous catalysis,” Nat Catal, vol. 2, pp. 659–670, 2019.

47. X. Qin, T. Vegge, and H. A. Hansen, “Cation-coordinated inner-sphere co<sub>2</sub>electroreduction at au–water interfaces,” J. Am. Chem. Soc., vol. 145, pp. 1897–1905, 2023.

48. I. C. Man, H. Su, F. Calle-vallejo, H. A. Hansen, J. I. Martínez, N. G. Inoglu, J. Kitchin, T. F. Jaramillo, J. K. Nørskov, and J. Rossmeisl, “Universality in oxygen evolution electrocatalysis on oxide surfaces,” ChemCatChem, vol. 3, pp. 1159–1165, 2011.

49. A. Auer, M. Andersen, E.-M. Wernig, N. G. Hörmann, N. Buller, K. Reuter, and J. Kunze-liebhäuser, “Self-activation of copper electrodes during co electro-oxidation in alkaline electrolyte,” Nat Catal, vol. 3, pp. 797–803, 2020.

50. Q. Wang, J. Pan, J. Guo, H. A. Hansen, H. Xie, L. Jiang, L. Hua, H. Li, Y. Guan, P. Wang, W. Gao, L. Liu, H. Cao, Z. Xiong, T. Vegge, and P. Chen, “Ternary ruthenium complex hydrides for ammonia synthesis via the associative mechanism,” Nat Catal, vol. 4, pp. 959–967, 2021.

51. J. K. Nørskov, F. Studt, F. Abild-Pedersen, and T. Bligaard, Fundamental Concepts in Heterogeneous Catalysis. John Wiley & Sons, Inc., 2014.

52. J. T. Margraf, H. Jung, C. Scheurer, and K. Reuter, “Exploring catalytic reaction networks with machine learning,” Nat Catal, vol. 6, pp. 112–121, 2023.

53. X. Yang, A. Bhowmik, T. Vegge, and H. A. Hansen, “Neural network potentials for accelerated metadynamics of oxygen reduction kinetics at au–water interfaces,” Chem. Sci., vol. 14, pp. 3913–3922, 2023.

54. K. Tran and Z. W. Ulissi, “Active learning across intermetallics to guide discovery of electrocatalysts for co2 reduction and h2 evolution,” Nat Catal, vol. 1, pp. 696–703, 2018.

55. L. Foppa, C. Sutton, L. M. Ghiringhelli, S. De, P. Löser, S. A. Schunk, A. Schäfer, and M. Scheffler, “Learning design rules for selective oxidation catalysts from high-throughput experimentation and artificial intelligence,” ACS Catalysis, vol. 12, no. 4, pp. 2223–2232, 2022.

56. M. Khatamirad, E. Fako, C. Boscagli, M. Müller, F. Ebert, R. Naumann d’Alnoncourt, A. Schaefer, S. A. Schunk, I. Jevtovikj, F. Rosowski, and S. De, “A data-driven high-throughput workflow applied to promoted in-oxide catalysts for co2 hydrogenation to methanol,” Catalysis Science & Technology, vol. 13, no. 9, p. 2656–2661, 2023.

57. S. Stocker, H. Jung, G. Csányi, C. F. Goldsmith, K. Reuter, and J. T. Margraf, “Estimating free energy barriers for heterogeneous catalytic reactions with machine learning potentials and umbrella integration,” J. Chem. Theory Comput., vol. 19, pp. 6796–6804, 2023.

58. R. Tran, J. Lan, M. Shuaibi, B. M. Wood, S. Goyal, A. Das, J. Heras-domingo, A. Kolluru, A. Rizvi, N. Shoghi, A. Sriram, F. Therrien, J. Abed, O. Voznyy, E. H. Sargent, Z. Ulissi, and C. L. Zitnick, “The open catalyst 2022 (oc22) dataset and challenges for oxide electrocatalysts,” ACS Catal., vol. 13, pp. 3066–3084, 2023.

59. M. Pourbaix, ATLAS of Electrochemical Equilibria in Aqueous Solutions. Pergamon Press, Oxford, 1966.

60. M. Pourbaix, Lectures on Electrochemical Corrosion. Springer Science and Business Media, 1973.

61. J. K. Nørskov, J. Rossmeisl, A. Logadottir, L. Lindqvist, J. R. Kitchin, T. Bligaard, and H. Jónsson, “Origin of the overpotential for oxygen reduction at a fuel-cell cathode,” J. Phys. Chem. B, vol. 108, pp. 17886–17892, Nov. 2004.

62. K. A. Persson, B. Waldwick, P. Lazic, and G. Ceder, “Prediction of solid-aqueous equilibria: Scheme to combine first-principles calculations of solids with experimental aqueous states,” Phys. Rev. B Condens. Matter Mater. Phys., vol. 85, June 2012.

63. A. K. Singh, L. Zhou, A. Shinde, S. K. Suram, J. H. Montoya, D. Winston, J. M. Gregoire, and K. A. Persson, “Electrochemical stability of metastable materials,” Chem. Mater., vol. 29, pp. 10159–10167, Dec. 2017.

64. F. Abild-Pedersen, J. Greeley, F. Studt, J. Rossmeisl, T. R. Munter, P. G. Moses, E. Skúlason, T. Bligaard, and J. K. Nørskov, “Scaling properties of adsorption energies for hydrogen-containing molecules on transition-metal surfaces,” Physical Review Letters, vol. 99, July 2007.

65. J. Pérez-Ramírez and N. López, “Strategies to break linear scaling relationships,” Nature Catalysis, vol. 2, p. 971–976, Oct. 2019.

66. R. García-Muelas and N. López, “Statistical learning goes beyond the d-band model providing the thermochemistry of adsorbates on transition metals,” Nat. Commun., vol. 10, p. 4687, Oct. 2019.

67. A. Tiwari, H. H. Heenen, A. S. Bjørnlund, D. Hochfilzer, K. Chan, and S. Horch, “Electrochemical oxidation of co on cu single crystals under alkaline conditions,” ACS Energy Letters, vol. 5, no. 11, pp. 3437–3442, 2020.

68. S. Dang, B. Qin, Y. Yang, H. Wang, J. Cai, Y. Han, S. Li, P. Gao, and Y. Sun, “Rationally designed indium oxide catalysts for $\mathrm { C O _ { 2 } }$ hydrogenation to methanol with high activity and selectivity,” Science advances, vol. 6, no. 25, p. eaaz2060, 2020.

69. A. S. Rosen, S. M. Iyer, D. Ray, Z. Yao, A. Aspuru-Guzik, L. Gagliardi, J. M. Notestein, and R. Q. Snurr, “Machine learning the quantum-chemical properties of metal–organic frameworks for accelerated materials discovery,” Matter, vol. 4, no. 5, pp. 1578–1597, 2021.

70. A. S. Rosen, V. Fung, P. Huck, C. T. O’Donnell, M. K. Horton, D. G. Truhlar, K. A. Persson, J. M. Notestein, and R. Q. Snurr, “High-throughput predictions of metal–organic framework electronic properties: theoretical challenges, graph neural networks, and data exploration,” npj Computational Materials, vol. 8, no. 1, p. 112, 2022.

71. J. Zeng, D. Zhang, D. Lu, P. Mo, Z. Li, Y. Chen, M. Rynik, L. Huang, Z. Li, S. Shi, Y. Wang, H. Ye, P. Tuo, J. Yang, Y. Ding, Y. Li, D. Tisi, Q. Zeng, H. Bao, Y. Xia, J. Huang, K. Muraoka, Y. Wang, J. Chang, F. Yuan, S. L. Bore, C. Cai, Y. Lin, B. Wang, J. Xu, J.-X. Zhu, C. Luo, Y. Zhang, R. E. A. Goodall, W. Liang, A. K. Singh, S. Yao, J. Zhang, R. Wentzcovitch, J. Han, J. Liu, W. Jia, D. M. York, W. E, R. Car, L. Zhang, and H. Wang, “DeePMD-kit v2: A software package for deep potential models,” The Journal of Chemical Physics, vol. 159, p. 054801, 08 2023.

72. A. K. Rappé, C. J. Casewit, K. Colwell, W. A. Goddard III, and W. M. Skif, “Uf, a full periodic table force field for molecular mechanics and molecular dynamics simulations,” Journal of the American chemical society, vol. 114, no. 25, pp. 10024–10035, 1992.

73. T. A. Manz and N. G. Limas, “Introducing ddec6 atomic population analysis: part 1. charge partitioning theory and methodology,” RSC advances, vol. 6, no. 53, pp. 47771–47801, 2016.

74. J. J. Potof and J. I. Siepmann, “Vapor–liquid equilibria of mixtures containing alkanes, carbon dioxide, and nitrogen,” AIChE journal, vol. 47, no. 7, pp. 1676–1682, 2001.

75. O. M. Yaghi, M. J. Kalmutzki, and C. S. Diercks, Introduction to reticular chemistry: metal-organic frameworks and covalent organic frameworks. John Wiley & Sons, 2019.

76. D. Britt, H. Furukawa, B. Wang, T. G. Glover, and O. M. Yaghi, “Highly eficient separation of carbon dioxide by a metal-organic framework replete with open metal sites,” Proceedings of the National Academy of Sciences, vol. 106, no. 49, pp. 20637–20640, 2009.

77. W. L. Queen, M. R. Hudson, E. D. Bloch, J. A. Mason, M. I. Gonzalez, J. S. Lee, D. Gygi, J. D. Howe, K. Lee, T. A. Darwish, et al., “Comprehensive study of carbon dioxide adsorption in the metal– organic frameworks M 2 (dobdc)(M= Mg, Mn, Fe, Co, Ni, Cu, Zn),” Chemical Science, vol. 5, no. 12, pp. 4569–4581, 2014.

78. J. H. Choe, H. Kim, and C. S. Hong, “Mof-74 type variants for co 2 capture,” Materials Chemistry Frontiers, vol. 5, no. 14, pp. 5172–5185, 2021.

79. Ü. Kökçam-Demir, A. Goldman, L. Esrafili, M. Gharib, A. Morsali, O. Weingart, and C. Janiak, “Coordinatively unsaturated metal sites (open metal sites) in metal–organic frameworks: design and applications,” Chemical Society Reviews, vol. 49, no. 9, pp. 2751–2798, 2020.

80. B. Zheng, F. L. Oliveira, R. Neumann Barros Ferreira, M. Steiner, H. Hamann, G. X. Gu, and B. Luan, “Quantum informed machine-learning potentials for molecular dynamics simulations of $\mathrm { C O _ { 2 } } \mathrm { { \dot { s } } }$ chemisorption and difusion in Mg-MOF-74,” ACS nano, vol. 17, no. 6, pp. 5579–5587, 2023.

81. L. Valenzano, B. Civalleri, S. Chavan, G. T. Palomino, C. O. Areán, and S. Bordiga, “Computational and experimental studies on the adsorption of CO, N , and $\mathrm { C O _ { 2 } }$ on Mg-MOF-74,” The Journal of Physical Chemistry C, vol. 114, no. 25, pp. 11185–11191, 2010.

82. M. Witman, S. Ling, S. Anderson, L. Tong, K. C. Stylianou, B. Slater, B. Smit, and M. Haranczyk, “In silico design and screening of hypothetical mof-74 analogs and their experimental synthesis,” Chemical science, vol. 7, no. 9, pp. 6263–6272, 2016.

83. T. D. Bennett and S. Horike, “Liquid, glass and amorphous solid states of coordination polymers and metal–organic frameworks,” Nature Reviews Materials, vol. 3, no. 11, pp. 431–440, 2018.

84. N. Castel and F.-X. Coudert, “Atomistic Models of Amorphous Metal–Organic Frameworks,” The Journal of Physical Chemistry C, vol. 126, no. 16, pp. 6905–6914, 2022.

85. J. D. Evans, V. Bon, I. Senkovska, H.-C. Lee, and S. Kaskel, “Four-dimensional metal-organic frameworks,” Nature Communications, vol. 11, no. 1, p. 2690, 2020.

86. M. K. Taylor, T. Runcevski, J. Oktawiec, J. E. Bachman, R. L. Siegelman, H. Jiang, J. A. Mason, J. D. Tarver, and J. R. Long, “Near-perfect CO<sub>2</sub>/CH<sub>4</sub> selectivity achieved through reversible guest templating in the flexible metal–organic framework co (bdp),” Journal of the American Chemical Society, vol. 140, no. 32, pp. 10324–10331, 2018.

87. V. Van Speybroeck, S. Vandenhaute, A. E. Hofman, and S. M. Rogge, “Towards modeling spatiotemporal processes in metal–organic frameworks,” Trends Chem., vol. 3, pp. 605–619, 2021.

88. J. Řezáč, K. E. Riley, and P. Hobza, “S66: A well-balanced database of benchmark interaction energies relevant to biomolecular structures,” Journal of Chemical Theory and Computation, vol. 7, no. 8, pp. 2427–2438, 2011. PMID: 21836824.

89. A. M. Reilly and A. Tkatchenko, “Understanding the role of vibrations, exact exchange, and many-body van der Waals interactions in the cohesive properties of molecular crystals,” The Journal of Chemical Physics, vol. 139, p. 024705, 07 2013.

90. T. W. Keal and D. J. Tozer, “Semiempirical hybrid functional with improved performance in an extensive chemical assessment,” The Journal of Chemical Physics, vol. 123, p. 121103, 09 2005.

91. M. McCloskey and N. J. Cohen, “Catastrophic interference in connectionist networks: The sequential learning problem,” Psychology of Learning and Motivation, vol. 24, pp. 109–165, 1989.

92. C. Chen, W. Ye, Y. Zuo, C. Zheng, and S. P. Ong, “Graph networks as a universal machine learning framework for molecules and crystals,” Chemistry of Materials, vol. 31, no. 9, pp. 3564–3572, 2019.

93. A. Jain, S. P. Ong, G. Hautier, W. Chen, W. D. Richards, S. Dacek, S. Cholia, D. Gunter, D. Skinner, G. Ceder, et al., “Commentary: The materials project: A materials genome approach to accelerating materials innovation,” APL materials, vol. 1, no. 1, 2013.

94. C. Chen and S. P. Ong, “A universal graph deep learning interatomic potential for the periodic table,” Nat Comput Sci, vol. 2, no. 11, pp. 718–728, 2022. Number: 11 Publisher: Nature Publishing Group.

95. B. Deng, P. Zhong, K. Jun, J. Riebesell, K. Han, C. J. Bartel, and G. Ceder, “CHGNet as a pretrained universal neural network potential for charge-informed atomistic modeling,” Nature Machine Intelligence, vol. 5, no. 9, pp. 1031–1041, 2023.

96. K. Choudhary, B. DeCost, L. Major, K. Butler, J. Thiyagalingam, and F. Tavazza, “Unified graph neural network force-field for the periodic table: solid state applications,” Digital Discovery, vol. 2, no. 2, pp. 346–355, 2023.

97. K. Choudhary, K. F. Garrity, A. C. E. Reid, B. DeCost, A. J. Biacchi, A. R. Hight Walker, Z. Trautt, J. Hattrick-Simpers, A. G. Kusne, A. Centrone, A. Davydov, J. Jiang, R. Pachter, G. Cheon, E. Reed, A. Agrawal, X. Qian, V. Sharma, H. Zhuang, S. V. Kalinin, B. G. Sumpter, G. Pilania, P. Acar, S. Mandal, K. Haule, D. Vanderbilt, K. Rabe, and F. Tavazza, “The joint automated repository for various integrated simulations (jarvis) for data-driven materials design,” npj Computational Materials, vol. 6, no. 1, p. 173, 2020.

98. J. Klimeš, D. R. Bowler, and A. Michaelides, “Chemical accuracy for the van der waals density functional,” Journal of Physics: Condensed Matter, vol. 22, no. 2, p. 022201, 2010.

99. A. Merchant, S. Batzner, S. S. Schoenholz, M. Aykol, G. Cheon, and E. D. Cubuk, “Scaling deep learning for materials discovery,” Nature, pp. 1–6, 2023. Publisher: Nature Publishing Group.

100. D. Zhang, H. Bi, F.-Z. Dai, W. Jiang, L. Zhang, and H. Wang, “Dpa-1: Pretraining of attention-based deep potential model for molecular simulation,” tbd, 2023.

101. D. Zhang, X. Liu, X. Zhang, C. Zhang, C. Cai, H. Bi, Y. Du, X. Qin, J. Huang, B. Li, Y. Shan, J. Zeng, Y. Zhang, S. Liu, Y. Li, J. Chang, X. Wang, S. Zhou, J. Liu, X. Luo, Z. Wang, W. Jiang, J. Wu, Y. Yang, J. Yang, M. Yang, F.-Q. Gong, L. Zhang, M. Shi, F.-Z. Dai, D. M. York, S. Liu, T. Zhu, Z. Zhong, J. Lv, J. Cheng, W. Jia, M. Chen, G. Ke, W. E, L. Zhang, and H. Wang, “Dpa-2: Towards a universal large atomic model for molecular and material simulation,” tbd, 2023.

102. S. Takamoto, C. Shinagawa, D. Motoki, K. Nakago, W. Li, I. Kurata, T. Watanabe, Y. Yayama, H. Iriguchi, Y. Asano, et al., “Towards universal neural network potential for material discovery applicable to arbitrary combination of 45 elements,” Nature Communications, vol. 13, no. 1, p. 2991, 2022.

103. S. Takamoto, S. Izumi, and J. Li, “Teanet: Universal neural network interatomic potential inspired by iterative electronic relaxations,” Computational Materials Science, vol. 207, p. 111280, 2022.

104. S. Takamoto, D. Okanohara, Q.-J. Li, and J. Li, “Towards universal neural network interatomic potential,” Journal of Materiomics, vol. 9, no. 3, pp. 447–454, 2023.

105. J. S. Smith, O. Isayev, and A. E. Roitberg, “ANI-1: an extensible neural network potential with DFT accuracy at force field computational cost,” Chem. Sci., vol. 8, no. 4, pp. 3192–3203, 2017. Publisher: The Royal Society of Chemistry.

106. J. S. Smith, B. T. Nebgen, R. Zubatyuk, N. Lubbers, C. Devereux, K. Barros, S. Tretiak, O. Isayev, and A. E. Roitberg, “Approaching coupled cluster accuracy with a general-purpose neural network potential through transfer learning,” Nat. Commun., vol. 10, no. 1, p. 2903, 2019.

107. R. Zubatyuk, J. S. Smith, J. Leszczynski, and O. Isayev, “Accurate and transferable multitask prediction of chemical properties with an atoms-in-molecules neural network,” Science Advances, vol. 5, no. 8, p. eaav6490, 2019.

108. D. P. Kovács, J. H. Moore, N. J. Browning, I. Batatia, J. T. Horton, V. Kapil, I.-B. Magdău, D. J. Cole, and G. Csányi, “Mace-of23: Transferable machine learning force fields for organic molecules,” arXiv preprint arXiv:2312.15211, 2023.

109. N. Lopanitsyna, G. Fraux, M. A. Springer, S. De, and M. Ceriotti, “Modeling high-entropy transition metal alloys with alchemical compression,” Physical Review Materials, vol. 7, no. 4, p. 045802, 2023.

110. J. Schmidt, T. F. Cerqueira, A. H. Romero, A. Loew, F. Jäger, H.-C. Wang, S. Botti, and M. A. Marques, “Improving machine-learning models in materials science through large datasets,” Materials Today Physics, vol. 48, p. 101560, 2024.

111. L. Barroso-Luque, M. Shuaibi, X. Fu, B. M. Wood, M. Dzamba, M. Gao, A. Rizvi, C. L. Zitnick, and Z. W. Ulissi, “Open Materials 2024 (OMat24) Inorganic Materials Dataset and Models,”

112. J. Kim, J. Kim, J. Kim, J. Lee, Y. Park, Y. Kang, and S. Han, “Data-eficient multifidelity training for high-fidelity machine learning interatomic potentials,” J. Am. Chem. Soc., vol. 147, no. 1, pp. 1042– 1054, 2024.

113. A. Bochkarev, Y. Lysogorskiy, and R. Drautz, “Graph atomic cluster expansion for semilocal interactions beyond equivariant message passing,” Phys. Rev. X, vol. 14, 2024.

114. M. Neumann, J. Gin, B. Rhodes, S. Bennett, Z. Li, H. Choubisa, A. Hussey, and J. Godwin, “Orb: A fast, scalable neural network potential,” arXiv:2410.22570v1, 2024.

115. B. Rhodes, S. Vandenhaute, V. Šimkus, J. Gin, J. Godwin, T. Duignan, and M. Neumann, “Orb-v3: atomistic simulation at scale,” 2025.

116. H. Yang, C. Hu, Y. Zhou, X. Liu, Y. Shi, J. Li, G. Li, Z. Chen, S. Chen, C. Zeni, M. Horton, R. Pinsler, A. Fowler, D. Zügner, T. Xie, J. Smith, L. Sun, Q. Wang, L. Kong, C. Liu, H. Hao, and Z. Lu, “Mattersim: A deep learning atomistic model across elements, temperatures and pressures,” arXiv:2405.04967v2, 2024.

117. X. Fu, B. M. Wood, L. Barroso-Luque, D. S. Levine, M. Gao, M. Dzamba, and C. L. Zitnick, “Learning smooth and expressive interatomic potentials for physical property prediction,” 2025.

118. J. P. Perdew, K. Burke, and M. Ernzerhof, “Generalized gradient approximation made simple,” Physical review letters, vol. 77, no. 18, p. 3865, 1996.

119. J. W. Furness, A. D. Kaplan, J. Ning, J. P. Perdew, and J. Sun, “Accurate and numerically eficient r<sup>2</sup>SCAN meta-generalized gradient approximation,” J. Phys. Chem. Lett., vol. 11, pp. 8208–8215, 2020.

120. R. Kingsbury, A. S. Gupta, C. J. Bartel, J. M. Munro, S. Dwaraknath, M. Horton, and K. A. Persson, “Performance comparison of r<sup>2</sup>SCAN and SCAN metaGGA density functionals for solid materials via an automated, high-throughput computational workflow,” Phys. Rev. Materials, vol. 6, 2022.

121. T. M. Henderson, J. Paier, and G. E. Scuseria, “Accurate treatment of solids with the HSE screened hybrid,” physica status solidi (b), vol. 248, no. 4, pp. 767–774, 2011.

122. J. Harl, L. Schimka, and G. Kresse, “Assessing the quality of the random phase approximation for lattice constants and atomization energies of solids,” Phys. Rev. B, vol. 81, p. 115126, Mar. 2010.

123. A. D. Kaplan, R. Liu, J. Qi, T. W. Ko, B. Deng, J. Riebesell, G. Ceder, K. A. Persson, and S. P. Ong, “A foundational potential energy surface dataset for materials,” 2025.

124. S. A. Ghasemi, A. Hofstetter, S. Saha, and S. Goedecker, “Interatomic potentials for ionic systems with density functional accuracy based on charge densities obtained by a neural network,” Phys. Rev. B, vol. 92, 2015.

125. A. Grisafi and M. Ceriotti, “Incorporating long-range physics in atomic-scale machine learning,” J. Chem. Phys., vol. 151, p. 12828, 2019.

126. T. W. Ko, J. A. Finkler, S. Goedecker, and J. Behler, “A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer,” Nat Commun, vol. 12, p. 585, 2021.

127. M. Vondrák, K. Reuter, and J. T. Margraf, “q-pac: A python package for machine learned charge equilibration models,” J. Chem. Phys., vol. 159, p. 10037, 2023.

128. I. Novikov, B. Grabowski, F. Körmann, and A. Shapeev, “Magnetic moment tensor potentials for collinear spin-polarized materials reproduce diferent magnetic states of bcc fe,” npj Computational Materials, vol. 8, no. 1, p. 13, 2022.

129. M. Rinaldi, M. Mrovec, A. Bochkarev, Y. Lysogorskiy, and R. Drautz, “Non-collinear magnetic atomic cluster expansion for iron,” 2023.

130. J. Byggmästar, A. Hamedani, K. Nordlund, and F. Djurabekova, “Machine-learning interatomic potential for radiation damage and defects in tungsten,” Phys. Rev. B, vol. 100, p. 144105, Oct 2019.

131. J. L. A. Gardner, K. T. Baker, and V. L. Deringer, “Synthetic pre-training for neural-network interatomic potentials,” Machine Learning: Science and Technology, vol. 5, p. 015003, Jan. 2024.

132. C. Ben Mahmoud, J. L. A. Gardner, and V. L. Deringer, “Data as the next challenge in atomistic machine learning,” Nature Computational Science, vol. 4, pp. 384–387, June 2024

133. A. P. Bartók, M. J. Gillan, F. R. Manby, and G. Csányi, “Machine-learning approach for one- and two-body corrections to density functional theory: Applications to molecular and condensed water,” Phys. Rev. B, vol. 88, p. 054104, Aug 2013.

134. P. O. Dral, A. Owens, A. Dral, and G. Csányi, “Hierarchical machine learning of potential energy surfaces,” The Journal of Chemical Physics, vol. 152, p. 204110, 05 2020.

135. J. W. Furness, A. D. Kaplan, J. Ning, J. P. Perdew, and J. Sun, “Accurate and Numerically Eficient r<sup>2</sup> SCAN Meta-Generalized Gradient Approximation,” The Journal of Physical Chemistry Letters, vol. 11, pp. 8208–8215, Oct. 2020.

136. A. Paszke, S. Gross, F. Massa, A. Lerer, J. Bradbury, G. Chanan, T. Killeen, Z. Lin, N. Gimelshein, L. Antiga, A. Desmaison, A. Köpf, E. Yang, Z. DeVito, M. Raison, A. Tejani, S. Chilamkurthy, B. Steiner, L. Fang, J. Bai, and S. Chintala, “Pytorch: An imperative style, high-performance deep learning library,” in Neural Information Processing Systems, 2019.

137. M. Geiger and T. Smidt, “e3nn: Euclidean neural networks,” 2022.

138. D. P. Kovács, I. Batatia, E. S. Arany, and G. Csányi, “Evaluation of the MACE force field architecture: From medicinal chemistry to materials science,” The Journal of Chemical Physics, vol. 159, p. 044118, 07 2023.

139. J. Ziegler, J. Biersack, and U. Littmark, The Stopping and Range of Ions in Solids. Stopping and ranges of ions in matter, Pergamon, 1985.

140. W. C. Witt, C. van der Oord, E. Gelžinyt˙e, T. Järvinen, A. Ross, J. P. Darby, C. H. Ho, W. J. Baldwin, M. Sachs, J. Kermode, N. Bernstein, G. Csányi, and C. Ortner, “Acepotentials.jl: A julia implementation of the atomic cluster expansion,” The Journal of Chemical Physics, vol. 159, p. 164101, 10 2023.

141. T. N. Kipf and M. Welling, “Semi-supervised classification with graph convolutional networks,” in International Conference on Learning Representations, 2017.

142. S. J. Reddi, S. Kale, and S. Kumar, “On the convergence of adam and beyond,” arXiv preprint arXiv:1904.09237, 2019.

143. D. P. Kingma and J. Ba, “Adam: A method for stochastic optimization,” arXiv preprint arXiv:1412.6980, 2014.

144. “Materials project calculation details.” https://docs.materialsproject.org/methodology/ materials-methodology/calculation-details. Accessed: 2023-12-18.

145. “Materials project.” https://docs.materialsproject.org/methodology/materials-methodology/ calculation-details/gga+u-calculations/hubbard-u-values. Accessed: 2023-12-12.

146. A. Jain, G. Hautier, S. P. Ong, C. J. Moore, C. C. Fischer, K. A. Persson, and G. Ceder, “Formation enthalpies by mixing GGA and GGA + U calculations,” Phys. Rev. B, vol. 84, p. 045115, July 2011.

147. M. K. Horton, J. H. Montoya, M. Liu, and K. A. Persson, “High-throughput prediction of the groundstate collinear magnetic order of inorganic materials using Density Functional Theory,” npj Comput Mater, vol. 5, pp. 1–11, June 2019.

148. R. Sabatini, T. Gorni, and S. de Gironcoli, “Nonlocal van der waals density functional made simple and eficient,” Phys. Rev. B, vol. 87, p. 041108, Jan 2013.

149. I.-C. Lin, A. P. Seitsonen, I. Tavernelli, and U. Rothlisberger, “Structure and dynamics of liquid water from ab initio molecular dynamics—comparison of blyp, pbe, and revpbe density functionals with and without van der waals corrections,” J. Chem. Theory Comput., vol. 8, no. 10, pp. 3902–3910, 2012.

150. A. V. Terentjev, L. A. Constantin, and J. M. Pitarke, “Dispersion-corrected pbesol exchange-correlation functional,” Phys. Rev. B, vol. 98, p. 214108, Dec 2018.

151. F. Formalik, M. Fischer, J. Rogacka, L. Firlej, and B. Kuchta, “Benchmarking of GGA density functionals for modeling structures of nanoporous, rigid and flexible MOFs,” J. Chem. Phys., vol. 149, p. 064110, 08 2018.

152. B. M. Axilrod and E. Teller, “Interaction of the van der Waals Type Between Three Atoms,” J. Chem. Phys., vol. 11, pp. 299–300, 12 2004.

153. S. Grimme, S. Ehrlich, and L. Goerigk, “Efect of the damping function in dispersion corrected density functional theory,” Journal of computational chemistry, vol. 32, no. 7, pp. 1456–1465, 2011.

154. A. P. Bartók, J. Kermode, N. Bernstein, and G. Csányi, “Machine learning a general-purpose interatomic potential for silicon,” Physical Review X, vol. 8, no. 4, p. 041048, 2018.

155. Y. Yoshida and G. Langouche, Defects and Impurities in Silicon Materials. Springer, 2015.

156. D. Richie, J. Kim, S. A. Barr, K. R. Hazzard, R. Hennig, and J. W. Wilkins, “Complexity of small silicon self-interstitial defects,” Physical review letters, vol. 92, no. 4, p. 045501, 2004.

157. B. Sahli and W. Fichtner, “Ab initio molecular dynamics simulation of self-interstitial difusion in silicon,” Physical Review B, vol. 72, no. 24, p. 245210, 2005.

158. M. Posselt, F. Gao, and D. Zwicker, “Migration of di-and tri-interstitials in silicon,” Nuclear Instruments and Methods in Physics Research Section B: Beam Interactions with Materials and Atoms, vol. 228, no. 1-4, pp. 212–217, 2005.

159. Y. A. Du, S. A. Barr, K. R. Hazzard, T. J. Lenosky, R. G. Hennig, and J. W. Wilkins, “Fast difusion mechanism of silicon tri-interstitial defects,” Physical Review B, vol. 72, no. 24, p. 241306, 2005.

160. P. Pichler, Intrinsic point defects, impurities, and their difusion in silicon. Springer Science & Business Media, 2012.

161. F. Dorner, Z. Sukurma, C. Dellago, and G. Kresse, “Melting si: beyond density functional theory,” Physical Review Letters, vol. 121, no. 19, p. 195701, 2018.

162. V. L. Deringer, N. Bernstein, G. Csányi, C. Ben Mahmoud, M. Ceriotti, M. Wilson, D. A. Drabold, and S. R. Elliott, “Origins of structural and electronic transitions in disordered silicon,” Nature, vol. 589, no. 7840, pp. 59–64, 2021.

163. N. Bernstein, B. Bhattarai, G. Csányi, D. A. Drabold, S. R. Elliott, and V. L. Deringer, “Quantifying Chemical Structure and Machine-Learned Atomic Energies in Amorphous and Liquid Silicon,” Angew. Chem. Int. Ed., vol. 58, pp. 7057–7061, 2019.

164. J. D. Morrow and V. L. Deringer, “Indirect learning and physically guided validation of interatomic potential models,” J. Chem. Phys., vol. 157, no. 10, p. 104105, 2022.

165. V. L. Deringer, N. Bernstein, A. P. Bartók, M. J. Clife, R. N. Kerber, L. E. Marbella, C. P. Grey, S. R. Elliott, and G. Csányi, “Realistic atomistic structure of amorphous silicon from machine-learning-driven molecular dynamics,” The journal of physical chemistry letters, vol. 9, no. 11, pp. 2879–2885, 2018.

166. S. Plimpton, “Fast parallel algorithms for short-range molecular dynamics,” Journal of computational physics, vol. 117, no. 1, pp. 1–19, 1995.

167. M. W. C. Dharma-wardana, D. D. Klug, and R. C. Remsing, “Liquid-Liquid Phase Transitions in Silicon,” Physical Review Letters, vol. 125, p. 075702, Aug. 2020.

168. A. Hedler, S. L. Klaumünzer, and W. Wesch, “Amorphous silicon exhibits a glass transition,” Nature Materials, vol. 3, pp. 804–809, Nov. 2004.

169. P. F. McMillan, “Relaxing times for silicon,” Nature Materials, vol. 3, pp. 755–756, Nov. 2004.

170. J. S. Custer, M. O. Thompson, D. C. Jacobson, J. M. Poate, S. Roorda, W. C. Sinke, and F. Spaepen, “Density of amorphous Si,” Applied Physics Letters, vol. 64, pp. 437–439, Jan. 1994.

171. S. Roorda, W. Sinke, J. Poate, D. Jacobson, S. Dierker, B. Dennis, D. Eaglesham, F. Spaepen, and P. Fuoss, “Structural relaxation and defect annihilation in pure amorphous silicon,” Physical review B, vol. 44, no. 8, p. 3702, 1991.

172. P. Grigorev, L. Frérot, F. Birks, A. Gola, J. Golebiowski, J. Grießer, J. L. Hörmann, A. Klemenz, G. Moras, W. G. Nöhring, et al., “matscipy: materials science at the atomic scale with python,” Journal of Open Source Software, vol. 9, no. 93, p. 5668, 2024.

173. V. L. Deringer and G. Csányi, “Machine learning based interatomic potential for amorphous carbon,” Phys. Rev. B, vol. 95, p. 094203, Mar 2017.

174. R. Jana, D. Savio, V. L. Deringer, and L. Pastewka, “Structural and elastic properties of amorphous carbon from simulated quenching at low rates,” Modeling and Simulation in Materials Science and Engineering, vol. 27, p. 085009, Oct. 2019.

175. M. Qamar, M. Mrovec, Y. Lysogorskiy, A. Bochkarev, and R. Drautz, “Atomic cluster expansion for quantum-accurate large-scale simulations of carbon,” Journal of Chemical Theory and Computation, vol. 19, p. 5151–5167, June 2023.

176. T. K. Stenczel, Z. El-Machachi, G. Liepuoniute, J. D. Morrow, A. P. Bartók, M. I. J. Probert, G. Csányi, and V. L. Deringer, “Machine-learned acceleration for molecular dynamics in CASTEP,” J. Chem. Phys., vol. 159, p. 044803, 07 2023.

177. C. de Tomas, A. Aghajamali, J. L. Jones, D. J. Lim, M. J. López, I. Suarez-Martinez, and N. A. Marks, “Transferability in interatomic potentials for carbon,” Carbon, vol. 155, pp. 624–634, 2019.

178. G. A. Marchant, M. A. Caro, B. Karasulu, and L. B. Pártay, “Exploring the configuration space of elemental carbon with empirical and machine learned interatomic potentials,” npj Comput. Mater., vol. 9, p. 131, 2023.

179. M. A. Caro, V. L. Deringer, J. Koskinen, T. Laurila, and G. Csányi, “Growth mechanism and origin of high sp<sup>3</sup> content in tetrahedral amorphous carbon,” Phys. Rev. Lett., vol. 120, p. 166101, Apr 2018.

180. P. Broqvist, J. Kullgren, M. J. Wolf, A. C. van Duin, and K. Hermansson, “Reaxf force-field for ceria bulk, surfaces, and nanoparticles,” The Journal of Physical Chemistry C, vol. 119, no. 24, pp. 13598– 13609, 2015.

181. T. P. Senftle, S. Hong, M. M. Islam, S. B. Kylasa, Y. Zheng, Y. K. Shin, C. Junkermeier, R. Engel-Herbert, M. J. Janik, H. M. Aktulga, T. Verstraelen, A. Grama, and A. C. T. van Duin, “The reaxf reactive force-field: development, applications and future directions,” npj Computational Materials, vol. 2, p. 15011, 2016.

182. J. Kullgren, K. Hermansson, and P. Broqvist, “Supercharged low-temperature oxygen storage capacity of ceria at the nanoscale,” The journal of physical chemistry letters, vol. 4, no. 4, pp. 604–608, 2013.

183. A. Marronnier, G. Roma, S. Boyer-Richard, L. Pedesseau, J. M. Jancu, Y. Bonnassieux, C. Katan, C. C. Stoumpos, M. G. Kanatzidis, and J. Even, “Anharmonicity and disorder in the black phases of cesium lead iodide used for stable inorganic perovskite solar cells,” ACS Nano, vol. 12, pp. 3477–3486, 4 2018.

184. W. J. Baldwin, X. Liang, J. Klarbring, M. Dubajic, D. Dell’Angelo, C. Sutton, C. Caddeo, S. D. Stranks, A. Mattoni, A. Walsh, and G. Csányi, “Dynamic local structure in caesium lead iodide: Spatial correlation and transient domains,” Small, vol. n/a, no. n/a, p. 2303565, 2023.

185. E. Fransson, J. Wiktor, and P. Erhart, “Phase transitions in inorganic halide perovskites from machinelearned potentials,” The Journal of Physical Chemistry C, vol. 127, no. 28, pp. 13773–13781, 2023.

186. R. Jinnouchi, J. Lahnsteiner, F. Karsai, G. Kresse, and M. Bokdam, “Phase transitions of hybrid perovskites simulated by machine-learning force fields trained on the fly with bayesian inference,” Phys. Rev. Lett., vol. 122, p. 225701, Jun 2019.

187. L. Mao, Y. Wu, C. C. Stoumpos, B. Traore, C. Katan, J. Even, M. R. Wasielewski, and M. G. Kanatzidis, “Tunable white-light emission in single-cation-templated three-layered 2d perovskites (ch3ch2nh3)4pb3br10–xclx,” Journal of the American Chemical Society, vol. 139, no. 34, pp. 11956– 11963, 2017. PMID: 28745881.

188. E. R. Dohner, A. Jafe, L. R. Bradshaw, and H. I. Karunadasa, “Intrinsic white-light emission from layered hybrid perovskites,” Journal of the American Chemical Society, vol. 136, no. 38, pp. 13154– 13157, 2014. PMID: 25162937.

189. C. Lermer, S. P. Harm, S. T. Birkhold, J. A. Jaser, C. M. Kutz, P. Mayer, L. Schmidt-Mende, and B. V. Lotsch, “Benzimidazolium lead halide perovskites: Efects of anion substitution and dimensionality on the bandgap,” Zeitschrift für anorganische und allgemeine Chemie, vol. 642, no. 23, pp. 1369–1376, 2016.

190. Z. Tang, J. Guan, and A. M. Guloy, “Synthesis and crystal structure of new organic-based layered perovskites with 2,2’-biimidazolium cations,” J. Mater. Chem., vol. 11, pp. 479–482, 2001.

191. D. Weber, “Ch3nh3pbx3, ein pb(ii)-system mit kubischer perowskitstruktur / ch3nh3pbx3, a pb(ii)- system with cubic perovskite structure,” Zeitschrift für Naturforschung B, vol. 33, no. 12, pp. 1443– 1445, 1978.

192. A. K. Jena, A. Kulkarni, and T. Miyasaka, “Halide perovskite photovoltaics: Background, status, and future prospects,” Chemical Reviews, vol. 119, no. 5, pp. 3036–3103, 2019.

193. D. H. Cao, C. C. Stoumpos, O. K. Farha, J. T. Hupp, and M. G. Kanatzidis, “2d homologous perovskites as light-absorbing materials for solar cell applications,” Journal of the American Chemical Society, vol. 137, no. 24, pp. 7843–7850, 2015. PMID: 26020457.

194. N. Karimitari, W. J. Baldwin, E. W. Muller, Z. J. L. Bare, W. J. Kennedy, G. Csányi, and C. Sutton, “Accurate crystal structure prediction of new 2d hybrid organic–inorganic perovskites,” Journal of the American Chemical Society, vol. 146, no. 40, pp. 27392–27404, 2024. PMID: 39344597.

195. T. Wang, X. He, M. Li, B. Shao, and T.-Y. Liu, “Aimd-chig: Exploring the conformational space of a 166-atom protein chignolin with ab initio molecular dynamics,” Scientific Data, vol. 10, Aug. 2023.

196. S. Agrawalla and A. C. T. van Duin, “Development and application of a reaxf reactive force field for hydrogen combustion,” The Journal of Physical Chemistry A, vol. 115, no. 6, pp. 960–972, 2011. PMID: 21261320.

197. D. L. Baulch, C. T. Bowman, C. J. Cobos, R. A. Cox, T. Just, J. A. Kerr, M. J. Pilling, D. Stocker, J. Troe, W. Tsang, R. W. Walker, and J. Warnatz, “Evaluated Kinetic Data for Combustion Modeling: Supplement II,” Journal of Physical and Chemical Reference Data, vol. 34, pp. 757–1397, 07 2005.

198. A. Ishikawa and Y. Tateyama, “Reaction energy benchmarks of hydrocarbon combustion by gaussian basis and plane wave basis approaches,” Journal of Computational Chemistry, vol. 40, no. 20, pp. 1866– 1873, 2019.

199. L. Martínez, R. Andrade, E. G. Birgin, and J. M. Martínez, “Packmol: A package for building initial configurations for molecular dynamics simulations,” Journal of computational chemistry, vol. 30, no. 13, pp. 2157–2164, 2009.

200. A. Stukowski, “Visualization and analysis of atomistic simulation data with ovito–the open visualization tool,” Modeling and simulation in materials science and engineering, vol. 18, no. 1, p. 015012, 2009.

201. R. Steudel, Elemental sulfur and sulfur-rich compounds II, vol. 2. Springer Science & Business Media, 2003.

202. P. Lindgren, G. Kastlunger, and A. A. Peterson, “Scaled and dynamic optimizations of nudged elastic bands,” Journal of Chemical Theory and Computation, vol. 15, no. 11, p. 5787–5793, 2019. PMID: 31600078.

203. S. Makri, C. Ortner, and J. R. Kermode, “A preconditioning scheme for minimum energy path finding methods,” The Journal of Chemical Physics, vol. 150, p. 094109, 03 2019.

204. M. Trachta, O. Bludský, J. Vaculík, R. Bulánek, and M. Rubeš, “Investigation of brønsted acidity in zeolites through adsorbates with diverse proton afinities,” Scientific Reports, vol. 13, p. 12380, Jul 2023.

205. S. Melchionna, G. Ciccotti, and B. L. Holian, “Hoover npt dynamics for systems varying in shape and size,” Molecular Physics, vol. 78, no. 3, pp. 533–544, 1993.

206. S. Melchionna, “Constrained systems and statistical distribution,” Phys. Rev. E, vol. 61, pp. 6165–6170, Jun 2000.

207. C. S. Cucinotta, A. Ruini, A. Catellani, and A. Stirling, “Ab initio molecular dynamics study of the keto–enol tautomerism of acetone in solution,” ChemPhysChem, vol. 7, no. 6, p. 1229–1234, 2006.

208. A. M. Elena, “md driver,” gitlab.com, 2023. 10.5281/zenodo.10432005 https://gitlab.com/drFaustroll/lavello.

209. D. A. Stevens and J. R. Dahn, “The mechanisms of lithium and sodium insertion in carbon materials,” Journal of The Electrochemical Society, vol. 148, p. A803, jun 2001.

210. J.-X. Huang, G. Csányi, J.-B. Zhao, J. Cheng, and V. L. Deringer, “First-principles study of alkali-metal intercalation in disordered carbon anode materials,” J. Mater. Chem. A, vol. 7, pp. 19070–19080, 2019.

211. M. Babar, H. L. Parks, G. Houchins, and V. Viswanathan, “An accurate machine learning calculator for the lithium-graphite system,” Journal of Physics: Energy, vol. 3, p. 014005, dec 2020.

212. A. Genreith-Schriever, A. Alexiu, G. Phillips, C. Coates, L. Nagle-Cocco, J. Bocarsly, F. Sayed, S. Dutton, and C. Grey, “Jahn-Teller distortions and phase transitions in LiNiO : Insights from ab initio molecular dynamics and variable-temperature x-ray difraction.,” Chem. Mater., vol. 36, pp. 2289– 2303, 2024.

213. L. A. V. Nagle-Cocco, A. R. Genreith-Schriever, J. M. A. Steele, C. Tacconis, J. D. Bocarsly, O. Mathon, J. C. Neuefeind, J. Liu, C. A. O’Keefe, A. L. Goodwin, C. P. Grey, J. S. O. Evans, and S. E. Dutton, “Displacive jahn–teller transition in nanio2,” Journal of the American Chemical Society, vol. 146, no. 43, pp. 29560–29574, 2024.

214. L. Ventelon, E. Clouet, and F. Willaime, “Ab initio modeling of dislocation core properties in metals and semiconductors,” Acta Materialia, vol. 124, pp. 633–659, 2017.

215. A. M. Goryaeva, J. Dérès, C. Lapointe, P. Grigorev, T. D. Swinburne, J. R. Kermode, L. Ventelon, J. Baima, and M.-C. Marinica, “Eficient and transferable machine learning potentials for the simulation of crystal defects in bcc fe and W,” Phys. Rev. Materials, vol. 5, p. 103803, Oct. 2021.

216. P. Hiremath, S. Melin, E. Bitzek, and P. A. Olsson, “Efects of interatomic potential on fracture behaviour in single- and bicrystalline tungsten,” Computational Materials Science, vol. 207, 2022.

217. D. Smirnova, S. Starikov, G. D. Leines, Y. Liang, N. Wang, M. N. Popov, I. A. Abrikosov, D. G. Sangiovanni, R. Drautz, and M. Mrovec, “Atomistic description of self-difusion in molybdenum: A comparative theoretical study of non-Arrhenius behavior,” Physical Review Materials, vol. 4, no. 1, p. 13605, 2020.

218. C. Yang and L. Qi, “Modified embedded-atom method potential of niobium for studies on mechanical properties,” Computational Materials Science, vol. 161, pp. 351–363, 2019.

219. M. Čák, T. Hammerschmidt, J. Rogal, V. Vitek, and R. Drautz, “Analytic bond-order potentials for the bcc refractory metals Nb, Ta, Mo and W,” Journal of Physics Condensed Matter, vol. 26, no. 19, p. 195501, 2014.

220. P. W. Ma and S. L. Dudarev, “Universality of point defect structure in body-centered cubic metals,” Physical Review Materials, vol. 3, no. 1, p. 13605, 2019.

221. S. Starikov, P. Grigorev, and P. A. Olsson, “Angular-dependent interatomic potential for large-scale atomistic simulation of w-mo-nb ternary alloys,” Computational Materials Science, vol. 233, p. 112734, 2024.

222. L. Ventelon and F. Willaime, “Generalized stacking-faults and screw-dislocation core-structure in bcc iron: A comparison between ab initio calculations and empirical potentials,” Philosophical Magazine, vol. 90, 2010.

223. L. Dezerald, L. Ventelon, E. Clouet, C. Denoual, D. Rodney, and F. Willaime, “Ab initio modeling of the two-dimensional energy landscape of screw dislocations in bcc transition metals,” Physical Review B, vol. 89, p. 024104, 1 2014.

224. P. Grigorev, A. M. Goryaeva, M.-C. Marinica, J. R. Kermode, and T. D. Swinburne, “Calculation of dislocation binding to helium-vacancy defects in tungsten using hybrid ab initio-machine learning methods,” Acta Materialia, vol. 247, p. 118734, 2023.

225. T. D. Swinburne and J. R. Kermode, “Computing energy barriers for rare events from hybrid quantum/classical simulations through the virtual work principle,” Phys. Rev. B, vol. 96, p. 144102, Oct 2017.

226. P. Grigorev, T. D. Swinburne, and J. R. Kermode, “Hybrid quantum/classical study of hydrogendecorated screw dislocations in tungsten: Ultrafast pipe difusion, core reconstruction, and efects on glide mechanism,” Physical Review Materials, vol. 4, no. 2, p. 023601, 2020.

227. R. H. Doremus, “Difusion in alumina,” Journal of Applied Physics, vol. 100, p. 101301, 11 2006.

228. E. L. Kolsbjerg, M. N. Groves, and B. Hammer, “An automated nudged elastic band method,” The Journal of Chemical Physics, vol. 145, p. 094107, 09 2016.

229. S. Makri, C. Ortner, and J. R. Kermode, “A preconditioning scheme for minimum energy path finding methods,” The Journal of Chemical Physics, vol. 150, p. 094109, 03 2019.

230. S. J. Clark, M. D. Segall, C. J. Pickard, P. J. Hasnip, M. I. Probert, K. Refson, and M. C. Payne, “First principles methods using castep,” Zeitschrift für kristallographie-crystalline materials, vol. 220, no. 5-6, pp. 567–570, 2005.

231. C. J. Pickard and R. Needs, “Ab initio random structure searching,” Journal of Physics: Condensed Matter, vol. 23, no. 5, p. 053201, 2011.

232. N. Bernstein, G. Csányi, and V. L. Deringer, “De novo exploration and self-guided learning of potentialenergy surfaces,” npj Computational Materials, vol. 5, no. 1, p. 99, 2019.

233. E. V. Podryabinkin, E. V. Tikhonov, A. V. Shapeev, and A. R. Oganov, “Accelerating crystal structure prediction by machine-learning interatomic potentials with active learning,” Physical Review B, vol. 99, no. 6, p. 064114, 2019.

234. C. J. Pickard, “Ephemeral data derived potentials for random structure search,” Physical Review B, vol. 106, no. 1, p. 014102, 2022.

235. D. Vanderbilt, “Soft self-consistent pseudopotentials in a generalized eigenvalue formalism,” Physical review B, vol. 41, no. 11, p. 7892, 1990.

236. M. Hart, J. Chen, A. Michaelides, A. Sella, M. S. Shafer, and C. G. Salzmann, “One-dimensional arsenic allotropes: Polymerization of yellow arsenic inside single-wall carbon nanotubes,” Angewandte Chemie, vol. 130, no. 36, pp. 11823–11827, 2018.

237. D. Schiferl and C. Barrett, “The crystal structure of arsenic at 4.2, 78 and 299 k,” Journal of Applied Crystallography, vol. 2, no. 1, pp. 30–36, 1969.

238. P. Smith, A. Leadbetter, and A. Apling, “The structures of orthorhombic and vitreous arsenic,” Philosophical Magazine, vol. 31, no. 1, pp. 57–64, 1975.

239. P. Silas, J. R. Yates, and P. D. Haynes, “Density-functional investigation of the rhombohedral to simple cubic phase transition of arsenic,” Physical Review B, vol. 78, no. 17, p. 174101, 2008.

240. M. Southard and D. Green, Perry’s Chemical Engineers’ Handbook, 9th Edition. McGraw-Hill Education, 2018.

241. L.-M. Liu, M. Krack, and A. Michaelides, “Density oscillations in a nanoscale water film on salt: Insight from ab initio molecular dynamics,” Journal of the American Chemical Society, vol. 130, pp. 8572–8573, 11 2008.

242. Y. Chiang, “Muse: A python package for fast building amorphous solids and liquid mixtures,” github.com, Dec. 2023. 10.5281/zenodo.10369245.

243. G. van Oudenaren, J. Ocadiz-Flores, and A. Smith, “Coupled structural-thermodynamic modeling of the molten salt system nacl-ucl3,” Journal of Molecular Liquids, vol. 342, p. 117470, 2021.

244. D. Andersson and B. W. Beeler, “Ab initio molecular dynamics (aimd) simulations of nacl, ucl3 and nacl-ucl3 molten salts,” Journal of Nuclear Materials, vol. 568, p. 153836, 2022.

245. I.-B. Magdău, D. J. Arismendi-Arrieta, H. E. Smith, C. P. Grey, K. Hermansson, and G. Csányi, “Machine learning force fields for molecular liquids: Ethylene carbonate/ethyl methyl carbonate binary solvent,” npj Computational Materials, vol. 9, no. 1, p. 146, 2023.

246. L. P. N. Rebelo, V. Najdanovic-Visak, Z. P. Visak, d. P. M. Nunes, J. Szydlowski, C. A. Cerdeiriña, J. Troncoso, L. Romaní, J. M. S. S. Esperança, H. J. R. Guedes, and d. S. H. C., “A detailed thermo dynamic analysis of [C4mim][BF4] + water as a case study to model ionic liquid aqueous solutions,” Green Chemistry, vol. 6, no. 8, pp. 369–381, 2004.

247. E. Perlt, P. Ray, A. Hansen, F. Malberg, S. Grimme, and B. Kirchner, “Finding the best density functional approximation to describe interaction energies and structures of ionic liquids in molecular dynamics studies,” The Journal of Chemical Physics, vol. 148, no. 19, p. 193835, 2018.

248. F. Zills, M. R. Schäfer, N. Segreto, J. Kästner, C. Holm, and S. Tovey, “Collaboration on Machine-Learned Potentials with IPSuite: A Modular Framework for Learning-on-the-Fly,” The Journal of Physical Chemistry B, vol. 128, pp. 3662–3676, Apr. 2024.

249. D. Weininger, “SMILES, a chemical language and information system. 1. Introduction to methodology and encoding rules,” Journal of Chemical Information and Computer Sciences, vol. 28, pp. 31–36, Feb. 1988.

250. M. J. Abraham, T. Murtola, R. Schulz, S. Páll, J. C. Smith, B. Hess, and E. Lindahl, “GROMACS: High performance molecular simulations through multi-level parallelism from laptops to supercomputers,” SoftwareX, vol. 1–2, pp. 19–25, Sept. 2015.

251. J. N. Canongia Lopes, J. Deschamps, and A. A. H. Pádua, “Modeling Ionic Liquids Using a Systematic All-Atom Force Field,” The Journal of Physical Chemistry B, vol. 108, pp. 2038–2047, Feb. 2004.

252. E. Gregoryanz, C. Ji, P. Dalladay-Simpson, B. Li, R. T. Howie, and H.-K. Mao, “Everything you always wanted to know about metallic hydrogen but were afraid to ask,” Matter and Radiation at Extremes, vol. 5, no. 3, 2020.

253. I. B. Magdău, M. Marqués, B. Borgulya, and G. J. Ackland, “Simple thermodynamic model for the hydrogen phase diagram,” Physical Review B, vol. 95, no. 9, p. 094107, 2017.

254. I. B. Magdău, F. Balm, and G. J. Ackland, “Theory of high pressure hydrogen, made simple,” in Journal of Physics: Conference Series, vol. 950, 4, p. 042059, IOP Publishing, 2017.

255. C. J. Pickard, M. Martinez-Canales, and R. J. Needs, “Density functional theory study of phase iv of solid hydrogen,” Physical Review B, vol. 85, no. 21, p. 214114, 2012.

256. I. B. Magdău and G. J. Ackland, “Identification of high-pressure phases iii and iv in hydrogen: Simulating raman spectra using molecular dynamics,” Physical Review B, vol. 87, no. 17, p. 174110, 2013.

257. R. T. Howie, I. B. Magdău, A. F. Goncharov, G. J. Ackland, and E. Gregoryanz, “Phonon localization by mass disorder in dense hydrogen-deuterium binary alloy,” Physical review letters, vol. 113, no. 17, p. 175501, 2014.

258. I. B. Magdău and G. J. Ackland, “Infrared peak splitting from phonon localization in solid hydrogen,” Physical review letters, vol. 118, no. 14, p. 145701, 2017.

259. P. I. Cooke, I. B. Magdău, M. Peña-Alvarez, V. Afonina, P. Dalladay-Simpson, X.-D. Liu, R. T. Howie, E. Gregoryanz, and G. J. Ackland, “Raman signal from a hindered hydrogen rotor,” Physical Review B, vol. 102, no. 6, p. 064102, 2020.

260. B. Cheng, G. Mazzola, C. J. Pickard, and M. Ceriotti, “Evidence for supercritical behaviour of highpressure liquid hydrogen,” Nature, vol. 585, no. 7824, pp. 217–220, 2020.

261. H. Zong, H. Wiebe, and G. J. Ackland, “Understanding high pressure molecular hydrogen with a hierarchical machine-learned potential,” Nature communications, vol. 11, no. 1, p. 5014, 2020.

262. T. Bischof, B. Jäckl, and M. Rupp, “Hydrogen under pressure as a benchmark for machine-learning interatomic potentials,” arXiv preprint arXiv:2409.13390, 2024.

263. G. J. Ackland and J. S. Loveday, “Structures of solid hydrogen at 300 k,” Physical Review B, vol. 101, no. 9, p. 094104, 2020.

264. S. Frueh, R. Kellett, C. Mallery, T. Molter, W. S. Willis, C. King’ondu, and S. L. Suib, “Pyrolytic decomposition of ammonia borane to boron nitride,” Inorganic Chemistry, vol. 50, pp. 783–792, 2 2011. doi: 10.1021/ic101020k.

265. B. Deng, Y. Choi, P. Zhong, J. Riebesell, S. Anand, Z. Li, K. Jun, K. A. Persson, and G. Ceder, “Systematic softening in universal machine learning interatomic potentials,” npj Computational Materials, vol. 11, no. 1, pp. 1–9, 2025.

266. A. Marfavi, P. Kavianpour, and L. M. Rendina, “Carboranes in drug discovery, chemical biology and molecular imaging,” Nature Reviews Chemistry, vol. 6, pp. 486–504, 2022.

267. I. B. Sivaev and V. I. Bregadze, “Chemistry of nickel and iron bis(dicarbollides). a review,” Journal of Organometallic Chemistry, vol. 614-615, pp. 27–36, 2000.

268. C. A. Brown and M. L. McKee, “Rearrangements in icosahedral boranes and carboranes revisited,” Journal of Molecular Modeling, vol. 12, pp. 653–664, 2006.

269. F. Neese, “Software update: The orca program system—version 5.0,” WIREs Computational Molecular Science, vol. 12, p. e1606, 9 2022.

270. A. S. Rosen, J. M. Notestein, and R. Q. Snurr, “Comprehensive phase diagrams of mos2 edge sites using dispersion-corrected dft free energy calculations,” The Journal of Physical Chemistry C, vol. 122, no. 27, pp. 15318–15329, 2018.

271. D. Kieczka, T. Durrant, K. Milton, K. E. J. Goh, M. Bosman, and A. Shluger, “Defects in ws2 monolayer calculated with a nonlocal functional: any diference from gga?,” Electronic Structure, vol. 5, no. 2, p. 024001, 2023.

272. Z. Fang, M. P. Confer, Y. Wang, Q. Wang, M. R. Kunz, E. J. Dufek, B. Liaw, T. M. Klein, D. A. Dixon, and R. Fushimi, “Formation of surface impurities on lithium–nickel–manganese–cobalt oxides in the presence of co2 and h2o,” Journal of the American Chemical Society, vol. 143, no. 27, pp. 10261– 10274, 2021.

273. S. P. Niblett, P. Kourtis, I.-B. Magdău, C. P. Grey, and G. Csányi, “Transferability of datasets between machine-learning interaction potentials,” arXiv preprint arXiv:2409.05590, 2024.

274. S. Ju, J. You, G. Kim, Y. Park, H. An, and S. Han, “Application of pretrained universal machinelearning interatomic potential for physicochemical simulation of liquid electrolytes in li-ion battery,” arXiv preprint arXiv:2501.05211, 2025.

275. A. H. Larsen, J. J. Mortensen, J. Blomqvist, I. E. Castelli, R. Christensen, M. Dułak, J. Friis, M. N. Groves, B. Hammer, C. Hargus, et al., “The atomic simulation environment—a python library for working with atoms,” Journal of Physics: Condensed Matter, vol. 29, no. 27, p. 273002, 2017.

276. E. Vanden-Eijnden and G. Ciccotti, “Second-order integrators for langevin equations with holonomic constraints,” Chemical Physics Letters, vol. 429, no. 1, pp. 310–316, 2006.

277. K. Elliott, Z. Federica, W. Jacob, D. Harvey, M. David, A. Patrick, and E. Alin, “janus-core,” Oct. 2024.

278. H.-C. Wang, S. Botti, and M. A. Marques, “Predicting stable crystalline compounds using chemical similarity,” npj Computational Materials, vol. 7, no. 1, p. 12, 2021.

279. H. Glawe, A. Sanna, E. K. U. Gross, and M. A. L. Marques, “The optimal one dimensional periodic table: A modified Pettifor chemical scale from data mining,” New Journal of Physics, vol. 18, no. 9, p. 093011, 2016.

280. J. Riebesell, R. E. A. Goodall, Y. Chiang, A. Jain, P. Benner, K. A. Persson, and A. A. Lee, “Matbench Discovery – An evaluation framework for machine learning crystal stability prediction,” arXiv, 2023.

281. D. Zagorac, H. Müller, S. Ruehl, J. Zagorac, and S. Rehme, “Recent developments in the Inorganic Crystal Structure Database: theoretical crystal structure data and related features,” J. Appl. Crystallography, vol. 52, pp. 918–925, Oct 2019.

282. N. E. R. Zimmermann and A. Jain, “Local structure order parameters and site fingerprints for quantification of coordination environment and crystal structure similarity,” RSC Adv., vol. 10, pp. 6063–6081, 2020.

283. J. K. Nørskov, T. Bligaard, J. Rossmeisl, and C. H. Christensen, “Towards the computational design of solid catalysts,” Nat. Chem., vol. 1, pp. 37–46, Apr. 2009.

284. Y. S. Al-Hamdani, M. Rossi, D. Alfè, T. Tsatsoulis, B. Ramberger, J. G. Brandenburg, A. Zen, G. Kresse, A. Grüneis, A. Tkatchenko, and A. Michaelides, “Properties of the water to boron nitride interaction: From zero to two dimensions with benchmark accuracy,” J. Chem. Phys., vol. 147, p. 044710, July 2017.

285. J. G. Brandenburg, A. Zen, M. Fitzner, B. Ramberger, G. Kresse, T. Tsatsoulis, A. Grüneis, A. Michaelides, and D. Alfè, “Physisorption of water on graphene: Subchemical accuracy from manybody electronic structure methods,” J. Phys. Chem. Lett., vol. 10, pp. 358–368, Feb. 2019.

286. C. Ehlert, A. Piras, and G. Gryn’ova, “CO<sub>2</sub> on graphene: Benchmarking computational approaches to noncovalent interactions,” ACS Omega, vol. 8, pp. 35768–35778, Oct. 2023.

287. T. Tsatsoulis, S. Sakong, A. Groß, and A. Grüneis, “Reaction energetics of hydrogen on Si(100) surface: A periodic many-electron theory study,” J. Chem. Phys., vol. 149, p. 244105, Dec. 2018.

288. T. Tsatsoulis, F. Hummel, D. Usvyat, M. Schütz, G. H. Booth, S. S. Binnie, M. J. Gillan, D. Alfè, A. Michaelides, and A. Grüneis, “A comparison between quantum chemistry and quantum Monte Carlo techniques for the adsorption of water on the (001) LiH surface,” J. Chem. Phys., vol. 146, p. 204108, May 2017.

289. H.-Z. Ye and T. C. Berkelbach, “Ab initio surface chemistry with chemical accuracy,” arXiv preprint arXiv:2309.14640, 2023.

290. P. G. Lustemberg, P. N. Plessow, Y. Wang, C. Yang, A. Nefedov, F. Studt, C. Wöll, and M. V. Ganduglia-Pirovano, “Vibrational frequencies of cerium-oxide-bound CO: A challenge for conventional dft methods,” Phys. Rev. Lett., vol. 125, p. 256101, Dec. 2020.

291. B. X. Shi, A. Zen, V. Kapil, P. R. Nagy, A. Grüneis, and A. Michaelides, “Many-body methods for surface chemistry come of age: Achieving consensus with experiments,” J. Am. Chem. Soc., vol. 145, pp. 25372–25381, Nov. 2023.

292. N. Hanikel, X. Pei, S. Chheda, H. Lyu, W. Jeong, J. Sauer, L. Gagliardi, and O. M. Yaghi, “Evolution of water structures in metal-organic frameworks for improved atmospheric water harvesting,” Science, vol. 374, pp. 454–459, 2021.

293. F. Berger, M. Rybicki, and J. Sauer, “Molecular dynamics with chemical accuracy–Alkane adsorption in acidic zeolites,” ACS Catal., vol. 13, pp. 2011–2024, 2023.

294. F. Berger and J. Sauer, “Dimerization of linear butenes and pentenes in an acidic zeolite (H-MFI),” Angew. Chem., Int. Ed., vol. 60, pp. 3529–3533, 2021.

295. G. Kresse and J. Hafner, “Ab initio molecular-dynamics simulation of the liquid-metal-amorphoussemiconductor transition in germanium,” Phys. Rev. B, vol. 49, p. 14251, 1994.

296. G. Kresse and J. Furthmüller, “Eficiency of ab-initio total energy calculations for metals and semiconductors using a plane-wave basis set,” Comput. Mat. Sci., vol. 6, p. 15, 1996.

297. J. K. Nørskov, F. Abild-Pedersen, F. Studt, and T. Bligaard, “Density functional theory in surface chemistry and catalysis,” Proceedings of the National Academy of Sciences, vol. 108, pp. 937–943, Jan. 2011.

298. L. Chanussot, A. Das, S. Goyal, T. Lavril, M. Shuaibi, M. Riviere, K. Tran, J. Heras-Domingo, C. Ho, W. Hu, A. Palizhati, A. Sriram, B. Wood, J. Yoon, D. Parikh, C. L. Zitnick, and Z. Ulissi, “Open Catalyst 2020 (OC20) dataset and community challenges,” ACS Catal., vol. 11, pp. 6059–6072, May 2021.

299. R. Tran, J. Lan, M. Shuaibi, B. M. Wood, S. Goyal, A. Das, J. Heras-Domingo, A. Kolluru, A. Rizvi, N. Shoghi, A. Sriram, F. Therrien, J. Abed, O. Voznyy, E. H. Sargent, Z. Ulissi, and C. L. Zitnick, “The Open Catalyst 2022 (OC22) dataset and challenges for oxide electrocatalysts,” ACS Catal., vol. 13, pp. 3066–3084, Mar. 2023.

300. B. Cantor, I. Chang, P. Knight, and A. Vincent, “Microstructural development in equiatomic multicomponent alloys,” Materials Science and Engineering: A, vol. 375, pp. 213–218, 2004.

301. A. Mazitov, M. A. Springer, N. Lopanitsyna, G. Fraux, S. De, and M. Ceriotti, “Surface segregation in high-entropy alloys from alchemical machine learning,” arXiv preprint arXiv:2310.07604, 2023.

302. A. P. Thompson, H. M. Aktulga, R. Berger, D. S. Bolintineanu, W. M. Brown, P. S. Crozier, P. J. in’t Veld, A. Kohlmeyer, S. G. Moore, T. D. Nguyen, et al., “Lammps-a flexible simulation tool for particle-based materials modeling at the atomic, meso, and continuum scales,” Computer Physics Communications, vol. 271, p. 108171, 2022.

303. C. R. Trott, D. Lebrun-Grandié, D. Arndt, J. Ciesko, V. Dang, N. Ellingwood, R. Gayatri, E. Harvey, D. S. Hollman, D. Ibanez, N. Liber, J. Madsen, J. Miles, D. Poliakof, A. Powell, S. Rajamanickam, M. Simberg, D. Sunderland, B. Turcksin, and J. Wilke, “Kokkos 3: Programming model extensions for the exascale era,” IEEE Transactions on Parallel and Distributed Systems, vol. 33, no. 4, pp. 805–817, 2022.

304. L. Barroso-Luque, M. Shuaibi, X. Fu, B. M. Wood, M. Dzamba, M. Gao, A. Rizvi, C. L. Zitnick, and Z. W. Ulissi, “Open materials 2024 (omat24) inorganic materials dataset and models,” arXiv:2410.12771v1, 2024.

305. R. P. Stofel, C. Wessel, M.-W. Lumey, and R. Dronskowski, “Ab Initio Thermochemistry of Solid-State Materials,” Angew. Chem. Int. Ed., vol. 49, no. 31, p. 5242, 2010.

306. C. J. Bartel, “Review of computational approaches to predict the thermodynamic stability of inorganic solids,” J Mater Sci, Feb. 2022.

307. J. D. Morrow, J. L. A. Gardner, and V. L. Deringer, “How to validate machine-learned interatomic potentials,” J. Chem. Phys., vol. 158, p. 121501, Mar. 2023.

308. J. George, G. Hautier, A. P. Bartók, G. Csányi, and V. L. Deringer, “Combining phonon accuracy with high transferability in Gaussian approximation potential models,” J. Chem. Phys., vol. 153, p. 044104, July 2020. Publisher: American Institute of Physics.

309. A. Togo, “First-principles Phonon Calculations with Phonopy and Phono3py,” Journal of the Physical Society of Japan, vol. 92, no. 1, p. 012001, 2023.

310. A. Togo, L. Chaput, T. Tadano, and I. Tanaka, “Implementation strategies in phonopy and phono3py,” Journal of Physics: Condensed Matter, vol. 35, no. 35, p. 353001, 2023.

311. A. Ganose, H. Sahasrabuddhe, M. Asta, K. Beck, T. Biswas, A. Bonkowski, J. Bustamante, X. Chen, Y. Chiang, D. Chrzan, et al., “Atomate2: Modular workflows for materials science,” ChemRxiv, pp. 1– 66, 2025.

312. “atomate2.” https://github.com/materialsproject/atomate2.

313. J. George, G. Hautier, A. P. Bartók, G. Csányi, and V. L. Deringer, “Combining phonon accuracy with high transferability in gaussian approximation potential models,” The Journal of Chemical Physics, vol. 153, July 2020.

314. A. Dunn, Q. Wang, A. Ganose, D. Dopp, and A. Jain, “Benchmarking materials property prediction methods: the Matbench test set and Automatminer reference algorithm,” Npj Comput. Mater., vol. 6, pp. 1–10, Sept. 2020. Number: 1 Publisher: Nature Publishing Group.

315. M. T. Agne, R. Hanus, and G. J. Snyder, “Minimum thermal conductivity in the context of difusonmediated thermal transport,” Energy & Environmental Science, vol. 11, no. 3, pp. 609–616, 2018.

316. W. Voigt, Lehrbuch der kristallphysik: (mit ausschluss der kristalloptik). B.G. Teubner, 1910. Google-Books-ID: 9GISAAAAIAAJ.

317. A. Reuss, “Berechnung der fließgrenze von mischkristallen auf grund der plastizitätsbedingung für einkristalle .,” ZAMM - Journal of Applied Mathematics and Mechanics / Zeitschrift für Angewandte Mathematik und Mechanik, vol. 9, no. 1, pp. 49–58, 1929. https://onlinelibrary.wiley.com/doi/pdf/10.1002/zamm.19290090104.

318. R. Hill, “The elastic behaviour of a crystalline aggregate,” Proc. Phys. Soc. A, vol. 65, no. 5, p. 349, 1952.

319. J. Riebesell, E. Liu, J. Qi, T. W. Ko, and S. P. Ong, “MatCalc: A Python library for calculating materi als properties,” github.com, 2023. released July 2023, https://github.com/materialsvirtuallab/matcalc.

320. P. J. Huber, “Robust estimation of a location parameter,” in Breakthroughs in statistics: Methodology and distribution, pp. 492–518, Springer, 1992.

321. C. M. Bishop, Neural networks for pattern recognition. Oxford university press, 1995.

322. J. Dodge, G. Ilharco, R. Schwartz, A. Farhadi, H. Hajishirzi, and N. Smith, “Fine-tuning pretrained language models: Weight initializations, data orders, and early stopping,” 2020.

323. H. Liu, D. Tam, M. Mohammed, J. Mohta, T. Huang, M. Bansal, and C. Rafel, “Few-shot parametereficient fine-tuning is better and cheaper than in-context learning,” in Advances in Neural Information Processing Systems (A. H. Oh, A. Agarwal, D. Belgrave, and K. Cho, eds.), 2022.

324. T. Lesort, H. Caselles-Dupré, M. Garcia-Ortiz, J.-F. Goudou, and D. Filliat, “Generative models from the perspective of continual learning,” 2019.

325. A. Wang, R. Kingsbury, M. McDermott, M. Horton, A. Jain, S. P. Ong, S. Dwaraknath, and K. A. Persson, “A framework for quantifying uncertainty in DFT energy corrections,” Scientific Reports, vol. 11, p. 15496, July 2021.

326. R. S. Kingsbury, A. S. Rosen, A. S. Gupta, J. M. Munro, S. P. Ong, A. Jain, S. Dwaraknath, M. K. Horton, and K. A. Persson, “A flexible and scalable scheme for mixing computed formation energies from diferent levels of theory,” npj Computational Materials, vol. 8, no. 1, p. 195, 2022.

327. J. Riebesell, “Pymatviz: visualization toolkit for materials informatics,” github.com, 2022. 10.5281/zenodo.7486816 - https://github.com/janosh/pymatviz.

328. S. De, A. P. Bartók, G. Csányi, and M. Ceriotti, “Comparing molecules and solids across structural and alchemical space,” Physical Chemistry Chemical Physics, vol. 18, no. 20, pp. 13754–13769, 2016.

329. G. Fraux, R. K. Cersonsky, and M. Ceriotti, “Chemiscope: Interactive structure-property explorer for materials and molecules,” Journal of Open Source Software, vol. 5, no. 51, p. 2117, 2020.

330. L. McInnes, J. Healy, and J. Melville, “UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction,” 2020.

331. F. Bigi, S. Chong, M. Ceriotti, and F. Grasselli, “A predicccction rigidity formalism for low-cost uncertainties in trained neural networks,” arXiv preprint arXiv:2403.02251, 2024.

332. P. S. Laplace, “Mémoire de mathématique et de physique,” Tome Sixième, 1774.

333. E. Daxberger, A. Kristiadi, A. Immer, R. Eschenhagen, M. Bauer, and P. Hennig, “Laplace reduxefortless bayesian deep learning,” Advances in Neural Information Processing Systems, vol. 34, pp. 20089–20103, 2021.

334. A. N. Angelopoulos and S. Bates, “A gentle introduction to conformal prediction and distribution-free uncertainty quantification,” arXiv preprint arXiv:2107.07511, 2021.

335. Y. Bai, S. Mei, H. Wang, Y. Zhou, and C. Xiong, “Eficient and diferentiable conformal prediction with general function classes,” arXiv preprint arXiv:2202.11091, 2022.

336. Y. Hu, J. Musielewicz, Z. W. Ulissi, and A. J. Medford, “Robust and scalable uncertainty estimation with conformal prediction for machine-learned interatomic potentials,” Machine Learning: Science and Technology, vol. 3, no. 4, p. 045028, 2022.

337. G. Shafer and V. Vovk, “A tutorial on conformal prediction.,” Journal of Machine Learning Research, vol. 9, no. 3, 2008.

338. C. H. Ho, C. Ortner, and Y. Wang, “Robust uncertainty quantification in machine-learned interatomic potentials using classification-based conformal prediction.” In preparation.

339. C. M. Bishop and N. M. Nasrabadi, Pattern recognition and machine learning, vol. 4. Springer, 2006.

## Supplementary Information

The following sections contain a diverse set of examples where the MACE-MP-0b3 foundation model is applied to a variety of material and chemical systems with each subsection containing one application with one or more related examples.

## Similarity statement

Each subsection also contains a statement (both qualitative and quantitative) about the extent to which the training data contains configurations similar to those relevant to the application in that section. This should inform the reader about the degree of extrapolation inherent in the particular example. In order to facilitate further scrutiny, we provide a data file for most applications that can be used in conjunction with the chemiscope tool (at chemiscope.org) to explore the chemical environments in the training data and the application example and their relation to one another.

## Performance summary

Each subsection also contains a concise statement summarising the performance of the MACE-MP-0b3 model in the application.

## Contents

A Further Applications 42
A.1 Self-interstitials in silicon . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42
A.2 Amorphous silicon from melt–quench simulations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
A.3 Amorphous carbon . . .
A.4 Ceria nanoparticles .. 50
A.5 Inorganic halide perovskite .. 53
A.6 Hybrid Organic-Inorganic Perovskites (HOIPs) .. 55
A.7 Protein Dynamics and Stability .. 57
A.8 Hydrogen combustion .. 62
A.9 Sulfur polymerisation .. 65
A.10 Zeolites .. 67
A.11 Open-circuit voltage of lithiated graphite .. 69
A.12 Jahn-Teller Distortions in LiNiO₂ .. 71
A.13 Point and extended defects in BCC metals .. 73
A.14 Alumina defects and bulk diffusion .. 77
A.15 Random structure search: Arsenic .. 79
A.16 Properties of bulk and nanoconfined water .. 82
A.17 Ethanol-water density-composition curves .. 83
A.18 Solvent mixtures .. 84
A.19 Aqueous interfaces .. 85
A.20 Molten salts .. 87
A.21 Room temperature ionic liquids .. 89
A.22 High-pressure hydrogen .. 91
A.23 Ammonia and borane thermal decomposition .. 93
A.24 Heterogeneous Catalysis .. 94
A.25 Carborane rearrangement .. 99
A.26 Transition Metal Dichalcogenides .. 101
A.27 Electrode-electrolyte interface / Battery system .. 103
A.28 Metal–organic frameworks .. 105
A.29 Combinatorial Materials Discovery .. 108
A.30 Alanine Tripeptide free energy surface .. 115
A.31 Molecule-Surface Interactions .. 117

A.32 Computational efficiency (twenty-element alloy) 120  
A.33 MPA-0: Scaling up with the Alexandria dataset 122  

B Benchmarks 125  
B.1 Phonons 125  
B.2 Bulk and Shear Moduli 128  
B.3 Cohesive energies 129  
B.4 Atomization energies and lattice constants of solids 130  
B.5 Reaction barrier heights 133  
B.6 Homonuclear diatomics 134  

C Training Methods and Data Exploration 135  
C.1 Training protocol 135  
C.2 Fine-tuning protocol 137  
C.3 Exploration of the training data 141  
C.4 Similarity analysis 146  

D Uncertainty quantification 146  
D.1 Theory and implementation 146  
D.2 Distribution of errors in the validation set 147  
D.3 Case studies 147  
D.4 Uncertainty Calibration 149

## A Further Applications

## A.1 Self-interstitials in silicon

![](images/772d3a8861a4532bd83c8bd715895d3817e2ce2b83898ab4bf88fa3a3cea4d8f.jpg)

![](images/f92fc5a893034679b3e4534b315ef0e65634b3d5c55e60a583a1b1c599c86415.jpg)  
Figure S1: Single- (I ) and di-interstitial $\left( I _ { 2 } \right)$ defects in silicon. Left: Nudged elastic band paths between two metastable sites with a subset of images shown (black dots). Right: Difusion coeficient against inverse temperature and Arrhenius laws with migration energy $E _ { \mathrm { m } }$ and phonon instability temperature $T _ { \mathrm { c r i t } }$

Di-interstitial silicon $\left( I _ { 2 } \right)$ constitutes a test case for the transferability of MACE-MP-0 to point defects in a periodic lattice. In the following, self-difusion coeficients D and interstitial migration energies $E _ { \mathrm { m } }$ are obtained from MD simulations without a D3 dispersion correction. Consistency tests with a $( 6 4 + 2 )$ -atom silicon structure from $( 1 5 \% )$ relaxed with the PW91 functional are performed. Relaxing with MACE-MP-0 showed no change in energy at a force tolerance of $0 . 0 5 \mathrm { e V } / \mathrm { \AA }$

The $I _ { 2 }$ structure was generated by relaxing a (216 + 2)-atom diamond structure with lattice constant 5.4 Å. After running NVT MD, the distance to the closest lattice site for each atom was plotted. The interstitials propagate consistent with the accepted mechanism (155). Isolating the trajectories of the point defect shows a characteristic jump length corresponding to expected jumps between stable sites.

At temperatures below 700 K, the interstitials almost exclusively remain bound in a state corresponding to the ground state with $C _ { 1 h }$ symmetry (156) and transition between symmetry-equivalent ground states. At higher temperatures, higher-energy states are sampled in which the interstitials separate into tetrahedral interstitial states, lying at a higher energy 0.3 eV (Fig. S1). We calculate D from the mean-square-displacement (MSD) of all atoms in the unit cell (157). The fit to the Arrhenius law (Fig. S1) gives $E _ { \mathrm { m } } = ( 0 . 3 6 \pm 0 . 0 7 ) \mathrm { e V }$ in agreement with (158) and (159).

The above calculations were repeated for a single interstitial $\left( I _ { 1 } \right)$ in a 64-atom cell. The interstitial predominantly occupies the tetrahedral state and transitions between symmetry-equivalent states via the split ⟨110⟩ state. While these states are expected, the occupancy of each state shows larger deviations from those reported in (157). Figure S1 shows a nudged elastic band (NEB) between two tetrahedral interstitial sites via a ⟨110⟩ split interstitial site, from which an energy barrier of 0.6 eV is calculated. Repeating the MD simulations at several temperatures (Fig. S1) gives $E _ { \mathrm { m } } = ( 0 . 5 3 \pm 0 . 0 6 ) \mathrm { e V }$ , in agreement with LDA (157). While the prefactor is strongly system-dependent (160), the migration energy is an intrinsic property of the energy landscape and may be compared with other calculations. However, the finite system size and the interaction between interstitials results in the diference between the single- and di-interstitial migration energies.

MACE-MP-0b3 displays the correct qualitative dependence of the phonon instability temperature $T _ { \mathrm { c r i t } }$ on interstitial density (fig. S1). Specifically, $T _ { \mathrm { c r i t } } = 1 4 0 0 \mathrm { K }$ of the (216 + 2)-system, which has an interstitial density of approximately 0.9%, is lower than the melting temperature of $( 1 4 4 9 \pm 1 0 )$ K calculated for cubic diamond silicon with PBE (161). A further decrease to $T _ { \mathrm { c r i t } } = 1 2 0 0 \mathrm { K }$ is observed for the (64 + 1)-system, which has a larger interstitial density of 1.5%. However, the phonon instability temperature for the (64 + 1)- system, calculated with LDA, is 1473 K (157), which MACE-MP-0b3 consequently underestimates. The melting points and phonon instability temperatures are expected to have a dependence on the exchangecorrelation functional.

## Similarity statement

The MP dataset contains 41 pure silicon structures, including the diamond structure but no self-interstitial defects.

## Performance summary

Silicon interstitials display the correct set of local minima, while their relative occupancy at finite temperature is not correct. The predicted activation energies for self-difusion of the single and di-interstitials are consistent with previous force field and DFT calculations. The dependence on interstitial density is at least qualitatively correct, whereas the phonon instability temperature of the single interstitial system is too low by about 20 %.

## Fine-tuning

![](images/4482a56174b77adc239cc66c3388dc5ccbbb1e909c2959147b5a223016f03519.jpg)

![](images/e171bd4c0421b17ceeee8799796f58a5244a2d409544407d14e7c381ccaed219.jpg)  
Figure S2: Results for the finetuned model. Plots are the same as in Fig. S1.

Fine-tuning was performed on 100 configurations sampled from an MD trajectory at 1800K from the $I _ { 2 }$ system. Fig. S2 shows the NEBs and difusion coeficients, recomputed with the finetuned model. The barrier heights of all NEBs have increased. The migration energy for $I _ { 1 }$ has increased to $E _ { \mathrm { m } } = ( 1 . 2 3 \pm 0 . 1 2 ) \mathrm { e V } .$ in agreement with the increase in barrier height. However, this is significantly larger than the LDA value in (157). For $I _ { 2 } ,$ the migration energy has not changed, within the error, and remains consistent with the barrier height. Finally, we note that the phonon instability temperatures for $I _ { 1 }$ and $I _ { 2 }$ are now above the melting temperature of cubic diamond silicon calculated with PBE (161).

## A.2 Amorphous silicon from melt–quench simulations

a  
![](images/efb85944f705dceb71a147a3a1bc212beee70b5756f55b53a87ec4c8d00bcfbd.jpg)

![](images/6f18a989c9d4b9fff4f86ca9529e9ada322e7afd3d737147a351e216c0d7acb6.jpg)

![](images/739806e659a05b86806cad8926f933e51ac511b6df52ba88b08405175feef4c7.jpg)

b  
![](images/92099420ef0a32eab90c677eeba60e66d5b336a9e5027116941ba8cb1584f648.jpg)

c  
![](images/b74ac136155b6e1c36069a36fd60756762c257528bf3543b37eb8ced7cf4478a.jpg)

![](images/cd485aa9da83b0e2efed0e9e5b259e75e6d8c42dec84571b32c2f6452d18d4bf.jpg)

d  
![](images/f807d1be0d3d4b5ff85a3d6c78f616c7da4cdbfa76ad010cc77a6149ea5ab8ce.jpg)

e  
![](images/7edfb220268f96762b2ab97c8799cb8c25e959352e986d16a050a5ac1c866bd5.jpg)

f  
![](images/293f21c841c0d7e6fe32303fd3a4584f04f91630f30752ebba60ea696872b121.jpg)  
Figure S3: Amorphous silicon. We characterise structural models of amorphous silicon simulated by melt-quenching using MACE-MP-0b3 and benchmark against the well-established Si-GAP-18 model (154). (a) Evolution of selected properties during the quench simulations: temperature (left), density (center), and average coordination number, defined using a bond-length cutof of 2.85 Å (right). (b) Amorphous silicon structure generated using the MACE-MP-0b3 potential, where atoms are color-coded by coordination number. (c) Excess enthalpies (∆E) relative to diamond-type silicon, computed using Si-GAP-18 (left) and MACE-MP-0b3 (right), for relaxed snapshots from simulations with either potential. (d) Coordination count, where the black crosses represent a study of a 100,000-atom system driven by Si-GAP-18 (162). (e) Bond-angle distribution, where the dashed line is the equilibrium 109.5<sup>◦</sup> angle for tetrahedral environments. (f) Ring-size distribution.

Amorphous silicon (a-Si) is a prototypical disordered material and has served as an example of both the physical and chemical insight aforded by machine-learned potentials (162, 163) and as a challenging benchmark for the development of new methodology and potential models (21, 154, 164).

Here, we assess the performance of the MACE-MP-0b3 potential on standard melt-quench simulations, and compare it to the well-established Si-GAP-18 potential, a general purpose GAP model for Si (154), that has been extensively validated in previous literature (162,163,165). We perform melt-quench simulations of

512-atom systems quenching from the liquid state at 1400 K to the amorphous state at 300 K at a rate of $1 \times 1 0 ^ { 1 2 } \mathrm { K / s }$ , for a total of 1100 ps. The simulations were run in LAMMPS (166), in the NpT ensemble using a Nosé-Hoover thermostat and barostat with a time step of 1 fs. A well-equilibrated liquid starting structure was generated by annealing a random hard-sphere model at 1400 K for 10 ps using Si-GAP-18. The protocol was repeated three times for each model to assess the variability in predictions.

Fig. S3 (a) presents the temperature, density and average coordination within a cutof of $2 . 8 5 \mathrm { \AA }$ as a function of the progress of the quench simulation. The density of the liquid structure stays constant for the Si-GAP-18 model, but increases slowly to around $2 . 6 5 \mathrm { g } / \mathrm { c m } ^ { 3 }$ for the MACE-MP-0b3 model, above the experimental density of liquid Si at $2 . 5 7 \mathrm { g } / \mathrm { c m } ^ { 3 }$ (167). When quenched from the liquid state, Si undergoes a vitrification transition that is accompanied by a sudden decrease in density and concomitantly by a decrease in the average atomic coordination number, as the highly-coordinated metallic liquid transforms into the mainly four-fold coordinated semiconducting a-Si. The MACE-MP-0b3 model predicts a glass transition temperature around 600 K, compared to around 1050 K for Si-GAP-18, and experimental observations of around 1000 K (168, 169). Hence the MACE-MP-0b3 model appears to overstabilise the liquid phase below the experimental glass transition temperature. After the transition, the resulting bulk structures are mostly fourfold-connected, with average densities of 2.266 $\mathrm { { g } / \mathrm { { c m } ^ { 3 } } }$ for Si-GAP-18 and $2 . 2 3 3 \mathrm { g / c m ^ { 3 } }$ for MACE-MP-0b3, close to the experimental density of 2.285 $\mathrm { { g } / \mathrm { { c m } ^ { 3 } } }$ (170).

The final structure from one of the three quench simulations driven by MACE-MP-0b3 is presented in Fig. S3 (b), where the Si atoms are color-coded by coordination numbers. This confirms the insight from Fig. S3 (a), which is that the majority of atoms are 4-fold coordinated, with some 3- and 5-fold coordination defects.

We further compare the excess energies (∆E), calculated relative to crystalline diamond-type silicon (dia), as shown in Fig. S3 (c). These values were computed by taking structural snapshots throughout the quench and relaxing them either with Si-GAP-18 (left) or MACE-MP-0b3 (right), similar to Ref. (165). Both Si-GAP-18 and MACE-MP-0b3 show small energy fluctuations between individual runs for the Si-GAP-18 simulations, while MACE-MP-0b3 had some minor variability in each run. MACE-MP-0b3 predicts the same overall trend in energies as Si-GAP-18, but the energy predictions have an ofset of around $+ 0 . 0 5 \mathrm { e V } / \mathrm { a t }$ for the liquid structures, while the predictions from both models on the amorphous structures are very close. The final structures quenched by MACE-MP-0b3 have a higher energy $\left( 0 . 1 8 \mathrm { e V } / \mathrm { a t } \right)$ than those quenched by $\mathrm { S i { - } G A P { - } 1 8 ~ ( 0 . 1 6 ~ e V / a t ) }$ . This compares to a previous result of $0 . 1 4 \mathrm { e V } / \mathrm { a t }$ t for a 4,096-atom system quenched at a rate of $1 . 0 \times 1 0 ^ { 1 1 } \mathrm { K / s }$ driven by Si-GAP-18 (165) and the experimental excess enthalpy of a-Si after deposition and annealing of 0.14 eV/at (171). The present quench rate is one order of magnitude faster, hence higher average enthalpies and variability can be expected. Nonetheless, the excess enthalpies predicted by MACE-MP-0b3 are qualitatively in the correct ballpark, viz. slightly above the corresponding crystalline phase.

Probing the short range order of the structure, Fig. S3 (d) presents the distribution of Si coordination, averaged over all three repeats for each model. While the Si-GAP-18 structures present fewer than 2% of 3- and 5- fold defects, the MACE-MP-0 structures features around 4% of coordination defects, mostly 5-fold coordinated atoms, but also 2-, 3- and 6-fold defects in smaller concentrations. The 100k-atom simulations in Ref. (162) predicted well-relaxed a-Si to contain on the order of 1.5–2% of defects, consistent with the 4,096-atom simulations of Ref. (165). Faster quenching leads to higher defect counts, as seen from the Si GAP-18 results in Fig. S3, whereas the overall defect count predicted by MACE-MP-0 is still notably higher than that of Si-GAP-18 at the same quench rate. Another measure of the quality of the short-range structure is the bond angle distribution, shown in Fig. S3 (e), where both distributions appear very similar, but for a small feature at $6 0 ^ { \circ }$ for the MACE-MP-0 structures [arrow in Fig. S3 (e)].

Finally, we assess the quality of the medium-range order of the network using shortest-path ring statistics with the matscipy package (172), depicted in Fig. S3 (f). The distribution of m-membered rings is very similar for both models, but the MACE-MP-0 structures have an increased count of small $( m < 5 )$ and large $( m > 7 )$ rings, with the presence of $m = 3$ rings that supports the feature in Fig. S3 (e) at $6 0 ^ { \circ }$ and the cluster of 5-fold coordinated atoms in Fig. S3 (b).

## Similarity statement

The MP dataset includes 41 diferent silicon-only structures, however, many of them are very high-density (high coordination number) or crystalline (all 4-fold). There were no cases of wide coordination number distribution, as seen in liquid Si – however, we found 5 unique a-Si structures (with 100 atoms each) with a mix of slightly higher and lower coordination numbers, providing information about a-Si. Based on a UMAP analysis, the closest structures in the training set are mp-1244971, mp-1245242 and mp-1245041. To help with visualization, we provide amorphous-silicon.json on chemiscope.org.

## Performance summary

The model performs reasonably well for the description of the melt–quench process, leading to good-quality a-Si structures, albeit markedly underestimating the vitrification temperature and the excess enthalpy and overestimating the number of 5-fold coordinated atoms compared to a domain-specific ML potential.

## A.3 Amorphous carbon

a  
![](images/f8cd0e7a24cda39fc945cb87a84a7000f41ffa526c923b0b43af5da5034fdbce.jpg)  
b

![](images/23cc39fd5ce5279636242e80a5ea7d17a17801cafda6f4d7a0249e709076600d.jpg)

C  
![](images/20977b1ed13254f36b5a981f7ebb22e1328c2aca92f8942b41f020a6e35df3fa.jpg)

d  
![](images/1f1982fe7aa5e7f178174a1b21bf16a09ec0756bfae63858a8b1672d22b3d79b.jpg)

![](images/83d5217ccfc0744da425a9605f498af32be4479087c25e1832229392890142d6.jpg)  
f

![](images/48f3fc0bf43443c254cadd84b737ead8d2788a649c7a2a31a64d59f7304a8876.jpg)

![](images/5c2ed0c5bedf8e7ee8f4c91d98e2bf079cc2721714038187f8fa19251b9d34f9.jpg)

h  
![](images/eb211e2582fa7d632d400dd4c3d73eece0ff9a5833598508e2251d160350df99.jpg)  
Figure S4: Amorphous carbon. (a) Count of $\mathrm { s p } ^ { 3 }$ (fourfold coordinated) carbon atoms in melt-quenched carbon structures as a function of density. The results obtained with the MACE-MP-0b3 model are compared to computational and experimental data compiled in Ref. (173) and references therein, as well as Refs. (174) and (175). (b–c) 4,096-atom structures generated using the MACE-MP-0b3 potential. (d) Results from 25 × 200 atom graphitisation simulations spanning relevant temperature and density ranges, similar to Ref. (176). The structures in panels (b–d) are colour-coded according to coordination numbers as indicated in the legends. (e) Shortest-path ring size count for 4,096-atom low-density structures as determined using matscipy (172). (f) Coordination number count for 4,096-atom low-density structures. (g–h) Same as panels (e) and (f) but for high-density structures. The results in panels (e–h) are shown for a C-GAP-17-driven simulation (gray) and for a comparable simulation driven by the MACE-MP-0b3 potential (red).

## A.3.1 Melt–quench simulations

Carbon forms many diferent crystalline and amorphous modifications. The structural diversity of amorphous carbon (a-C), characterised by the simultaneous presence of three-fold coordinated $\left( \mathrm { s p } ^ { 2 } \right)$ and four-fold coordinated carbon atoms $\left( \mathrm { s p } ^ { 3 } \right)$ , makes it a challenging system for both classical and ML force fields (177, 178). The correct description of its growth mechanism has been among the early successes of ML-driven materials modeling (179).

We assess the accuracy of the MACE-MP-0 model in reproducing the structural complexity of amorphous phases by plotting the concentration of four-fold coordinated atoms $\left( \mathrm { s p } ^ { 3 } \right)$ as a function of density in Fig. S4. To generate amorphous structures with a given density with the MACE-MP-0 model, we perform meltquench simulations. We start by melting diamond structures at a given density by running NVT simulations at 8000 K for $3 \mathrm { p s }$ . We then perform a fast quench, reducing the temperature from 8000 K to 300 K at a cooling rate of $1 0 0 0 \mathrm { K / p s }$ . Finally, we optimize the geometry with LFBGS to obtain the final structure and determine the count of $\mathrm { s p } ^ { 3 }$ atoms using a bond-length cutof of 1.85 Å. We observe in Fig. S4 that the MACE-MP-0 model predictions reproduce the trend observed in both the DFT $( 1 \% )$ and the experimental data extracted from (173). We also see good agreement with results of quenches using the carbon ACE reported by Qamar et al. in Ref. (175), and using C-GAP-17 reported in Ref. (174), noting that both potentials had been specifically trained on large carbon datasets.

## A.3.2 Graphitisation

MACE-MP-0 was used for two annealing runs for simulation cells containing 4096 atoms at low density $\mathrm { ( 1 . 5 g / c m ^ { 3 } ) }$ and high density $\mathrm { ( 3 . 5 g / c m ^ { 3 } ) }$ , respectively. The low-density simulation was run at 2000 K and the high-density simulation was run at 4000 K. Additionally, 25 × 200 atom annealing runs spanning from 2000 to 4000 K and 1.5 to $\mathrm { 3 . 5 g / c m ^ { 3 } }$ were conducted to explore a finer grid of parameters. Both 4,096-atom structures were compared to structures generated using C-GAP-17 using the same protocol, which was also used recently for an “on-the-fly” generated GAP potential (176). The protocol has two stages. The goal of stage I is to prepare the starting configuration for the annealing in stage II, and it begins with a random structure with a hard-sphere constraint of $r _ { m i n } \ge 1 \mathrm { \AA }$ and equilibrating it at9000 K for $4 0 \mathrm { p s }$ , followed by cooling to 5500 K over 40 ps and subsequent quenching to 300 K over 10 ps. The structures are then held at 300 K over 50 ps before being rapidly heated up to the annealing temperature over $1 0 \mathrm { p s }$ . This concludes stage I. In stage II, the structure is annealed at 2000 K or 4000 K for 350 ps using a time step of 1 fs. We used C-GAP-17 to perform stage I because MACE-MP-0 was found to be unstable at 9000 K.

For the low-density case, the structures generated by MACE-MP-0 in annealing simulations agree with the predictions of the established C-GAP-17 model in terms of overall trends (Figs. S4b and S4d). For more detailed insight, Fig. S4e shows the shortest-path ring distribution for the low-density structure, indicating that MACE-MP-0 predicts a greater number of 6-membered rings and fewer large rings for the low-density structure compared to C-GAP-17 (thus suggesting a higher degree of crystallinity in the MACE-MP-0 prediction) – this might be correlated with the higher relative count of graphite versus amorphous-like structures in the training dataset, although further analysis is required.

Figure S4g shows poor agreement between MACE-MP-0 and C-GAP-17 in terms of ring count for the high-density structure. Whereas annealing with C-GAP-17 led to a partly crystallised structure under the conditions chosen (indicated by the large abundance of 6-membered rings, as are found in the diamond structure), the MACE-MP-0b3 model gave rise to a highly disordered structure – this is evident from a visual inspection of Fig. S4c, and reflected in the ring-count plot in Fig. S4g showing a notable number of (presumably strained) 3-membered rings as well as larger ring sizes of $> 7 .$ . In other words, the MACE-MP-0b3 appears to fail to describe the crystallisation in this case (we note that a partially ordered structure was obtained in a 200-atom simulation at 3000 K but not at 4000 K at the same density; Fig. S4d). Finally, Figs. S4f and S4h show the coordination number for both 4,096 atom structures. MACE-MP-0b3 leads to more $\mathrm { s p } ^ { 2 }$ environments and fewer sp and $\mathrm { s p } ^ { 3 }$ environments compared to C-GAP-17 (again likely consistent with a higher degree of crystallinity, as suggested by the ring count in Fig. S4e). In the high-density 4,096- atom structure obtained with MACE-MP-0b3, a notable amount of 5-fold coordinated atoms are observed, on the order of about 10% – a behaviour that would not be expected in a simulation of carbon at diamond-like density.

We note that these issues are not expected to be a fundamental shortcoming of the MACE architecture: we show that training on a wider-ranging dataset with more crystal structures like the Alexandria dataset (which notably has no amorphous structures) results in a model, MACE-MPA-0, that describes the structure of amorphous carbon in better agreement with C-GAP-17 at high and low density, as shown in the section dedicated to the MACE-MPA-0 model (A.33).

## Similarity statement

The MP dataset contains 89 diferent all-carbon structures, most of which correspond to diamond and related stacking polytypes (lonsdaleite-like and more complex ones, all purely sp<sup>3</sup>-bonded), as well as graphite in various forms. These structures include a range of mixed configurations with $\mathrm { s p } ^ { 2 } / \mathrm { s p } ^ { 3 }$ coexistence – the latter is expected to be critical for a correct description of a-C. The dataset also contains a number of compressed and defective fullerene configurations, with one of those cells containing sp-, $\mathrm { s p } ^ { 2 } -$ , and $\mathrm { s p } ^ { 3 } .$ -like environments, and a few hypothetical allotropes (notably “T-carbon” and a cubane-motif-based form, representing 3- and

4-membered shortest-path rings, respectively). In essence, the dataset does contain relevant carbon environments but does not contain a significant share of highly disordered carbon configurations. Based on UMAP analysis, we find that the closest structures in the training set are mp-568028 and mp-568806. We provide amorphous\_carbon.json to help visualize the interactive UMAP on chemiscope.org.

## Performance summary

The MACE-MP-0 model correctly captures the $\mathrm { s p } ^ { 3 }$ content as a function of density in melt–quench simulations. Detailed analysis of long-annealing simulations shows qualitative agreement with a purpose-trained ML force field for low-density a-C graphitization and poor agreement for high-density annealing.

## A.4 Ceria nanoparticles

![](images/a137c5315f70bccf61e60d81e76e81b5ab8b488b7b0ed35355a68293aa279eb5.jpg)  
Figure S5: Size-dependent formation energies for diferent shapes and stoichiometries of ceria nanoparticles (NPs). Left panel: Results calculated with the MACE-MP-0 model, which was not trained on any data from ceria surfaces or NPs. Right panel: Independent validation data from PBE+U calculations. The NP images are just illustrations; the optimized structures from MACE-MP and DFT are compared in more detail in Fig. S6. The formation energy is calculated with respect to stoichiometric bulk $\mathrm { C e O _ { 2 } }$ (and gas-phase $\mathrm { O _ { 2 } }$ molecules as needed).

Cerium oxide (ceria, $\mathrm { C e O _ { 2 } ) }$ is a reducible metal oxide with intriguing chemical and physical properties, and important technological applications especially for nanostructured ceria. Experiments in the literature have for example shown that the oxygen storage capacity (OSC) of ceria at the nanoscale is strongly shapeand size-dependent.

Behind the versatile usage of ceria lies one overriding feature, namely, its exceptional reduction-oxidation (redox) properties enabled by the duality of the cerium ion $( \mathrm { C e } ^ { 4 + } \longleftrightarrow \mathrm { C e } ^ { 3 + } )$ . It is generally a formidable task to try to mimic interactions, structure and energetics simultaneously for a compound like ceria without having access to explicit electrons. In earlier work (180), we constructed a reactive interaction model using the ReaxFF modelling framework (181) with the aim of handling stoichiometric and partially reduced ceria bulk, surfaces, and nanoparticles (NPs). The model was based on a training set of DFT calculations for a large number of ceria systems in various forms and configurations (bulk, clusters, surface systems; stoichiometric as well as reduced systems). With some exceptions that model performed very well. In the present study, instead, our forcefield is MACE-MP-0, where the content of ceria in the training set is only bulk structures, namely exactly 18 bulk polymorphs (stoichiometric or partially reduced).

Here we assess the ability of the MACE-MP-0 model to describe small ceria nanoparticles of diferent shapes, sizes and reduction degrees without the training ever including any ceria NPs or surfaces. The optimized NP structures/shapes as well as their formation energies (with respect to stoichiometric bulk $\mathrm { C e O _ { 2 } }$ and gas-phase $\mathrm { O _ { 2 } }$ as needed) will be assessed.

The left panel in Fig. S5 shows the MACE-MP-0 results for optimized particles up to 140 formula units: stoichiometric tetrahedra, stoichiometric truncated octahedra, and perfect octahedra (which are partially reduced by virtue of their shapes). The bottommost curve pertains to “supercharged” NPs, i.e. perfect octahedra that are decorated with oxygen molecules. The right panel shows the corresponding results from independent reference calculations at the DFT (PBE+U) level, taken from Refs. (180, 182)

The agreement between the energetics in the two panels in Fig. S5 is good overall, which is satisfying. However, we note that as far as structures are concerned, the MACE-MP-0 model (leftmost panel of Fig. S6) is unable to distinguish between $\mathrm { C e ^ { 3 + } }$ and $\mathrm { C e ^ { 4 + } }$ ions, both of which should in fact be present in a partiall reduced perfectly octahedral ceria nanoparticle. This deficiency of the MACE-MP-0 structure is evident from a comparison with the independent electronic PBE+U calculations in the rightmost panel of Fig. S5, labelled $\mathrm { ^ { 6 4 } D F T + U ^ { 5 } }$ . Such calculations involve a Hubbard correction which enforces a stronger and more adequate localization of electrons at $\mathrm { C e ^ { 3 + } }$ sites than what is achieved by standard PBE without U, which is the DFT method used in the Materials Project for ceria. The presence of both $\mathrm { C e ^ { 3 + } }$ and $\mathrm { C e ^ { 4 + } }$ ions in the PBE+U results is seen to lead to local relaxations of the nearest-neighbour oxygen ions around the Ce ions, resulting in symmetry breaking of the NP; see for example the lack of symmetry with respect to the NP edges in the rightmost panel.

Neither the proper local relaxation nor the symmetry breaking, both seen in the PBE+U results, is captured by the MACE-MP-0 model. On the other hand, the middle panel of Fig. S6 shows our PBEoptimized results for the same NP. The structural similarity between the MACE-MP-0 result and the PBEoptimized nanoparticle is evident.

## Similarity statement:

There are altogether $1 8 \ \mathrm { C e O _ { 2 } }$ and $\mathrm { C e O } _ { 2 - \mathbf { x } }$ bulk structures present in the MP dataset. No examples of stoichiometric or reduced ceria surface structures or ceria nanoparticles are present in MP.

## Performance summary

Broadly correct prediction of the energy of nanoparticles as a function of size, including overoxidised particles, with respect to reference DFT results.

Average Ce—O coordination distance

![](images/335ba2596bb77a9dd7af726541490a431cb78752d7a3b44f7ee9e9daf077440c.jpg)  
Figure S6: Optimized structures of the perfect $\mathrm { C e } _ { 4 4 } \mathrm { O } _ { 8 0 }$ octahedron with three diferent methods: MACE-MP-0, PBE, and PBE+U. The purpose of the figure is to highlight the “pattern of distances” rather than quantitative values. The large spheres are the Ce ions (regardless of charge), and the small red spheres are oxygens. The colour scheme indicates the optimized interatomic distances in the following way: for each Ce atom, the distances to its O neighbours in the coordination figure of nearest-neighbours is measured and the average value is reflected in the colour of the sphere. Light blue indicates a short average Ce–O distance, dark blue indicates a long average Ce–O distance. The distance scale is shown in the colour bar to the right which covers the range from 2.0 Å to 2.5 Å.

## A.5 Inorganic halide perovskite

![](images/16d871e1b84ab0a1339ee62495b7c5a6b1b6ab1019d93b2d277a2e80dc46df29.jpg)  
Figure S7: Variation of pseudo-cubic lattice parameters with temperature for $\mathrm { C s } \mathrm { P b } { \mathrm { I } } _ { 3 } .$ The MACE-MP-0 model is compared to experimental data reported by Even and co-workers (183) and an atomic cluster expansion (ACE) model trained for this material $( 1 8 4 )$ . Inset shows an illustration of the system used to calculate the lattice constant dependence on temperature.

Halide perovskites have been shown to exhibit subtle phase transitions and long-range structural correlations. The MACE-MP-0 model has been applied to these systems by predicting phase transitions in the inorganic perovskite $\mathrm { C s } \mathrm { P b } { \mathrm { I } } _ { 3 } .$ This material shows two solid-solid phase transitions between room temperature and 600 K, both of which involve small rotations of the octahedral units and accompanying changes in pseudo-cubic lattice parameters (183).

To analyze these transitions, we ran constant pressure simulations of a 14000 atom supercell with a slowly varying temperature. Figure S7 shows the variation in pseudo-cubic lattice parameters with temperature, compared to experimental data. These data were obtained from a 3 ns simulation during which the temperature was raised from 350 K to 550 K. The MACE-MP-0 model correctly predicts the qualitative nature of both phase transitions. There is a shift in both the transition temperatures and the average lattice constant, which has also been observed in other studies of these materials with DFT $( 1 8 4 )$ . It is also known that the choice of exchange-correlation functional has a large efect on transition temperatures for these materials (185, 186).

## Similarity statement

There are 57 structures in the MP dataset containing some combination of $\mathrm { C s } ,$ , Pb and I, without other elements. Of these, 5 structures contain all three of these elements in diferent compositions spanning several phases of this material. Based on UMAP analysis, these 5 structures are close to the training dataset. In particular, the cubic and orthorhombic phases which are studied in this example are present. Several simila structures with Br replacing I are also in the training set.

## Performance summary

Both structural phase transitions and their transition temperatures well captured, and the 10% discrepancy in the latter with respect to experimental values is likely due to the PBE functional.

## Fine-tuning

Fine-tuning was performed using 100 configurations sampled randomly from the database used in reference (184), wherein an ACE model was constructed specifically for studying phase transitions and nanostructural features of CsPbI and the LDA exchange correlation functional was used. This database was obtained by running NPT and NVT MD of the material at a range of temperatures. Figure S7 compares the predictions of the lattice constant variation from the MACE-MP-0 foundation model to that of the finetuned model, and the ACE model trained in reference (184). One can see that the model prediction is shifted substantially towards that of the ACE model.

(a)  
![](images/87f5aee2b5d20299faa699fec386f96ade5f459cde5d69562a5f69fca1823ade.jpg)

(b)  
![](images/37c632290f45efbdd0eedd8e123fcb197732a25dd55010b2b2b2823f22df7591.jpg)

(c)  
![](images/a1265b380c5213b53526469c6cb4c7eb48f021c7eb5a5ffb4bec3e2215ef40e7.jpg)

(d)  
![](images/566b51734e8ef96141f551c5f5cff805f5517065cc40a8b8ec2aa74d9ec1d69a.jpg)  
Figure S8: (a) Four selected HOIP structures (187–190) with CCDC deposition numbers given below each structure. (b) Force parity and (c) energy parity plots, with samples taken from MD trajectories using both the MACE-MP-0 and a version fine-tuned on 159 configurations, and compared directly with the corresponding DFT values. (d) The MD trajectories for 159 compositions for 10 ps in NPT ensemble at $T = 3 0 0 ~ \mathrm { K }$

Hybrid organic-inorganic perovskites (HOIPs) (191) are a promising class of perovskites that have been studied extensively due to their strong chiral response, optical absorption, high carrier mobility. However, the most-studied three-dimensional $\mathrm { M A P b I _ { 3 } }$ sufers considerably from low stability (192). Two-dimensional HOIPs have the advantages of enhanced stability and structural tunability, which makes them candidates for promising applications in photoluminescence (PL), solar cells and light emitting diodes (LEDs) (193). However, 2D HOIPs are computationally expensive to examine using DFT because of their complicated unit cells formed when the organic cations separate the inorganic layers in (100) direction, giving the modified general formula $\mathrm { A } ^ { \prime } { } _ { m } \mathrm { A } _ { n - 1 } \mathrm { B } _ { n } \mathrm { X } _ { 3 n + 1 } ,$ corresponding to n layers of the 3D-parent $\mathrm { A B X _ { 3 } }$ structure, separated by a layer of A’ organic cations that carry either a single charge (m = 2) or two charges $( m = 1 )$ ; the diversity of these systems can be seen in Fig. S8a.

Using MACE-MP-0, we investigated a set of 159 experimentally synthesized 2D HOIPs from the Cambridge Structural Database (none are in the MP) with $\mathrm { B } = \mathrm { P b }$ and X = Cl, I, and Br. The organic cations (A’ and A) are comprised of only the elements C, H, N and O, with either a +1 or +2 charge. MD simulations were performed within the NPT ensemble using MACE-MP-0 with the D3 correction at a temperature of 300 K and pressure of 1 atmosphere for 10 ps. For all the 159 MD the trajectories remain stable and reach equilibirum in about 3 ps (Fig. S8a. No bond-breaking or surface cleavage between the organic/inorganic layers occurred. To test the accuracy of the model, we applied it to a set of 3,007 configurations drawn from a recent study of HOIPs (194), also sampled from multiple MD trajectories, with the errors in forces (RMSE = 137 meV/Å) and energies (RMSE = 35.9 meV/atom) (Fig. S8b and c).

To fine-tune the model, a total of 159 configurations (one per composition) was randomly sampled from the MD trajectories. The errors in forces and energies are significantly reduced to 51 meV/Å and 6.7 meV/atom, and are similar to the errors reported in (194). However, in that study, the training procedure required 2457 configurations from MD trajectories, about 15× more than what is used in the fine-tuning in this study.

## Similarity statement

In the MP training set, there are in total 398 structures with PbX (X: Cl, Br, I), and 1627 structures with organics made of the elements C, H, N and O. Based on UMAP analysis, we observe that some have similarities in environments to the MP training set, but only 22 structures have a mixture of PbX and CHNO. From these, there are 14 3D HOIPs in which 12 of them have methylammuniumm (MA) as the organic cation, 3 0D HOIPs, and 4 cases of non-perovskite systems. In the MP, there is one 2D HOIP, which is the most similar to our dataset (mp-1194995), but this structure was not in the our dataset.

## Performance summary

Stable NPT MD at ambient conditions for all 159 2D hybrid perovskite materials.

## A.7 Protein Dynamics and Stability

![](images/af6c70edd150c1d5a0c4ebd0636b2348970b122494646dc7a123f431030558cb.jpg)  
Figure S9: Plot of the radius of gyration (Å) versus the time of simulation (ns) for the three simulations performed on Chignolin (PDB: 1UAO) and Chignolin mutant (PDB: 5AWL) with both MACE-MP-0b3 and the fine-tuned (FT) version. The radius of gyration curves are smoothed with a running mean over 10 steps to better visualise their overlap. The "Unfolded" simulation trajectories start from an unfolded structure of Chignolin, the "Mutant" lines correspond to the simulations for the Chignolin mutant and "Folded" corresponds to the simulations that start from a partially folded structure of Chignolin. The red line corresponds to the computed radius of gyration for the PDB 1UAO structure.

Understanding the dynamics of proteins is crucial for deciphering their biological function, and remains a core challenge of computational chemistry. Machine learning potentials have the capability of modelling non-covalent interactions, which are key components of secondary and tertiary structures of proteins, due to the quantum mechanical data on which they are trained on. In this section, we perform simulations on the well-known engineered Chignolin peptide (PDB: 1UAO), an artificial prototype for the protein folding phenomenon. This study diverges significantly from the majority of studies discussed in this manuscript as we are employing a machine-learning potential trained on inorganic crystals for a biological purpose.

We perform three separate simulations for each trained or fine-tuned model:

• A simulation starting from a partially folded structure of Chignolin.

• A simulation starting from an unfolded structure of Chignolin.

• A simulation of a mutant of Chignolin (PDB: 5AWL) starting from its PDB structure which contains 12 crystallographic waters.

Representative starting structures for the folded and unfolded Chignolin were obtained from Ref (195), specifically the first (folded) and last (unfolded) geometries from the 9543 conformations sampled by replica exchange molecular dynamics. We protonate negatively charged residues (1UAO: ASP3, GLU5, GLY10 | 5AWL: ASP3, GLU5, TYR10) and remove the proton on GLY1 for 1UAO and on TYR1 for 5AWL. We are aware that the real stable state of Chignolin is non-neutral and solvated but this test is performed in a neutral environment as MACE-MP-0 was not trained with a charge-based loss and testing stability of the simulation is our primary goal. Simulations were performed at 300K for 1 ns at 1 fs time-step and a sampling frequency of 1 ps in the NVT ensemble using the Atomic Simulation Environment (ASE) package. The Langevin thermostat was employed with a friction coeficient of 10 $\mathrm { p s ^ { - 1 } }$ . MACE-MP-0b3 with the D3 dispersion correction was used for all simulations. Most simulations completed successfully in less then a day (elapsed-time) while one simulation ("Mutant") with the pre-trained MACE-MP-0b3 model took about three days.

We first analyse the results obtained from the pre-trained-only version of MACE-MP-0. From Figure S9 we can see that from its unfolded state (green line), Chignolin is quickly compacting at the start of the simulation and then maintains a stable radius of gyration, while the folding state (blue line) is maintained when starting from a partially folded state. Both simulations of Chignolin try to converge around the radius of gyration computed for the crystal structures 1UAO (red line), with the "Folded" simulation undershooting and the "Unfolded" simulation slightly over-shooting it. On the other hand, the Chignolin mutant (yellow line) shows a perturbed radius of gyration due to some of the crystallographic waters losing contact to the protein early on in the simulation. Note that the radius of gyration was computed considering all the system’s atoms. This was done to highlight any lack of stability in the simulation.

The simulations pursued with the fine-tuned (FT) model show improvements in terms of stability for the Chignolin Mutant (red line) as the crystallographic waters interact with the protein at any given time during the simulation. The unfolded Chignolin simulation (light-blue line) has an even faster formation of a compact protein structure compared to the pre-trained-only model, while the folded Chignolin simulation (purple line) is stable but has a shift towards a higher-average radius of gyration. To investigate this further, we performed a proton transfer analysis, shown in Figure S10.

On the left, we estimate the amount of proton transfers happening across time steps of each simulation. We use a simple distance-based detection to define the transfer of a proton. At every time step, we keep track of the closest heavy-atom neighbour of each proton. If in a time-step the proton has a new heavy atom neighbour with respect to the previous time-step and its distance to it is less or equal to 1.2 Å (resembling the fact that a bond has likely formed), then we increase the total transfer count by one. We observe a large number of proton transfers for the folded Chignolin and Chignolin mutant in the pre-trained MACE-MP-0, while none in the unfolded. The number of proton transfers drops drastically in the fine-tuned version of the model. In theory, we expect the transfers to be low as the system is neutralised and there are little to no water solvation shell with which the system could interact. Thus, it is clear that the fine-tuned model is closer to our expectations. This however might also mean that the fine-tuned model is biased towards weaker covalent and non-covalent interactions, which could also explain the higher radius of gyration observed in Figure S9 for all of the fine-tuned simulations.

We want to point out that some proton transfers are still observed in the Chignolin mutant even after finetuning. The proton transfer encountered happens between the neutralised COOH and NH functional groups of GLY1 and GLY10 of Chignolin. This is a typical case of acid-base chemistry where we would expect the proton to transfer from the more acidic carboxylic acid group to the basic amine group, forming a zwitterion in physiological conditions (i.e. neutral pH). Overall this small case-study shows the capability of MACE in modelling reactivity in molecular dynamics simulations. We point out that these observed processes of proton transfer cannot be observed with classical force fields as they are generally not parametrised for such efects. Moreover, we conclude that fine-tuning the pre-trained foundation model is overall necessary to find a better agreement with the experiment and realistic physicochemical behaviour. However, more real-world tests, which are out of the scope of this section, are needed to confirm that the model behaves correctly. Such tests would include a fully solvated system in physiological pH conditions and use of a better-tailored fine-tuning dataset.

## Similarity statement

The MP dataset encompasses only 99 structures exclusively composed of the elements hydrogen (H), carbon (C), oxygen (O), and nitrogen (N). Based on the UMAP analysis, the atomic environments of Chignolin and Chignolin mutant are clustered similarly to those of the filtered 99 structures (see Figure S11), which could mean that the environments of the training set are fairly similar to those of the test structures . However, after manual inspection, we observe that the filtered structures only resemble the protein under study by some functional groups such as carboxylic acid (-COOH), amino groups (-NH ), aromatic and amide groups. Some of the most similar structures are e.g. mp-998880, mp-1203308, mp-556151, mp-707289 and mp-1203544.

![](images/730e8b8359cbad8e414e8b826c0d24548a5740c28bd49fea628763079bf1d0ec.jpg)  
Figure S10: Histogram of protons transfers occurring during the 1 ns simulations. Total count of proton transfers throughout the simulation for each system.

![](images/60300fb2eeb6e4803143f4bd73e9b041c98213a593f5d1855b4115daffd725cc.jpg)  
Figure S11: Comparison of the atomic environments in the 99 filtered structure of the training data (blue dots) and in the Chignolin mutant structure (green dots) in the form of a UMAP plot. Insets of some local environments are shown for a few key functional groups of the protein (green circles) with corresponding similar clustered environments from the training set (blue circles)

## Fine-tuning

Fine-tuning of the MACE-MP-0b3 model was performed with 100 configurations obtained from the simulations done with the model itself. Specifically, 50 samples of the "Unfolded" Chignolin simulation with 25 in the first third of the simulation where the system is less compact and 25 in the rest of the simulation, 25 of the "Folded" Chignolin simulation and 25 of the "Mutant" Chignolin. For the latter, we only kept into account the water molecules that were interacting with the system and removed those that went towards very large distances from the protein center of mass (>20 Å).

## Performance summary

Most simulations performed showed no specific un-physical phenomena (e.g. no "explosions" are observed), however many proton transfers that can be deemed to be unchemical are observed for the pre-trained model. For a few systems, the radius of gyration is maintained or converges to the value computed from the PDB structures. However, we note that residues that were charged in the PDB structures were protonated, thus the experimental folding (i.e. formation of secondary structure) cannot be fully recovered in this context.

## A.8 Hydrogen combustion

![](images/c48b7da153efcba89cf3b5167d02c8355e910c164e1ae627c0d36351815ee3fb.jpg)  
Figure S12: Comparison of Heats of Reaction of Key Hydrogen Combustion Reactions with ReaxFF and Literature

Describing the complex reactivity in hydrogen combustion systems is a challenging task, often approached through thermodynamics via quantum mechanical (QM) calculations. However, accurately capturing kinetics in molecular dynamics simulations is hindered by the lack of a suitable transferable empirical force field, a dificulty compounded by the challenge of collecting experimental data in high-pressure, extreme explosion conditions. In this context, we compare our machine learning force field, MACE-MP-0, against the reactive classical empirical force field ReaxFF (196). ReaxFF model was created by fitting to an extensive QM dataset. The creation involved the identification of key reactions and components, and the collection of data on formation heats, reaction heats, and energy barriers, as well as computing bond stretching energies and valence angle distortion energies for all combinations of hydrogen and oxygen. In our study, the performance of MACE-MP-0 in describing these reactions is evaluated and compared to both ReaxFF and experimental values. It is important to note that MACE-MP-0 has not been specifically trained for hydrogen combustion reactions as the training data primarily comprises periodic representations of strongly bonded inorganic materials and a smaller fraction of molecular crystals; see appendix A.8.

As seen in Fig. S12, the ReaxFF model agrees well with experimental values (197) for heats of reaction, with an RMSE of 4.82 kcal/mol. The MACE-MP-0b3 model (green in the figure) that is used in almost all other examples, while qualitatively showing the right trend, is significantly less accurate (with an RMSE of 14.7 kcal/mol). It is interesting to note that this example is one of the very few cases where the original version of the foundation model, MACE-MP-0a (orange in the figure) does much better, with an RMSE of 6.6 kcal/mol (and its “large” version, with more free parameters, reaches the accuracy of ReaxFF). The latest version of the foundation model is significantly more stable in general than the original versions, due to better architectural choices. Nevertheless, this example shows that there is still more understanding to be gained, and in the future it should be possible to improve the out-of-the-box accuracy of the foundation model without sacrificing its stability. Furthermore, a detailed investigation of the accuracy of diferent foundation models would need to necessarily include a study of the accuracy of DFT and the exchangecorrelation functional that is used to generate the training data, rather than assuming that it is close to th experimental values. For example, the PBE functional has a mean absolute deviation of about 9 kcal/mo for a set of reactions relevant to hydrocarbon combustion (198).

We used Packmol (199) to randomly arrange a 1:1 fuel mixture comprising 128 $\mathrm { H _ { 2 } }$ and 64 $\mathrm { { O _ { 2 } } }$ molecules within cubic cells (side length, $\mathrm { a } = 2 5 { - } 4 2 \mathrm { \AA } )$ , yielding densities ranging from 0.05–0.25 $\mathrm { k g / d m ^ { 3 } }$ . Employing NVT simulations for 100 ps with the MACE-MP-0b3 potential, we tracked the evolution of $\mathrm { H _ { 2 } / O _ { 2 } }$ mixtures. Reactivity analysis focused on water formation, identified via pairwise cutofs derived from the first minima of the radial distribution function. The relationship between temperature/density variations in the fuel mixture and the water formation rate is depicted in Fig. S13a and Fig. S13c. We find qualitative agreement with the water formation curves of Ref. (196), with a max conversion of approx. 80 %.

## Similarity statement

We analyze the MPtrj training dataset for the key species in hydrogen combustion $( \mathrm { O _ { 2 } } , \mathrm { H _ { 2 } } , \mathrm { H _ { 2 } O } , \mathrm { H _ { 2 } O _ { 2 } }$ $\mathrm { H O _ { 2 } } .$ , and OH). These species are present as minority units in other structures, appearing in 2277, 1310, 1342, 232, 21, and 0 structures, respectively. We find 21 molecular crystals composed exclusively of $\mathrm { O _ { 2 } } .$ , 17 for $\mathrm { H _ { 2 } } ,$ 11 for $\mathrm { H _ { 2 } O , 2 }$ for $\mathrm { H _ { 2 } O _ { 2 } }$ . There are only eight structures made up of multiple key reaction species. UMAP analysis reveals only 2 MPtrj structures (mp-684678 and mp-1181087) with high similarity to frames within MD simulations.

## Performance summary

Heats of reaction show the right trend for 19 reactions. Chemically correct species produced during combustion, with final yield also consistent with reference methods.

a  
![](images/7322e92f5c92050e7d9da8cdc20d2360e89efd5aabbcc5f6deb36166cf170f46.jpg)  
c

b  
![](images/fd77c1e07afb26b972573f5c504fca7e5cac4a3fa2406518179b3cd83ec88a1e.jpg)

![](images/cd8e0001c07c89a8a7bb449e943717e8207ca3ae781edbe5c01af6f29005bbe2.jpg)  
Figure S13: Analysis and visualization of hydrogen combustion in MD simulations using the MACE-MP-0b3 potential. Water formation as a function of elapsed time for a range of (a) densities and (b) temperatures. (c) Representative snapshot during MD simulations, with key species highlighted. Note, although $\mathrm { { O _ { 3 } } }$ is not present in the particular simulation frame shown, it is occasionally observed in other simulations.

## A.9 Sulfur polymerisation

![](images/eeba16ad2bc7991a46a90f8a3af6fcb164e65c52a98162e04bfb4f026c7d122c.jpg)

![](images/143c5bdee5d0378bdb9d4b671ed07deb92e48b99ad64610acb761c1615e79c86.jpg)  
Figure S14: Elemental sulfur. Evolution of the cluster size as a function of temperature in a $2 0 \mathrm { p s }$ heat-up simulation with a linear increase in temperature applied over time. The pictures below are representative snapshots from the simulation, visualised in OVITO (200).

We ran a 20 ps NPT heat-up of a 128-atom structural model of elemental sulfur from 300 to 1400 K at 1 bar. At ambient pressure, experiments show that the molecular crystal formed of $\mathrm { S } _ { 8 }$ rings melts at 392 K and starts polymerizing at 432 K (201), forming large chains that result in a 4-fold increase in viscosity of the liquid. We can qualitatively reproduce this melting and chain formation with MACE-MP-0b3+D3 correction (Fig. S14). The simulated melting temperature does not exactly match the experiment, as expected for a very fast run with only 128 atoms – however, the simulation does qualitatively reproduce the onset of de-polymerisation with increasing temperature, where large chains break down into smaller ones. For these reasons, we can say that MACE-MP-0b3+D3 is at least qualitatively applicable to simulate the polymerisation of elemental sulfur starting from α-rhombohedral crystalline $\mathrm { S } _ { 8 }$ (with further work being required to test the quantitative agreement).

## Similarity statement

The MP dataset contains 31 structures that only contain the element sulfur. Based on UMAP analysis, we see that a large part of the atomic environments in the example system are similar to environments in the training data. The database contains geometry optimizations of sulfur crystals formed of rings with various sizes: 6 (mp-7), 7 (mp-557559), 8 (mp-77), 9 (mp-556269), 10 (mp-557031), 11 (mp-561370), 12 (mp-558014), 13 (mp-583072), 14 (mp-561513), 10x6 (there exists a sulfur crystal form comprised of $\mathrm { S } _ { 1 0 }$ and $\mathrm { S } _ { 6 }$ rings, 557031), 18 (mp-555915) and 20 (mp-558964). It also contains crystals with planar strands of sulfur (mp-1179643), trigonal polymeric sulfur (mp-555760), and so-called fibrous sulfur (quenched polymeric liquid sulfur, mp-1196831), as well as isolated dimers (mp-1179639), trimers (mp-655141) and single atoms (mp-1063988). It does not contain melt or polymeric liquid structures. Based on the UMAP analysis, the closest (most relevant) structures in the training set are: mp-556269, mp-555915, mp-83, mp-557031, mp-557559, mp-666931. We provide sulfur.json to help visualize the interactive UMAP on chemiscope.org.

## Performance summary

Qualitatively correct polymerisation, with large clusters forming then subsequently breaking down to smaller size with an increase in temperature.

![](images/40242cb364a79d40e99f1aa94eef9550fe1fee3bd5d301b20d164c55e568869d.jpg)

![](images/b3375b1ac50b9535853371665dcf40b91fca6969b83e687891fd4034f3872124.jpg)

![](images/be057aa4154a378ce7ddc1586380d62a21761a59312cfcc31237ec0815ea0fdb.jpg)  
Figure S15: a) MOR-Al with acetone, instantaneous bond lengths between O@BAS, H@BAS and O@acetone and H@BAS upper panel and angles lower panel - for both MACE-MP-0b3 and D3 corrected a hydrogen bond is formed. b) same as a) but for formamide, one can see deprotonation events when O – H bond value approaches 1 Å, c) $\mathrm { N H _ { 3 } }$ case with bonds same as a) $\mathrm { N H _ { 3 } }$ quickly deprotonates the BAS to form $\mathrm { N H } _ { 4 } ^ { + } \ \mathrm { d } )$ NEB (202, 203) path for keto–enol tautomerism of acetone, the path is indicated by the H atom traces, only final position of the rest of the atoms is shown

Zeolites are mesoporous materials with an important role as heterogeneous catalysts in several industrial processes. In this section, we assess the suitability of MACE-MP-0 to model these materials. We chose two zeolites, Modernite and Zeolite Socony Mobil–5 - ZSM-5 or MOR and MFI by their International Zeolite Association names. We have investigated the dynamic stability of the zeolite frameworks themselves, MOR with $\mathrm { N H } _ { 3 } ,$ acetone and formamide inside one channel and MFI with water, cyclohexane and a mixture of $\mathrm { N _ { 2 } }$ in one channel and $\mathrm { C O _ { 2 } }$ in the other. Each zeolite was modified by adding a Brønstead acide site - BAS, Al, and the compensating H on the adjacent oxygen, see Fig. S15. Another set of simulations was carried out on MOR-Al, where in addition to acetone, we introduced 20 water molecules and 32 water molecules, and similarly for MFI-Al with cyclohexene instead of acetone. MACE-MP-0 correctly identified the adsorption sites, for ammonia, acetone and formamide and the structural motifs in agreement with DFT calculations from, (204) in NPT ensemble (205, 206) simulations carried at 300 K and 400 K for 125 ps each using ASE. Furthermore, in the case of ammonia MACE-MP-0 correctly predicts the formation of the $\mathrm { N H } _ { 4 } ^ { + }$ and its stabilization around the BAS by the creation of hydrogen bonds with adjacent oxygen atoms, see Fig. S15 panel c. MACE-MP-0 also correctly reproduces the DFT findings that acetone does not deprotonate the BAS but forms hydrogen bonds, while formamide predominantly forms hydrogen bonds but deprotonates the BAS occasionally. Additionally, for the system MOR-Al with acetone and 20 water molecules, we have computed the barrier of the keto-acetone to enol-acetone conversion. MACE-MP-0 gave a barrier of 2.11 eV and with D3 correction, 2.20 eV, numbers are in good agreement with PBE calculations reported in (207). The code used to generate the trajectories is available in the repo (208).

## Similarity statement

For the system MOR-Al the training set contains 145 structures that have Si, O, Al, and H elements on their own or along with other elements. Based on UMAP analysis, we see almost all atomic environments in the example system are similar to environments in the training data. Similar findings hold true for MFI-Al with 145 structures matches. The structures with adsorbates inside have very low structural matches, for examples, acetone in MOR-Al, matches only three structures, and formamide only one, and none very close to the studied zeolites. Adsorbants on their own match 1029 structures for formamide, 1892 for acetone and 3139 for $\mathrm { N H } _ { 3 } .$ . If we consider only Si, O, Al, and H elements we have only 11 similar structures for both zeolites considered and none is an exact match but they ofer good representability of the local environments.

The closest (most relevant) structures in the training set are CO (mp-556034, mp-20066, mp-995224, mp-11725, mp-644607, mp-1102227, mp-1190685, mp-995198, mp-1190699, mp-1077906, mp-1077316, mp 729728). CO alone matches 4896 structures with C, O and alongside other elements.

We provide

• MOR-Al\_FilterType.exclusive\_SiOAlH\_chemiscope\_input.json

• MFI-Al\_FilterType.exclusive\_SiOAlH\_chemiscope\_input.json

• MFI-Al-H2O\_FilterType.exclusive\_SiAlOH\_chemiscope\_input.json

• MFI-Al-H2O-cyclohexene\_FilterType.exclusive\_SiAlOCH\_chemiscope\_input.json

• MFI-Al-H2O\_FilterType.exclusive\_SiAlOH\_chemiscope\_input.json

• MFI-Al-cyclohexene\_FilterType.exclusive\_SiAlOCH\_chemiscope\_input.json

• MOR-Al\_FilterType.inclusive\_SiOAlH\_chemiscope\_input.json

• MFI-Al\_FilterType.inclusive\_SiOAlH\_chemiscope\_input.json

to help visualize the interactive UMAP on chemiscope.org.

## Performance summary

Correct prediction of binding sites, and qualitatively correct reaction behaviour for a range of structures and ligands, including good agreement of predicted reaction barrier with DFT.

## A.11 Open-circuit voltage of lithiated graphite

![](images/97f944c755a371a15073c7a648cd0f5e7c9a7e0d8dc5b1a86a1e1115d104c39a.jpg)  
Figure S16: (a) The open-circuit voltage profile of lithium in graphite versus lithium metal, computed with MACE-MP-0b3 (blue) using a hybrid Grand Canonical Monte Carlo(GCMC)/Molecular Dynamics protocol, contrasted with an experimental reference (black) (209). The variance of the simulated voltage is estimated over 100 bootstrapped samples of GCMC/MD trajectories. Representative lithium-graphite configurations are shown at $x = 0 . 3 , 0 . 5 , 1 . 0$ . (b) The contributions to the free energy of formation of sampled lithiumgraphite phases. (c) The density plot of individual Li/graphite structures sampled during a GCMC/MD simulation, showing the distribution of potential values over the configurational ensemble.

The open-circuit voltage profile of an electrode material is an example of a technologically relevant macroscopic observable that can be accessed through atomistic simulation. We apply MACE-MP-0b3 to model the thermodynamics of lithium-ion intercalation in graphite using hybrid grand canonical Monte Carlo/molecular dynamics (GCMC/MD).

Beginning from a 720-atom cell of pristine graphite containing 10 graphene layers, we generate 40 parallel simulation trajectories of 30,000 steps each at a system temperature of 300 K. In our GCMC/MD protocol, at every simulation step, we update the ionic positions according to Verlet dynamics. Every 5 steps, we generate a Monte Carlo proposal on the system volume, followed by a proposal on the system’s composition. For the volume proposal, we sample a perturbation of the unit cell: this is a set of 3 Euclidean vectors sampled component-wise from a normal distribution with a mean of zero and variance of 0.01 Å. We add these random vectors to the existing lattice vectors and rescale the atomic positions to generate the proposed unit cell update. For the composition proposal, we randomly make one of three modifications to the population of lithium ions: insertion, deletion, or swapping. We choose one of these types of modification at random and then generate 5 candidate structures, each with either a single new lithium atom placed in a void in the host lattice (insertion), an existing lithium atom displaced into a void (swapping), or an existing lithium atom removed (deletion). As the lattice in our simulations is not fixed, but evolves under molecular dynamics, we use Voronoi triangulation to identify void sites in the atomic lattice, excluding all sites subject to steric overlap according to the atomic radii. Once the set of composition candidates is generated, their energy is evaluated, and the lowest-energy candidate is used as the composition proposal. If a composition proposal is accepted, before proceeding to the next simulation step, we relax the ionic positions and the unit cell for up to ten ionic steps with a force tolerance of 0.05 eV/Å using the FIRE algorithm.

After sampling configurations with this protocol, we compute the open-circuit voltage as a function of lithium concentration over the sampled ensemble. Following previous work (210), the open-circuit voltage is estimated as the negative of the free energy of formation per atom of the phase with composition $\mathrm { L i _ { x } C _ { 6 } }$ from reference states of graphite $\mathrm { ( C _ { 6 } ) }$ and metallic BCC lithium, divided by the lithium concentration: $V ( x ) =$ $- \Delta G _ { f , L i _ { x } C _ { 6 } } / x$ . The free energy per atom of the metallic lithium reference state is taken as the potential energy predicted by MACE-MP-0 of BCC lithium after structural optimization, neglecting entropy. To determine the free energies per atom of the $\mathrm { C _ { 6 } }$ and Li C $\mathrm { L i _ { x } C _ { 6 } }$ phases, we compute the internal energy U and Gibbs entropy $S$ as Boltzmann averages over the sample distribution at concentration x: $G ( x ) = U ( x ) - T S ( x )$ 2 $\begin{array} { r } { U ( \boldsymbol { x } ) = \sum _ { i } ( E _ { j } \cdot p _ { j } ) , S ( \boldsymbol { x } ) = - k _ { B } \cdot \sum _ { i } ( p _ { j } \cdot \ln ( p _ { j } ) ) } \end{array}$ , with probabilities $\begin{array} { r } { p _ { j } = e ^ { - \frac { E _ { j } } { k _ { B } T } } / \sum _ { j } e ^ { - \frac { E _ { j } } { k _ { B } T } } } \end{array}$ , where $E _ { j }$ is the potential energy per atom predicted by MACE-MP-0 and j indexes the set of all simulation frames with composition $\mathrm { L i _ { x } C _ { 6 } . }$

MACE-MP-0 reproduces the experimentally known voltage profile of Li/graphite with good quantitative accuracy (Fig. S16a). In the regime of $x > 0 . 0 4$ , the error is <0.1 V, which reflects the combined error of the model as well as the limitations of the GCMC/MD protocol. This may be compared favorably with a recent purpose-developed model for lithium-graphite energetics (211), which reported <0.1 V error for $x { > } 0 . 0 8 3 3$ in an open-circuit voltage profile produced through GCMC; that model was trained on more than 8,000 systemspecific DFT calculations, while MACE-MP-0 obtains comparable accuracy zero-shot. We note that at very low concentrations, our predicted voltage is higher than the experimental voltage by as much as a factor of $^ { 3 , }$ indicating overstabilization of dilute lithium. Since the lithium fraction appears in the denominator of the expression for the open-circuit voltage, very slight energetic deviations are magnified in this range; moreover, the free energy at low concentrations is dominated by the entropic contribution (Fig. S16b), for which the limited sample size introduces uncertainty. Beyond this lowest-concentration regime, MACE-MP-0 provides good agreement with experiment.

## Similarity statement

There is a skew towards battery materials in MP. Given this, there are several $\mathrm { L i } { - } \mathrm { C }$ structures that are relevant to this application: mp-1210743 $\mathrm { ( L i _ { 2 } C ) }$ , mp-976060 $\mathrm { ( L i _ { 3 } C ) }$ , mp-1223102 $\left( \mathrm { L i } _ { 7 } \mathrm { C } _ { 1 2 0 } \right)$ , mp-1378 (LiC), mp-1021323 $\mathrm { ( L i C _ { 1 2 } ) }$ , mp-1232339 $\mathrm { ( L i C _ { 1 2 } ) }$ , mp-1001581 $\mathrm { ( L i C _ { 6 } ) }$ . There also exist 62 pure carbon structures including graphite (mp-48).

## Performance summary

Correct prediction of voltage as a function of Li concentration with reference to experimental curve.

## A.12 Jahn-Teller Distortions in $\mathbf { L i N i O _ { 2 } }$

![](images/8e4317dc50524d4a455d4d9f955ba5566ebbf5b2808a11ea5c69f088c877a15c.jpg)

![](images/c7928142208b0163380cee959dd4c978a57d8c1115b222af962660f24668f90f.jpg)  
Figure S17: a) Ground state structure of LNO. Magnified insert shows a $\mathrm { N i O _ { 6 } }$ octahedron with Jahn-Teller distortion producing long and short axes. b) Ni O pair distribution functions (PDF) as a function of ion separation computed by AIMD. (212) Line colour corresponds to trajectory temperature as shown in the colorbar. c) PDFs computed by MACE-MP-0b3. Inserts indicate shapes of $\mathrm { N i O _ { 6 } }$ octahedra (blue: distorted, red: undistorted). d) PDFs computed by fine-tuned MACE model as described in text. The same temperature values are used in panels c) and d), slightly fewer values are used in AIMD but spanning a similar range of temperature.

$\mathrm { L i N i O _ { 2 } }$ (LNO) is an important material in lithium-ion battery research, serving as a model for future high-performance cathode materials with reduced or no cobalt content. Structural and chemical degradation of these materials is a key challenge, so understanding their thermodynamic and dynamic properties is critical. In particular, the presence of ordered regions of Jahn-Teller distorted $\mathrm { N i O _ { 6 } }$ octahedra may influence electron and Li-ion transport. Recent ab initio molecular dynamics (AIMD) and variable-temperature X-ray difraction (VT-XRD) measurements have suggested a phase transition from a low-temperature phase with Jahn-Teller distortions to a dynamic phase without permanent Jahn-Teller distortions at high temperature (212). Above this displacive phase transition the material does not exhibit Jahn-Teller distortions either in the time-averaged bulk structure or in instantaneous snapshots of the local structure. A similar displacive transition was also observed in the related sodium-ion battery cathode materia $\mathrm { N a N i O } _ { 2 } .$ (213)

We have investigated the ability of MACE-MP-0 to reproduce the temperature dependence of the structural distortions in LNO. We used a 256-atom supercell, initialized from the established DFT ground state structure which has distorted $\mathrm { N i O _ { 6 } }$ octahedra with zigzag long-ranged ordering of their long axes (see fig. S17a). We performed NPT-ensemble dynamics using MACE-MP-0 without a D3 correction, in line with the earlier AIMD simulations at the PBE+U level of theory.

Trajectories were propagated for approximately 250 ps at 13 temperature values from 25 K to 1000 K. These trajectories were used to analyse the phase transition behaviour (fig. S17c), and a sample of 104 configurations was used to fine-tune a new model following the protocol outlined in sec. C.2. Specifically, we extracted configurations from each trajectory at 20 ps intervals, after discarding the first 100 ps fo equilibration. The performance of the fine-tuned model is compared with that of the original MACE-MP-0 in the next section.

## Performance

The MACE-MP-0 model demonstrates stable dynamics during a heating trajectory from 0 K to 1000 K with temperature increments of 10 K/ps, time step 1 fs. Long simulations (at least 500 ps) could be run at 1000 K without significant energy drift or noticeably unphysical behavior.

The Ni-O pair distribution functions predicted by both AIMD and MACE-MP-0 (Fig. S17b and c) show two peaks at low temperature corresponding to the short and long Ni-O bonds in Jahn-Teller distorted octahedra. At higher temperatures one broad asymmetric peak appears, which is characteristic of octahedra in a displacive high-temperature phase. (212) MACE-MP-0 thus correctly predicts a phase transition from Jahn-Teller-distorted to undistorted octahedra on heating. However, it significantly underestimates the temperature at which the transition occurs. We diagnose the onset of the transition at the lowest temperature where the PDF has only one maximum and the second peak (at longer bond lengths) becomes a shoulder on the short-bond peak. Above this temperature the trajectories show dynamic Jahn-Teller distortions, i.e. reorientations of the long O-Ni-O axes over time. This onset occurs between 50 and 100 K in the MACE-MP-0 simulations, compared to ca. 250 K with AIMD. (212) The transition is complete when the Ni-O PDF exhibits only one broad asymmetric peak without a shoulder. MACE-MP-0 predicts that this completion temperature is below 150 K, compared with 350 K in AIMD.

By contrast, the fine-tuned model predicts an onset temperature between 250 and 300 K, and the transition to complete by 350 K, both in excellent agreement with the AIMD results. This improvement suggests that the deficiency of the original model results from undersampling of important configurations in the training data.

## Similarity statement

Battery materials are well represented in the MP database. 1393 structures in the training set contain Li, Ni, or O atoms, 143 contain all three elements, and 23 have the exact formula $\mathrm { L i N i O _ { 2 } }$ representing diferent crystal structures. However, many of these structures are obtained from geometry optimization and hence neglect the temperature dependence of the equilibrium geometry. The substantial improvement of MACE-MP-0 performance for this system after fine-tuning on variable-temperature trajectories suggests that incorporating these temperature-dependent configurations is necessary to describe structural propertie of the material.

## Performance summary

MACE-MP-0 correctly captures the loss of Jahn-Teller distortions on heating, with an underestimation of the transition temperature compared with AIMD that is largely corrected with a small amount of fine-tuning.

## A.13 Point and extended defects in BCC metals

This test explores bulk and extended defect properties of three prototypical BCC metals: W, Mo and Nb. An accurate description of these properties is essential to enable predictive modelling of mechanical responses to applied loads such as dislocation glide (21 $( 2 1 \% )$ , dislocation climb through interaction with point defects, grain boundary motion, and the competition between cleavage and dislocation emission that underpins the brittl to ductile transition in fracture. Across-the-board accuracy for bulk and defect properties in these systems is challenging even for bespoke machine learning potentials fit to carefully curated datasets (215).

<table><tr><td></td><td>DFT</td><td>MACE-MP-0b3</td><td>MACE-MP-0b3-FT</td></tr><tr><td>W</td><td>3.185</td><td>3.203</td><td>3.191</td></tr><tr><td>Mo</td><td>3.163</td><td>3.182</td><td>-</td></tr><tr><td>Nb</td><td>3.322</td><td>3.321</td><td>-</td></tr></table>

Table S1: Lattice constants (in units of $\textup { \AA }$ for W, Mo and Nb computed by variable-cell minimisation. DFT reference data is from Ref. (216) for W, Ref. (217) for Mo and Ref. (218) for Nb.

![](images/7eed429e648b3bc879a3ca98d69ae8c85ff98badd1550cb92f54d3bb5db8674a.jpg)

![](images/7da81fc46ba75f690dad66ab10e5b83d1f10fb6cfc5fa9fac921a5dec6741d2a.jpg)

![](images/e1a91287e5cac837a28f680c20749ee9d54662537ad2e4203aac859a45a60337.jpg)  
Figure S18: Cubic elastic constants for W, Mo and Nb computed with linear stress-strain fits for DFT (black; from Ref. (216) for W, Ref. (217) for Mo and Ref. (218) for Nb), the MACE-MP-0b3 (solid red). MACE-MP-0b3-FT model finetuned on W data is shown with hatched red bars.

![](images/f476cc64e24fc00ecd9bab227493f14ba3a881aeb3bbfdfee060446d8378d8a4.jpg)  
Figure S19: Energy vs volume curves for W, Mo and Nb computed with the medium MACE-MP-0b3 model (solid lines) FCC (red) and BCC (blue) crystals. MACE-MP-0b3-FT model finetuned on W data is shown with dashed lines. The DFT reference data shown with the black circular (BCC) and triangular (FCC) points is from Ref. (219).

Lattice and elastic constants are shown in Table S1 and Fig. S18, respectively. Lattice constants are generally well reproduced, but there is a general softening of the elastic response. In Fig. S19 we compare the energy-volume (E-V) curves predicted by the MACE-MP-0b3 model for BCC and FCC phases of the three metals with reference DFT data from Ref. (219). The BCC cases show generally good agreement. There is room for improvement in the curvature of the E-V curves (critical for the elastic properties) for W and Mo, while Nb is well described. FCC energies are underestimated while the curvature is approximately correct giving reasonable predictions of the elastic response.

We next investigated point defect formation energies, including vacancies and self-interstitial atoms (SIAs). Calculations were performed in a $5 \times 5 \times 5$ supercell and were relaxed to a force tolerance of $1 \times 1 0 ^ { - 5 } \mathrm { e V / \AA }$ . For the SIAs, a short MD run was performed to escape the initial metastable configuration. The results, illustrated in Fig. S20 show good agreement with reference DFT data is from (220): vacancy energies are predicted within ca. 20% of the DFT value and SIA energies within 50%. For all three elements the MACE-MP-0b3 predicts that the ⟨111⟩ dumbbell is the most stable SIA configuration, in agreement with DFT.

![](images/6fb886f4412b549b7d14ed3dd088463467b7b0d102735937d028e67d1bbed525.jpg)

![](images/953143bef2babb2037c513914c6e627a882a19198d9b2379c9debccc097638d5.jpg)  
Figure S20: Vacancy and SIA formation energies for W, Mo and Nb computed with the MACE-MP-0b3 model (solid red), W finetuned MACE-MP-0b3-FT model (hatched red) and DFT reference data from Ref. (220) (black).

![](images/dc3e41bc09d5c8a69f7088a2d01bef070a1c594fb91e30fe9d6ca794983c8369.jpg)  
Figure S21: Generalised stacking fault profiles for (112)[111] and (110)[111] Γ-surfaces predicted by the MACE-MP-0b3 model, shown in red. The DFT reference data, shown in black, is from Ref. (221).

We next looked at generalised stacking fault energy profiles for the (112) and (110) Γ-surfaces along the [111] direction as shown in Fig. S21. These results were obtained with constrained minimisation where atoms were allowed to move only in the direction perpendicular to the cut surface and with a force tolerance of $1 \times 1 0 ^ { - 3 } \mathrm { e V / \AA }$ The details of the method are explained in Ref. (222). Nb is very well described by the MACE-MP-0b3 model, while there is an underestimate in the stacking fault energies in W and Mo by around a factor of two that explains the underestimates in the screw dislocation glide barriers discussed below.

Dislocations in BCC materials lie predominantly in the ⟨111⟩{110} and ⟨100⟩{010} slip systems. We investigate the characteristics of ⟨111⟩ screw and ⟨100⟩ edge dislocations by calculating the transition path ways and Peierls barriers using the nudged elastic band (NEB) method and the MACE-MP-0b3 potential comparing against DFT (223) and hybrid QM/MM calculations (224, 225) where the data is available.

The cells contained ≈1400 atoms for the [111] screw dislocation and ≈2200 for the [100] edge dislocation. Geometry optimisations to obtain starting configurations used the FIRE algorithm with a force tolerance of $1 \times \mathrm { { 1 0 ^ { - 6 } e V / \AA } }$ . To create and analyze atomistic dislocation configurations we employed the matscipy.dislocation module (172). The transition path calculation is performed with an adaptive ODE solver (203) following the approach of Refs. (224, 226), using fifteen intermediate images with stopping force tolerance of 0.025 eV/Å. Starting positions for the NEB relaxation were obtained by linear interpolation between initial and final configurations.

![](images/9deb722abdb16a608e8a4f8a92e6a84fcf2be105c44dc4f349b307ac1aefeb15.jpg)  
Figure S22: Screw dislocation glide barriers for W, Mo and Nb. DFT data from (223)

Figs. S22 and S23 illustrate the NEB minimum energy path depicting the Peierls barriers for ⟨111⟩ screw and ⟨100⟩ edge dislocations in W, Mo and Nb. We compare to DFT results where they are available. Insets within Fig. S22 illustrate the dislocation core structures at the initial, intermediate, and final positions along the MACE-MP-0b3 minimum energy path. Screw dislocations are known to be a sensitive probe of potentials, since the accuracy required is on the meV/atom level. DFT predicts dislocations to move between highly symmetric easy core configuration via split core configuration at the saddle point (223). For all three metals the degenerate core is incorrectly predicted to be the most stable configuration by MACE-MP-0b3 model. At the same time, split core configuration at the saddle point is correctly predicted for Mo and Nb, while for W the single hump shape of the glide barrier is not reproduced with some intermediate configurations having energy, close to the degenerate core. The barrier height is underestimated for all three metals compared to reference DFT results (223). For the edge dislocation, where energy diferences are larger, we find that the barrier height aligns well with QM/ML results in W (224) and Mo (225). However, the presence of a minimum along the transition path for Mo results in a spurious stable dislocation configuration.

We anticipate the performance of MACE-MP-0b3 for all properties considered here would be substantially improved by enhanced accuracy in stress and a more precise agreement on the elastic constants, followed by fine-tuning on defect configurations where necessary.

![](images/3985ccaa76972b7d74821afe6de59c961e4fb98513ebd53372db098ade324488.jpg)  
Figure S23: Edge ⟨100⟩ dislocation glide barriers for W, Mo and Nb. QM/ML data for W from Ref. (224), QM/MM data for Mo from Ref. (225)

## Fine-tuning

Fine-tuning was performed on 142 W configurations containing isolated atom, deformed perfect BCC and FCC structures, vacancy in BBC and Molecular Dynamics snapshots for BCC. This is suficient to correct softening of BCC and the over stabilty of FCC as seen in the updated elastic constants and equation of state plots in Fig. S18 and Fig. S19, and also improves the agreement of the lattice parameter and the vacancy and SIA formation energies as seen in Table S1 and Fig. S20. The improvement in the SIA formation energy demonstrates transferability as there are no interstitial configurations included in the fine-tuning dataset.

## Similarity statement

The MP dataset includes 7 elemental tungsten, 7 elemental molybdenum, and 4 elemental niobium structures. They are all crystalline without any defects. Based on UMAP analysis, we find that the closest structures in the training set are mp-8641 for tungsten, mp-8637 for molybdenum and mp-8636 for niobium. We provide W\_input.json, Mo\_input.json and Nb\_input.json to help visualize the interactive UMAP on chemiscope.org.

## Performance summary

Energy-volume curves for BCC are well reproduced, while for FCC structures the MACE-MP-0b3 model shows a ca. 0.5 eV/atom shift in energy; this is corrected by fine-tuning. Stacking fault profile energies for Nb are well reproduced, while for W and Mo they are underestimated by a factor of around two with respect to DFT. Relaxed point defect structures are reasonable in all cases, with formation energies within 50% of reference DFT values (again, improved by fine tuning). Peierls energy barrier profiles for dislocation glide are qualitatively correct for the edge dislocations and underestimated for the screw dislocation together with incorrect screw dislocation core stability. There is a small spurious local minimum near the top of the barrier for the edge dislocation in Mo.

![](images/a5f9c27c74f88a7b7b61df885a3ee408fbb441830d1818acf0636d66dd05cfe3.jpg)  
Figure S24: (a–b) Arrhenius plot of elemental difusion in $\mathrm { { A l } _ { 2 } \mathrm { { O } _ { 3 } } }$ compared with experimental results from (227); (c) Comparison of MACE-MP-0b3 NEB barrier paths (red) and PBE single point evaluation of the MACE-MP-0b3 transition state (black) for elements in Al or O sites in $\mathrm { { A l } _ { 2 } \mathrm { { O } _ { 3 } } }$ moving to neighboring sites (connecting lines are guides to the eye), same protocol repeated with MACE-MP-0b3-FT as well shown with dashed lines; (d–e) lowest energy NEB path for Y (where MACE-MP-0b3 is accurate) and Co (where there is a substantial discrepancy), with single-point PBE evaluations on selected images of the obtained NEB path, indicated by black points; (f–g) Y and Co NEBs with the fine-tuned MACE-MP-0b3-FT model and the corresponding single point PBE evaluations.

## A.14 Alumina defects and bulk difusion

## A.14.1 Bulk difusion

One Al and one O vacancy were introduced into a 270-atom alumina supercell, and over 2 ns (at 2.5 fs) MD was used at temperatures between 2600–3200 K to measure difusivities of the two elements. Difusivities agree within one order of magnitude for Al, and activation energies are underestimated for both compared to extrapolated experimental values (227). This demonstrates the long-timescale stability of the model, even at high temperatures and for long MD trajectories, but highlighting a shortcoming of the model for quantitative prediction of macroscopic observables.

## A.14.2 Elemental defects

Elemental defects in $\mathrm { { A l } _ { 2 } \mathrm { { O } _ { 3 } } }$ were investigated by substituting Si, S, Ti, V, Cr, Fe, Co, Ni, Cu, Y, $\mathrm { A g } ,$ and Pt into lattice sites in a $2 \times 2 \times 1$ supercell (120 atom) and minimal energy paths to neighbouring sites were obtained using NEB (228, 229) starting from a linear interpolation. Paths were converged (max 100 steps, 0.3 eV/Å tolerance on projected forces) and the lowest energy one was tested with PBE single point evaluations using CASTEP (230). Comparing MACE-MP-0b3 and PBE on Fig. S24c–e there are large discrepancies, with a total force component RMSE of 0.35 eV/Å across 152 structures evaluated.

## Finetuning

Fine-tuning was performed on 72 configurations, which included substitutions of each element and snapshots from paths found with MACE-MP-0b3. The barrier energies computed with the finetuned model are shown on Fig. S24c, showing improved agreement with the PBE reference in barrier energies and a lower 0.21 eV/Å force component RMSE on 149 PBE evaluations. Notably, the MACE-MP-0b3 model found a lower energy path for S, Ni, Cu, and Y than the finetuned model.

## Similarity statement

There are 109 structures in the MP dataset containing exclusively Al & O, pure $\mathrm { { A l } _ { 2 } \mathrm { { O } _ { 3 } } }$ appears as mp-1143 (used to generate supercells). There is a total of 243 structures in the training set with Al & O and exactly

## Performance summary

Activation energies for self-difusivity are underestimated compared to experimental values (extrapolated from lower temperatures). Dopant atom migration minimum energy paths are all stable, and are sometimes accurate (e.g., Y) and sometimes only qualitative (e.g., Co) with respect to DFT single-point reevaluations. Fine-tuning substantially improves agreement with DFT.

## A.15 Random structure search: Arsenic

![](images/36c9aba9a2918da2a9205470d2a6230a51ba2c24d5b8ecf3826a09033e3e4354.jpg)

![](images/213aa5653aa83f4093fd7cb89891b30ecf3db2dfd7549b6780984de9aec2008d.jpg)

![](images/81abada5c4306c33cafb510bbe083c4c203c78e6292bb12b6f60f6ce13ee8b50.jpg)

![](images/4fb0d9d70bee49981a8501fe67a815f2f6e505ac9de6c7b95b25eb3d65310168.jpg)

![](images/7e8883fa67cb5cfc2608316b615350a784f9bc188571da660126294b64294b6b.jpg)

![](images/7a47ece74a64df05b39dd35de7ae2a56839b83e174de0926e1d45d26b45519dd.jpg)  
Figure S25: Densities of states of random structure search (RSS) minima for As at 0.1, 10 and 50 GPa obtained using DFT (brown, circles) and MACE-MP-0b3 (black, squares) before (top row) and after finetuning (bottom row). Known As structures are highlighted in various colors (see legend).

Ab initio Random Structure Searching (AIRSS) (231) is a simple, yet highly successful, approach for discovering new materials computationally. Multiple candidate structures are generated randomly, subject to physically motivated constraints, and then relaxed to local enthalpy minima using ab-initio methods such as DFT. There is great interest in accelerating structure prediction by using surrogate models (99,232–234), such as ML potentials, to perform the initial structural relaxations. Here we test the suitability of MACE-MP-0 (without the D3 correction) for this task by searching for structures of Arsenic at 0.1, 10 and 50 GPa. The exceptional structural variety encountered during RSS probes the robustness of the model in an extremely extrapolative regime; there are only six As structures and no high-pressure data in the training set.

At each pressure, 2000 (×100 n) random structures were generated using $n = 2 \mathrm { - } 6$ atoms per primitive unit cell, 2-4 randomly chosen symmetry operations, minimum distance constraints of 2 Å and a volume per atom of $\mathrm { 1 5 { - } 4 0 \AA ^ { 3 } }$ . The structures were then relaxed with MACE-MP-0 (ASE, force tolerance of $1 \times 1 0 ^ { - 3 } \mathrm { e V / \AA } )$ and CASTEP (230); PBE exchange-correlation functional (118), 400 eV cutof energy, k-point spacing of $2 \pi \times 0 . 0 5 \mathrm { { \AA } ^ { - 1 } }$ and Vanderbilt ultrasoft pseudopotentials (235) with a force tolerance of 0.05 eV/Å and stress tolerance of 0.1 GPa. With these settings 96% and 99% (at 0.1 and 10 GPa) of structural relaxations were successful with DFT and MACE-MP-0 respectively. The distributions of relaxed structures are depicted in Fig. S25 and the known structures listed in table S2 are highlighted with colored symbols. The energy and volume distributions are visually similar with the relative energy diferences between the highlighted structures, particularly the low-energy ones, generally being small compared to the overall range. Finetuning improves the agreement further and reduces the systematic shift in volume distribution. Inspection of the structures at 0.1 GPa reveals that similar 3-fold coordinated 3D, layered, and 1D structures are found with both MACE-MP-0 and DFT. Furthermore, all known structures listed in table S2 were found using MACE-MP-0, including a simplified packing of the $\mathrm { A s _ { 4 } }$ tetrahedra found in yellow As.

![](images/2bcfd8431df0f2b466353fb15442cf3ca3fde1f0c36eaec167ca6df31a283d6e.jpg)

![](images/2ceaec39ccde445c2f719a5b9250c33dd3169e02d3f481be9f041627a54ba765.jpg)

![](images/23358a2c2075f98b00029c23a9b71cfa355f820006b7c6d9b6dd5e4e28575c14.jpg)  
Figure S26: The binding energy of 7 (unrelaxed) randomly generated structures (colored lines), and one pathological structure found during RSS with MACE-MP-0a, the original version of our model, (black line and inset), are shown as the structures are compressed uniformly with fixed fractional atomic coordinates. The As – As dimer energy and the RDF for the 0.1 GPa As RSS structures are shown for comparison. Left panel corresponds to the original MACE-MP-0a model, the middle panel to MACE-MP-0b3, while the right panel to the fine-tuned MACE-MP-0b3-FT model.

The original MACE-MP-0a foundation model sufers from “holes” in the potential energy surface, where exceptionally dense, highly coordinated structures are predicted to be overly stable, as shown in Fig. S26. The repulsion seen in the As–As dimer curve indicates that these holes are caused by higher body-order terms in an extrapolative regime - holes occurs at shorter As – As distances than occur in the radial distribution function of the 0.1 GPa RSS results. These holes are typically not an issue during ambient pressure MD, due to the large energy barriers seen in Fig. S26. The updated model does not exhibit these holes due to the use of the ZBL repulsive pair potential and density normalisation (see Methods). Bar a systematic shift in the volume distribution, there is reasonable agreement with DFT even at 50 GPa.

Table S2: Summary of known Arsenic structures. The white P structure type is used as a proxy for yellow As as the structure is unknown (236).

<table><tr><td>Structure</td><td>Pressure</td><td>In training set?</td><td>Space Group</td><td>Z</td><td>Found with 0.1 GPa MACE-MP-0b3?</td></tr><tr><td>A7, grey As (237)</td><td>ambient</td><td>yes</td><td> $R\bar{3}m$ </td><td>2</td><td>yes</td></tr><tr><td>black P (238)</td><td>ambient</td><td>yes</td><td> $Cmce$ </td><td>4</td><td>yes</td></tr><tr><td>white P</td><td>ambient</td><td>no</td><td> $P\bar{1}$ </td><td>24</td><td> $As_{4}$  tetrahedra found</td></tr><tr><td>simple cubic (239)</td><td>27–57 GPa</td><td>yes</td><td> $Pm\bar{3}m$ </td><td>1</td><td>yes</td></tr><tr><td>bcc (239)</td><td>≥110 GPa</td><td>no</td><td> $Im\bar{3}m$ </td><td>1</td><td>yes</td></tr></table>

## Fine-tuning

Fine-tuning was performed on a total of 200 configurations. The 5 known structures were relaxed at each pressure contributing 15 configurations to the fine-tuning. A further 185 configurations were selected from the relaxed structures from the original RSS using furthest-point sampling on averaged (across atomic sites) MACE descriptors. This procedure yielded a roughly even split between configurations at each pressure with 77, 51 and 72 configurations selected at 0.1, 10 and 50 GPa respectively.

## Similarity statement

The MP dataset contains six pure As structures. Grey arsenic (R<sup>¯</sup>3m) (237) and the orthorhombic allotrope (Cmce, isostructural with black phosphorus) (238) have been observed at ambient conditions whilst the simple cubic structure (Pm<sup>¯</sup>3m) (239) is stable at moderate pressure between 27-57 GPa. The remaining three structures are ${ > } 0 . 4 \mathrm { e V } /$ atom above grey arsenic. There are an additional 3857 unique structures that contain As and other elements. Within these structures there are a total of 22047 As environments of which 1606, 1537, 534 and 12 are 1, 2, 3 and 4-fold coordinated by neighbouring As atoms respectively (2.7 Å cutof). Many of the 3-fold As environments are found in AsX compounds where X is a group I or II element and the As atoms are arranged in local clusters. There is one $\mathrm { A s }$ atom which is bonded to 4 neighboring As atoms $( \mathrm { C s } _ { 7 } ( \mathrm { I n A s } _ { 2 } ) _ { 3 } ,$ mp-1203378), one structure containing isolated $\mathrm { A s _ { 4 } }$ tetrahedra $( \mathrm { A s O _ { 3 } } , \mathrm { m p - 1 2 1 5 1 4 4 } )$ and two structures containing connected $\mathrm { A s } _ { 4 }$ tetrahedra $\mathrm { ( R e _ { 4 } A s _ { 5 } S _ { 4 } }$ mp-1209063 and $\mathrm { R e _ { 4 } A s _ { 6 } S _ { 3 } }$ mp-1219545).

## Performance summary

All expected low enthalpy stable structures found.

## A.16 Properties of bulk and nanoconfined water

See main text section 2.1 for results and discussion.

## Similarity statement

The MP dataset contains 21 structures composed of O and H elements and 7769 structures that have O and H elements alone or together with other elements. Based on UMAP analysis, we see that some atomic environments in the example system are similar to environments in the training data. For instance, bulk water and ice comprise typical molecular environments (e.g., the environment of atom 20 in structure 13 of water\_exclusive\_OH\_chemiscope\_input.csv) but also environments of hydrogen peroxide (e.g., the environment of atom 1 in structure 14 of ice\_exclusive\_OH\_chemiscope\_input.csv). Despite being two dimensional, the superionic phase also comprises distinct environments mimicking those of water molecules (e.g., the environment of atom 3 in structure 20 of

superionic\_exclusive\_OH\_chemiscope\_input.csv) and dissociated environments mimicking those of hydrogen peroxide (the environment of atom 12 structure 12 of

superionic\_exclusive\_OH\_chemiscope\_input.csv). The environments farthest from the MP dataset are the monolayer oxygen environments surrounded by a (flat) hexagon of 6 other oxygen atoms.

## Performance summary

The MACE-MP-0 model demonstrates stability and reliable performance in conducting simulations across diverse conditions for both bulk and confined water. It maintains stability in NVT simulations at experimental densities and temperatures for bulk water, ice Ih, and reactive proton defects (OH<sup>–</sup> and $\mathrm { H _ { 3 } O ^ { + } } )$ . The model describes extensive proton transfer in nanoconfined water at 4 GPa and 600 K, in good agreement with reference methods.

## A.17 Ethanol-water density-composition curves

![](images/5586a51d7f63262fe8ae4743b39d40a74b672b797ddfabba1acff3f982058bce.jpg)  
Figure S27: Ethanol–water density curves obtained by NPT MD using MACE-MP-0b3 in single precision, compared to experimental data taken from Ref. (240).

In this section, we investigate the ability of the MACE-MP-0b3 model to describe mixtures of molecular liquids. In particular, we study the density-composition curve for a range of volume fractions of ethanol in water. Initial configurations were generated with Packmol (199), with 120 molecules per box, and the initial box vectors were set to be slightly below the experimental density for each composition. Initial structures were minimised to a tolerance of 0.01 eV/Å with the L-BFGS algorithm. Trajectories were generated in the NPT ensemble using ASE, including a D3 dispersion correction with the Becke-Johnson damping function. Final densities were computed as the averaged of the final 1000 snapshots from the simulation, once the density had converged.

## Similarity statement

The MP dataset contains 37 structures that contain only the elements C, H, and O. Based on UMAP analysis, we observe that almost all atomic environments in the example system are similar to environments in the training set. On closer inspection, we find that the most similar environments to the majority of the example configurations are clusters primarily containing water, hydroxide and atomic hydrogen and oxygen, with a few examples containing small hydrocarbon-type fragments.

## Performance summary

For low volume fractions of ethanol, MACE-MP-0b3 predicts a spurious density maximum at 50% volume fraction, whilst correctly predicting the lower density for high ethanol volume fractions. MACE-MP-0b3-FT densities more closely follow the shape of the experimental curve, successfully capturing the deflection from linear behaviour. MACE-MP-0b3-FT overpredicts the absolute densities by approximately 4% with respect to experiments, which is not uncommon for a GGA DFT functional on molecular liquids.

A.18 Solvent mixtures  
![](images/49d529f792cb56ed0ecdf37ba1c771081dd7c77725b0b42e329ebaabef7784d4.jpg)  
Figure S28: Snapshots of solvent mixtures after 1 ns of NVT MD with MACE-MP-0b3. The solvents shown are benzene (blue), heptane (green), ethanol (red), and water (grey). Axis orientations in the figures were chosen to highlight the phase separation in these systems.

Modeling solvent mixtures requires an accurate description of intermolecular forces within highly disordered systems. To investigate the performance of MACE-MP-0 in this setting, MD simulations were performed for four mixtures of solvents of varying polarity. The investigated systems are water-benzene, water-heptane, water-ethanol, and benzene-ethanol. Simulations were performed at 300 K in the NVT ensemble via the ASE interface. A time step of 1 fs and a friction constant of $0 . 0 0 1 \mathrm { f s } ^ { - 1 }$ were used. In the case of immiscible solvents, a mixture of equal volumes of both solvents with their corresponding densities was assumed. In the case of miscible solvents, the experimental density of the mixtures was used. All systems were initialized with a uniform random mixture of both solvents using the packmol code. (199)

Figure S28 shows the states of all systems after 1 ns. Notably, mixtures of water with apolar solvents (heptane and benzene) quickly form separate phases, whereas the ethanol-water and ethanol-benzene systems remain mixed on the timescale of the simulation. This is in good agreement with experiment.

## Similarity statement

The MP dataset contains 37 structures composed exclusively of C, H, and O, and 1902 structures that contain C, H, and O along with other elements. Regarding the specific molecules, several ice structures but none of the other molecules are included as pure compounds. The closest to benzene (with the ratio of C:H 1:1) is mp-995197 containing chains of dimethylbenzenes with methyl-methyl bridges. The UMAP analysis shows that many atomic environments from our structures have similar environments in the training data. However, no liquid configurations are included in the MP. We provide two files to visualize the interactive UMAP on chemiscope.org. solvents\_mixtures\_CHO.json contains structures exclusively containing C,H, and O. solvents\_mixtures\_CHOplus.json includes structures containing C, H, and O along with other elements.

## Performance summary

Miscibility of all four mixtures correctly predicted, at least on the limited timescale of the MD simulations.

## A.19 Aqueous interfaces

![](images/b852c5f945d194a2756b1c963ea11b61a419c449cdff12769422a6271178ab62.jpg)  
Figure S29: Water structure and density at various interfaces. Representative snapshots of investigated systems are shown with corresponding water density profiles. The red curve represents the average water density profile obtained from three independent MD simulations, the grey shading indicates the standard deviation. The systems depicted are water on silicon dioxide $\left( \mathrm { { S i O } _ { 2 } } \right)$ , titanium dioxide $\left( \mathrm { T i O _ { 2 } } \right)$ , copper (Cu), between two layers of molybdenum disulfide $\mathrm { ( M o S _ { 2 } ) }$ , and on sodium chloride (NaCl).

Simulating complex systems, such as solid-liquid interfaces, is a dificult endeavor, as the potential must simultaneously describe the two materials and their interface. We tested the efectiveness of MACE-MP-0 on a wide range of aqueous interfaces, from oxides and metals to confinement.

NVT MD simulations were performed on a variety of surfaces at a temperature of 330 K. The average density of water above the surface is shown in Fig. S29.

$\mathrm { S i O _ { 2 } }$ and $\mathrm { T i O _ { 2 } }$ were two notable oxide systems in which dissociative and molecular adsorption was observed, respectively. Deprotonation of water was expected on the surface of silicon dioxide, which is evidenced by the shoulder in the water density plot. These figures show that the interfacial water property is accurately reproduced; however, the liquid phase is overstructured, which is a common characteristic of the PBE functional (31) used in the Materials Project.

Water in confinement was also investigated within $\mathrm { M o S _ { 2 } }$ slit pores. The simulation captures the pronounced stratification characteristic of the aqueous phase perpendicular to the two-dimensional layers. This was also observed for water confined between graphene sheets and boron nitride nanotube. In particular, in Fig. S29 we show sharply defined interfacial water layers between the ${ \mathrm { M o S } } _ { 2 }$ sheets. Upon the addition of interlayer spacing (not shown), we also capture additionally smoother intermediate layers, noting that with more layers, we lose the sharp peaks at the surfaces.

Finally, the NaCl (001) surface in contact with water was simulated. The system comprised a $\left( 3 \times 4 \right)$ NaCl(001) supercell containing 24 atoms, with 3 NaCl layers and a unit cell lattice constant of 5.72 Å on top of which were 89 water molecules. A subsequent 25 Å of vacuum was added between the adsorbed water layer and the lower layer of the surface. The layered structure of the water as previously observed in ab initio PBE simulations in Ref. (241) is captured by the MACE-MP-0 model, with the positions of the density minima and maxima qualitatively agreeing with the PBE simulations.

Simulation of dissolution processes is another challenge for the MACE-MP-0 model. It must be able to describe the very diferent chemical environments of the bulk crystal surrounded by water going through the stages of ions detaching from the crystal to fully solvated ions in solution. In Fig. S30, we compare the MACE-MP-0 model in NVT simulations of the pristine NaCl (001) interface in contact with water and a NaCl nanocrystal surrounded by water at 400 K. The nanocrystal system simulated comprised ${ \textrm { a 4 } } \times 4 \times 4$ NaCl nanocrystal comprising 32 ions, with lattice constant 5.72 Å surrounded by 625 water molecules, giving a final concentration when dissolved of 2.84 mol/kg.

As expected, for a pristine NaCl surface, the model predicts no dissolution events on the time scale of the simulation. Meanwhile, for the nanocrystal surrounded by water, the model captures a dissolution mechanism similar to that reported by Ref. (30) with an ML model trained specifically to capture NaCl dissolution at revPBE-D3 level of theory. The dissolution proceeds via a crumbling mechanism, where an initial steady loss of ions precedes rapid disintegration of the crystal. Moreover, the dissolution process is stochastic, leading to an intrinsic variation between independent simulations, as shown by three examples. The resulting solution of ions in water also displays correct expected orientation of the water molecules with respect to the ions.

![](images/dd57774eeb288d2002b6fd4fac044dd5e609be858f21212b1c0270fb8972a591.jpg)

![](images/0cb49aa5b19da529680c730f8b3d32e0583362f1fa911dd9a0724c79f5a6bb9b.jpg)

![](images/da5d4313655d9cf7a262f4b7aa3ff6f39fc8ee14e05f5138b5cb1170f133c6c5.jpg)

![](images/ce514dd852f28c21e4e2864b16bdb913f2a7ddb25904fb3a514462fc4dae03b0.jpg)

![](images/6175d8d2867aa13a5baac745263d3ebf6d957857b0dbb3c63c038de2935c44f3.jpg)

![](images/88f5a8b51526c010ed9bde9e28b01513877d556b5691014ae2d21bbfe4e4f9f6.jpg)  
Figure S30: Dissolution of NaCl in water. (a) Density profile of water in contact with NaCl(001) surface, with a representative snapshot from the simulation showing no dissolution events from the pristine surface. (b) Evolution of crystal size of 4×4×4 NaCl nanocrystal in water over time, comparing the MACE-MP-0 (red line) with an ML model explicitly trained to capture NaCl dissolution (black dashes) (30). Representative snapshots showing the dissolution progress of the crystal are shown above the plot.

## Similarity statement

The MP dataset contains 460, 100, 112, 13 and 29 structures composed exclusively of [H, O, Si], [H, O, Ti], [H, O, Cu], [H, O, Mo, S] and [H, O, Na, Cl], respectively. The corresponding number of structures inclusive of the given atoms along with other elements is 477, 215, 435, 260 and 190. Based on UMAP analysis, the closest atomic environments for each of these systems are mp-626085, mp-626550, mp-697660, mp-990086 and mp-504600. Two files are provided for each of the systems for visualising using chemiscope, one for inclusive and one for exclusive matches in the training set.

## Performance summary

All interface structures correctly predicted, including dissociative adsorption on $\mathrm { S i O _ { 2 } }$ and molecular adsorption on $\mathrm { T i O } _ { 2 } .$ At the salt/water interface correctly predicted dissolution from nanocrystal and no dissolution from flat surface on nanosecond time scale.

## A.20 Molten salts

![](images/c325b03fc8d633d9b9f4c792426572647e25cc0190e59b7de4b6ba0c48698a75.jpg)  
(a) MACE-MP-0b3+D3

![](images/0eb58c409ea5abac956fafa1352d47c6428a55b3113757820d6e59bb286d5de6.jpg)  
(b)  
Figure S31: $\mathrm { N a C l { - } U C l _ { 3 } }$ molten salt mixtures at 1100K. (a) Pair correlation function of $\mathrm { N a C l { - } U C l _ { 3 } }$ mixtures at 1100 K. (b) Example U Cl oligomers forming vertex sharing coordination polyhedra (U: yellow, Cl: green, Na: purple).

With increasing interests in molten-salt energy technologies, we have simulated binary $\mathrm { N a C l { - } U C l _ { 3 } }$ salt mixtures $\mathrm { ( N a C l ) _ { ( 1 - x ) } ( U C l _ { 3 } ) _ { x } }$ at diferent compositions using MACE-MP-0. The initial structures were randomized using Packmol in a cubic cell at the density estimated by the linear interpolation of the densities of constituent solid-state salt at 0 K. (199, 242). We then implemented geometric optimization using Lennard-Jones potential and further relaxed structures using MACE-MP-0+D3 with a two-step process: NVT relaxation through annealing at 1.2× target temperature for $5 \mathrm { p s } .$ , and NPT relaxation at 1100 K and zero pressure for 10 ps. Figure S31a presents the pair correlation functions between Cl – U, U – U, Cl – Cl in salt mixtures. The characteristic peaks and transitions are consistent with previous polarizable ion models $( 2 4 \beta )$ and AIMD simulations $( 2 4 4 )$ , except for a noticeable shift of U-U peak from 4.5 to 4 Å and a U-U peak formation at 5.5 Å at high $\mathrm { U C l _ { 3 } }$ concentration. The shift could be explained by the lack of Hubbard U correction for rare earth elements in MP, leading to unrealistic ionic radii and solvation shell in the mixture. We also note that there is a small U-U peak around 2.5 Å. This peak is absent in previous molten salt studies at high temperature $( 2 4 4 )$ , but as it is close to the equilibrium distance between U as demonstrated by the homonuclear diatomic curve (Fig. S62), its appearance indicates the formation of a few U – U bonds at a high fraction of molten $\mathrm { U C l _ { 3 } }$ salt.

## Similarity statement

The MP dataset contains 573 structures composed of at least one Na, U, or Cl atom, 14 elemental Na crystals, 14 elemental U crystals, and $\mathrm { 3 ~ C l _ { 2 } }$ molecular crystal structures. Based on UMAP analysis, we see that all atomic environments in the example system are similar to environments in the training data. We found that $\mathrm { C l } _ { 2 }$ molecular crystals are close to the molten salts but most of the pure U metals are found separated from the molten salt in terms of MACE descriptors. We provide

• T\_1100-P\_0-seed\_3-npt-5\_chemiscope\_input.json

to help visualize the interactive UMAP of molten $\mathrm { C l _ { 6 4 } N a _ { 2 8 } U _ { 1 2 } }$ on chemiscope.org.

## Performance summary

Correct pair distribution peaks and variation of peak positions as a function of concentration, with a notable shift in the first U-U peak position, due to absence of Hubbard-U correction.

## A.21 Room temperature ionic liquids

![](images/e046a71ccfdeac8c999d5db50807ec2be1717f3943a41ef410ed2c611214affc.jpg)

![](images/26ca255b1322b8b99c133f28682fe085d95b98f78eaa0687016190df7ca0f8df.jpg)

![](images/cfcf802baec127672af3857e32dbfb54bb11db9b8b165f33ffc8628391890b78.jpg)

![](images/0c78df7409d240dc9fcf1a2447de49fbbb84c0c54243843e2bb226e307d5db77.jpg)

![](images/e374295ac89086a9cab6ec380c1ab0d0e9927e46e27dc5d2f3d493c2a8292036.jpg)  
Figure S32: MD simulation of the BMIM $\mathrm { B F _ { 4 } }$ room temperature ionic liquid. The left panel shows energy as a function of the trajectory, starting from an energy minimization, followed by MD simulation in an NVT ensemble with a step-wise increase in temperature (dashed lines, right axis). The middle column of panels shows energy and force parity plots for configurations from the trajectory (red markers). The right top panel compares RDF to AIMD, and the right bottom panel shows a rigid-molecule volume-scan test (245).

Room temperature ionic liquids provide a class of organic solvents with desirable properties such as low melting and high boiling points, chemical inertness, and good ionic conductivity, making them applicable to diferent chemical and physical applications. Furthermore, these properties can be tuned by changing substituents on the anion or cations. The vast availability of substituents makes simulations at quantum mechanical accuracy to optimize these in silico a very interesting approach.

For the given example, the class of imidazolium-based ionic liquids was chosen. Simulations using the $\mathrm { B F _ { 4 } } ^ { - }$ anion with the 1-butyl-3-methylimidazolium (BMIM) cation were conducted. A single MD simulation was performed starting at the experimental density $( 2 4 6 )$ of BMIM $\mathrm { B F _ { 4 } }$ at 273 K. The temperature was stepwise increased from 273 K to 323 K. Between each increase, the cell was adjusted to the new density and equilibrated over 500 fs. All simulations are conducted using the MACE-MP-0b3 with additional D3(BJ) corrections

At each temperature, an NVT simulation using a Langevin thermostat was conducted for $5 0 \mathrm { p s }$ with a time step of 0.5 fs. From the final trajectory spanning $2 5 0 \mathrm { p s }$ over 5 diferent temperatures, data points were uniformly selected, and energies and forces were compared to DFT $( 2 4 7 )$ . Additionally, the radial distribution function was compared to an AIMD simulation, indicating a shift in the hydrogen positions compared to DFT. Furthermore, interatomic interactions are probed using a volume scan, demonstrating the importance of the additional D3(BJ) correction to stabilize the correct volume (see Figure S32). Finally, a MD simulation in an NPT ensemble at 1 atm and 300 K showed that the model reproduces the experimental density within 5%.

All models struggle to run simulations using a Cl<sup>–</sup> anion instead of $\mathrm { B F _ { 4 } ^ { - } }$ , as this results in Cl atoms bonding to the aromatic ring. To address this, fine-tuning was performed on 100 configurations of 16 ion pairs of BMIM Cl. A workflow using IPSuite (248) was used to set up the simulation box from SMILES $( 2 4 9 )$ generate GROMACS (250) input files and sample random configurations. The CL&P force field (251) was used in the 50 ns NVT sampling simulation. After fine-tuning, the MACE-MP-0b3-FT model was able to run stable simulations for BMIM Cl.

## Similarity statement

There are 52 structures in the MP dataset that explicitly include the $\mathrm { B F _ { 4 } }$ anion. Although there are organic nitrogen-containing molecules as well as heterocyclic systems, there are no alkyl-substituted imidazolium derivatives like BMIM in the training dataset. We provide BMIM\_BF4.json for a comparison of snapshots from the MD trajectory to the training dataset on chemiscope.org.

## Performance summary

Stable MD for BF anion, but Cl anion bonded to imidazolium. Bond formation is prevented by applying fine-tuned models. Intermolecular distance distribution shows small peak shift, and intermolecular attraction underestimated.

A. MACE Dynamics  
![](images/8ed8feca26dbf74c271f445fbf5d566defd24514a08f1c7fe02173272ce16ad4.jpg)

C. AIMD / MACE re-eval  
![](images/587e2cb5dc2e3259245b9523efa45807003810103132d38a16d32c03fe74fe0f.jpg)

D. MACE-MD solid rotor phase I (HCP)  
![](images/221800bbe6bab220b546ceb991a907fb09f4585732dfeddea1cd8a234c2455bd.jpg)

B. Phase Diagram  
![](images/9010cbac521b13f3147b972046c59dfc39b92c0a5d6872c0959214ce1252261b.jpg)

![](images/ede488f48a733607b9395e35b1707b30429fd78f8e9651462fe5fdd7adde72f9.jpg)

![](images/eaa7c537f039c367e9fbf25c3b65c4e597039a8070d2e79fbcf5cc00b959083f.jpg)  
E. MACE dimer curves

![](images/411ce1e12df131bd7c5b110c3238babdf804494e8dcc565b3518526c3da4c575.jpg)  
Figure S33: (A) Pressure/density dependence in MACE-MD compared to AIMD. (B) Illustrative phase diagram of high-pressure hydrogen (252,253). Horizontal lines show the NPT-MD simulations: MACE-MP-0b3 (dark red), MACE-MP-0b3-FT (red) (see text) and AIMD/PBE (black) (254). (C) MACE properties (pressure, energy, forces) evaluated on the AIMD trajectory and compared to the original PBE result. (D) MACE reproduces solid hydrogen phase I as a hexagonal-close-packing (HCP) lattice of free rotors. (E) MACE energy curves computed for diferent orientations of the $\mathrm { H _ { 2 } \mathrm { - H _ { 2 } } }$ dimers compared to DFT/PBE results. The distance is measured between the centers of mass of the two molecules. The curves were ofset along the y-axis to improve readability.

Condensed-phase hydrogen is an exotic state of matter that forms at extreme conditions in the core of larger planets and in specially-designed laboratory diamond anvil cells. Despite the simplicity of the hydro gen atom and molecule, the condensed phase exhibits fascinating phenomena such as entropy-driven phase transitions (255,256), phonon localization (257,258), quantum rotor solid phases (259), and an insulator-tometal transition (260,261). AIMD has been used extensively to study the molecular mechanisms underlying these phenomena, however, simulations are often afected by finite-size efects. Bespoke ML potentials (262), fitted to reproduce the interaction of hydrogen molecules with ab initio accuracy, have demonstrated sim ulations at an unprecedented level of detail, unlocking new scientific observations (260). Being so diferent from other materials in the MP database, solid hydrogen is a uniquely challenging test for MACE-MP-0b3.

The stability of the potential on this system was tested by running MD simulations at high pressure and by investigating the H-H and $\mathrm { H _ { 2 } \mathrm { - H _ { 2 } } }$ dimer curves for molecules in diferent orientations. The MD simulations started from an AIMD thermalized Pc-48 crystal structure (255,256,263) and pressure was slowly ramped up at constant temperature. The MACE-MP-0b3 potential is stable up to a density of $0 . 7 \mathrm { g } / \mathrm { c m } ^ { 3 }$ and pressure of 50 GPa, however it does not accurately reproduce the AIMD equation of state (EoS). At low pressures, the dynamics does reproduce the expected behaviour of hydrogen in phase I – HCP crystal of freely rotating hydrogen molecules. A fine-tuned variant of the potential, MACE-MP-0b3-FT, was obtained by sampling 50 configurations with densities ranging from $0 . 5 - 0 . 9 \mathrm { g } / \mathrm { c m } ^ { 3 }$ from a MD trajectory generated with an earlier MP potential. These configurations were evaluated with PBE and the MACE-MP-0b3 model was fine-tuned on this new dataset. The resulting potential is more robust and remains stable up to a remarkable 300 GPa and a density of $\mathrm { 1 . 0 g / c m ^ { 3 } }$ . Additionally, the MACE-MP-0b3-FT model accurately reproduces the AIMD EoS up to 130 GPa.

The accuracy of both potentials was also quantified by re-evaluating the pressure, energy and forces on an existing AIMD trajectory (254). MACE-MP-0b3 follows the overall trend of the PBE EoS up to $0 . 9 \mathrm { g } / \mathrm { c m } ^ { 3 }$ but shows a constant erroneous shift to lower pressures. MACE-MP-0b3-FT significantly improves the result and accurately captures the EoS up to $0 . 8 \mathrm { g } / \mathrm { c m } ^ { 3 }$ . A similar result is found for energy and forces, where MACE-MP-0b3-FT significantly improves the agreement with PBE in the density range $0 . 5 \mathrm { ~ - ~ } 0 . 9 \mathrm { g / c m ^ { 3 } }$ ， where new data was added. Finally, the energy dissociation curves for $\mathrm { H _ { 2 } \mathrm { - H _ { 2 } } }$ dimers are smooth at separation distances above 1.4 Å, which corresponds to distances observed in equilibrium MD. Similar smooth behaviour is observed for the H-H energy dissociation curve, where both models accurately reproduce PBE around the 0.75 Å equilibrium bond length of the $\mathrm { H _ { 2 } }$ molecule.

## Similarity statement

The MP dataset contains 17 structures crystal structure composed exclusively of H. From these, only 2 structures are above the $0 . 2 \mathrm { g } / \mathrm { c m } ^ { 3 }$ density value: mp-1096977 (hexagonal P4/mmm $0 . 2 4 \mathrm { g } / \mathrm { c m } ^ { 3 } )$ and mp-754417 (hexagonal P6/mmm $0 . 2 4 \mathrm { g } / \mathrm { c m } ^ { 3 } )$ , yet MACE-MP-0b3 was found to be stable up to around $\mathrm { 0 . 7 g / c m ^ { 3 } }$ We provide hydrogen\_exclusive.json for visualization on chemiscope.org.

## Performance summary

Correct solid hydrogen structure reproduced at low to moderate pressures by MACE-MP-0b3 with inaccurate EoS. At pressures above 50 GPa, the potential failed and resulted in unphysical structures. A MACE-MP-0b3-FT potential fine-tuned on 50 configurations successfully reproduced the EoS up to 130 GPa and remained stable up to 300 GPa.

![](images/f7888490365542c061a2f026932792b2ca0abda263b5f471c25437fdb84649ac.jpg)

![](images/05fa5dc80ef267ff92a1647d03020ac646d2cf7afa557c56dcbd228fc34cb39f.jpg)  
Figure S34: Decomposition of ammonia and borane at 1600 K. The plot shows the time evolution of cluster size in terms of the fraction of heavier atoms (B and N) found in each cluster size group. Snapshots of the system at diferent times show the growth of BN clusters and evolution of $\mathrm { H _ { 2 } }$ molecules.

Ammonia and borane form an adduct $\mathrm { N H _ { 3 } B H _ { 3 } } .$ . At high temperatures, these molecules lose hydrogen gas to give increasingly heavier B- and N-containing molecules, ultimately resulting in the growth of hexagonal boron nitride (hBN) (264). We simulated this process with MACE-MP-0b3 by running NVT molecular dynamics simulation of 32 ammonia and 32 borane molecules in a cubic box of length 16 Å, at a temperature of 1600 K for 1 ns with 0.5 fs time step. We analysed the time evolution of the system in terms of the sizes of heavier atom clusters (excluding hydrogen), illustrated in Fig. S34. Initially, the formation of ammonia borane adduct and small borane clusters is seen, while in 100 ps timescales B and N atoms are increasingly more clustered, with preference for B-N bonds over homonuclear bonds. Ultimately, an hBN-like fragmen is formed.

## Similarity statement

The training set contains 67 structures composed of H, B, N elements. The training set contains various structures encountered during the simulation including ammonia, borane, and HBN compounds of various stoichiometries, for example borazine $\mathrm { ( B _ { 3 } N _ { 3 } H _ { 6 } ) }$ and $\mathrm { ( B N H _ { 2 } ) _ { n } }$ chains. We performed UMAP analysis for 100 frames taken from a 1 nanosecond MACE-MP-0 MD simulation against training data containing at least one of the HBC elements and any other elements. Based on the UMAP values, most of the simulation atomic environments are clustered near the training data, with exceptions being species with unusual valency (e.g. BH ). The closest structures in the training set are mp-1197795, mp-1203334 (both containing B and N, among other elements) and mp-1214811 $\mathrm { ( B _ { 6 } N _ { 6 } H _ { 1 0 } }$ bicyclic aromatic compound). We provide ammonia-borane.json for visualization on chemiscope.org.

## Performance summary

Model correctly predicts hydrogen production and BN cluster formation from thermal decomposition of $\mathrm { N H _ { 3 } B H _ { 3 } }$

## A.24 Heterogeneous Catalysis

Computational heterogeneous catalysis evolves around the exploration of operando catalyst stability and catalytic reaction mechanisms to provide information about the nature of the active site that defines a catalyst’s performance. This information provides a basis for screening applications to find eficient and ideally non-precious and non-toxic catalysts. To this end, a variety of atom-scale properties are investigated, including bulk and surface energies to evaluate catalyst stability in (surface) phase- or Pourbaix diagrams, as well as adsorption energies, reaction thermodynamics, and reaction barriers that are key to elucidating mechanisms and catalytic activity (51). Local geometry optimizations and transition state searches via e.g. NEB calculations (228,229) that yield target properties are usually conducted on slab models that exemplify the catalyst surface. By expanding the usual surface science approaches via thermodynamic referencing of protons and electrons to pH and applied potential on basis of the computational hydrogen electrode (CHE) (61), concepts in thermal catalysis can be extended to electrocatalysis. This approach provides fairly robust results even though the simulation of the electrolyte, charged species or an applied potential and thus the direct influence of the electrified solid/liquid interface is omitted. The computationally involved methodology is fully transferable to MACE-MP-0 and we apply it in full to the examples presented in the main text and below.

## A.24.1 Pourbaix diagrams

![](images/836b053cfddb782c78e01a915faa55e76ab5b2a22d312fc2a1791aab226f74da.jpg)  
b

![](images/1a92a7bf3deb6f9660adaf24746ea63bed09a96b9e047327b7546baf0fa95edb.jpg)

c  
![](images/26748eafc14aa1a716d35d094a76fd36a7ff8997209153520226a38be09ab9d5.jpg)

d  
![](images/86397a234847de9f8461d0ed7f314522b7eefe23ba22b291c90c752371559a5f.jpg)

![](images/dddd65cf3d9821263ce60edaf2239abdab369e185602e11cbe4a0c5f9bd9f83a.jpg)  
Figure S35: Pourbaix diagrams of CuO bulk systems with energies of relevant solid compounds taken from (a) the MACE-MP-0 calculations and (b) the MP reference. (c) and (d) shows the MACE-MP-0-calculated Pt(111) surface Pourbaix diagrams at pH = 0 and at various pH, respectively, which are in good agreement with (39). Diferent stable surface structures are represented in diferent colors. (e) shows the stable Pt(111) surface structures from low to high applied potentials. The red dashed lines indicate the stable window of water ranging from $U _ { \mathrm { R H E } } = 0 \mathrm { V }$ to $U _ { \mathrm { R H E } } = 1 . 2 3 \mathrm { V }$ (U<sub>RHE</sub> ≈ U<sub>SHE</sub> + 0.059 · pH).

In Fig. S35 we show the Pourbaix diagrams, calculated by MACE-MP-0 with D3 corrections, which illustrate the aqueous stability for a CuO bulk and a Pt(111) surface in dependence of applied potential and pH as referenced by the CHE. Structures for bulk CuO and all other related oxide and peroxide compounds are taken from MP and are subsequently optimized (both atomic positions and cell parameters) using MACE MP-0. The energy corrections for oxides and peroxides, as well as the free energies for aqueous ions, are consistent with the values used in MP. As shown in Fig. S35a and b, the overall trend of the CuO stability predicted by MACE-MP-0 is well-aligned with the result given by MP, except for the narrow region of the $\mathrm { { C u _ { 2 } O } }$ phase that is not reproduced by MACE-MP-0. As depicted in Fig. S35c–e, MACE-MP-0 predicts that the Pt(111) surface starts to oxidize at $U _ { \mathrm { S H E } } = 0 . 7 2 \mathrm { V } \ ( \mathrm { p H } { = } 0 )$ , followed by a step-wise increasing ${ \mathrm { O H ^ { * } } } / { \mathrm { O ^ { * } } }$ surface coverage with more positive electrode potential. This is generally in good agreement with the $\mathrm { P t } ( 1 1 1 )$ surface Pourbaix diagram reported previously (58) (39), despite the predicted starting oxidation potential being 0.06 V too low.

## A.24.2 Linear Scaling Relationships (LSR)

![](images/26c2ac7a27ded549447dc941a4c2b08b374f00c78888f5219280e7c6e6f4a349.jpg)

![](images/96a2f61c9bd87f731eb31ab03ad91cd0203961928cf9583f62725d8129b0885c.jpg)

![](images/3c0468f4d226ad2992df87de3323f7738a0841bbee95f846fa174e23994160a9.jpg)

![](images/4907ef342408b6264e846db0172fc5d4d90c77306be4d045a157e6b55912fccf.jpg)

![](images/b14dbc3172f5627268361dff8c593331e40f79291515abfa59d482bdaef4e217.jpg)

![](images/370fb0621846d215a99afe0c99d959015d405236cbb1d14a2a69670c2a0103e0.jpg)

![](images/3c11aa756bdf04d6789cde301a2718a14832e236e5fde7b8c9d9c2b8daf60099.jpg)

![](images/0ac60e3adebd8787b2ae81d03af6a9a64a2743cccad5a2b080ebeef501309a49.jpg)

![](images/57eebd857748131de3a33ed2d1d51c36ddd922a48df039ecdad0a27eecc13373.jpg)  
Figure S36: Correlation plots (a) between the adsorption energies of two intermediates at the same (hollow site) of tightly packed metal surfaces (b). The correlation between $^ { * } \mathrm { O }$ and $^ * \mathrm { C }$ (c) is not linear (in agreement with the literature).

Adsorption energies of molecules and intermediates are indicative of catalyst reactivity and often used as descriptors in screening studies for catalyst materials. The adsorption energies are governed by electronic and geometric factors. Provided a consistent geometric environment (e.g. a hollow site of a tightly packed metallic lattice) across diferent metal surfaces, the trend in adsorbate binding energies resulting primarily due to electronic efects can be observed. A well-known property of catalytic surfaces $( e . g .$ transition metals) is that binding energies of individual intermediates are not independent of each other, as a consequence of the varying degree of occupation of the metallic d-band $( 4 0 , 6 4 )$ . Linear scaling relationships (LSR) were found for a range of metallic surfaces and molecules that bind to this surface through the same atom (e.g.

E scales with $\mathrm { E H _ { x } } ,$ where $\mathrm { E } = \mathrm { C } , \mathrm { O } , \mathrm { N } , \mathrm { S }$ and $\mathbf { x } = 1 , 2 , 3 )$ , however, this scaling is not linear when comparing adsorbates that bind through diferent atoms $( e . g . \mathrm { ~ C ~ }$ versus O).

In Fig. S36 we show the correlation between the adsorption energies of $\mathrm { E H _ { x } }$ , where $\mathrm { E } = \mathrm { C } , \mathrm { O } , \mathrm { N } , \mathrm { S }$ , and x $= 0 , 1 , 2 , 3$ . The structures (Fig. S36b) were relaxed with the MACE-MP-0 model with D3 correction (cutof = 4 nm), and the adsorption energy was computed as $\Delta E _ { \mathrm { a d s } } = E ( a * ) - E ( * ) - E ( a )$ , with a as the adsorbate and \* as the empty surface site. The observed correlations are linear in all cases except for the correlation between O and C. In Fig. S36, the MACE-MP-0 computed adsorption energies (blue/green/orange circles) are compared to the corresponding DFT values (connected with faint gray lines to faint gray circles) as reported by Norskøv $( \mathit { 4 0 } )$ . In this plot, although the absolute error of the obtained adsorption energies in comparison to the DFT values is high (which is not surprising as the model is extrapolating in this example), the trend of grouping metals into passive (noble, e.g. Au) catalytic (so-called Pt group) and non-reducible (e.g. Zr) is correctly captured and the essence of the LSR relationships was reproduced with the MACE-MP-0+D3 model.

## A.24.3 CO (electro-)oxidation on Cu

We test the ability of MACE-MP-0 to predict the catalytic reaction mechanisms for the oxidation of CO on diferent facets of $\mathrm { C u } ,$ as previously explored via DFT (67). Specifically, we evaluate two complex potentialindependent reaction steps of the CO oxidation, $\mathrm { O H ^ { * } + C O ^ { * }  C O O H ^ { * } }$ and $\mathrm { O H ^ { * } + C O O H ^ { * }  C O _ { 2 } ( g ) }$ $+ \ \mathrm { H _ { 2 } O ( g ) }$ as shown in Fig. Fig. S37. Each reaction contains two reaction barriers, labeled i, ii and iii, iv, respectively. Other reaction steps of the CO oxidation which we do not include in our evaluation, are the adsorption of $\mathrm { C O ^ { * } }$ and $\mathrm { O H ^ { * } }$ , where the latter is an electrochemical process that can be described via the CHE (61). We recompute the reaction pathways for two Cu terraces (111) and (100) and two step-sites (110) and (211) via geometry optimizations of the initial and final states and subsequent NEB calculations (one for each reaction barrier i-iv) in lattice-parameter-adjusted simulation cells.

The reaction profiles and reaction barriers from the converged NEB calculations are shown in Fig. Fig. S37 for PBE+D3, MACE-MP-0+D3, and fine-tuned model (+D3). Fine-tuning was performed via a training set of 70 structures which was collected by drawing every fifth MACE-MP-0 NEB trajectory image and recomputing energies and forces with the computational settings of the MPtrj dataset. The foundation model MACE-MP-0+D3 shows in most cases qualitative agreement to the PBE+D3 reference, capturing the trends in barrier height diferences for reaction steps i-iv. Quantitatively, the MACE-MP-0 barriers are underestimated, in line with systematic softening behavior noted in (265). Except to this are the cases of $\mathrm { C O _ { 2 } }$ and $_ \mathrm { H _ { 2 } O }$ desorption (vi) for the (110) and (211) facet. Here, the barriers are overestimated due to an underestimated final binding energy and (relatedly) a diferent final state geometry. In contrast, the fine-tuned model shows near-quantitative agreement in terms of the barrier heights, deviating on average by only 0.056 eV). This close agreement does not become immediately apparent when comparing the NEB profiles which show some deviations. This can be attributed to a diferent number of images in the climbing image NEB calculations (43 for MACE and 19 for PBE+D3). To better demonstrate the accuracy of the fine-tuned MACE, we additionally performed PBE+D3 single point calculations for images of the fine-tuned NEB path, illustrating excellent agreement with the PBE-D3 energies.

## A.24.4 $\bf { I n _ { 2 } O _ { 3 } }$

As a final test system we investigate a key step $\small \mathrm { ( C H _ { 2 } O _ { 2 } \longrightarrow C H _ { 2 } + O ) }$ in carbon dioxide hydrogenation to methanol over indium oxide via an NEB transition state search. This reaction has been extensively studied with ab initio methods due to indium oxide’s promising selectivity compared to conventional modified copper catalysts $( 4 1 , 6 8 )$ . First, we perform a global geometry optimization of the reactant near an oxygen vacancy. MACE-MP-0 correctly identifies the three-oxygen-coordinated indium as the active site (41). Following a NEB calculation MACE-MP-0 predicts the reaction barrier within 15% of that investigated with DFT (1.16 eV vs. 0.98 eV), as visible in Fig. 2. Fine-tuning with just five single-point DFT calculation recovers the barrier with quantitative accuracy.

![](images/c267bcbae074e08e8c1dc5d5fd977bd2c446a9c96beca89a051d62d08b0098a2.jpg)

![](images/42c071d421931b50f949daefbe1d4b1b0d98a65c2e8727a10ddb87172807aa36.jpg)  
Figure S37: NEB profiles (top) and extracted barriers (bottom) of reactions (i-iv) computed for the potential independent steps in the multistep reaction mechanism of CO electro-oxidation on Cu for the low index facets (100), (110), (111), and (211). The reaction mechanism without implicit solvent is adapted from (67). The NEB calculations were carried out with MACE-MP-0b3 (orange), a finetuned model (lightblue) and DFT (darkred), each with the D3 dispersion correction. Additionally, single point PBE+D3 calculations (deepblue) were performed for the finetuned NEB-path. Faint vertical lines indicate minima and saddle points along the reaction coordinate for reaction steps i-iv.

## Similarity statement

With the exception of the CuO bulk Pourbaix diagram, which is based on structures from the Materials Project, all presented examples treat surface slab models (with and without reacting adsorbates) and represent a significant extrapolation. The dataset does not include any such slab models but only related bulk structures. These bulk structures include 6 bulk structures that contain Pt, O, H and 15 bulk structures that contain Pt and O for the Pt Pourbaix diagram and the corresponding LSR example (similar number for other metals in the LSR), 8 diferent Cu-bulk phases and 111 structures composed of $\mathrm { { C u , O , C u , } }$ and H along with other elements for the example of CO oxidation on diferent Cu facets, and 9 structures that contain In, O, H and C and a 825 bulk structures that contain indium and oxygen for the $\mathrm { { I n } _ { 2 } \mathrm { { O } _ { 3 } } }$ example. The most similar configurations for the CO oxidation example are $\mathrm { C u _ { 2 } H _ { 4 } C _ { 4 } N _ { 3 } O }$ with the Materials Project ID mp-686268 and for the $\mathrm { { I n } _ { 2 } \mathrm { { O } _ { 3 } } }$ example $\mathrm { ( N H _ { 4 } ) I n ( O H ) P O _ { 4 } }$ with the ID mp-764968. We provide Pt\_LSR.json and COoxCu\_closest\_training\_points.csv for the LSR and CO oxidation example to help visualize the interactive UMAP on chemiscope.org.

## Performance summary

Solid energies accurately predicted leading to correct Pourbaix diagrams. Adsortion energies overestimated, but linear scaling relationships between diferent surface/adsorbate pairs preserved. Minimum energy paths for reactive steps qualitatively correct, in some cases small (0.2 eV) in other larger (0.5 eV) energy errors.

## A.25 Carborane rearrangement

![](images/b0af07a7c9559d2abb5a4a53c4256b3b887ccd84ac2fcea95dbe5741e443b477.jpg)  
Figure S38: MACE-MP-0b3 and MACE-MP-0b3-FT NEB minimum energy paths for the isomerization reaction of ortho-carborane to meta-carborane. DFT energies, evaluated on selected structures, are shown. All energies are shown relative to the ortho isomer energy. On the right, end point and transition state structures are illustrated.

Carborane $\mathrm { ( C _ { 2 } H _ { 1 2 } B _ { 1 0 } ) }$ is an organoboron compound with uses in drug discovery (266) and organometallic chemistry (267). It adopts icosahedral cluster structures, with three isomers based on diferent relative positions of carbon atoms: ortho (o), meta (m), and para (p). The thermally activated rearrangements between these isomers have been thoroughly studied (268), with several mechanisms proposed involving triangular face rotation (TFR). We used MACE-MP-0b3 to study two pathways from the ortho isomer to the meta isomer: one involving an anticuboctahedral transition state (by mutual rotation of two opposite faces), the other involving the rotation of a single triangular face.

We used MACE-MP-0b3 to obtain rearrangement pathways for each mechanism. The o and m isomer structures were relaxed with a force tolerance of $0 . 0 1 \mathrm { e V } / \mathrm { \AA }$ using MACE-MP-0b3. Pathways were obtained using nudged elastic band with 50 images, relaxed with a force tolerance of $0 . 0 5 \mathrm { e V } / \mathrm { \AA }$ , first with spring constants of 0.5 and then $0 . 0 5 \mathrm { e V } / \mathrm { \AA } ^ { 2 }$ . We also evaluated energies of the images at the PBE/def2-TZVPPD level of theory using ORCA 5.0.3 (269).

## Fine-tuning

We finetuned MACE-MP-0b3 using the ortho, meta, para structures and 7 high-energy structures from various pathways connecting these isomers. MACE-MP-0b3 and MACE-MP-0b3-FT pathways, along with some reference DFT energies, are shown in Figure S38. MACE-MP-0b3-FT gave larger energy barriers than MACE-MP-0b3: 2.56 eV vs 1.52 eV for the anticuboctahedral mechanism and 2.32 vs 1.45 eV for the single TFR mechanism. While fine-tuning improved energy errors in the high-energy regions, the reaction energy errors were not improved significantly. The reference DFT reaction energy is -0.647 eV while MACE-MP-0b3 and MACE-MP-0b3-FT predicted -0.355 and -0.380 eV, respectively.

## Similarity statement

The training set contains 5 structures composed of H, B, C elements, and 21837 structures that have H or B or C along with any other elements. The dataset contains 2 structures or containing icosahedral $\mathrm { C _ { 2 } H _ { 1 1 } B _ { 1 0 } }$ clusters linked by a C-C bond to form a dimer, 1 icosahedral borane $\mathrm { B _ { 1 2 } H _ { 1 2 } }$ cluster and 18 other borane clusters containing trigonal $\mathrm { B _ { 3 } }$ faces. Along these, the dataset contains several hundred structures involving derivatives of borane and carborane clusters such as salts, metal complexes, and halogenated species. The closest structures in the training set are mp-1194548 $\mathrm { ( C _ { 4 } H _ { 2 2 } B _ { 2 0 } }$ containing two icosahedral carborane clusters joined with a C-C bond), and metal complexes containing carborane ligands: mp-759303, 705569, 1199795, 1198024.

Carborane rearrangement pathways found with MACE-MP-0b3 are qualitatively correct but do not lie on the reference DFT minimum energy path, as shown by the >1 eV energy errors relative to DFT in the high energy regions of the pathway.

## Performance summary

## A.26 Transition Metal Dichalcogenides

a) ${ \mathsf { M o S } } _ { 2 }$ Equilibrium Edge Structures  
![](images/1199ab9c499704ea9eb1c4fcfe54d336bd14ff91835170e973f5109e7347c24e.jpg)

b) Defect Formation Energy in WS<sub>2</sub>  
![](images/9c31f0367c3866d7bb07ad061fecef48b464c415bfe2aa72df2c287f0db7a1ee.jpg)  
Figure S39: Panel (a) shows four ${ \mathrm { M o S } } _ { 2 }$ edge models of diferent type and sulfur coverage $( \theta _ { S } )$ . DFT-predicted structures are obtained from (270). Geometry optimizations using MACE-MP-0b3 and MACE-MP-0b3-FT starting from DFT-optimized structures are shown. Panel (b) compares $\mathrm { W S _ { 2 } }$ defect formation energies predicted by MACE-MP-0b3, MACE-MP-0b3-FT, and DFT-PBE results from (271). Geometries of defects considered here as relaxed using MACE-MP-0b3 are also shown in panel (b).

Edges in ${ \mathrm { M o S } } _ { 2 }$ and TMDs more broadly are known to be sites of high reactivity with much relevance to TMD-catalyzed reactions and material aging studies. Studies have recently addressed the structure of ${ \mathrm { M o S } } _ { 2 }$ edges under various conditions using DFT (270). Here, we examine stable Mo-edge and S-edge configurations with sulfur coverage $\theta _ { S } = 0 . 5$ and $\theta _ { S } = 1$ from (270). The edge models are multi-layer models, i.e stacked infinite stripes. Figure S39a shows the ${ \mathrm { M o S } } _ { 2 }$ edge structures considered. Geometry optimization performed on the DFT-optimized structures using MACE-MP-0b3 and MACE-MP-0b3-FT generally preserved the configurations. One notable deviations was observed for the MACE-MP-0b3 model prediction. The $\theta _ { S } = 0 . 5$ S-edge configuration slightly deviated from the DFT-predicted zigzag structure which was corrected following fine-tuning. To assess the extent of deviation, the $\theta _ { S } = 0 . 5$ S-edge was further geometry-optimized using DFT, quickly converging in 9 steps to the DFT minimum which was 1.6 eV lower in energy. We further assessed the MD stability of MACE-MP-0b3 + D3 dispersion on these structures by running 100 ps of MD (NVT ensemble) at 300 K. This was also repeated using the fine-tuned model MACE-MP-0b3-FT. The MD simulations were found to be stable for the edge configurations above, using both models. Select MD trajectories can be found in supplementary files.

Defects have a significant impact on the optical and electronic properties of 2D TMDs and come in various types including vacancies. We assess the ability of MACE-MP-0 to describe defect formation energies $\left( E _ { f } \right)$ of various defects in $\mathrm { W S _ { 2 } }$ as compared to PBE results from (271). The formation energy is calculated using the formula:

$$
E _ {\mathrm{f}} = E _ {\mathrm{defect}} - E _ {\mathrm{pristine}} - \sum \Delta n _ {i} \mu_ {i}\tag{S6}
$$

where $E _ { \mathrm { d e f e c t } }$ and $E _ { \mathrm { p r i s t i n e } }$ are energies of the $\mathrm { W S _ { 2 } }$ with and without defects, $n _ { i }$ and $\mu _ { i }$ are the number of atoms and chemical potential of element i. The chemical potential of S obeys the equilibrium condition $\mu _ { \mathrm { W S } _ { 2 } } = \mu _ { \mathrm { W } } + 2 \mu _ { \mathrm { S } }$ , and is bounded by predefined S-poor and S-rich conditions: $\begin{array} { r } { \mu _ { S } ^ { \mathrm { b u l k w } } \leq \mu _ { S } \leq \frac { 1 } { 2 } \mu _ { S } ^ { \mathrm { S } _ { 2 } } } \end{array}$ . It is calculated with respect to the α-S as the reference state (271). Figure S39b shows $E _ { F }$ values predicted by MACE-MP-0b3, MACE-MP-0b3-FT and DFT are in qualitative agreement with regards to trend. MACE-MP-0b3-FT showed significant improvements in quantitative agreement with DFT-PBE particularly for high-energy defects such as $V _ { W S _ { 3 } }$ and $V _ { W }$

## Fine-tuning

We finetuned MACE-MP-0b3 on a collection of data comprising both $\mathrm { M o S _ { 2 } }$ and $\mathrm { W S _ { 2 } }$ structures. For ${ \mathrm { M o S } } _ { 2 } ,$ 60 configurations were added in total. These comprise 15 snapshots from MACE-MP-0b3 MD runs of each of the four edge models. For $\mathrm { W S } _ { 2 } ,$ 45 configurations in total were added which include three rattled copies of each of the defects and reference state configurations: pristine $\mathrm { W S } _ { 2 } ,$ α-sulfur, tetragonal $\mathrm { W O } _ { 3 } ,$ body-centered cubic tungsten, $\mathrm { S _ { 2 } }$ and $\mathrm { S O _ { 2 } }$

## Similarity statement

The majority of the Mo – S or $\mathrm { W } - \mathrm { S }$ containing structures in the database include primitive units of layers of $\mathrm { M o S _ { 2 } }$ or $\mathrm { W S } _ { 2 } .$ . However, clusters of Mo – S and W – S were found as well. Edge models for ${ \mathrm { M o S } } _ { 2 }$ are rare, with three structures identified (mp-990083, mp-989179 and mp-990086). These include a variant of the $\theta _ { S } = 1$ S-edge and the $\theta _ { S } = 0$ Mo-edge. No defect models of $\mathrm { W S _ { 2 } }$ were found in the dataset.

## Performance summary

Geometric reconstruction of nanoribbon edges mostly correct, apart from small deviations. Ordering of defect formation energies qualitatively correct with an overall tendency to underestimate precise values.

## A.27 Electrode-electrolyte interface / Battery system

![](images/b370d7a24db0dc1b6b4658fdc2322357fd256383d5651e701a2b8be868dd8205.jpg)  
Figure S40: (A) Flowing EC/EMC $\mathrm { L i P F _ { 6 } }$ liquid electrolyte with stable density and intact molecules at 500 K NPT MD. (B) MACE-MP-0b3 and MACE-MP-0b3-FT Intra-/Inter-molecular energy $/$ forces $/$ virial evaluated on independent PBE test set spanning all possible compositions of $\mathrm { E C / E M C \ L i P F _ { 6 } }$ electrolyte at densities between $0 . 1 { - } 2 . 5 \mathrm { g } / \mathrm { c m } ^ { 3 }$ . Note that the 10 $\mathrm { F T }$ configurations were randomly selected from this set of 200 configurations. (C) Rigid-molecule volume-scan test (245) for both neat EC/EMC solvent and full EC/EMC $\mathrm { L i P F _ { 6 } }$ electrolyte, compared to PBE. (D) Full battery simulation (Cu | H-capped graphite+Li | $\mathrm { E C / E M C + L i P F _ { 6 } \mid N M C + L i \mid ( \mathcal { Q } 7 \mathcal { Q } ) } )$ , final snapshot of 500 K MACE-MP-0b3 NVT-MD, showing degraded solvent (grey iso-surface molecules), new $\mathrm { C O _ { 2 } }$ (green iso-surface) and $\mathrm { H _ { 2 } O }$ (purple iso-surface) molecules, oxygen atoms originating from the cathode floating in the electrolyte (solid red spheres). (E) Time progression of the predominant molecular species in the electrolyte for the two NVT simulation settings (1. neat NMC, 2. H-capped NMC).

Atomic-level interactions between the electrodes and electrolyte play a crucial role in determining the performance of electrochemical devices, including batteries, fuel cells, and electrocatalysts. Understanding these interactions is essential for optimizing the energy storage, conversion, and catalytic properties of these devices and to this end molecular modelling plays a crucial role. The remaining challenge is that processes underpinning transport and degradation in these devices take place on a long time scale, inaccessible to ab initio simulations. MLIPs are ideally suited to bridge this gap, bearing in mind that these complex materials and heterogeneous interfaces cover an extensive chemical space which poses a big challenge to ML models. Here we test the performance of MACE-MP-0b3 on two separate systems – pure (EC/EMC $\mathrm { L i P F _ { 6 } ) }$ electrolyte and the complete battery including the copper interface, anode, electrolyte and NMC cathode (totalling 9 chemical elements). Additionally, we test a fine-tuned model, MACE-MP-0b3-FT, for the pure electrolyte. We performed MD simulations at 500 K using the models plus the D3 correction to stress-test the qualitative robustness of the potentials. Further, we quantitatively assessed the potentials on a separate 200-config PBE test set in order to establish the accuracy of describing intra- and intermolecular interactions.

Previous work (245, 273, 274) has shown that modelling even the neat solvent is a challenge to MLIPs owing to the weak, but crucially important, inter-molecular interactions. Here we find that MACE-MP-0b3 is stable in the NPT ensemble at 500 K, the density is preserved while the electrolyte (solvent+salt) remains liquid and all molecules remain intact for the entire duration of the simulation (1 ns). A second NPT simulation was performed with MACE-MP-0b3-FT – a model fine-tuned on 8 electrolyte and 2 pure solvent configurations with densities between $0 . 1 { - } 2 . 3 \mathrm { g } / \mathrm { c m } ^ { 3 }$ that were selected from the 200-config PBE data set. The dynamics was found to be similarly robust with stable density and intact molecules, however the densities and difusivities found with the fine-tuned model are more physically realistic, meaning the electrolytes is less dense and and significantly more difusive, as expected at 500 K. The accuracy of both models was independently tested on the 200-config PBE test set of electrolytes spanning all physical compositions and densities (will be published elsewhere). The MACE-MP-0b3-FT model yields lower RMSEs on both intra- and inter-molecular properties, demonstrating that fine-tuning can significantly specialize the potential with minimal number of new training data points (10 configs). That MACE-MP-0b3-FT reproduces intermolecular interactions better than MACE-MP-0b3 is also clearly illustrated on the rigid-molecule Volume Scans (245) test. MACE-MP-0b3-FT accurately describes the PES as compared to PBE for both the neat solvent and the full electrolyte. Note that the potential correctly captures the $1 / r$ Coulomb scaling of the energy up to large volume (low density), despite its short-range nature.

The full battery was simulated by MACE-MP-0b3 in the NVT ensemble, since the volume of the entire system was not stable in NPT simulations (possibly the result of large compressibility diferences along the x-direction normal to the liquid electrolyte layer vs the y/z-directions along the solid electrode slabs). All NVT simulations were stable at 500 K for the entire simulation time (1 ns). The electrolyte Li-ions were found to deintercalate from both the graphite anode and NMC cathode and the electrolyte was mobile. The H-capped graphite was found to be inert, whereas the cathode-electrolyte interface exhibited pronounced reactivity. Evident from the start of the simulation was the extensive proton transfer from the carbonate solvent (EMC in particular) to the oxygen atoms in NMC. This in turn led to continuous breakdown of solvent molecule (which became a radical) and chemisorption onto the cathode surface, possibly demonstrating the initial steps of SEI formation. Notably, substantial amounts of $\mathrm { C O _ { 2 } }$ and $\mathrm { H _ { 2 } O }$ were generated in the process Furthermore, oxygen atoms were easily extracted from the cathode leaving behind binding sites for the oxygen-rich carbonate molecules. A separate simulation setting was tested where the exposed oxygen atoms of the cathode were hydrogenated before the simulation. Similar reactivity was observed albeit with diferent outcomes, notably more water molecules and less carbon dioxide was generated in the process. These early simulations demonstrate MACE-MP-0b3 is robust for battery interfaces and showcase the initial steps in modelling the SEI formation with ab initio accuracy – which has been a long-held dream of the scientific community.

## Similarity statement

To perform the similarity analysis, 100 representative (decorrelated) structures were taken from the previously described simulations. While the MP dataset does not contain liquids, for all three simulations the UMAP analysis showed that all atomic environments were well represented in the MP dataset. More specifically, the pure electrolyte was found to contain environments close to mp-995234 and mp-995218 which correspond to HCO and $\mathrm { H } _ { 4 } \mathrm { C } _ { 5 } \mathrm { O } _ { 2 }$ , respectively. These configurations were also found to be similar for the snapshots obtained by running the electrolyte-anode interface, and also notably included mp-707412 corresponding to $\mathrm { H _ { 2 2 } C _ { 1 0 } O _ { 3 } }$ . For the entire battery system configurations such as mp-1194779 and mp-698267 were found to be similar which correspond to $\mathrm { C u H _ { 3 } C _ { 3 } O _ { 4 } }$ and $\mathrm { C o H C O _ { 3 } }$ respectively. We provide:

• interface\_chemiscope\_input.json

• battery\_chemiscope\_input.json

• electrolyte\_chemiscope\_input.json

to help visualize the atomic environments against the MP dataset at chemiscope.org.

## Performance summary

Fine-tuning considerably improved solvent and electrolyte property (density, difusivity) prediction. Full battery simulations were stable at fixed volume but unstable with variable volume, and show electrolyte reactions at unpassivated electrode.

## A.28 Metal–organic frameworks

![](images/05c110ca0e186c55ac40f2fb9e9fe7030db0e59547a8ff8c51f9d2efe8e90354.jpg)

![](images/c677c2012a4bc81ed45738661730596dffd398f0a51568b032ddfd8a6e6c194c.jpg)  
(a)

![](images/b547daafa95b2882f1a1add513933235ab663e6e8871744f715048b80309aa8e.jpg)

![](images/2530e49848d402d3e0d3818497e4ca3234368fb8caec6d0eac5ea67a559a4754.jpg)  
(b)

GGA only, incompatible PSPs (3955 MOFs)  
![](images/108c4f681426c6c32ff8a9e292375a4b5332f4b09f40430324c3b46f86324546.jpg)  
(c)

GGA+U only, same PSPs (1521 MOFs)  
![](images/d0c67cb0c51ae5e4ec5f765e1a54e277e348505d1b1e50e8e7f438c6c3b87844.jpg)  
(d)  
Figure S41: (a) Top panel: instantaneous distance between the $\mathrm { M g }$ center and the closest oxygen from $\mathrm { C O _ { 2 } }$ in $\mathrm { M g - M O F { - } 7 4 }$ , the red line shows the predicted average value from previous work. (71) Bottom panel: instantaneous angle between $\mathrm { M g }$ center, closest oxygen and carbon in the $\mathrm { { C O } _ { 2 } , }$ red line indicates an average value from previous work from Ref. (71) (b) Elemental dependence of energy error distribution over the periodic table on complete QMOF dataset (20,375 relaxed structures) (69, 70), correlating with incompatible pseudopotentials used between MPtrj training and QMOF test sets (Table S3). The absolute error of total energy was equally distributed to all atoms in the single MOF structure, and the average of each absolute error across diferent MOF structures were averaged for each element. (c) MACE-MP-0b3 energy predictions compared to QMOF GGA-PBE calculations using pseudopotentials (PSPs) incompatible with the $\mathrm { M P T r j }$ . Structures that would be calculated at GGA-PBE+U level by MP standard, i.e. structures containing oxygen (or fluorine) and any element of V, Cr, Mn, Fe, Co, Ni, W, or Mo, are excluded. (d) MACE-MP-0b3 energy predictions compared to QMOF GGA-PBE calculations on only the structures that would be calculated at GGA-PBE+U level by MP standard. QMOF structures calculated with incompatible PSPs are excluded.

## A.28.1 QMOF

Given that MACE-MP-0 is pretrained against PBE, whereas QMOF was constructed from PBE-D3(BJ) calculations to account for dispersion corrections (29, 153), in the comparison with QMOF, we compare MACE-MP-0 predicted energies with QMOF PBE energies by subtracting the dispersion correction from total QMOF energies.

We noted that most of the high-energy error MOF structures have high atomic density (Figure S41c inset), and that the errors cannot be canceled by adding dispersion correction. In Figure S41b, we analyze the element-wise energy error per atom by distributing the absolute energy error per atom to the constituen elements by the corresponding composition in each MOF structure. As presented in Figure S41b, there is a strong elemental dependence of energy error per atom. Most of high error elements can be attributed to the diference of chosen pseudopotentials used by MP and QMOF databases (in particular the choices of which electrons are treated as valence states), see Table S3.

Figure S41c and Figure S41d present the incompatible QMOF entries excluded from the analysis in Figure 3a. The incompatibility stems from (i) diferent, incompatible pseudopotentials (PSPs), or (ii) mismatched calculation parameters (with or without Hubbard U correction) used in QMOF and MP database, or the combinations of both. Figure S41c compares MACE energies with QMOF PBE energies calculated with incompatible PSPs (case i). Figure S41d compares MACE energies with QMOF PBE calculations on structures that would be calculated at PBE+U level by MP standard at the curation time of MPTrj.

<table><tr><td>MPtrj</td><td>Be</td><td>Bi</td><td>Cu_pv</td><td>Eu</td><td>Fe_pv</td><td>Gd</td><td>Li_sv</td><td>Mg_pv</td><td>Mo_pv</td><td>Nb_pv</td><td>Ni_pv</td><td>Os_pv</td><td>Re_pv</td><td>Ti_pv</td><td>V_pv</td><td>W_pv</td><td>Yb_2</td></tr><tr><td>QMOF</td><td>Be_v</td><td>Bi_d</td><td>Cu</td><td>Eu_3</td><td>Fe</td><td>Gd_3</td><td>Li</td><td>Mg</td><td>Mo_sv</td><td>Nb_sv</td><td>Ni</td><td>Os</td><td>Re</td><td>Ti_sv</td><td>V_sv</td><td>W_sv</td><td>Yb_3</td></tr></table>

Table S3: Diference in VASP POTCARs used by MPtrj and QMOF

## A.28.2 $\mathbf { C O _ { 2 } }$ adsorption

All the calculations for the $\mathrm { C O } _ { 2 }$ dynamics with MOFs were performed with MACE-MP-0 by adding the D3 dispersion correction (29) to the MACE-MP-0 potential. The simulations were carried out with ASE (275) on a cell containing 165 atoms with one $\mathrm { C O } _ { 2 }$ molecule, initialised at the centre of the pore, using NVT Langevin dynamics (276) with a friction factor of $5 \times 1 0 ^ { - 3 } \mathrm { f s } ^ { - 1 }$ . The temperature was set to 600 K with a time step of 1 fs. Twenty-four 1 ns trajectories were generated using diferent initial velocities, and all quantities presented were averaged over all of them, discarding the first 2 ps from each to account for equilibration. All structures had their cells and positions optimised at start using FrechetCellFilter from ASE. The code used to generate the trajectories is available in the repo (208) and (277).

## Similarity statement

The MP dataset does not contain MOFs. There are 8 structures containing all MgOCH elements, and 62 structures that have MgOHC elements on their own or along with other elements. Based on UMAP analysis, we see that most atomic environments, both $\mathrm { M g O }$ and linkers, in the example system, are similar to environments in the training data but none is Mg-MOF-74 specific.

The closest (most relevant) structures in the training set are $\mathrm { C O _ { 2 } }$ (mp-556034 mp-20066 mp-995224 mp-11725 mp-644607 mp-1102227 mp-1190685 mp-995198 mp-1190699 mp-1077906 mp-1077316 mp-729728). $\mathrm { C O _ { 2 } }$ alone matches 4896 structures with C, O and alongside other elements.

We provide

• co2\_FilterType.exclusive\_OC\_chemiscope\_input.json

• mg-mof-74-co2\_FilterType.exclusive\_MgOCH\_chemiscope\_input.json

• mg-mof-74-co2\_FilterType.exclusive\_MgOCH\_chemiscope\_input.json

that contain exact matches of Mg, O, C and H and the inclusive versions

• mg-mof-74-co2\_FilterType.exclusive\_MgOCH\_chemiscope\_input.json

• mg-mof-74-co2\_FilterType.inclusive\_MgOCH\_chemiscope\_input.json

• mg-mof-74\_FilterType.inclusive\_MgOCH\_chemiscope\_input.json

to help visualize the interactive UMAP on chemiscope.org.

## Performance summary

Excellent energy prediction for large database of MOFs. Correct prediction of binding structure and free energy of $\mathrm { C O _ { 2 } }$ in Mg-MOF-74.

## A.29 Combinatorial Materials Discovery

## A.29.1 Formation energy of hypothetical materials

![](images/2155790ea1beca4dcd1d9150932c2b1822e94ff6ac12953d3cee17359f0ae88d.jpg)

![](images/c18e7ba4fb6a652c75092410c1742d9b8db8cd1696c46f5e85a9109aff2c5fa7.jpg)  
Figure S42: Formation energy parity plot showing the diference between the DFT-relaxed energy and the MACE-MP-0b3-relaxed energy (left) and MACE-MPA-0-relaxed energy starting (right) from WBM initial structures.

MACE-MP-0b3 trained on the MPtrj dataset and MACE-MPA-0 trained on the combined MPtrj and sAlex (111) datasets generalize to out-of-distribution (OOD) chemistries as shown by their performance on the WBM dataset (278) which was generated using elemental substitutions drawn according to a datamined chemical similarity measure (279). The initial set of 9,524 structures for substitution were taken from the Materials Project convex hull. The substituted structures were relaxed using the MPRelaxSet PBE DFT workflow. After this, the convex hull was recalculated using the new structures and then subsequent rounds of substitution were carried out on the new structures that ended up on the combined MP plus growing WBM convex hull. In total, 5 rounds of substitutions were carried out yielding a dataset of 257,487 inorganic crystals that are OOD with respect to MP and therefore well suited to benchmarking. For this investigation, we use the cleaned version of the WBM dataset released in Matbench Discovery (MBD) (280), which first discards 524 crystals with unphysical or missing labels. Subsequently, all structures in WBM with composition+prototype matching a structure in $\mathrm { M P }$ are removed. Within WBM composition+prototype, duplicates are dropped leaving only the lowest energy structure. The final test set consists of 215 488 materials, and of these we obtained MACE-MP-0b3 relaxed structures for 215 488 and 215 486 for MACE-MPA-0.

Following the MBD protocol, we use MACE-MP-0b3 to relax the initial substituted structures and compare these predictions against the ground truth formation energy calculated with DFT. The predictions on the MACE-MP-0b3 self-relaxed structures result in an MAE of 58 meV/atom as shown in Fig. S42. MACE-MPA-0 cuts this error more than in half, achieving a formation energy MAE of 28 meV/atom. Similarly, MACE-MPA-0’s $R ^ { 2 }$ improves on MACE-MP-0b3’s $R ^ { 2 }$ , going from 0.987 to 0.993. However, both model’s energy error exhibit a systematic tendency to underpredict the PBE formation energy as seen in the least-square fits of $y = 0 . 9 4 x - 0 . 1 9$ for MACE-MP-0b3 and $y = 0 . 9 x - 0 . 2 2$ for MACE-MPA-0. Interestingly, despite the lower error and higher $R ^ { 2 }$ , MACE-MPA-0’s error is more systematic since slope and intercept are further from 1 and 0, respectively. Thus a simple afine fit to correct for the systematic component in the energy error would reduce MACE-MPA-0’s already lower error more than MACE-MP-0b3’s. While Alexandria is overall a highly valuable training set, this result is consistent with the observation that it is even more biased towards low-energy structures than MPtrj.

The OOD nature of the WBM dataset can be seen in the increase in MAE between WBM batches from 48 meV/atom for the first batch to 78 meV/atom for the final batch as the structures become increasingly dissimilar to MP due to accumulated substitutions. When these predictions are used to attempt to classify whether the structure lies above or below the MP convex hull training set, MACE-MP-0b3 achieves an F1 score of 0.66 and a discovery acceleration factor (DAF) of 3.95 compared to F1 of 0.85 and DAF of 5.58 for MACE-MPA-0. The DAF is the ratio of the precision $( \mathrm { T P / P P ) }$ to the prevalence $( \mathrm { P } / \mathrm { N } )$ of the test set. Here, TP = True Positives, PP = Predicted Positives, P = Total Positives and N is the test set size. These results show that MACE-MP-0b3 and especially MACE-MPA-0 can extrapolate to novel chemistries and are well-suited to high-throughput materials discovery.

## Similarity statement

By construction there is no overlap in terms of both composition and prototype together between MP and the WBM test set studied here. However there is overlap for both compositions and prototypes separately. MP contains 105 583 unique reduced formulae, whilst the WBM test set contains 160 055. Of these 15 782 overlap MP albeit with all instances being examples of diferent prototype structures. MP contains 32 933 diferent isopointal prototypes, whilst the WBM test set contains just 2816. Of the prototypes found in WBM 1813 are also found in MP. Of the isopointal prototypes not seen in MP the 5 most common are (occurrences in parentheses): $\mathrm { A B C 2 \_ o I 8 \_ 7 1 \_ a \_ b \_ f \ ( 3 2 3 ) }$ , ABC2\_hP12\_181\_c\_d\_i (215), $\mathrm { A B 2 \_ h P 9 \_ 1 8 9 \_ f \_ a d g }$ (156), ABC2\_ $\mathrm { \Delta I 8 \_ 4 4 \_ a \_ b \_ c \_ c \_ ( 1 1 7 ) , A B 4 C 6 \_ m C 2 2 \_ 8 \_ a \_ 2 a \_ 2 a b \_ 2 a 2 b \ ( 1 0 6 ) }$ . These arise due to changes in symmetry during the relaxation of the substituted structures.

## A.29.2 Stoichiometric substitutions

![](images/ca6211fa91b380aafa4237be0beec6f1a4eea45db75ba5945280e04d000394ac.jpg)  
Figure S43: Left: Relative energies vs. volumes of ca. 150k relaxed structures generated via exhaustive element substitutions for 100 MP compositions. Center: Error of relative energies calculated with PBE and MACE-MP-0b3 for 6909 randomly drawn structures from the left plot, as a function of the PBE relative energy. Right: DFT validated examples of newly discovered stable phases, along with their energies relative to the MP convex hull.

To test the interpolative and extrapolative capabilities of the model within MP chemistry, exhaustive element substitutions for 100 randomly selected compositions were performed. Specifically, $\mathrm { M P }$ was first filtered to remove all compositions with more than 16 atoms in the reduced formula, to ensure that a suficient number of possible substitutions. This set was randomly split into host and target compositions with a 60:40 ratio. 100 compositions were randomly drawn from the target split and substituted into each stoichiometrically matching host, yielding 154,685 substituted structures. These were optimized with MACE-MP-0 using full unit cell relaxations (without the D3 correction). In Fig. S43, the results are shown in terms of energies and volumes relative to the most stable structure of that composition within the MP. The distribution is sharply peaked at $\frac { V } { V _ { \mathrm { r e f } } } = 1$ and $E - E _ { \mathrm { r e f } } = 0$ , indicating that the substituted cells often relax back to the known ground state structure from MP. This makes MACE-MP-0 suitable for predicting the crystal structures of unknown materials. For a random sample of 16126 structures, the MACE-MP-0 relative energies were validated with MP-compatible PBE DFT calculations, yielding an RMSE of 0.097 eV/atom.

Beyond recovering the MP ground state, the wide range of substitutions tested also yields a large number of alternative structures for each composition. 3522 of these have relative energies of zero or lower and are thus predicted to be more stable than the MP reference. To validate these predictions, DFT relaxations were performed for all structures with negative relative energies. The results confirms that 2724 of them are indeed more stable than the corresponding MP reference. Importantly, not each of these is a new stable phase, as some relaxations converged to the same minimum and multiple lower energy structures are found for some compositions. Nonetheless, for eight of the 100 compositions considered here, new structures with energies below the current MP hull were discovered $\mathrm { \mathit { f o r } \ B P S _ { 4 } , \ C s _ { 3 } T I F _ { 6 } , \ G d S b O _ { 4 } , \ L u C r O _ { 5 } } .$ $\mathrm { N a S r S n B i O _ { 6 } } .$ $\mathrm { N d G a A u _ { 2 } , \ S b F _ { 5 } , }$ and $\mathrm { S r _ { 2 } C o O _ { 4 } ) }$ These constitute genuine predictions of new, thermodynamically stable phases relative to the MP convex hull. These phases were also not reported in the recent GNoME efort (which focused on compositions not included in MP). However, the WBM dataset does report slightly more stable structures for $\mathrm { C s _ { 3 } T l F _ { 6 } }$ and $\mathrm { S b F _ { 5 } }$ . It also includes structures for $\mathrm { N d G a A u _ { 2 } }$ , which are less stable than the one reported herein.

## Similarity statement

The MP contains at least one $( e . g . \ N a N i I O _ { 6 } , \ N a S r S n B i O _ { 6 } )$ and at most 423 $\mathrm { ( S r _ { 2 } C o O _ { 4 } ) }$ structures that contain all elements in the discovered stable phases. These matches are similar to the discovered structures, as host and reference structures are present in the MP. Yet, the discovered phases are unique and by definition not part of the training set. For each discovery, the closest structures in the training set are: mp-1106139 $\mathrm { ( B i _ { 3 } P b ) }$ , mp-559695 $\mathrm { ( C s _ { 3 } B i F _ { 6 } ) }$ , mp-561827 $\mathrm { ( C s _ { 3 } T l F _ { 6 } ) }$ , mp-1211553 $\left( \mathrm { L u C r O _ { 5 } } \right)$ , mp-545399 $\left( \mathrm { N a N i I O _ { 6 } } \right)$ , mp-1522253 $\left( \mathrm { N a S r S n B i O _ { 6 } } \right)$ , mp-1220399 (NdGaAu ), mp-1100068 $\mathrm { ( S r _ { 2 } C o O _ { 4 } ) }$ , mp-775149 $\mathrm { ( T i S _ { 2 } O _ { 8 } ) }$ ). We provide json files to visualize interactive UMAPs on chemiscope.org.

![](images/891599d9fc21ef8b6929bb0d037860522167930cdc6eca6545581d425f91fc96.jpg)  
Figure S44: Comparison of the percentage volume change under relaxation relative to the initial structure volume as taken from the GNoME dataset. MACE-MP-0b3 is plotted on the horizontal axis, and MACE MPA-0 on the vertical. The line indicates perfect agreement between both MACE models, and the $^ { 6 } \mathrm { x } ^ { \mathrm { y } }$ indicates perfect agreement with the GNoME volume. We observe a slight tendency of MACE-MP-0b3 to predict larger volume changes, and thus larger volumes, than MACE-MPA-0. The points are colored by the diference in energy between MACE-MPA-0 and MACE-MP-0b3, thus darker colors indicate MACE-MP-0b3 predicts a lower total energy than MACE-MPA-0, and brighter colors indicate that MACE-MP-0b3 predicts a higher total energy than MACE-MPA-0.

The recent GNoME database (99) published approximately 381,000 stable materials which could not be matched to any experimental structure in the Inorganic Crystal Structure Database (ICSD) (281), nor any public repository of theoretical structures such as the Open Quantum Materials Database (OQMD) or Materials Project. An analysis of the local coordination environment of these structures using the CrystalNN algorithm (282) reveals 21,300 structures with maximum coordination number greater than 16.

To evaluate the performance of MACE-MP-0b3 and MACE-MPA-0 against the GNoME potential which generated these structures, we have re-relaxed 1,199 structures with a predicted maximum coordination number greater than 20. Additionally, to compute formation energies, we re-relaxed all elemental structures in the Materials Project identified to be the lowest energy configuration from $\mathrm { P B E } / + U$ calculations. The FrechetCellFilter class in the Atomic Simulation Environment (ASE) (275) was used to relax structures until the maximum (absolute) Cartesian component of any inter-atomic force was less than $2 \times 1 0 ^ { - 2 } \mathrm { e V } / .$ This force convergence setting is consistent with the most stringent force relaxation criterion used by the Materials Project. No dispersion correction was used to augment the MACE models, consistent with the lack of a dispersion correction in GNoME. All relaxations ran successfully on CPU resources.

The MACE-relaxed structures are highly similar to the GNoME ones. S44 plots the percentage change in volume,

$$
\delta V = (100\%) \times \frac{V_{\mathrm{MACE}}}{V_{\mathrm{GNoME}}}\tag{S7}
$$

for both MACE-MP-0b3 and MACE-MPA-0. MACE-MPA-0 tends to predict smaller volumes than MACE-MP-0b3, with a mean absolute deviation (MAD) from the GNoME structure volumes of 0.117 $\mathrm { \AA ^ { 3 } } _ { / }$ /atom, compared to the 0.085 $\mathrm { \AA ^ { 3 } }$ /atom MAD of MACE-MP-0b3. However, their energies (indicated by the colors of the points) are nearly the same in all cases.

In virtually all cases, the MACE models relax structures to an indistinguishable configuration from their GNoME starting point. Only 14 (1) structures undergo an energy lowering of greater than 10 meV/atom during relaxation with MACE-MP-0b3 (MACE-MPA-0). 15 (14) structures underwent an increase of symmetry under relaxation with MACE-MP-0b3 (MACE-MPA-0), as measured by their space group number.

![](images/4c27a9b42b7ce800c345151f91e0ae07edd763fb971bc2e4578c6fdac411aaaa.jpg)

![](images/e5060dd4a4bcbab6c1ad964d9e3376124eb505c842c1b9f12757ad56d0cce974.jpg)  
Figure S45: The final volume of the highly-coordinated GNoME materials before (horizontal) and after relaxation with a MACE model (vertical). Panel (a) plots the MACE-MP-0B3 model results, and (b) the MACE-MPA-0 results. The points are colored by their change in maximum observed coordination number as measured by CrystalNN (282): a hollow circle indicates no change. Nonzero changes in the maximum coordination number, suggesting a decrease in dense bond patterns, are indicated by increasingly light colors for larger magnitude changes. In all cases, the maximum coordination number was observed to decrease or stay the same.

Only one structure decreased in symmetry when relaxed with MACE-MP-0b3. The maximum coordination number decreased for 82 (87) structures under relaxation with MACE-MP-0b3 (MACE-MPA-0), and stayed the same otherwise. Figure S45 presents these observations for both MACE models.

Last, we consider the formation enthalpies, defined as

$$
\delta H _ {f} = \frac {1}{\sum_ {i} c _ {i}} \left[ H _ {\mathrm{solid}} - \sum_ {i} c _ {i} \mu_ {i} \right],\tag{S8}
$$

the total enthalpy of a solid $H _ { \mathrm { s o l i d } }$ minus the chemical potentials of its elemental constituents $\mu _ { i }$ weighted by their stoichiometry $c _ { i }$ in the structure. Note that $\sum _ { i } c _ { i }$ is the total number of atoms in the computational cell of the structure. After relaxation, the enthalpies and chemical potentials in Eq. S8 should be well-approximated by energies. Figure S46 presents the distribution of formation energies of the GNoME structures. Two distinct peaks can be observed, one for the intermetallics and covalently bound structures between -1 and 0 eV/atom, and one for the oxides below -1 eV/atom. Also note that no materials were found to be unstable as indicated by a positive formation energy.

Cumulatively, these observations suggest that both MACE models perform comparably to the GNoME UIP for these highly-coordinated structures, and yield equilibrated structures of equal or higher symmetry than the GNoME UIP.

## Similarity statement

By construction, the materials in the GNoME set do not exist in the MP dataset. The GNoME set was constructed in part by substituting elements on structures that originated in the Materials Project. However, some of the GNoME materials exist in the same chemical space as those in MP. For the 1,199 GNoME materials considered here, 131 (10.9%) contain exactly the same elements as structures in MP. The chemical space of maximum overlap, Cu-La-Zn, contains four GNoME (7ee54b7a37, 3422b9acb0, f36439bb45 and 68a5e7535f) and two MPtrj (mp-1223296 and mp-1093834) materials. We provide two JSON-format dictionaries, MPtraj\_chem\_env.json.gz, and GNoME\_chem\_env\_w\_ovlp.json.gz, which tabulate the chemical environments spanned by MP and the GNoME subset, respectively. The GNoME subset is further categorized by overlap with MP.

![](images/0a2dacd4b8f1e3f3a7f0cab8a6fc5a49a44a3e68152bd0c6a36bca1edcfa473e.jpg)  
Figure S46: The distribution of formation energies (zero-pressure limit of the formation enthalpies at zero temperature) of the highly-coordinated GNoME structures after relaxation with MACE-MP-0b3(red) and MACE-MPA-0(transparent purple). Note the dual peaks in formation energies: between -1 and 0 eV/atom, most structures are intermetallics or covalently bound; below -1 eV/atom, most structures are oxides.

## Performance summary

Excellent energy prediction of WBM and GNoME hypothetical materials, and able to newly discover stable materials as validated by DFT.

## A.30 Alanine Tripeptide free energy surface

![](images/e20367cb5f691cb662e7f8316b29046430e5860ebe144eaa2ad1773e7e1d455b.jpg)  
Figure S47: Free energy surfaces constructed from 1 ns sampling with well-tempered metadynamics. Enhanced sampling was performed on the central $\psi$ and $\phi$ backbone angles.

In this section, we investigate the ability of MACE-MP-0b3 to construct the free energy surface of a simple peptide. We simulate a periodic box containing an alanine tripeptide solvated with explicit water for 1 ns without D3 correction. Sampling of the central backbone torsions was accelerated by well-tempered metadynamics, as implemented in OpenMM, using an initial Gaussian height of 1 kJ/mol and a temperature scaling factor of 10. MACE-MP-0b3 only approximately identifies the features of the free energy landscape, whilst MACE-MP-0b3-FT identifies the positions of the minima in better qualitative agreement with the classical forcefield. MACE-MP-0b3-FT also more accurately predicts the relative population of the minima. However, neither model fully resolves the $\mathrm { a } \beta$ and PPII minima around $( \phi = - 1 0 0 ^ { \circ } , \psi = 1 5 0 ^ { \circ } )$ . MACE-MP-0b3 in particular overpopulates the $\alpha { \mathrm { - H } } ( \mathrm { L } )$ basin at $\phi = 8 0 ^ { \circ }$ , ψ = −100<sup>◦</sup>. .

## Similarity statement

The MP dataset contains 99 structures containing exclusively the elements H, C, O and N. Based on UMAP analysis, we observe that all atomic environments in the example system are similar to environments in the training set. On closer inspection, we find that the most similar environments to the majority of the example configurations are clusters of water, ammonia and $\mathrm { N O _ { 2 } }$ molecules. Several examples contain oxygen-bearing molecules near water molecules, allowing for sampling of hydrogen bonding. We also find configurations containing clusters of large aromatic compounds containing carbon, nitrogen, oxygen and hydrogen. Interestingly, we also find a large cluster containing diverse configurations of small $\mathrm { C , H , N , O }$ containing fragments, including carboxyl and amide fragments, e.g. mp-997182.

## Performance summary

Stable MD at ambient conditions, but incorrect free energy of conformers.

A.31 Molecule-Surface Interactions A.31.1 Adsorption energies - S24 dataset  
![](images/f0846be49e5f263ac561ce484df699c2ddea44f5e186c60fc2afb10a16122d7d.jpg)  
Figure S48: Comparison between DFT (PBE+D3(BJ), red crosses) and MACE-MP-0b3+D3 (blue circles) adsorption energies calculated for a diverse set of surfaces. These surfaces consist of covalent, metallic, and ionic bonds as well as the porous material classes: MOFs and zeolites. Filled circles indicate surfaces where the MACE model reaches chemical accuracy (43 meV) agreement to DFT. The inset shows that there is a good correlation between and MACE-MP-0b3+D3 and the DFT references.

Describing the interaction between a molecule and a surface with first-principles accuracy is central towards designing new and improved materials for heterogeneous catalysis, gas storage and separation, and many more (283). Here, we test the accuracy of MACE-MP-0 augmented with the Becke-Johnson D3 dispersion correction for a set of prototypical systems found in surface chemistry, encompassing metallic, covalent and ionic-bonded surfaces, together with porous metal-organic frameworks (MOFs) and zeolites. The structures used within this work - dubbed the S24 dataset - were taken from an amalgamation of published (284–294) and unpublished works. Fig. S48 summarises the computed PBE-D3(BJ) adsorption energies using pymatgen to generate VASP (4, 295, 296) inputs with the MPRelaxSet settings.

Table S4: Mean absolute deviation in meV for the S24 dataset and its sub-categories of surfaces.

<table><tr><td></td><td>MACE-MP-0b3+D3</td></tr><tr><td>Covalent</td><td>308</td></tr><tr><td>Ionic</td><td>361</td></tr><tr><td>MOF</td><td>380</td></tr><tr><td>Metal</td><td>265</td></tr><tr><td>Overall</td><td>305</td></tr><tr><td>Zeolite</td><td>229</td></tr></table>

We summarise the overall MAD as well as the MAD within the sub-categories of surfaces for MACE-MP-0b3+D3 in Table S4. Performance is moderately good, with an overall MAD of 305 meV, in line with the errors observed from a typical DFT functional. Performance across the various sub-categories of surfaces is relatively uniform, with best performance for zeolites with an MAD of 229 meV. It performs poorly for $\mathrm { H _ { 2 } }$ on Si(100), with errors exceeding 600 meV.

## Similarity statement

The S24 dataset contains 72 structures comprising 24 adsorbates, surfaces, and adsorbate-surface combinations. Based on the UMAP analysis, the elemental compositions of the adsorbates occur 6 to 27 times, the surfaces 0 to 9043 times and the adsorbate-surface combinations 0 to 4896 times on their own or along with other elements. Importantly, the training dataset does not contain any gas-phase molecules, surfacetruncated models, or MOFs. For bare surfaces, on average, similar element compositions occur in the training data as follows: 3997 covalent, 5805 metallic, 2859 ionic, 46 MOFs, and 88 zeolites. For adsorbate-surface combinations, on average, the number of similar element compositions occurring in the training data are lowered to: 1492 covalent, 340 metallic, 499 ionic, 46 MOFs, and 59 zeolites. There is no clear correlation between the number of similar training data for a surface type and the accuracy of MACE-MP-0b3+D3.

## Performance summary

Moderately good agreement is generally achieved for adsorption energies, with improved performance for adsorption onto zeolites for MACE-MP-0b3+D3. Performance appears to become poorer with dissociative chemisorption of $\mathrm { H _ { 2 } }$ on Si(100), albeit still reproducing the adsorption energy to the correct order of magnitude.

## A.31.2 Relative energies - OC157 dataset

![](images/52d0a60b44304f6a661f99ce89f6ad299e1ed0faeb1c87fa2ebbdf17da8c84bc.jpg)  
Figure S49: Comparison of MACE-MP-0b3+D3 and its fine-tuned (FT) version (see text) against DFT (PBE-D3(BJ)) in predicting the relative energies between three structures across 157 molecule-surface combinations. This contains a highly diverse set of molecule-surface combinations which span 54 elements of the periodic table involving up to three elements per surface.

Identifying the most stable structures for a molecule-surface system is pivotal towards predicting the activity and selectivity of a catalyst, facilitating rational design of new catalyst materials (297). We compare MACE-MP-0b3+D3 and the model following fine-tuning against MPRelaxSet DFT at predicting the relative energies between 3 structures for 157 molecule-surface combinations. The fine-tuned (FT) models wer trained on a dataset containing one high-energy structure (not from the test set) for each of the 157 moleculesurface combination. These surfaces were taken from the Open Catalyst Challenge 2023 (298, 299), using structures generated by the baseline EquiformerV2 model trained on the OC20-S2EF-2M dataset. While 200 molecule-surface combinations were originally provided, we have excluded those containing oxygen (O) in combination with several transition metals (Co, Cr, Fe, Mn, Mo, Ni, V and W) as this leads to complications with the Hubbard U correction (see main text) with MPRelaxSet settings. Fig. S49 shows the 471 relative energies $( \Delta _ { 1 2 } , \Delta _ { 1 3 }$ and $\Delta _ { 2 3 } )$ for each of the remaining 157 molecule-surface systems, where $\Delta _ { X Y }$ is the relative energy between structure X and Y, predicted with the MACE models and calculated with DFT. Overall, we observe a strong correlation between MACE-MP-0b3+D3 and DFT on the relative energies, providing a Pearson correlation coeficient of 0.86 and an MAD of 0.38 eV. We find that fine-tuning produces a small improvement, decreasing the MADs by 0.03 meV. In particular, out of the 157 molecule-surface combinations, the lowest DFT energy configuration was correctly identified by MACE-MP-0b3+D3 for 126 of the surfaces. Fine-tuning further increases this number to 132 for MACE-MP-0b3+D3 FT.

## Similarity statement

The molecule-surface combinations in the OC157 dataset cover all elements up to and including Bi (atomic number 83), except He, Li, Be, B, F, Ne, Mg, Cl, Ar, Br, Kr, I, Xe, Ba and all lanthanoids. The UMAP analysis shows that 126 of the 157 molecule-surface combinations have no similarity to the training dataset, with a further 20 having less than 10 and only 3 having more than 20 similar compositions.

## Performance summary

Good performance at predicting the absolute value of the relative energies between various molecule-surface configurations. Lowest energy (DFT) structure correctly predicted in 80% of the cases for MACE-MP-0b3+D3 with fine-tuning further improving performance to 84%

## A.32 Computational eficiency (twenty-element alloy)

MACE-MP-0b3 molecular dynamics (NPT, FP64) on CPU (2x AMD EPYC 7742, 128 cores) vs GPU (1x NVIDIA A100)

![](images/5f0f9943bbfd598717776c284934bdd787c1840a9ec08a4d3afc96bd4107faf8.jpg)

![](images/3bd2ff9290860bf00f8da2304cdcf62d11e7403ceea6d2133449f43254458817.jpg)

![](images/d9c4043215506bdc8a6d42df5acecf4b9a3bdee63d81814b3730bd7cc1440dd1.jpg)  
Figure S50: Double-precision computational performance for NPT dynamics in LAMMPS, measured for the 20-element Cantor alloy at ambient pressure and 300 K. The two plots show the same data, highlighting throughput (left) and speed (right). Results are shown for a 128-core CPU node utilizing AMD EPYC 7742 CPUs as well as a single NVIDIA A100 GPU. Each plot has three curves: one for the Torch baseline on GPU and two for an optimized MACE evaluator available from the symmetrix package. The symmetrix evaluator uses Kokkos, a vendor-agnostic library, to enable fast CPU and GPU performance.

This section demonstrates the computational performance of the medium MACE-MP-0b3 model (without dispersion correction), while also illustrating stable dynamics for a large, diverse system. High entropy alloys are multicomponent mixtures with at least four or five distinct elements, where each component appears in non-trace proportions. Here, we consider the 20-component alloy investigated by Cantor (300), which contains equal amounts of Mn, Cr, Fe, Co, Ni, Cu, Ag, W, Mo, Nb, Al, Cd, Sn, Pb, Bi, Zn, Ge, Si, Sb, and Mg. [See also recent computational work by Ceriotti and co-workers (109, 301).] Our simulations were performed with LAMMPS (302), utilizing its Kokkos extensions (303), on AMD CPUs and NVIDIA A100 GPUs.

Figure S50 shows single-node computational performance and Figure S51 demonstrates multi-node scaling. For each simulation, we began with a 20-atom FCC primitive cell and generated randomised supercells with sizes up to 1,024,000 atoms, measuring the performance over at least 5 ps of NPT dynamics at ambient pressure and 300 K. In all cases, the primary aim was to measure performance for a reasonably well-mixed system, and we did not attempt to reach full equilibration.

Multi-node MACE-MP-0b3 molecular dynamics (NPT, FP64)  
![](images/9c57ea48faaf61979acd2bc3b50d2079183b9ef72ed093c447599d205362f367.jpg)  
Figure S51: Double-precision multi-node performance for NPT dynamics in LAMMPS, measured for the 20-element Cantor alloy at ambient pressure and 300 K. The left plot contains data for 1-256 CPU nodes, with 128 cores per node, and the right plot has data for 1-256 A100 GPUs, with four GPUs per node. Near-perfect weak scaling is achieved with as little as a few thousand atoms per CPU node or GPU.

## Similarity statement

Of the 150k MP structures, roughly 100k have at least one of the 20 elements used in this example, but only 3461 have compositions drawn exclusively from that set. Of this latter group, 193 are single-component structures, 2079 are binaries, 1155 are ternaries, and 34 are quaternaries. Moreover, no structure in the entire database has five or more of the 20 elements considered here. While it is encouraging that the dynamics appear stable for such a diverse, out-of-sample composition, we expect that incorporating dedicated datasets like that reported in (109) could enhance quantitative predictions.

## A.33 MPA-0: Scaling up with the Alexandria dataset

To investigate the efect of training set size on model performance, we developed a MACE model, MPA-0, using identical hyperparameters to the MP-0b3 medium model but trained on an expanded dataset combining MPtraj and sAlex (304). The sAlex dataset comprises 10.5M structures extracted from the original Alexandria dataset, curated for compatibility with the Matbench Discovery benchmark. The Alexandria dataset consists only of randomly generated and relaxed crystal structures. Here, we demonstrate that increased data volume on just crystal structures significantly enhances model robustness across multiple applications. Notably, we observe strong enhancement in the accuracy of the MPA-0 model compared to MP-0b3 on applications for which coverage was not increased, namely amorphous phases and small molecules on surfaces.

## A.33.1 Metals

Figure S52 compares generalized stacking fault profiles for body-centered cubic (BCC) metals (W, Mo, Nb) along (112)[111] and (110)[111] Γ-surfaces. MPA-0 shows markedly improved agreement with DFT reference data compared to MP-0b3 for W and Mo where MP-0b3 substantially underestimates the fault energies. For W and Mo, MPA-0 correctly captures the peak heights and the overall energy landscape, while maintaining proper symmetry across the normalized displacement. This improved accuracy in stacking fault energetics is critical for predicting mechanical properties and plastic deformation mechanisms in structural metals. This enhancement is likely due to an increase in chemical coverage for these metals in the Alexandria dataset.

![](images/c5360ecde04b3ea83c369b91348bb3da842e29e4e06f2a056adf220dbf1f9afd.jpg)  
Figure S52: Generalized stacking fault profiles for (112)[111] and (110)[111] Γ-surfaces predicted by MP-0b3 (red) and MPA-0 (green) compared to DFT reference data (black). MPA-0 demonstrates improved agreement across all three BCC metals, especially for Nb.

## A.33.2 Surfaces

The prediction of surface energetics represents a critical test for materials models. Figure S53 shows parity plots comparing the performance of MP-0b3+D3 and MPA-0+D3 in predicting relative energies between three structures across 157 molecule-surface combinations. MPA-0+D3 achieves a significantly lower MAD (0.28 eV vs. 0.38 eV), RMSD (0.37 eV vs. 0.52 eV), and higher Pearson correlation (0.92 vs. 0.86) compared to MP-0b3+D3. Fine-tuning further improves these metrics for MPA-0+D3 FT, reducing MAD to 0.25 eV and RMSD to 0.34 eV while increasing correlation to 0.94. This enhanced accuracy spans a diverse range of molecule-surface interactions involving 54 elements, indicating improved transferability for heterogeneous catalysis and materials interface applications. It is notable that Alexandria does not contain any surfaces, nor isolated small molecules, meaning that better coverage of ly crystal structureson improves even not directly related downstream tasks.

![](images/29de19e0e29a34cd11835cabdfd80edcaff9b2c1d1d6a79ba91e0b9a5530660b.jpg)  
Figure S53: Comparison of MP-0b3+D3, MPA-0+D3 and their fine-tuned (FT) versions against DFT (PBE-D3(BJ)) in predicting relative energies between three structures across 157 molecule-surface combinations. MPA-0 demonstrates consistently smaller errors and improved correlation with DFT values.

## A.33.3 Amorphous carbon

Accurate modeling of amorphous materials requires precise representation of local atomic environments and bonding. Figure S54 compares the structural properties of amorphous carbon predicted by MP-0b3, MPA-0, and the reference GAP-17 model. While MP-0b3 performs qualitatively well at low density (panel e-g), MPA-0 significantly improves the distribution of shortest-path ring sizes for the high density phases, showing a sharper peak at 6-membered rings (panel f) that closely aligns with GAP-17, whereas MP-0b3 displays a broader, less defined distribution across ring sizes 6-8. For coordination numbers at high density (panel h), MPA-0 reproduces the correct $\mathrm { s p } ^ { 3 } { : } \mathrm { s p } ^ { 2 }$ ratio with approximately 85% 4-coordinated and 15% 3-coordinated carbon atoms, closely matching GAP-17. In contrast, MP-0b3 shows excess 3-coordinated $\left( \mathrm { s p } ^ { 2 } \right)$ and 5- coordinated carbon atoms, indicating structural deficiencies in the predicted amorphous networks. The Alexandria dataset does not contain any amorphous structures, demonstrating that an increase in broad chemical coverage of crystals helps in predicting amorphous phases.

## A.33.4 Metastable cell

A critical test for materials discovery applications is a model’s ability to correctly rank metastable structures relative to the ground state. Figure S55 compares the error distributions of MP-0b3 and MPA-0 in predicting energy diferences above the ground state $\left( \Delta E _ { \mathrm { M L I P } } - \Delta E _ { \mathrm { D F T } } \right)$ across 16,126 relaxed structures from 100 diferent compositions. Both models exhibit a systematic tendency to overstabilize local minima, as indicated by negative errors that increase with distance from the ground state. However, MPA-0 shows a considerably narrower error distribution and significantly reduced overstabilization, particularly for structures with $\Delta E _ { \mathrm { D F T } } > 0 . 5 ~ \mathrm { e V / a t o m }$ . This improved energy ranking enhances MPA-0’s reliability for polymorph prediction, phase stability assessment, and materials discovery applications.

![](images/04baed65b3d7be6c94ce3c7fab936741ea4eb43a6d1bb919c33f2a759f00e0c8.jpg)

![](images/b3af7c28dc7354d2afc01da0fe8cee395089518a1e49d32e60b15ae0d6c31339.jpg)

g  
![](images/3e0dc05222251988e7fd6e3a6b423249eb42d6e7a4b0bc09110a5d7fb6e63ac7.jpg)

h  
![](images/240e98d756b644ce4cb734e5b2f34cb4a0ea16035ffd9dda9f1f8e87367d0f38.jpg)  
Figure S54: Structural analysis of 4,096-atom amorphous carbon configurations. (e-f) Shortest-path ring size distributions and (g-h) coordination number distributions for MP-0b3 (red), MPA-0 (green), and GAP-17 reference model (gray). MPA-0 better captures the correct bonding environments and medium-range order.

![](images/410ad6d9e032262c4ca0ae6c925fff7ee600ecfcfabf3ef9da0374d5999af6d1.jpg)  
Figure S55: Errors in prediction of energies above the ground state for MP-0b3 (left) and MPA-0 (right) across 16,126 relaxed structures from 100 diferent compositions. The color scale indicates point density. Dashed lines represent zero error (horizontal) and the boundary where structures would be erroneously predicted to have lower energy than the true ground state (diagonal). MPA-0 shows reduced error magnitude and spread, particularly for higher-energy structures.

## B Benchmarks

## B.1 Phonons

![](images/2936ec9fe8f7977f05b87693ca1a0b4cb89928c518c0ea50e33137ac57e1a17a.jpg)  
(a) PbTe phonon band structure

![](images/41baf1aaa77ab931f3801b9f4de031786ecc85c364988f12ef95ef8efacbe384.jpg)  
(b) Ag<sub>2</sub>S phonon band structure

![](images/879a2cbcd284802acdaebed6115204c1c4dfc9b7c1b668623eda745f19c915ad.jpg)  
(c) CaSb<sub>2</sub> phonon band structure

![](images/df648a01eca81b9c44e7ec2495e4e0af350ec5a73b0f66ec26aa10d85db63c79.jpg)  
(d) MACE vs PBE highest phonon frequency parity plot  
Figure S56: Comparison of DFT PBE and MACE-MP-0b3 phonon band structures. Imaginary modes are plotted with a negative sign. a) and b) show examples of particularly good phonon bands. c) is a particularly bad example. d) Parity plot of MACE-MP-0b3 vs PBE highest phonon band frequency showing good agreement across the chosen materials. showing excellent agreement across diverse materials.

Accurate modeling of phonons is essential for determining dynamic stability of crystals, as well as thermoelectric properties and entropic contributions to the free energy (305, 306). Those are important factors in the discovery of new materials. Harmonic phonons are typically calculated from the restoring force on atomic displacements and require highly accurate force predictions to be physical. An ML potential trained on PBE forces should be able to reproduce PBE lattice vibrations $( \mathcal { B } O \ 7 , \mathcal { B } O \ 8 )$ . To assess the accuracy of MACE-MP-0b3 restoring forces, we compare harmonic phonon modes predicted via the finite-displacement method as implemented in Phonopy (309, 310) and atomate2 (311, 312). For this purpose, we use a benchmark set of 70 thermoelectric, phase-change, and chalcogenide-based materials. Furthermore, the reference set only contains materials in which magnetism does not play a role and U-correction is not applied in the MP.

For all materials in the benchmark set we used the MPRelaxMaker (311) for structure optimization and chose a k-point density of 300 k-points per reciprocal volume and a cutof energy of 520 eV (1.3\*ENMAX of the highest ENMAX indicated in the pseudopotential files for the PAW method for each compound). We chose an electronic convergency criterion of $\mathrm { 1 0 ^ { - 7 } ~ e V }$ and the ionic convergence criterion of $1 0 ^ { - 6 } \ \mathrm { e V }$ We perform the calculations of single-atom-displaced supercells with the MPStaticMaker (311), setting the displacement amplitude to 0.01 Å and setting the minimum edge length to 20 Å, which allows us to perform the calculation with only one k-point. All data and scripts for reproducing the benchmark can be found under: https://doi.org/10.5281/zenodo.15462976

![](images/7141ce52d2fda3edfc0c7b87e5adee8bef906cee2e6f301e1d90a6d907cee9ad.jpg)

(a) Violin/Box plot of phonon RMSE.  
![](images/92eb4049d77e21e66e089ae6f56f3943726bfc27dd7192a3e7c989db37cb7c5d.jpg)  
(b) confusion matrix

![](images/75db72265db17faac97450662da562a2afbc98e19d7857a69da39fcb76f82bea.jpg)  
(c) Relative error of difusive thermal conductivity  
Figure S57: Comparison of DFT PBE and MACE-MP-0b3 phonons. (a) shows the violin and box plot of the RMSE over the whole Brillouin zone. (b) shows the confusion matrix of occurrence of imaginary modes with a threshold of $| \omega _ { i m a g } | < 0 . 0 5 ~ \mathrm { T H z }$ . (c) Relative Error of the difusive thermal conductivity

As examples, we show two compounds out of our set where DFT and MACE-MP-0b3 agree well (Figs. S56a and b), and one of the compounds of largest qualitative disagreement (Fig S56c). The noticeable drop in the optical modes around Gamma for PbTe arises from neglecting the non-analytic corrections derived from Born charges, which are unavailable from electronic structure-less ML potentials. The parity plot of MACE-MP-0b3 vs PBE highest-frequency phonon modes in Fig. S56d reveals that MACE-MP-0b3 typically slightly underestimates the highest overall frequency in the phonon band structure (henceforth referred to as bandwidth, which correlates with the stifness of the material’s strongest bond) by a mean absolute error of 0.55 THz in comparison to DFT. MACE-MP-0b3 bandwidths have an excellent predictive power of $\mathrm { R ^ { 2 } }$

= 0.88. The least squares regression (red line), with a slope close to one, indicates that the error is largely independent of the actual bandwidth. The largest absolute discrepancy between PBE vs MACE-MP-0b3 maximal phonon frequency is around 2.7 THz (47%) for orthorhombic GaAs (mp-603640). In contrast, 49 out of 70 materials show a maximal phonon frequency error of less than 10%. The violin and box plot of the root mean square errors (RMSEs) in Fig. S57a indicate a median error of 0.33 THz. We calculate the RMSE over the entire Brillouin zone, as the density of states (DOS) is the only invariant quantity and the choice of the k-path is arbitrary. Highly specialised models for one element can achieve much lower errors of 0.1–0.2 THz over the whole band structure (313). MACE-MP-0b3 attains this level of accuracy for a few materials but does not achieve it on average. However, the deviations are better compared to results from models that specifically train only on the highest phonon peak on MatBench (314). Here, the best models arrive at mean absolute errors of 0.8–1 THz for the last DOS peak of phonons, which is a similar but not identical quantity to the width of the band.

As shown in the confusion matrix inset to Fig. S57, the model also provides a signal on the presence of imaginary modes. The presence of such lattice vibrations indicates that the structure is dynamically unstable, meaning it can transform into a lower-energy structure by displacing atoms along the corresponding vibrational eigenvector. MACE-MP-0b3 achieves 64% accuracy on binary dynamic stability classification with a PBE unstable rate of 51.4% (a nearly balanced data set). Although this outperforms the dummy accuracy of 50%, it also leaves room for significant improvement. A set threshold of 0.05 THz determines how large the absolute value of the imaginary mode must be to count as imaginary. For example, a mode depicted at -0.04 THz in the phonon band structure would not be considered dynamically unstable while -0.06 THz would. The false negative values are strikingly high. We assume there are three reasons for this. Firstly, a caveat to the above analysis is that the PBE unstable labels we use as ground truth may themselves contain false negatives due to potential convergence errors. Secondly, the data set contains mainly thermoelectric materials, which are more prone to the occurrence of imaginary modes. Thirdly, some materials in the dataset have exceptionally long unit cells ( 20 Å) in one direction. In these nearly amorphous structures in one direction, the energy landscape becomes more complex due to the increased degrees of freedom and leads faster to false positives or false negatives.

As is, MACE-MP-0b3 can already serve as a useful pre-screening filter for dynamically unstable materials, especially given the lower false positive (5.7%) than false negative rate (30.0%). This means MACE-MP-0b3 is less likely to predict materials as unstable that are stable than vice versa and, therefore, is biased toward keeping materials in the candidate pool.

We also emphasize the low computational cost of these predictions. Generating a complete phonon band structure on an Apple M2 Max CPU takes approximately 30 s. Running MACE-MP-0b3 on a supercomputer could easily generate approximate phonon bands for every material in MP or other large databases. However, the accuracy of harmonic phonons of MACE-MP-0b3 is still insuficient to be a standard substitute for DFT.

However, MACE-MP-0b3 is already well suited for estimating difusive thermal conductivity, which represents a lower limit of thermal conductivity. Following the proposed model of Agne et al. (315), the difusive thermal conductivity in the high-temperature limit only depends on the average phonon frequency. Figure S57 shows the violin and parity plot of the relative difusive thermal conductivity error of the prediction by MACE-MP-0b3. Since the phonon bandwidth is systematically underestimated (Fig.S56d), a consistent downshift is observed, with a median of -9.11%. The other diferences in the phonon band shapes between DFT and MACE-MP-0b3 are efectively averaged out. Imaginary modes were not included in the calculation. The long tail in the violin plot arises from a few cases where the maximum phonon frequencies are significantly underestimated. This occurs due to a softening efect (265), which results in an efective underestimation of the PES and, consequently, an underestimation of the forces, leading to a reduced phonon mean frequency.

## Similarity statement

The structures whose phonon predictions we analyzed are all part of the training set. However, the supercells, including single-atom perturbations performed by the finite-displacement method are not.

## B.2 Bulk and Shear Moduli

![](images/d04f5c1c99b0dacf94f555cd81f0dc12eaa4d074a5432e41e24dc24ad7f31d96.jpg)

![](images/45ae3221bdadff9513a5cc81b072a519ee8db0cfc8f72d1ca967f04811b96f52.jpg)  
Figure S58: Comparison between MACE-MP-0- and MP-calculated (a) bulk moduli and (b) shear moduli for approximately 8,400 materials stored in the MP Database. The dashed line is a parity line (i.e. the target distribution of data). For shear moduli, note that 10 points were excluded from this plot, as MACE-MP-0 predicted an unphysically high (≥600 GPa) or low (≤−50 GPa) shear modulus; this includes mp-{1007819, 1008669, 1009019, 11478, 2458, 27954, 631377, 631633, 721759, 984628}.

MACE-MP-0 was benchmarked against the elastic properties of over 8,000 materials stored in the MP database. Being able to capture elastic properties such as bulk and shear modulus - which depend on the second derivatives of the energy with respect to strain - demonstrates a more precise ability to capture the potential energy surface

Specifically, MACE-MP-0 was used to calculate the Voigt-Reuss-Hill average (316–318) bulk modulus and shear modulus as derived from stress-strain relations. The initial structures used for these calculations were the relaxed PBE (118) structures from MP; these structures were then re-relaxed using the MACE-MP-0 model, and then deformed. Specifically, a total of 4 strain magnitudes were used along 6 independent strain modes (in Voigt notation): $\epsilon \in [ \epsilon _ { 1 1 } , \epsilon _ { 2 2 } , \epsilon _ { 3 3 } , \epsilon _ { 4 4 } , \epsilon _ { 5 5 } , \epsilon _ { 6 6 } ]$ . For $\epsilon _ { 1 1 } , ~ \epsilon _ { 2 2 }$ , and $\epsilon _ { 3 3 } .$ the strain magnitudes were ±0.01 and ±0.005. For $\epsilon _ { 4 4 } , \epsilon _ { 5 5 }$ , and $\epsilon _ { 6 6 }$ , the strain magnitudes were ±0.06 and ±0.03. These calculations were performed using the elasticity module from the MatCalc package (319). Hence, all of these predictions are based on equilibrium, bulk crystals alone. Moreover, to filter out likely unphysical DFT predictions, elastic properties from MP were excluded from this analysis if the DFT VRH average bulk or shear modulus are less than −50 GPa or greater than 600 GPa. Note that the data excluded due to unphysical DFT-based properties are distinct from the data not plotted in Fig. S58 due to poor MACE-MP-0 predictions.

Results comparing MP and MACE-MP-0 bulk moduli with MAE of 15.70 GPa and $R ^ { 2 }$ of 0.84 are shown in Fig. S58(a). This compares favorably to the $R ^ { 2 }$ value of 0.757 reported for M3GNet $( 9 \% )$ . Similarly, results for shear moduli are shown in Fig. S58(b). MACE-MP-0 struggles to predict shear properties, likely due to a lack of sheared structures in MP.

## Similarity statement

None of the DFT deformation calculations contained in $\mathrm { M P }$ are present in the MPtrj training set used for MACE-MP-0.

## B.3 Cohesive energies

![](images/3082835800f20792609bad2d40d4c47a2c12bf874a14e1c4e81434b34b4acdf5.jpg)  
Figure S59: Comparison between DFT (black) and MACE-MP-0 (red) calculated binding energies of the S66 dimers. The binding energies are divided by the number of atoms in each dimer. The lines are guides for the eye.

![](images/54aa2e3dfa93aed59a120e30bafa8bf470fbdcc3b596ebe6ee90aadda03ef5d3.jpg)  
Figure S60: Comparison between DFT (black) and MACE-MP-0-calculated (red) lattice energies of the X23 dataset. The lines are guides for the eye.

In this section, we benchmark MACE-MP-0 against the cohesive energies of widely used data sets of molecules and molecular crystals, S66 (88) and X23 (89). S66 is a dataset comprising 66 molecular complexes at their reference equilibrium geometries, designed to cover the most common types of noncovalent interactions in biomolecules while keeping a balanced representation of dispersion and electrostatic contri butions. X23 is a dataset of 23 organic molecular crystals. Furthermore, we analyze the relative stabilities of the ice polymorphs in DMC-ICE13 (35). The DFT calculations were performed using VASP (4,295,296) with the PBE functional and D3 dispersion correction with Becke-Johnson damping. The energy cutof is 520 eV. Gas phase calculations were performed at the Γ point in a 25 Å cubic box. Solid phase calculations were performed with a 4×4×4 k-point grid. The results comparing MACE-MP-0 and DFT binding energies of the S66 dimers, and the lattice energies of X23 and DMC-ICE13 are shown in Fig. S59, Fig. S60, and

![](images/f67e32c50541a4d2dcc96b533ae698c0dd5dac0b9622f89d45485780ce1302bb.jpg)

![](images/a8f6f2486626df4cb1ae482d77c88bcd89979aeba3ad1cad364c47be30719bcd.jpg)  
Figure S61: Comparison between DFT (black) and MACE-MP-0b3 (red) lattice energies of the DMC-ICE13 dataset. We report both the absolute lattice energies (left), i.e. the energy per molecule of each crystalline phase with respect to the gas phase, and the relative lattice energies (right), i.e. the lattice energy relative to mean value among the 13 polymorphs.

Fig. S61. The MAE is approximately 4 meV/atom for S66, 459 meV for X23, and 190 meV for the DMC-ICE13 absolute lattice energies. The relative stabilities of the ice polymorphs are correctly captured with an MAE of 5 meV on the relative lattice energies.

## Similarity statement

S66 and X23 comprise dimers and molecular crystals containing C, H, N, or O atoms. Ice polymorphs contain H and O atoms. The MP database contains 73799 structures with O atoms, 10312 structures with H atoms, 11356 structures with N atoms, and 9043 structures with C atoms. The database contains 6 structures matching an exact chemical formula in S66; these are $\mathrm { H _ { 4 } O _ { 2 } , C _ { 4 } H O _ { 8 } O _ { 4 } , C _ { 8 } H _ { 8 } }$ and $\mathrm { C _ { 4 } H _ { 4 } }$ . 16 structures match an exact chemical formula in X23; these are $\mathrm { C _ { 8 } H _ { 1 6 } O _ { 8 } , \ C _ { 2 0 } H _ { 3 2 } , \ H _ { 1 2 } N _ { 4 } , \ C _ { 4 } O _ { 8 } , \ C _ { 8 } H _ { 1 6 } N _ { 1 6 } }$ and $\mathrm { C _ { 2 } H _ { 8 } N _ { 4 } O _ { 2 } }$ 9 structures match an exact chemical formula in DMC-ICE13; these are $\mathrm { H } _ { 2 4 } \mathrm { O } _ { 1 2 }$ and $\mathrm { H } _ { 1 6 } \mathrm { O } _ { 8 }$ . Overall, the database contains 630 structures with organic molecules and 1342 structures with water molecules. We pro vide s66\_chemiscope\_input.json, x23\_chemiscope\_input.json, and dmcice13\_chemiscope\_input.json to help visualize the interactive UMAP on chemiscope.org.

## B.4 Atomization energies and lattice constants of solids

In the following section, we benchmark MACE-MP-0 against the atomization energies and lattice constants of a set of solids. The details of the DFT calculations are the same as in appendix B.3. Solid phase DFT total energies were computed with a 16 × 16 × 16 k-point grid. MACE-MP-0 and DFT atomization energies (in eV/atom) are reported in table S5. The MAE is 0.03 eV/atom. Lattice constants are computed on equilibrium structures obtained by geometry relaxation with a force convergence threshold of 0.03 eV/Å. MACE-MP-0 and DFT lattice constants (in Å) are reported in table S6. The MAE is 0.03 Å.

## Similarity statement

All the tested solids are contained in the database, with an exact matching chemical formula for 71 structures. We provide solids\_chemiscope\_input.json to help visualize the interactive UMAP on chemiscope.org.

Atomization energy of solids

<table><tr><td></td><td>DFT</td><td>MACE-MP-0</td><td> $\Delta$ </td><td> $\Delta / \text{DFT} [\%]$ </td></tr><tr><td>Ag</td><td>3.0980</td><td>3.0560</td><td>0.0420</td><td>1.4</td></tr><tr><td>Pd</td><td>4.3980</td><td>4.3560</td><td>0.0420</td><td>1.0</td></tr><tr><td>Rh</td><td>6.4040</td><td>6.4380</td><td>-0.0340</td><td>0.5</td></tr><tr><td>Li</td><td>1.7820</td><td>1.7820</td><td>0.0000</td><td>0.0</td></tr><tr><td>Na</td><td>1.2440</td><td>1.2300</td><td>0.0140</td><td>1.1</td></tr><tr><td>K</td><td>0.9870</td><td>0.9700</td><td>0.0170</td><td>1.7</td></tr><tr><td>Rb</td><td>0.8810</td><td>0.8500</td><td>0.0310</td><td>3.5</td></tr><tr><td>Cs</td><td>0.8080</td><td>0.7770</td><td>0.0310</td><td>3.8</td></tr><tr><td>Ca</td><td>2.1380</td><td>2.1370</td><td>0.0010</td><td>0.0</td></tr><tr><td>Sr</td><td>1.8100</td><td>1.8120</td><td>-0.0020</td><td>0.1</td></tr><tr><td>Ba</td><td>2.0790</td><td>2.0790</td><td>0.0000</td><td>0.0</td></tr><tr><td>Al</td><td>3.8910</td><td>3.8320</td><td>0.0590</td><td>1.5</td></tr><tr><td>Cu</td><td>4.0750</td><td>4.0840</td><td>-0.0090</td><td>0.2</td></tr><tr><td>Si</td><td>4.9220</td><td>4.8680</td><td>0.0540</td><td>1.1</td></tr><tr><td>Ge</td><td>4.0360</td><td>4.0870</td><td>-0.0510</td><td>1.3</td></tr><tr><td>C</td><td>8.0330</td><td>7.9910</td><td>0.0420</td><td>0.5</td></tr><tr><td>LiF</td><td>4.2670</td><td>4.1830</td><td>0.0840</td><td>2.0</td></tr><tr><td>NaF</td><td>3.7980</td><td>3.7320</td><td>0.0660</td><td>1.7</td></tr><tr><td>NaCl</td><td>3.1290</td><td>3.1080</td><td>0.0210</td><td>0.7</td></tr><tr><td>MgO</td><td>4.7100</td><td>4.7020</td><td>0.0080</td><td>0.2</td></tr><tr><td>SiC</td><td>5.7620</td><td>5.7130</td><td>0.0490</td><td>0.9</td></tr><tr><td>GaAs</td><td>2.5480</td><td>2.4720</td><td>0.0760</td><td>3.0</td></tr><tr><td>LiCl</td><td>3.3770</td><td>3.3540</td><td>0.0230</td><td>0.7</td></tr><tr><td></td><td></td><td></td><td>MAE</td><td></td></tr><tr><td></td><td></td><td></td><td>0.03</td><td></td></tr></table>

Table S5: Comparison between DFT and MACE-MP-0b3-calculated atomization energies of solids. The column ∆ reports the diference between DFT and MACE-MP-0 values. Energies are reported in eV/atom.

Lattice constants of solids

<table><tr><td></td><td>DFT</td><td>MACE-MP-0b3</td><td> $\Delta$ </td><td> $\Delta /DFT [\%]$ </td></tr><tr><td>Ag</td><td>4.0820</td><td>4.0820</td><td>0.0000</td><td>0</td></tr><tr><td>Al</td><td>4.0020</td><td>3.9880</td><td>0.0140</td><td>0</td></tr><tr><td>Ba</td><td>4.9760</td><td>4.9490</td><td>0.0270</td><td>1</td></tr><tr><td>C</td><td>3.5620</td><td>3.5510</td><td>0.0110</td><td>0</td></tr><tr><td>Ca</td><td>5.4630</td><td>5.4410</td><td>0.0220</td><td>0</td></tr><tr><td>Cs</td><td>6.1060</td><td>5.9220</td><td>0.1840</td><td>3</td></tr><tr><td>Cu</td><td>3.5680</td><td>3.5480</td><td>0.0200</td><td>1</td></tr><tr><td>GaAs</td><td>5.6900</td><td>5.6760</td><td>0.0140</td><td>0</td></tr><tr><td>Ge</td><td>5.7190</td><td>5.6770</td><td>0.0420</td><td>1</td></tr><tr><td>K</td><td>5.1910</td><td>5.1910</td><td>0.0000</td><td>0</td></tr><tr><td>Li</td><td>3.3520</td><td>3.2890</td><td>0.0630</td><td>2</td></tr><tr><td>LiCl</td><td>5.0560</td><td>5.0490</td><td>0.0070</td><td>0</td></tr><tr><td>LiF</td><td>3.9950</td><td>4.0210</td><td>-0.0260</td><td>1</td></tr><tr><td>MgO</td><td>4.2030</td><td>4.2070</td><td>-0.0040</td><td>0</td></tr><tr><td>Na</td><td>4.1070</td><td>4.1850</td><td>-0.0780</td><td>2</td></tr><tr><td>NaCl</td><td>5.5850</td><td>5.5750</td><td>0.0100</td><td>0</td></tr><tr><td>NaF</td><td>4.6190</td><td>4.5980</td><td>0.0210</td><td>0</td></tr><tr><td>Pd</td><td>3.8910</td><td>3.9120</td><td>-0.0210</td><td>1</td></tr><tr><td>Rb</td><td>5.5720</td><td>5.5720</td><td>0.0000</td><td>0</td></tr><tr><td>Rh</td><td>3.7600</td><td>3.8090</td><td>-0.0490</td><td>1</td></tr><tr><td>Si</td><td>5.4340</td><td>5.4170</td><td>0.0170</td><td>0</td></tr><tr><td>Sr</td><td>5.9080</td><td>5.9660</td><td>-0.0580</td><td>1</td></tr><tr><td>SiC(a)</td><td>3.0720</td><td>3.0780</td><td>-0.0060</td><td>0</td></tr><tr><td>SiC(c)</td><td>5.0290</td><td>5.0310</td><td>-0.0020</td><td>0</td></tr><tr><td></td><td></td><td></td><td>MAE</td><td></td></tr><tr><td></td><td></td><td></td><td>0.03</td><td></td></tr></table>

Table S6: Comparison between DFT and MACE-MP-0b3 lattice constants of solids. The column ∆ reports the diference between DFT and MACE-MP-0b3 values. Lattice constants are in Å.

## B.5 Reaction barrier heights

In the following section, we benchmark MACE-MP-0 against the reaction barrier heights of the CRBH20 database (90), comprising 20 barrier heights for the cycloreversion of heterocyclic rings. The set-up of the DFT calculations is the same as in appendix B.3. MACE-MP-0 and DFT barrier heights (in eV) are reported in table S7. The MAE is approximately 0.3 eV.

## Similarity statement

The CRBH20 dataset comprises barrier heights of organic molecules, containing H, O, C, N, S, and F atoms. We report the list of atoms with the number of structures in which they are contained in parentheses: O (73799), S (11972), H (10312), N (11356), F (11277), C (9043). Overall, the database contains no structures matching an exact chemical formula in CRBH20. We provide crbh20\_chemiscope\_input.json to help visualize the interactive UMAP on chemiscope.org.

<table><tr><td colspan="5">Reaction barrier heights</td></tr><tr><td></td><td>DFT</td><td>MACE-MP-0b3</td><td> $\Delta$ </td><td> $\Delta / \text{DFT} [\%]$ </td></tr><tr><td>1</td><td>1.7194</td><td>2.0431</td><td>-0.3237</td><td>19</td></tr><tr><td>2</td><td>1.9241</td><td>1.9988</td><td>-0.0747</td><td>4</td></tr><tr><td>3</td><td>1.7499</td><td>1.8505</td><td>-0.1006</td><td>6</td></tr><tr><td>4</td><td>1.8238</td><td>1.8179</td><td>0.0059</td><td>0</td></tr><tr><td>5</td><td>1.7237</td><td>1.8621</td><td>-0.1384</td><td>8</td></tr><tr><td>6</td><td>1.5653</td><td>1.1341</td><td>0.4312</td><td>28</td></tr><tr><td>7</td><td>1.0911</td><td>1.1134</td><td>-0.0223</td><td>2</td></tr><tr><td>8</td><td>1.8983</td><td>1.6116</td><td>0.2867</td><td>15</td></tr><tr><td>9</td><td>1.5477</td><td>1.7161</td><td>-0.1684</td><td>11</td></tr><tr><td>10</td><td>1.7115</td><td>1.1390</td><td>0.5725</td><td>33</td></tr><tr><td>11</td><td>1.7379</td><td>1.8005</td><td>-0.0626</td><td>4</td></tr><tr><td>12</td><td>2.0361</td><td>1.6698</td><td>0.3663</td><td>18</td></tr><tr><td>13</td><td>1.8739</td><td>1.5611</td><td>0.3128</td><td>17</td></tr><tr><td>14</td><td>1.9760</td><td>1.6166</td><td>0.3594</td><td>18</td></tr><tr><td>15</td><td>1.8865</td><td>1.5719</td><td>0.3146</td><td>17</td></tr><tr><td>16</td><td>1.5741</td><td>0.7963</td><td>0.7778</td><td>49</td></tr><tr><td>17</td><td>1.2587</td><td>0.8127</td><td>0.4460</td><td>35</td></tr><tr><td>18</td><td>1.7497</td><td>1.3373</td><td>0.4124</td><td>24</td></tr><tr><td>19</td><td>1.6989</td><td>1.4281</td><td>0.2708</td><td>16</td></tr><tr><td>20</td><td>1.7654</td><td>0.8742</td><td>0.8912</td><td>50</td></tr><tr><td colspan="5">MAE</td></tr><tr><td colspan="5">0.3</td></tr></table>

Table S7: Comparison between DFT and MACE-MP-0b3 barrier heights for CRBH20. The column ∆ reports the diference between DFT and MACE-MP-0b3 values. Energies are in eV.

B.6 Homonuclear diatomics  
![](images/4c4c6f0760f9fb0c900139888eeeab96827a0bf0b26e151548f02975a20f8ff5.jpg)  
Figure S62: Energies of homonuclear diatomics in vacuum. Interactions are repulsive at small distances for the entire periodic table.

Core repulsion is essential for stable modeling of atomic interactions, so atoms are prevented from coming too close together, especially when modeling high temperatures and pressures. The energies of all pairs of atoms were evaluated with the model in vacuum to test the 2-body interaction. The resultant curves for homonuclear diatomics are plotted in Fig. S62. All elements have repulsive potential at small distances, even elements with minimal presence in the training set (Fig. S66). As an outlier, the Praseodymium pair shows an attractive non-physically large potential with an energy gain of over 450 eV for two Pr atoms combining in vacuum.

## C Training Methods and Data Exploration

## C.1 Training protocol

The pretrained MACE-MP-0 interatomic potentials consist of many-body message passing (interaction) layers. In each layer, the message is encoded in the irreducible representation basis with C channels up to an angular frequency of order L. This is specified as (128x0e+128x1o) for 128 channels and $L = 1$

In each batch updating step, the weighted sum of Huber losses (320) of energy, forces, and stress incurred by all structures in a batch are averaged and back-propagated into the neural networks:

$$
\begin{array}{l} \mathcal {L} = \frac {\lambda_ {E}}{N _ {b}} \sum_ {b = 1} ^ {N _ {b}} \mathcal {L} _ {\mathrm{Huber}} \bigg (\frac {\hat {E} _ {b}}{N _ {a}}, \frac {E _ {b}}{N _ {a}}, \delta_ {E} \bigg) + \frac {\lambda_ {F}}{3 \sum_ {b = 1} ^ {N _ {b}} N _ {a}} \sum_ {b = 1} ^ {N _ {b}} \sum_ {a = 1} ^ {N _ {a}} \sum_ {i = 1} ^ {3} \mathcal {L} _ {\mathrm{Huber}} ^ {\star} \bigg (- \frac {\partial \hat {E} _ {b}}{\partial r _ {b , a , i}}, F _ {b, a, i}, \delta_ {F} \bigg) \\ + \frac {\lambda_ {\sigma}}{9 N _ {b}} \sum_ {b = 1} ^ {N _ {b}} \sum_ {i = 1} ^ {3} \sum_ {j = 1} ^ {3} \mathcal {L} _ {\mathrm{Huber}} \bigg (\frac {1}{V _ {b}} \frac {\partial \hat {E} _ {b}}{\partial \varepsilon_ {b , i j}}, \sigma_ {b, i j}, \delta_ {\sigma} \bigg), \end{array}\tag{S9}
$$

where $\lambda _ { E } , \lambda _ { F } , \lambda _ { \sigma }$ are predetermined weights of energy, forces, and stress losses. $( \lambda _ { E } , \lambda _ { F } , \lambda _ { \sigma } ) = ( 1 , 1 0 , 1 0 )$ is adopted. Huber deltas $\delta _ { E } = \delta _ { F } = \delta _ { \sigma } = 0 . 0 1$ are used. In particular, we use conditional Huber loss $\mathcal { L } _ { \mathrm { H u b e r } } ^ { \star }$ for forces, where the Huber delta $\delta _ { F }$ is adaptive to the force magnitude on each atom. To be specific, the Huber delta $\delta _ { F }$ decreases step-wise by a factor from 1.0 to 0.1 as the atomic force increases from 0 to $3 0 0 \mathrm { e V / \AA / a t o m }$ . The Huber loss for forces can therefore be equivalently represented as:

$$
\mathcal {L} _ {\text { Huber }} ^ {\star} \left(\frac {\partial \hat {E} _ {b}}{- \partial r _ {b , a , i}}, F _ {b, a, i}, \delta_ {F}\right) = \left\{ \begin{array}{l l} \mathcal {L} _ {\text { Huber }} (\ldots , \delta_ {F})  , & F _ {b, a, i} <   1 0 0 \\ \mathcal {L} _ {\text { Huber }} (\ldots , 0. 7 \delta_ {F})  , & 1 0 0 \leq F _ {b, a, i} <   2 0 0 \\ \mathcal {L} _ {\text { Huber }} (\ldots , 0. 4 \delta_ {F})  , & 2 0 0 \leq F _ {b, a, i} <   3 0 0 \\ \mathcal {L} _ {\text { Huber }} (\ldots , 0. 1 \delta_ {F})  , & F _ {b, a, i} \geq 3 0 0 \end{array} \right.\tag{S10}
$$

Standardization of target variables (here energies, forces and stresses) with diferent scales has been proven to be important for weight initialization and training stability (321), in that a large spread of input or output will result in large and uneven weight values and cause model instability. After each message passing layer k, the node energies $\epsilon _ { a }$ are scaled and shifted before sum pooling. The energy prediction of each structure therefore reads:

$$
\hat {E} = \sum_ {a = 1} ^ {N} \left[ \sigma \left(\sum_ {k = 1} ^ {K} \epsilon_ {a} ^ {(k)}\right) + \mu_ {Z _ {a}} \right],\tag{S11}
$$

where K denotes the total number of message passing layers and $\epsilon _ { a } ^ { ( k ) }$ is the node energy of atom a at k-th layer. σ is the root mean square of the atomic forces computed over the training dataset. In order to ensure the correct limit for the dissociation of atoms, we take $\mu _ { Z }$ as the isolated atom energy computed with the MPtrj DFT. The predicted forces and stress are computed through PyTorch’s automatic diferentiation torch.autograd of total energy with respect to atomic positions and lattice strain tensor.

The original MACE-MP-0a models were trained for 200 epochs with 40–80 NVIDIA A100 GPUs across 10–20 nodes on HPE (Hewlett Packard Enterprise) Cray EX supercomputer Perlmutter, maintained by National Energy Research Scientific Computing Center (NERSC), a U.S. Department of Energy Ofice of Science User Facility located at Lawrence Berkeley National Laboratory (LBNL).

The updated MACE-MP-0b3 models is trained for 99 epochs with 32 NVIDIA H100 GPUs across 8 nodes on the Jean Zay cluster managed by the GENCI–IDRIS.

All the finetuned model were trained on a single NVIDIA H100 GPUs Jean Zay cluster managed by the GENCI–IDRIS.

![](images/3c9735e9da343c173a7c886d87c07b691d8f3fb712ab374eb8ea233bf52496d3.jpg)

b  
![](images/bef4799756e019bf74c070c50a03afde63b2e6a49aa92eae364df189a118b50b.jpg)

c  
![](images/5466e0760da079b5c507711957e8390379c53f5b51ab01d002eae28c099a1196.jpg)

d  
![](images/8e0e0d775afd4a309b091153f5630f72d7894f08ddbefdfce266832673de62a1.jpg)  
Figure S63: Training curves of MACE-MP-0b3 models fitted to MPtrj data. (a) Loss (eq. (5)). (b-d) Root Mean Square Error (RMSE) of (b) energy per atom, (c) force, and (d) stress per atom. All curves are evaluated on the validation set.

## C.2 Fine-tuning protocol

As described in the previous section, MACE-MP-0 ofers qualitatively good performance across a wide range of chemistry and materials at the PBE+U level of theory. However, for specific applications, it may be beneficial to fine-tune the model to improve its accuracy. There are two main motivations to fine-tune a foundation model:

1. To reach better quantitative accuracy for a specific application, in order to compute an observable that requires high precision.

2. To increase the electronic-structure level of theory, in case a more accurate functional is required for a specific application.

The fine-tuning process involves training the model on a new dataset, called the fine-tuning dataset, which contains a limited amount of data that are only relevant to the specific application. The goals in designing a good fine-tuning protocol are threefold:

1. To ensure that the fine-tuned model achieves the desired accuracy for the specific application (no under-fitting).

2. To ensure that the fine-tuned model retains the robustness of the foundation model (no catastrophic forgetting).

3. Ensure that the cost of the fine-tuning process is reasonable.

Fine-tuning protocols have received significant attention in the machine learning community (322, 323), especially in the context of computer vision and natural language processing. The most naive protocols consist of just continuing training the model on the new dataset and restarting from the pre-trained model parameters. However, this approach is prone to catastrophic forgetting (91), where the model forgets the knowledge it has learned during the pre-training phase. In the context of ML potentials, this can lead to a model that is not robust and that is more prone to explode during molecular dynamics simulations. To mitigate catastrophic forgetting, several strategies have been proposed that can be decomposed into four main categories: (1) regularization, (2) architecture, (3) data, and (4) optimization.

Today, there exists a wide variety of fine-tuning strategies in the literature that are often specific to the application, the resource constraints, and the desired accuracy. Most state-of-the-art fine-tuning protocols use a combination of regularization, architecture, data, and optimization techniques (324). One of the most widely used approaches is the replay bufer that consists in storing a subset of the pre-training dataset and replaying it during the fine-tuning phase.

In the context of ML potentials, the pre-training dataset is often very large, and eficient subsampling techniques are required to maximize the diversity of the replay bufer while keeping the computational cost reasonable. Moreover, the model might be fine-tuned to new data that were generated using a diferent level of theory or electronic structure code from the one used to generate the pre-training dataset. Therefore, the model needs to be able to learn from potentially inconsistent data efectively.

In the following, we present a fine-tuning protocol that we call the multi-head replay that is specifically designed for ML potentials and that is used to fine-tune the MACE-MP-0 model for diferent tasks. We demonstrate that fine-tuned models using this protocol achieve the desired accuracy for the specific application using a few configurations, while retaining the robustness of the foundation model.

## C.2.1 Multi-head replay fine-tuning protocol

The multihead replay protocol consists of two main steps: (1) the replay bufer construction and (2) the fine-tuning phase. The construction of the replay bufer consists of selecting a subset of the pre-training dataset that will maximize the robustness of the fine-tuned model while keeping the computational cost reasonable.

Let $\mathcal { D } _ { \mathrm { p r e } }$ be the pre-training dataset, and $\mathcal { D } _ { \mathrm { f i n e } }$ be the fine-tuning dataset. And let $Z _ { \mathrm { p r e } }$ and $Z _ { \mathrm { f i n e } }$ be the set of atomic numbers present in $\mathcal { D } _ { \mathrm { p r e } }$ and $\mathcal { D } _ { \mathrm { f i n e } } .$ , respectively. We first select a subset of the pre-training dataset that has at least two elements that are present in the fine-tuning dataset,

$$
\mathcal {D} _ {\mathrm{Z}} = \left\{d \in \mathcal {D} _ {\text {pre}} \mid \exists Z _ {1}, Z _ {2} \in Z _ {\text {fine}}, Z _ {1} \neq Z _ {2}, Z _ {1}, Z _ {2} \in d \right\}.\tag{S12}
$$

If the size of $\mathcal { D } _ { \mathrm { Z } }$ is smaller than a predefined threshold, we add a random selection of configurations from $\mathcal { D } _ { \mathrm { p r e } } .$ $\mathcal { D } _ { \mathrm { Z } } = \mathcal { D } _ { \mathrm { Z } }$ ∪ random\_sample $( \mathcal { D } _ { \mathrm { p r e } } )$ . If the size of $\mathcal { D } _ { \mathrm { Z } }$ is larger than a predefined threshold, we subsample it to keep the computational cost reasonable by using a farthest point sampling algorithm. We embed the configurations in a high-dimensional space using the pre-trained model descriptors, and we select the configurations that are the farthest from each other. Note that other subsampling approaches might be more eficient and this is an ongoing research question.

A MACE model can be decomposed into two main parts, the descriptor part and the readout part. The descriptor part is the part of the model that is responsible for computing the atomic features that are invariant to rotations, and the readout maps the atomic features to the atomic energies. In order to train the model on both the pre-training and fine-tuning datasets, we use a multi-head architecture, where the model has two readouts, one for the pre-training dataset and one for the fine-tuning dataset. As the descriptor part is shared between the two readouts, the model can learn from both data sets simultaneously.

An important detail in MACE is the normalization of the total energies. When fitting the energies, we usually subtract the sum of the isolated atomic energies, $\mu _ { Z _ { a } }$ , to the total energy. This is done to ensure that the model is able to predict the energy of the isolated atoms correctly. As the isolated atomic energies are diferent for the pre-training and fine-tuning datasets, we need to ensure that the model is able to predict the energy of the isolated atoms correctly for both datasets.

## C.2.2 Multi-head fine-tuning examples

r2scan Materials Project dataset One application of fine-tuning is to increase the level of theory of the model. To test the performance of our fine-tuning protocol, we use the r2scan dataset, which is a subset of the Materials Project data set that was recomputed using the r2scan functional. It contains 17,000 relaxed configurations out of the 1.5M configurations in the MPtrj dataset.

<table><tr><td>Method</td><td>Energy MAE (eV)</td></tr><tr><td>Scratch ( $n_{r2scan} = 17200$ )</td><td>0.5430 eV</td></tr><tr><td>MP-0 Fine-tune No Replay ( $n_{r2scan} = 17200$ )</td><td>0.1620 eV</td></tr><tr><td>MP-0 Fine-tune Replay + Heads ( $n_{r2scan} = 300$ )</td><td>0.077 eV</td></tr><tr><td>MP-0 Fine-tune Replay + Heads ( $n_{r2scan} = 3000$ )</td><td>0.039 eV</td></tr><tr><td>MP-0 Fine-tune Replay + Heads ( $n_{r2scan} = 17200$ )</td><td>0.032 eV</td></tr></table>

Table S8: Comparison of energy MAE for diferent methods. Models are trained on 17000 configurations from the r2scan Materials Project dataset and test on the 300,000 configurations from the newly discovered Gnome dataset (99). "Scratch" refers to a model trained from scratch on the r2scan dataset. "Fine-tune No Replay" refers to a model fine-tuned just by restarting training.

We observe in Table S8 that going from a model trained from scratch to a model fine-tuned even naively reduces the MAE energy by a factor of 3. Using the multi-head replay protocol with randomly selected 100000 configurations fron MPtraj as the replay bufer, we are able to reduce the energy MAE by a factor of 17 compared to training from scratch, reaching an energy MAE of 0.032 eV. The test set consists of the Gnome dataset, which is entirely composed of new crystals.

Fine-tuning on Applications To further demonstrate the efectiveness of our fine-tuning protocols, we pick configuration on a variety of examples of the present paper, and perform fine-tuning on them. For each selected examples, we select a hundred representative configurations and we recompute them using the MPtraj DFT. We then perform a multihead fine-tuning using both the MP-0 and MPA-0 models. We use randomly selected 100000 configurations fron MPtraj as the replay bufer, a learning rate of 0.0001 and exponential moving average decay of 0.9999, with Adam optimizer and a batch size of 16. We use a 10% validation set for each task. In order to assess the performance of our fientuning protocal, we train models from scratch, using the same model sizes as the foundation models and the default optimization parameters.

In S64, we compare the RMSE forces errors on the validation set of each task, of (i) the two out of the box foundation models (ii) the equivalent models trained from scratch and (ii) the multihead replay fine-tuned models. The first remarkable result is that the foundation model often matches in performance the from scratch trained model showing the good out of the box performance of these models. The MACE-MPA-0 shows consistent out of the box improvement. Secondly, the fine-tuning shows an improvement of an x4 to x10 in performance compared to the models trained from scratch. Fine-tuning shows impressive data eficiency and reduces significantly the cost of building a system specific model even when the out of the box model is not the most accurate. We also observe only a slight improvement on accuracy for the fine-tuned MPA-0 model compared to MP-0, demonstrating that they are both good for fine-tuning purposes.

![](images/61670545edb35225a9b6bd93cb6c3e624fdce5db038231bce139ea8bea14df00.jpg)  
Figure S64: Comparison of validation RMSE on diferent applications for out of the box foundation models MP-0 and MPA-0, equivalent models trained from sratch and multihead fine-tuned models.

To evaluate the amount of forgetting that occurs during fine-tuning, we assess the accuracy of a model fine-tuned on one task (A01) across configurations from other tasks. We then compute the ratio of fine-tuned model accuracy compared to the original model’s accuracy. We call this metric the "Forgetting ratio." In Figure S65, we compare the forgetting ratios of two multihead replay fine-tuned models and one naively finetuned model. All three models achieve similar validation RMSE on the A01 task and require similar GPU resources for the fine-tuning step. We observe minimal force forgetting in the multihead replay fine-tuned model (forgetting ratios of approximately 1.1 for MPA-0 and 1.4 for MP-0), while the naively fine-tuned model (without replay) shows forgetting ratios around 4.0 for forces. For energy and stress predictions, the multihead replay fine-tuned models demonstrate an order of magnitude improvement in forgetting ratios compared to the naively fine-tuned model. This dramatic reduction in forgetting significantly improves the stability and robustness of the fine-tuned model without compromising accuracy or performance, as all these models maintain similar performance metrics and GPU resource requirements.

Model Performance Changes After Finetuning  
![](images/edda202e577360bcdedfba9232eadd487683f957cb242b108cb61ce8093c47fc.jpg)  
Figure S65: Comparison of performance degradation after fine-tuning across three model variants: MP with multihead replay (blue), Alexandria with multihead replay (pink), and MP with naive fine-tuning (green). The forgetting ratio (y-axis, log scale) represents the ratio of RMSE between fine-tuned and pretrained models for energy, forces, and stress predictions. A ratio of 1.0 (dashed line) indicates no degradation in performance. The box plots show the distribution of ratios across diferent configurations, with outliers represented as individual points.

## C.3 Exploration of the training data

![](images/e0b24f94713e9e448e82740dcd1c31e38e00ab1232736b303aed01780c48f7fe.jpg)

(a) MPtrj training set element occurrence  
![](images/9b8bf9e2e50536abed529e8cd2d8ddc234c69ac50b0cda581771c38ffd7a9294.jpg)  
(b) Normalized ratio of elements in MPtrj to MP, MPtrj / len(MPtrj) MP / len(MP)  
Figure S66: The number of structures containing a given element in the MPtrj training set (95). MPtrj consists of multiple configurations from every relaxation trajectory in MP. Some elements can require more ionic steps to relax than others. To visualize this, b shows the overabundance of elements relative to the number of structures containing a given element in MP ground states (after normalizing by dividing each dataset by its number of structures). That is, the factor 1.33 for hydrogen in b indicates that structures containing hydrogen were selected 33% more frequently than the base prevalence of hydrogen in MP ground states.

![](images/d2cb029aed05d443194c6bb14b919d48eed053cbb7716e82a1c9b7a3b4de7892.jpg)  
(a) MPtrj formation energies

![](images/a5659a2baf0b88ddb2b072bbc134476ef0ba54c1ed2d8a50c1b532b66a371585.jpg)  
(b) MPtrj forces

![](images/4567cb9aa616071aebfaac885891a7d0038570acff5959399596964bc5518779.jpg)  
(c) MPtrj stresses

![](images/9977c6147d17ad89f41141aa4cf4d739cb66178b31120defba3e6095bb7f48c5.jpg)  
(d) MPtrj magnetic moments  
Figure S67: Distribution of energies, forces, stresses and magnetic moments in the MPtrj dataset (95, 280). The bimodality in the formation energy distribution is due to the MP anion correction scheme (325, 326) which significantly lowers oxide formation energies.

![](images/6207539533fca24c59229b4b573c1db2f6f065a2859967c9d42ad0e261ad99c4.jpg)  
Figure S68: Distribution of magnetic moments for each element in the MPtrj dataset (95, 280, 327). The y-axis is log-scaled to allow visualization of the tail of high magnetic moments in some elements with a sharp peak at 0. The number in the top right corner of each element tile counts magnetic moments for that element in the MPtrj dataset. This plot reveals rare erroneous data points in MPtrj. For instance, Cr has a single-point calculation with a highly unphysical magnetic moment of $1 7 \mu _ { \mathrm { B } }$

![](images/2a458191d7e4e3b3aca8389a409adb866ff909e6bda23830a84b0c42f248483b.jpg)  
Figure S69: Distribution (PDF) of approximate deviation of energy within each material due to variation in magnetic order (non-magnetic calculation, calculation converges to moment zero, ferromagnetic, and other magnetic orders), with cumulative distribution (CDF) on right axis. The vast majority of materials have very small variation (y axis range does not show full extent of first PDF bar), but a few hundred include diferent magnetic orders with energies that vary by more than 0.1 eV/atoms

![](images/cbaf5d4e33cb0bfd4e49c753c0241ae24f1a57798b3d124c387c9c1be016690b.jpg)  
(a)

![](images/a5c9ef5c689aec699c9d04e96a5e9052bf14ec06a0cf5e4a766355180312df86.jpg)  
(b)  
Figure S70: a) Distribution of the number of elements in the compositions of MP structures compared to MPtrj. We observe a slight overabundance of small numbers of elements in $\mathrm { M P t r j }$ relative to MP. b) Distribution of a number of sites in MPtrj. The inset shows the same distribution log-scaled to visualize the tail of high site counts. The green cumulative line in the inset shows that 82% have less than 50 sites and 97% of structures in MPtrj have less than 100 atoms.

![](images/202669b9c005d5451d6df5c42da236bfafae38237f354cff5c709888ca7edf8c.jpg)

![](images/af64e6b5b6f36d3996178bb8c6f1c006f4819ed54f83652ecc16bb87e210b973.jpg)  
Figure S71: UMAP projection of MACE descriptors for atoms in MPtrj. Each point represents the averaged feature vector of a single element in one structure and is colored by atomic number (left) and group (right) in the periodic table. The features of MACE-MP-0 model are 256-dimensional vectors (concatenation from both first and second layer of 128 channels). Manhattan distance is used for the construction of a highdimensional UMAP manifold.

## C.4 Similarity analysis

In the examples above, we have shown that MACE-MP-0 is capable of surprising degrees of extrapolation. The use of semi-local features (as a result of message passing) (23) and element mixing (24) within the MACE architecture are key components underlying MACE-MP-0’s capabilities. These components allow MACE-MP-0 to extrapolate to systems that globally seem completely diferent from the training data but have close matches locally.

To quantify the similarity, we compare atomic environments from test systems to filtered portions of the training data using the following procedure:

1. Filter training data to a subset with elemental compositions similar or exactly matching the test system.

2. Use MACE-MP-0 to extract invariant descriptors for all atoms in both the test system and the filtered training subset.

3. Calculate the cosine similarity between the atoms in the test system and each filtered training structure. For each atom, we use the maximum cosine similarity found this way. This is essentially a best-match structure kernel (328) that allows many-to-one mappings.

4. Average these maximum atomic similarities by element and then combine them by averaging again, yielding an element-stratified similarity.

Through this procedure, we identify training set structures that contain the most similar local environments to those in any given test system. In addition, we create chemiscope (329) (https://chemiscope. org/) input files containing UMAP (330) projections of the atomic descriptors (fitted only on the training environments), allowing a more granular and interactive inspection of the environments in the test and training data.

The code for analysing the data and generating chemiscope inputs is available as a Python package (43).

## D Uncertainty quantification

## D.1 Theory and implementation

Predictive uncertainties for MACE-MP-0b3 are obtained with the last-layer prediction rigidity (LLPR) method (331). This approach is well-suited for MACE-MP-0b3 as it is simple, scalable, and allows to obtain uncertainty for neural networks that have already been trained. In the simplest form, LLPR uncertainties are given by

$$
\sigma_ {i} ^ {2} = \alpha^ {2} \mathbf {f} _ {i} ^ {\top} \mathbf {H} _ {o} ^ {- 1} \mathbf {f} _ {i},\tag{S13}
$$

where $\mathbf { f } _ { i }$ is the hidden features of structure i in the last layer of the neural network (before entering the final linear transformation), $\mathbf { H } _ { o }$ is the generalized Gauss-Newton pseudo-Hessian of the loss at the end of training, $\alpha ^ { 2 }$ is a calibration parameter, and $\sigma _ { i } ^ { 2 }$ is the resulting LLPR uncertainty for structure i.

In calculating the $\mathbf { H } _ { o }$ for MACE-MP-0b3, only the energy part of the loss function is taken into account, while the force and stress terms are omitted. This greatly simplifies the practical calculation of the pseudo-Hessian, and—as we show in Fig. S72—still allows one to obtain high-quality error estimates on forces and stresses. In simple cases, LLPR uncertainties can easily be analytically propagated to the derived targets. A simple example is given by the subtraction of two diferent energies, which is later used to generate uncertainties for several NEB experiments in Section D.3. In such cases, the uncertainty in the diference between the energies of structures i and $j$ is computed as $\alpha ^ { 2 } ( \mathbf { f } _ { i } - \mathbf { f } _ { j } ) ^ { \top } \mathbf { H } _ { o } ^ { - 1 } ( \mathbf { f } _ { i } - \mathbf { f } _ { j } )$ . Other cases can be treated similarly by making use of the connection (331) between the LLPR method and the Laplace approximation (332, 333).

In terms of computational cost, the energy uncertainties obtained with (S13) generate negligible overhead when compared to simple energy predictions of MACE architecture. Predicting the error on gradients (e.g. forces, stresses) is more demanding, as it requires performing multiple backpropagation steps. However, this is only needed when explicit estimates of the gradient error, or of properties that depends explicitly on the gradient values, are desired. A LLPR-wrapped version of MACE-MP-0b3 that can output uncertainties for energy, force, and stress predictions are made available alongside the original model.

## D.2 Distribution of errors in the validation set

Figure S72 shows the distributions of the predicted and actual errors on the forces and stresses of the validation set used in the training of MACE-MP-0b3 potential. Energies are omitted as the limited size of the validation set (160 structures) is not suficient to gather significant statistics. Nonetheless, it is clear that the LLPR method recovers good-quality uncertainty predictions in both cases, despite the exclusion of forces and stresses terms from the pseudo-Hessian calculations. See Section D.3.1 for results on out-of-domain energy predictions.

![](images/62212c5730f76bb300603b70acb9408583932942e42d3fc5322ad2bf7e2b731d.jpg)

![](images/4fe253a52109ebc1c25c5da5cf48c9dc50549440c6a494a4acff8ecb3a9c7bf6.jpg)  
Figure S72: Force (left) and stress (right) errors on the validation structures for MACE-MP-0b3. The black line represents y = x, while the grey lines are pairs of isolines enclosing approximately 68%, 95% and 99% of the expected distribution, respectively. Errors on very small predictions (which are present due to the symmetry of several validation structures) are cut out, but they are nonetheless well-predicted by the LLPR approach. See Section D.3.1 for more details on these plots and their expected distribution.

## D.3 Case studies

In this section, we show the LLPR uncertainties for a subset of the case studies found in section A. When interpreting these results, it is important to keep in mind that only the WBM dataset (section D.3.1) provides reference DFT energies that are consistent with the dataset MACE-MP-0b3 has been trained on. This is not the case for the other case studies considered, which makes it dificult to make any quantitative assessments, and in particular to pinpoint whether the discrepancy between the DFT reference data and the MACE-MP-0b3 predictions stems from the error in model prediction or the inconsistencies in the DFT methods employed. Nonetheless, the following subsections demonstrate that performing uncertainty quantification can still be insightful in detecting where the model succeeds or fails, even in the absence of consistent DFT calculations. Note that uncertainties for the NEB case studies are demonstrated using the NEB frames acquired with a previous generation of the model (MACE-MP-0a).

## D.3.1 Uncertainty quantification for the WBM dataset

As discussed in section A.29, the WBM dataset (278) can be regarded as an out-of-distribution test set for MACE-MP-0b3. The WBM dataset also provides reference DFT energies that are consistent with that of the MPtrj dataset which the MACE-MP-0b3 has been trained on. We hence demonstrate the eficacy of the LLPR-based error estimates by performing uncertainty quantification for the total energies of the structures in the WBM dataset. Figure S73 shows the distribution of the absolute errors versus the estimated errors.

It should be understood that the estimated error corresponds to the width of the distribution of the prediction errors, and that it does not directly correlate with the actual absolute error. This is apparent from the probability densities of the vertical “slices” (the inset of Figure S73) in the distribution, where the observed probability densities closely match that of the expected Gaussian distributions with σ values corresponding to each slice. One can see that a majority of the empirical errors lie within 3σ of the estimated error, and there is a limited number of statistically significant underestimations.

![](images/6fe7a18ef6048883c2fc709bf85a7a99f8145d1cb05a4898974c79be86384065.jpg)  
Figure S73: Scatter plot that shows the absolute error vs. estimated error in the total energies for the WBM dataset of Wang et al. (278) $y = x$ is shown in black, and isolines that successively bound 68%, 95%, and 99% of the distribution are shown in gray. Scatter plot for the entire dataset (light gray) is shown together with its 2D histogram. The inset shows the probability densities of points within three “slices” (highlighted in the main panel) of estimated errors. Solid line shows the probability density within a given slice estimated by Gaussian kernel density estimation. Dashed line shows the actual Gaussian distribution using the mean estimated error of the slice.

## D.3.2 Uncertainty quantification for elemental defects in alumina

In section A.14.2 (Figure S24d-e), it is shown that MACE-MP-0b3 accurately recovers the reference NEB barrier path of an elemental defect difusion for Y, whilst failing to do so for Co. In Figure S74, we show that LLPR-based uncertainty quantification can correctly discern the model accuracy between these two cases. The uncertainties for the case of Y remain small in the beginning and end of the NEB path, and only shows notable uncertainty in the middle of the path. On the contrary, the estimated uncertainties for the Co NEB barrier path is considerably large throughout the entire NEB path, even close to the beginning and end. In fact, it is generally larger by a factor of 4 when compared with that of Y.

## D.3.3 Uncertainty quantification for CO oxidation on Cu

Section 2.2 and section A.24 demonstrates the application of MACE-MP-0b3 for CO oxidation on several diferent surfaces of Cu. Figure S75 shows the results for the first half of the pathway accompanied by the LLPR-based uncertainties. In all cases, LLPR uncertainties generally remain small for the reaction pathway up to coupling at (i). Despite inconsistencies in the DFT details, this is indeed where the MACE-MP-0b3 predictions remain close to the available DFT data. Past this range in the reaction coordinate, the uncertainties become larger in all cases, and the actual errors with respect to the available DFT data also become more severe.

![](images/40db0f907a4b2a3180864492dfa7ce6470b0bdae35f6a7fb8b98d2ff0e4c941f.jpg)  
Figure S74: MACE-MP-0b3-predicted relative energies along the NEB barrier paths of elemental defect difusion in alumina, for Y (left) and Co (right). Estimated error bounds are shaded along the plot, where 1σ, 2σ, and 3σ bounds are shown in successively lighter shades. Available DFT data (that is not entirely consistent with the MPtrj dataset) is shown with black square markers.

## D.3.4 Uncertainty quantification for carborane rearrangement

Section A.25 discusses the capability of MACE-MP-0b3 to qualitatively capture the energetics of carborane rearrangement. Figure S76 shows that LLPR-based uncertainty quantification can further shed light on the accuracy of the model along the NEB pathways. In both cases, the estimated uncertainties grow quickly along the NEB path especially towards the transition state, but diminsh towards the end when the system reaches the meta isomer products. These uncertainties are in good alignment with the actual discrepancies between the MACE-MP-0b3 predictions and the available DFT reference data, where the MACE-MP-0b3 predictions are found to notably underestimate the energies in the middle of the NEB paths, but becomes comparable when predicting the overall reaction energy.

## D.4 Uncertainty Calibration

Post-processing techniques ofer a way to calibrate inaccurate uncertainty estimates. A common approach involves introducing a calibration set, $\mathcal { D } _ { \mathrm { c a l } } : = \left\{ \left( \mathbf { X } _ { n } , \mathbf { Y } _ { n } \right) \right\} _ { n = 1 } ^ { N } ,$ to calibrate the original uncertainty. Among these techniques, conformal prediction (CP) has gained popularity for its simplicity and efectiveness in both classification and regression tasks (334–336).

To calibrate a heuristic uncertainty σ(X) using CP, we first define a score function: $s ( \mathbf { X } , \mathbf { Y } ) : = \| \widetilde { \mathbf { Y } } - \|$ $\mathbf { Y } \parallel / \sigma ( \mathbf { X } )$ , where $\widetilde { \mathbf Y }$ represents the model’s prediction (e.g., energy, forces, or stress). For each data point in the calibration set $\mathcal { D } _ { \mathrm { c a l } }$ , we compute the corresponding score $s _ { i } = s ( \mathbf { X } _ { i } , \mathbf { Y } _ { i } )$ . Next, let $\alpha \in ( 0 , 1 )$ , and define $q _ { \alpha }$ as the empirical quantile of $\{ s _ { i } \} _ { i = 1 } ^ { N } ,$ given by

$$
q _ {\alpha} := \text { quantile } \left(\{s _ {i} \} _ {i = 1} ^ {N}, \frac {\lceil (N + 1) (1 - \alpha) \rceil}{N}\right).
$$

The calibrated uncertainty is then obtained as $q _ { \alpha } \sigma ( \mathbf { X } )$ . This adjustment guarantees that the calibrated uncertainty provides a probabilistic bound on the true error, $, \lVert \widetilde { \mathbf Y } - \mathbf Y \rVert$ , with at least 1−α confidence (334,337).

A recent extension of the standard CP method is to incorporate the dependence of the quantile value on the local atomic environment (LAE) (338). Specifically, the quantile forms a step function, denoted as $\hat { q } _ { \alpha } \big ( \mathcal G ( \mathbf { X } _ { i } ) \big )$ , where $\mathcal { G }$ is a classification model that assigns each LAE $\mathbf { X } _ { i }$ to a distinct class. The calibration $\hat { q } _ { \alpha }$ is then applied independently within each class, a technique referred to as class-based CP.

![](images/0f7018bdb0bee0d775976c65a2779fb92952ae5d13bd8ea2ceeee231af3dd473.jpg)  
Figure S75: MACE-MP-0b3-predicted relative energies along the NEB barrier paths of CO oxidation on four diferent surfaces of Cu. Estimated error bounds are shaded along the plot, where 1σ, 2σ, and 3σ bounds are shown in successively lighter shades. The DFT reference data (that is not entirely consistent with the MPtrj dataset) is shown in black.

The hyperparameter α is a crucial component of this framework and must be carefully fined. In our numerical experiments, we set $\alpha = 0 . 5$ by default unless stated otherwise, as it as it consistently yields stable results across diferent scenarios. Alternatively, cross-validation on various calibration sets can be employed to determine the optimal α. The classification model G is constructed by clustering invariant descriptors generated by MACE-MP-0B3 using a Bayesian variant of the Gaussian Mixture Model (GMM) (339).

Next, we examine the feasibility of uncertainty calibration by applying CP and its classification-based extensions to three case studies: (1) validation error on the MP dataset, (2) NEB transition paths for CO oxidation on Cu with diferent surface orientations, and (3) NEB transitions in carborane rearrangement. In this section, force errors are measured using the magnitude of the force on each atom rather than considering force components, as done in the previous section.

## D.4.1 Calibrating uncertainty for the MP validation set

We begin by demonstrating the improvements in predicted error using CP and class-based CP. In this example, 10% of the data was randomly selected for calibration. As shown in Figure S77, the predicted force error from LLPR (left panel) overestimates the true force error. The original CP without classification (middle panel) provides a modest improvement over LLPR. Notably, applying class-based CP (right panel) results in a further slight enhancement, primarily in terms of point density. However, increasing the numbe of classes in GMM clustering does not lead to any significant improvement. These findings suggest that while CP efectively improves uncertainty calibration, the additional benefit of class-based CP is marginal for large, diverse datasets. This outcome is expected, given the inherent dificulty of classifying complex atomic environments.

![](images/f037fae7c378a493218151ea1fd3fa46f7609d442107084c0ae8c0de52e3693a.jpg)  
Figure S76: Relative energies predicted by MACE-MP-0b3 along the NEB barriers obtained for the anticuboctahedral transition state and single triangular face rotation pathways suggested for carborane rearrangement. Estimated error bounds are shaded along the plot, where 1σ, 2σ, and 3σ bounds are shown in successively lighter shades. DFT reference data (that is not entirely consistent with the MPtrj dataset) is shown in black.

## D.4.2 Calibrating uncertainty for CO oxidation on Cu

To highlight the potential of classification on calibrating force uncertainty in specific cases, we evaluate the uncertainty of forces and energy diferences along the NEB paths for CO oxidation on the (111) and (211) surfaces, where LLPR provides only qualitative uncertainty estimates. For calibration, we select 10 uniformly spaced images along each NEB path rather than using random sampling.

Figure S78 compares the predicted force errors against DFT references and illustrates the NEB barrier paths for two diferent surfaces, with error bars derived from LLPR uncertainty, original CP, and class-based CP.

After calibration, the predicted force errors align more closely with the ground truth for both surfaces. However, when applying original CP to all sites on the (111) surface, force uncertainties remain inaccurate due to the predominance of “bulk” copper surface sites in the calibration set, as indicated by the brown atoms in the right panels of Figure S78. This imbalance leads to overestimated quantiles and inflated errors for high-error sites. By incorporating classification, the predicted errors for outlier sites better match the true errors, as shown in the left panel of the figure.

![](images/64d47af662e71a9168c001469676aaeb7cc7a9c1776ba1e227b9f93a5cdfa682.jpg)  
Figure S77: Force errors on the validation set for Large MACE-MP0B3. Quantile in simple CP is $\hat { q } = 0 . 7 6$ Quantile for class-based CP with 6 classes ranges from 0.5 to 2.0 and are of similar range with increasing number of clusters.

For uncertainties in energy diferences along the NEB paths (right panel of Figure S78), original CP provides accurate calibration based on LLPR uncertainties. Class-based CP ofers a slightly more refined calibration, particularly for the (111) surface.

![](images/2f324cc0605a42d1d4c28fc1df23bdd2c3f9566d8f01ea6847652ea4337e1290.jpg)

![](images/59807a96a54cabb75f4e74a11622e5a242ed8c5c71d9db2921c3728d74c46782.jpg)

![](images/7c197e7f3b9ab94989bc5f43405d179cf7e45b7c9d8af416877e67f5f8c5c23e.jpg)

![](images/abac62492249755a537230f23982748b3ea7bb32ab028b59487a06d305dae775.jpg)  
Figure S78: MACE-predicted forces and relative energies along the NEB barrier paths for CO oxidation on the Cu(211) (top) and Cu(111) (bottom) surfaces. The estimated force and NEB barrier path errors from MACE-LLPR uncertainty, after calibration and class-based calibration, are shown in diferent colors. The DFT reference data for the NEB barrier path is shown in blue.

## D.4.3 Calibrating uncertainty for carborane rearrangement

Next, we further evaluate the robustness of the proposed method on a more challenging system: carborane rearrangement. We selected Anticuboctahedral TS and single TFR cases as their results are representative. Calibration samples are selected using the same scheme as in the previous example. We set $\alpha = 0 . 2$ , as this choice enables meaningful variation in quantiles across distinct classes during class-based CP calibration.

As shown in the left panels of Figure S79, the LLPR method slightly underestimates the actual force error in both cases, while calibration improves alignment with the true error. Notably, classification plays a crucial role in achieving robust calibration, as it accounts for the coexistence of both accurate and underestimated LLPR uncertainties within the system. This efect is particularly evident in the isomerization reaction of TFR (bottom), where separate calibration for diferent subsets of observations is necessary. This underscores the potential application of class-based calibration in active learning for chemically diverse systems, where both severe under- and overestimation of force uncertainties occur during iterative fine-tuning.

However, as shown in the right panels of Figure S79, while calibration significantly improves force error estimates and classification enhances robustness, this efect does not directly carry over to the calibration of energy diferences along the NEB path. This discrepancy arises from the strong symmetry in system movement, which leads to error cancellation when summing uncertainty contributions from individual atoms. We speculate that this issue could be mitigated by performing calibration directly on energy rather than force, particularly for energy-related properties.

![](images/f38ce9c38e57072d45ba6d60f47f865212bb58d258b62ac89c5dc16d2c6d870c.jpg)

![](images/d07af1969426c23d119bc16b08c2c7f3da79f0ef4d5bcf6bccddb4418949c475.jpg)

![](images/adcf3b9dd1c5548e3efebceb686654e0d0e6a2e84a1c439306c6199e4d024528.jpg)

![](images/e44d0247dd449f3772468d89687e6b0725e08fc91b8ba0415235718d7b31f609.jpg)  
Figure S79: MACE-predicted forces and relative energies along the NEB barrier paths for carborane rearrangement in Anticuboctahedral TS and single TFR. The estimated force and NEB barrier path errors from MACE-LLPR uncertainty, after calibration and class-based calibration, are shown in diferent colors. The DFT reference data for the NEB barrier path is shown in blue.