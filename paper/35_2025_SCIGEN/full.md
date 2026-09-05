# Structural Constraint Integration in Generative Model for Discovery of Quantum Material Candidates

Ryotaro Okabe<sup>1,2,</sup> <sup>\*</sup>, Mouyang Cheng<sup>1,3,4</sup>, Abhijatmedhi Chotrattanapituk<sup>1,5</sup>, Nguyen Tuan Hung<sup>1,6,7</sup>, Xiang Fu<sup>5</sup>, Bowen Han<sup>8</sup>, Yao Wang<sup>9</sup>, Weiwei Xie<sup>10</sup>, Robert J. Cava<sup>11</sup>, Tommi S. Jaakkola<sup>5</sup>, Yongqiang Cheng<sup>8,\*\*</sup>, and Mingda Li<sup>1,6,\*\*\*</sup>

<sup>1</sup>Quantum Measurement Group, Massachusetts Institute of Technology, Cambridge, MA, USA <sup>2</sup>Department of Chemistry, Massachusetts Institute of Technology, Cambridge, MA, USA <sup>3</sup>Department of Materials Science and Engineering, Massachusetts Institute of Technology, Cambridge, MA, USA <sup>4</sup>Center for Computational Science & Engineering, Massachusetts Institute of Technology, Cambridge, MA, USA <sup>5</sup>Department of Electrical Engineering and Computer Science, Massachusetts Institute of Technology, Cambridge, MA, USA

<sup>6</sup>Department of Nuclear Science and Engineering, Massachusetts Institute of Technology, Cambridge, MA, USA <sup>7</sup>Frontier Research Institute for Interdisciplinary Sciences, Tohoku University, Sendai 980-8578, Japan

<sup>8</sup>Chemical Spectroscopy Group, Spectroscopy Section, Neutron Scattering Division Oak Ridge National Laboratory, Oak Ridge, TN, USA

<sup>9</sup>Department of Chemistry, Emory University, Atlanta, Georgia, USA

<sup>10</sup>Department of Chemistry, Michigan State University, East Lansing, MI, USA

<sup>11</sup>Department of Chemistry, Princeton University, Princeton, NJ, USA

e-mail: rokabe@mit.edu

<sup>\*\*</sup>e-mail: chengy@ornl.gov

<sup>\*\*\*</sup>e-mail: mingda@mit.edu

## ABSTRACT

Billions of organic molecules are known, but only a tiny fraction of the functional inorganic materials have been discovered, a particularly relevant problem to the community searching for new quantum materials. Recent advancements in machinelearning-based generative models, particularly diffusion models, show great promise for generating new, stable materials. However, integrating geometric patterns into materials generation remains a challenge. Here, we introduce Structural Constraint Integration in the GENerative model (SCIGEN). Our approach can modify any trained generative diffusion model by strategic masking of the denoised structure with a diffused constrained structure prior to each diffusion step to steer the generation toward constrained outputs. Furthermore, we mathematically prove that SCIGEN effectively performs conditional sampling from the original distribution, which is crucial for generating stable constrained materials. We generate eight million compounds using Archimedean lattices as prototype constraints, with over 10% surviving a multi-staged stability pre-screening. High-throughput density functional theory (DFT) on 26,000 survived compounds shows that over 50% passed structural optimization at the DFT level. Since the properties of quantum materials are closely related to geometric patterns, our results indicate that SCIGEN provides a general framework for generating quantum materials candidates.

## Introduction

The structure-property relationships are instrumental in understanding quantum and functional materials, and are a fundamenta part of any materials science curriculum. Two key structural indicators, symmetry, and geometric pattern, profoundly influence materials properties. For example, materials with inversion symmetry can lead to topological crystalline insulators<sup>1</sup>, whereas breaking inversion symmetry can result in a variety of phenomena such as Rashba spin-orbit coupling<sup>2</sup>, ferroelectricity<sup>3</sup>, second harmonic generation<sup>4</sup>, and topological Weyl semimetals<sup>5</sup>. Meanwhile, a material’s geometric pattern is closely linked to its electronic states and magnetic orderings. The square lattice serves as a prototype for high-temperature cuprate superconductors<sup>6</sup>, while triangular, honeycomb, and kagome lattices can host exotic magnetic states like quantum spin liquids<sup>7,8</sup>. Additionally, kagome and Lieb lattices can support electronic flat bands<sup>9,10</sup> with the technological importance of replacing rare-earth elements<sup>11</sup>. Also, porous structures like zeolite lattices find applications in catalysis<sup>12</sup>. However, designing stable materials with desired properties can be nontrivial. For example, only a dozen quantum spin liquid candidates have been identified after a decade of research<sup>13</sup>, and even fewer are known for the Lieb lattice.

Machine-learning (ML) based materials generators have led to a paradigm shift in material design. Diffusion models like CDVAE, UniMat, and DiffCSP<sup>14–16</sup>, and graph neural network models like GNoME<sup>17</sup>, have shown great promise in identifying stable structures to generate millions of materials. However, most ML-based generators create new materials with respect to the distribution of the database, making it challenging to generate materials with specific constraints. Although there have been some developments in the incorporation of crystallographic space groups in the materials generation<sup>18–20</sup>, the integration of geometric patterns into generation algorithms for functional materials remains challenging. In quantum materials, space group symmetry and geometric patterns can be independent; including the space group symmetry alone will sometimes not allow for proper screening, as is often encountered in monoclinic stacking variants of hexagonal symmetry layers. Moreover, in frustrated magnets, the geometric pattern such as a kagome lattice filled with magnetic atoms plays more important roles than the overall space group in supporting the exotic magnetic structures. Therefore, there is a pressing need to develop an ML-based generator capable of producing new materials constrained by particular geometric patterns.

To answer this need, in this work, we present SCIGEN: Structural Constraint Integration in the GENerative model. SCIGEN is a scheme that can be utilized by any pre-trained generative diffusion model for the incorporation of geometric pattern and symmetry constraints during the generation, without the need for retraining or fine-tuning. Starting from the target constraints, SCIGEN diffuses a random constrained structure over multiple time steps. The constrained structures are used to mask the denoised structure before each diffusion step, creating an inductive bias that directs the generation process toward producing outputs that adhere to the constraints. It turns out that, as we have proven, SCIGEN effectively performs conditional generation with respect to the distribution of the base model. This indicates that the constraint set by SCIGEN would preserve the integrity of the base generative model, including but not limited to the stability of generated materials. To demonstrate, we apply SCIGEN to DiffCSP<sup>16</sup> for generating materials constrained by Archimedean lattices $( \mathrm { A L s } ) ^ { 2 1 , 2 2 }$ , which are a collection of 2D lattice tiling with square, triangular, honeycomb, kagome, and a few other geometric patterns, and rich harbors for exotic quantum materials. We generate a total of 7.87 million materials belonging to ALs. After a four-staged stability pre-screening, over 790,000 materials survived. Structure relaxation on a subset containing 26,000 materials is computed with high-throughput density functional theory (DFT), showing that 95% completed the calculation, and more than 53% can reach the energy minimum within 150 steps of structural optimization. Since SCIGEN requires no extra training apart from the underlying generative model, it also offers a flexible and generically applicable conditioning scheme of materials generation with constraints from both symmetry and geometric patterns.

## Results

## Structural constraint integration in the generative model

Figure 1 presents the schematic overview of SCIGEN. The goal of crystal structure generation is to find periodic crystals M, which can be represented by the three components: the lattice matrix containing three basis vectors $\pmb { L } = [ \pmb { l } _ { 1 } , \pmb { l } _ { 2 } , \pmb { l } _ { 3 } ] \in \mathbb { R } ^ { 3 \times 3 }$ the fractional coordinates $\bar { { \pmb { F } } } = [ { \pmb f } _ { 1 } , { \pmb f } _ { 2 } , \ldots , \bar { { \pmb f } } _ { N } ] \in [ 0 , 1 ) ^ { 3 \times N }$ , and one-hot representations of atom types $\pmb { A } = [ \pmb { a } _ { 1 } , \pmb { a } _ { 2 } , \dots , \pmb { a } _ { N } ] \in$ $[ 0 , 1 ] ^ { h \times N }$ . Our methods impose geometric constraints on L, F and A respectively in diffusion-based material generation. Figure 1a illustrates notable geometries including triangular, honeycomb, and kagome lattices. Following the guideline in Fig. 1b, we initiate the constrained structures with an AL composed of magnetic atoms. Figure 1c explains the algorithm of the generative process integrating the constrained components. The initialized structure is subjected to a diffusion process by adding noise over T-steps denoted as $\pmb { M } _ { t } ^ { c }$ where $t \in [ 1 . . T ] \ : ( T = 1 0 0 0$ by choice), providing the pre-defined pathway of denoising process for the constrained components. An unconstrained structure is initiated as a completely noisy structure ${ \pmb M } _ { T } ^ { u }$ . Both ${ \pmb M } _ { T } ^ { c }$ and $\pmb { M } _ { T } ^ { u }$ are integrated to form ${ \pmb M } _ { T }$ . This composite structure ${ \pmb M } _ { T }$ is then denoised to retrieve ${ \pmb { M } } _ { T - 1 } ^ { u }$ . SCIGEN repeats this process through all steps; it merges $\pmb { M } _ { t } ^ { c }$ and $\pmb { M } _ { t } ^ { u }$ to get $\pmb { M } _ { t }$ , and then predicts $\pmb { M } _ { t - 1 } ^ { u }$ . This iteration optimizes the final material structure ${ \pmb M } _ { 0 }$ by guiding a subset of atoms to form AL planar structures. More details are shown in Supplementary Information 3. Additionally, as proven in Supplementary Information 4, SCIGEN can take the structural constraints and fill the remaining unconstrained components, while preserving the integrity of the unconstrained optimization. Following the generation of a large set of material candidates, we evaluate their stability through a four-staged pre-screening process . The pre-screening involves applying chemical rules such as charge neutrality and the volume of atoms occupying the lattice unit cell, along with auxiliary neural networks that predict stability based on the energy above convex hull $( E _ { \mathrm { { h u l l } } } )$ values. After that, we employ high throughput DFT to relax structures and identify potentially stable candidates.

## Materials generation with Archimedean lattice constraints

Figures 2a-c display the results of materials generation constrained by three primary AL types: (a) triangular, (b) honeycomb, and (c) kagome. The AL structures are formed in the generated structures, as SCIGEN algorithm has guided them to be formed as pre-defined. The positions of the other unconstrained atoms are not specified rigorously but are often found to reside on the sites that bridge the AL atoms. For triangular lattices (Fig. 2a), each of the unconstrained atoms is placed on the sites connecting with three magnetic atoms forming an equilateral triangle. For honeycomb lattices (Fig. 2b), we often observe materials with one unconstrained atom at the center of the hexagon formed with magnetic atoms within the same plane. As to kagome materials (Fig. 2c), unconstrained atoms bridge the equilateral triangles and the hexagons of kagome lattice layers. If the space inside the polygons is too small compared to the atomic radii, the filler atoms will be pushed outside the AL plane. On the other hand, large polygons like hexagons can accommodate the filler atoms to fit within the same plane.

To generate constrained material structures with a higher likelihood of stability, we develop a scheme for sampling initial conditions. We analyze the ratio of stable outputs, defined as the survival ratio after the multi-staged pre-screening processes. First, we sample the number of atoms per unit cell (N) from a uniform distribution to identify which N values are more likely to pass the stability pre-screening. This results in a probability distribution $p _ { N }$ values based on their pre-screened stability. We then use this probability distribution $p _ { N }$ to sample N for initializing the large-scale generative process. Figure 2d shows the sampling profile of N, which covers all of the 10 common magnetic atoms as the vertices of AL structures. For triangular lattice materials, smaller N values show higher success rates, whereas larger N values are favored for honeycomb and kagome. This result is reasonable since the AL type is directly linked to the unit cell size, which is a linear function of bond lengths for each class of AL types. For triangular lattice, the lattice parameters $l _ { 1 }$ and $l _ { 2 }$ are the same as the bond length of the neighbor node, while for honeycomb and kagome lattices, the lattice parameters are $\sqrt { 3 }$ and 2 times of the bond length, respectively. In the case where many atoms are packed into the unit cell of a small cross-section of the AL, the cell needs to be “tall”, i.e., l<sub>3</sub> needs to be larger with respect to $l _ { 1 }$ and $l _ { 2 } .$ . Next, we survey which magnetic atoms are suitable as the vertices of ALs. Figure 2e presents the number of stable materials after the prescreening with respect to magnetic atom types, which we analyze from the set of 3000 generated materials for each lattice type and each magnetic atom. Despite variations, all magnetic atoms are shown to be able to form AL structures. Therefore, we choose to sample atom types for AL vertices with equal probabilities for large-scale materials generation and database construction. Methods section and Supplementary Information 2 describe in detail the sampling schemes for the initialization conditions.

Our exploration of materials with geometrical constraints does not end with the three primary types of ALs but can apply to other geometrical patterns. In contrast to the common types of triangular, honeycomb, and kagome lattices, magnetic systems known to fit in other ALs are extremely rare. Figure 3 showcases 3 3 1 supercells of the generated materials with seven other types of Archimedean lattices: Square, Elongated triangular, Snub square, Truncated square, Small rhombitrihexagonal, Snub hexagonal, and Truncated hexagonal. One type of AL lattice, Great rhombitrihexagonal, is not presented due to the challenge to generate stable materials. The unconstrained atoms within these materials often play a critical role in the overall stability of the structures. They tend to bridge gaps between structured lattice layers, either by sitting at the center of polygons on the same plane or contacting all vertices of the polygon structures, effectively stabilizing the AL layers. This bridging is not just a passive consequence of the material generation process but actively contributes to the mechanical and thermal stability of materials<sup>23</sup>. Interestingly, even when not explicitly constrained to form specific lattice structures, these unconstrained atoms frequently organize into recognizable Archimedean patterns. This trend could suggest an inherent preference or stability in the configurations of AL whose vertices are equivalent with respect to the local coordinates.

## Materials generation with Lieb-like lattice structures

The Lieb lattice is a variation of AL that consists of a square lattice with additional atoms located at the centers of each edge of the squares, as visualized in Fig. 4a. Each unit cell of the Lieb lattice contains three atoms. The geometry of the Lieb lattice can lead to magnetic frustration when interacting spins are placed at each lattice site, as we expect for AL structures. This can result in complex magnetic states, which are of significant interest for studying quantum magnetism. Beyond that, Lieb lattices are studied to possess characteristic electronic properties. One key feature of the Lieb lattice is the presence of a flat electronic band<sup>10</sup>. Contrary to localized atomic orbitals, the flat bands formed from the Lieb lattice originate from the destructive quantum interference effect which quenches the kinetic energy. This may lead to interesting physical phenomena such as enhanced electron correlation and high-temperature superconductivity<sup>24,25</sup>. Also, recent research has shown that the Lieb lattice can exhibit non-trivial topological properties when subjected to various perturbations<sup>26</sup>. However, the Lieb lattice has mainly been achieved in artificial systems like photonic crystals<sup>27,28</sup>, and atomic solids that can host Lieb lattice are extremely rare.

In this work, we also focus on the Lieb-like lattice where magnetic atoms sit on the Lieb lattice. Figures 4b,c show the generated materials with Lieb-lattice-based crystal structures and their calculated band structures. In these generated materials, magnetic atoms such as terbium (Tb) and dysprosium (Dy) are strategically positioned at the nodes of the Lieb lattice. Following structural relaxation through DFT calculations, the integrity of the Lieb lattice architecture is maintained, and the structures exhibit the anticipated flat-band characteristics close to the Fermi level. These outcomes demonstrate SCIGEN’s ability to generate new, stable materials with exotic geometric patterns, even when there are very few known materials that fit the desired geometric pattern.

## Database of the materials with Archimedean lattice

As detailed in Supplementary Information 7, we generate an AL materials database using SCIGEN. The database contains three components: the total 7.87 million materials generated by the SCIGEN model, the 790 thousand materials that survived four stages of stability pre-screening processes, and 24,743 out of 26,000 sub-sampled materials in which DFT calculations are successfully converged. By systematically extending our exploration to encompass a wider range of ALs, we can investigate new exotic magnetic orderings, discover porous structures beyond zeolites, and explore new electronic flatband structures, among other possibilities.

## Conclusions

In this work, we present SCIGEN, a new generative model aimed at discovering quantum material candidates that adhere to geometric constraints. Our method leverages an AL layer within the crystal structure to identify potential quantum materials. These materials have been validated through DFT to ensure that their relaxed structures are consistent with the machine-learning generations.

To further enhance the validity of SCIGEN, it is crucial to conduct experimental verification through the synthesis of these machine-generated materials. Computation-aided synthesizability check may involve additional analysis in binary, ternary, or other more complex phase diagrams. Setting aside experimental validation, SCIGEN paves an avenue for a few future directions. By focusing on atomic arrangements, we can explore additional geometry-related constraints, such as bonding types, coordination numbers, short-range orderings, and point-group and space group symmetries, during materials generation. Additionally, integrating other diffusion channels, like through the virtual node approach, allows us to incorporate more complex constraints such as defect constraints and magnetic interaction constraints, broadening the scope of the SCIGEN model. Moreover, conditioning the generation process with targeted functionalities, such as specific electrical and optoelectronic properties, or sustainability or environmental impact of materials, can lead to the direct creation of materials with tailored performance. Our SCIGEN model represents a general machine learning-based framework for discovering new quantum materials. It leverages information typically absent from crystal structure databases, offering deeper insights into the structure-property relationships of emerging quantum materials.

## Methods

## Initialization of the Archimedean Lattices

We describe the workflow to initialize the materials generation process related to the both AL and the entire structure of crystal for the diffusion model. This initialization process involves a few steps: the choice of AL, the atom types, and the total number of atoms per unit cell. Here we provide a summary of the initialization process in Fig. 2b, where more detailed scheme can be found in Supplementary Information 2.

First, we assign the required geometric domain condition to the crystals. In SCIGEN, we specify one of the AL structures, such as triangular, honeycomb, or kagome lattice, as geometric domain condition. Each type of AL requires the number of vertices per unit cell and the size of the unit cell. Supplementary Information 1 presents the geometric patterns and the preliminary profiles of all AL and Lieb lattices.

Second, we choose the constrained atom type ${ \mathcal { A } } ^ { c }$ placed on the vertices of the AL structure assigned above. To generate candidate materials which may host geometrically frustrated quantum magnetism, we specify 10 types of common magnetic atoms (Mn, Fe, Co, Ni, Ru, Nd, Gd, Tb, Dy, Yb) on the vertices. The atom types are chosen independently from the AL choice above.

Third, we sample the constrained magnetic bond lengths $d ^ { c }$ , aka the distances between the nearest-neighbor magnetic atoms forming the ALs. For each magnetic atom type ${ \mathcal { A } } ^ { c }$ , we generated the profile of the bond lengths by sampling the nearest-neighbor distances between the corresponding atoms in the MP-20 dataset<sup>29,30</sup> using CrystalNN<sup>31</sup>. To ensure the nearest-neighbor distances do not become significantly close, we cut the minimum lengths by the metallic radii<sup>32</sup> for each atom type. The bond length distribution for each magnetic atom type $\mathcal { A } ^ { c } , p _ { d ^ { c } } ( \mathcal { A } ^ { c } )$ , is presented in Supplementary Information 2.

Finally, we sample the total number of atoms per unit cell N. Each of the ALs has the distribution of the preferable N values with better stability. We generate $p _ { N }$ , the stable materials probability distribution of N. We can sample N from p<sub>N</sub> as the sampling profile of N for each AL type. The sampling profile of both $p _ { N }$ and $p _ { N } ( \mathcal { A } ^ { c } )$ , which is distribution of with each magnetic atom type ${ \mathcal { A } } ^ { c }$ , are displayed in Supplementary Information 2.

To impose Archimedean lattice as the constraints, we organize masks $\pmb { m } = ( \pmb { m } ^ { L } , \pmb { m } ^ { F } , \pmb { m } ^ { A } )$ , which give constraints to the lattice L, fractional coordinates $F ,$ and atom types A respectively. $m ^ { L }$ is equal to 1 for the two lattice basis vectors $\boldsymbol { l } _ { 1 }$ and $\mathbf { \delta } _ { l _ { 2 } }$ , defining the unit cell of AL layer plane. $m ^ { L }$ is equal to 0 for $\iota _ { 3 } ,$ as we let the diffusion model generate $\iota _ { 3 }$ without explicit constraints. We assign $m ^ { F }$ is equal to 1 for the i-th atoms $( i \in [ 1 , N ^ { c } ] )$ to guide them to be placed at the vertex positions of AL layers. The same rule applies for $\pmb { m } ^ { A }$ so that the atoms at AL vertices result in the magnetic atom types ${ \mathcal { A } } ^ { c }$

## Integration of constrained and unconstrained components to guide materials generation

We design SCIGEN as a generic framework applicable for any diffusion model as a base model. Without loss of generality, let the pre-trained base model represent a periodic structure as $\pmb { M } _ { 0 }$ , with $T$ diffusion steps, a sampling probability prior $P _ { T }$ , diffusion inference model $q ,$ which is normally chosen to map the materials distribution of the training dataset to $P _ { T }$ , and denoising generative model $p$ which needs to be trained. The diffusion inference model $q$ works by iteratively injecting noise to the input structure, $\pmb { M } _ { 0 }$ . The inference probability of most diffusion models is a Markov process, i.e., the probability of diffusing $\pmb { M } _ { 0 }$ for t steps to $\pmb { M } _ { t }$ can be written as

$$
P (\boldsymbol {M} _ {t} | \boldsymbol {M} _ {0}) = q _ {0, t} (\boldsymbol {M} _ {t} | \boldsymbol {M} _ {0}) = \prod_ {s = 1} ^ {t} q _ {s - 1, s} (\boldsymbol {M} _ {s} | \boldsymbol {M} _ {s - 1})\tag{1}
$$

with

$$
P (\boldsymbol {M} _ {T} | \boldsymbol {M} _ {0}) = q _ {0, T} (\boldsymbol {M} _ {T} | \boldsymbol {M} _ {0}) \approx P _ {T}.\tag{2}
$$

A well-trained diffusion model should have denoising generative model $p$ that can inverse the diffusion, i.e., for a denoising step from $\pmb { M } _ { t }$ to $\pmb { M } _ { t - 1 }$

$$
p _ {t, t - 1} \left(\boldsymbol {M} _ {t - 1} \mid \boldsymbol {M} _ {t}\right) \approx q _ {t, t - 1} \left(\boldsymbol {M} _ {t - 1} \mid \boldsymbol {M} _ {t}\right).\tag{3}
$$

Here, the subscripts of $p$ and $q$ indicate the initial and final time steps that the models are applied to, $\mathrm { e . g . , } q _ { t _ { 1 } , t _ { 2 } }$ is the diffusion inference from time step $t _ { 1 } \ t _ { 0 } t _ { 2 }$ . Note that, since $q$ is normally chosen to be a simple probabilistic function, we cannot easily find its inverse. Hence, the training for the denoising generative model is required.

Our approach to material design is summarized in Algorithm 1, where integration of geometrical constraints plays a pivotal role in ensuring that certain structural elements, like lattice configurations or specific atomic distributions, adhere closely to predefined parameters. This method effectively blends prescribed structural characteristics with the creative latitude allowed in other aspects of the material’s architecture. Previously, a generative model with unmasked areas as constraints has been employed in image generation for image inpainting, such as RePaint method<sup>33</sup>. However, the geometrical pattern constraint for crystal generation is still challenging and differs in a few ways. The generation of crystal generative model with geometrical constraint involves several key steps:

1. Adding noise to the constraint structures: Initially, we introduce noise to a structure which is randomly selected from structures that satisfy the target constraints (This constrained structure can be unstable, or unrealistic as long as it contains the target constraints.) with the diffusion inference model, q, to get diffused constrained structures for each time step $t \in [ 1 , T ]$ . This operation is aimed at creating a predefined pathway for denoising the constrained structures. The unconstrained components of the crystals are guided by this known denoising pathway, which results in the presence of constrained components in the final outputs.

2. Denoising the unconstrained structures with a base diffusion model: Concurrently, the parts of the structure that are unconstrained from these specific constraints undergo a normal denoising process with $p .$ This process, facilitated by the base model, iteratively refines these regions by methodically reducing the introduced noise, thereby nudging them toward physically realistic configurations.

3. Integration of the constrained and unconstrained structures: For each denoising step, after processing both parts independently, they are carefully recombined. This combination is critical as it ensures the integrity of the predefined constraints is maintained while integrating seamlessly with the freely generated segments. This method preserves essential structural features and fosters innovation in material design.

Algorithm 1 presents the SCIGEN sampling procedure designed to generate material structures with structural constraints. The algorithm utilizes a diffusion model to iteratively refine structures, ensuring the generated structures contain specific geometry as constraints. The procedure begins with the initialization of constrained structures, indicated with superscript $c , { \pmb { M } } _ { 0 } ^ { c } ,$ along with the corresponding masks $^ { m , }$ which indicate the constrained components in ${ \pmb M } _ { 0 } ^ { c }$ with binary masking, i.e., assigns value of 1 to constrained, and 0 to the unconstrained components. The final-time-step unconstrained structure, indicated with superscript u, ${ \pmb M } _ { T } ^ { u }$ , and constrained structure ${ \pmb M } _ { T } ^ { c }$ are sampled from the probability prior $P _ { T }$ of the base model. Through masking, we obtain the final-time-step structure ${ \pmb M } _ { T }$ that contains the constrained components from ${ \pmb M } _ { T } ^ { c }$ , and the remaining parts from ${ \pmb M } _ { T } ^ { u }$ formulated as $\pmb { M } _ { T } \gets \pmb { m } \odot \pmb { M } _ { T } ^ { c } + \left( 1 - \pmb { m } \right) \odot \pmb { M } _ { T } ^ { u }$ where $\odot$ represents a component-wise multiplication. Basically, the components of ${ \pmb M } _ { T }$ that got masked (values in m equal to 1) come from ${ \pmb M } _ { T } ^ { c }$ while the remaining components (values in m equal to 0) come from ${ \pmb M } _ { T } ^ { u }$

The iterative process begins from the final time step T and proceeds backward to 0. For each time step t, the structure $\pmb { M } _ { t }$ undergoes the denoising process giving the distribution of the unconstrained structure at time step $t - 1 , \pmb { M } _ { t - 1 } ^ { u } , \mathrm { a s } p _ { t , t - 1 } ( \pmb { M } _ { t - 1 } ^ { u } | \pmb { M } _ { t } )$ Concurrently, the diffusion process gives the distribution of the constrained structure $\pmb { M } _ { t - 1 } ^ { c }$ as $q _ { 0 , t - 1 } ( \pmb { M } _ { t - 1 } ^ { c } | \pmb { M } _ { 0 } ^ { c } )$ . Then, the unconstrained structure $\pmb { M } _ { t - 1 } ^ { u }$ , and constrained structure $\pmb { M } _ { t - 1 } ^ { c }$ are sampled from their corresponding probability distributions. The structure $\pmb { M } _ { t }$ is updated by combining the sampled constrained and unconstrained parts using the mask m similar to th final-time-step case. The process continues iteratively until the initial time step is reached, at which point the refined structure ${ \pmb M } _ { 0 }$ is returned. This ensures that the generated material structures respect the given constraints and exhibit realistic and viable configurations. Supplementary Information 3 provides the schematic explanation of the denoising process, as well as the integration of constrained and unconstrained components of material structures.

This approach effectively integrates structural constraints into the diffusion model, enabling the generation of novel material structures that align with the AL structures as the predefined requirements. Using masks to combine constrained and unconstrained parts ensures that the constraints are maintained throughout the iterative refinement process, resulting in high-quality material structures suitable for practical applications.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 1 Structural Constraint Integration in Material Generation Procedure
1: Input: constrained structure $M_0^c$, constraint mask $m$, diffusion inference model $q$, denoising generative model $p$, number of steps $T$, probability prior $P_T$
2: Sample $M_T^u \sim P_T$, $M_T^c \sim P_T$
3: $M_T \leftarrow m \odot M_T^c + (1 - m) \odot M_T^u$
4: for $t = T, \ldots, 1$ do
5:    Sample $M_{t-1}^c \sim q_{0,t-1}(M_{t-1}^c | M_0^c)$
6:    Sample $M_{t-1}^u \sim p_{t,t-1}(M_{t-1}^u | M_t)$
7:    $M_{t-1} \leftarrow m \odot M_{t-1}^c + (1 - m) \odot M_{t-1}^u$
8: return $M_0$.
</div>

To demonstrate the algorithm for the generation of AL materials, we chose $\mathrm { D i f f C S P ^ { 1 6 } }$ as the base model of SCIGEN before applying geometric constraint. In DiffCSP, the structure representation got divided into three components $M = \left( L , F , A \right)$ : the lattice matrix containing three basis vectors $\pmb { L } = [ l _ { 1 } , l _ { 2 } , l _ { 3 } ] \bar { \in } \mathbb { R } ^ { 3 \times 3 }$ , the fractional coordinates $\pmb { F } = [ \pmb { f } _ { 1 } , \pmb { f } _ { 2 } , \dots , \pmb { f } _ { N } ] \in [ 0 , 1 ) ^ { 3 \times N }$ and one-hot representations of atom types $\pmb { A } = [ \pmb { a } _ { 1 } , \pmb { a } _ { 2 } , \dots , \pmb { a } _ { N } ] \in [ 0 , 1 ] ^ { h \times N }$ . Using these components, the infinite periodic crystal can be described as

$$
\left\{\left(\boldsymbol {a} _ {i}, \boldsymbol {x} _ {i}\right) \mid \boldsymbol {x} _ {i} = \boldsymbol {L} \cdot \left(\boldsymbol {f} _ {i} + \boldsymbol {k}\right), \forall \boldsymbol {k} \in \mathbb {Z} ^ {3 \times 1}, \forall i \in [ 1.. N ] \right\}\tag{4}
$$

which tell all atomic types ${ \pmb a } ,$ and Cartesian coordinates x of every atoms in the structure. DiffCSP uses normalized Gaussian diffusion in its diffusion inference model q which have standard normal distribution as probability prior, i.e., $P _ { T } = \mathcal { N } ( 0 , I )$ Furthermore, the diffusion is applied independently between components, making it possible to split the model as $q =$ $( q ^ { L } , q ^ { F } , q ^ { A } )$ where the superscripts indicate the components that the diffusion acts on. We can write the split diffusion inference model of DiffCSP as

$$
q _ {t, t + 1} \left(\boldsymbol {M} _ {t + 1} \mid \boldsymbol {M} _ {t}\right) = q _ {t, t + 1} ^ {\boldsymbol {L}} \left(\boldsymbol {L} _ {t + 1} \mid \boldsymbol {L} _ {t}\right) \cdot q _ {t, t + 1} ^ {\boldsymbol {F}} \left(\boldsymbol {F} _ {t + 1} \mid \boldsymbol {F} _ {t}\right) \cdot q _ {t, t + 1} ^ {\boldsymbol {A}} \left(\boldsymbol {A} _ {t + 1} \mid \boldsymbol {A} _ {t}\right).\tag{5}
$$

Since the denoising generative process of DiffCSP utilizes Predictor-Corrector sampling<sup>34</sup> mechanism on the fractional coordinate components only, the model need to be split into $p = ( p ^ { L } , p ^ { F , p } , p ^ { F , c } , p ^ { \pmb { A } } )$ where the boldface superscripts indicates the components that the diffusion gives while $p$ and c superscripts indicate predictor and corrector sub-models, respectively. We can write the split denoising generative model of DiffCSP as

$$
p _ {t, t - 1} (\boldsymbol {M} _ {t - 1} | \boldsymbol {M} _ {t}) = p _ {t, t - 1} ^ {\boldsymbol {L}} (\boldsymbol {L} _ {t - 1} | \boldsymbol {M} _ {t}) \cdot p _ {t, t - 1} ^ {\boldsymbol {F}, p} (\boldsymbol {F} _ {t - \frac {1}{2}} | \boldsymbol {M} _ {t}) \cdot p _ {t, t - 1} ^ {\boldsymbol {F}, c} (\boldsymbol {F} _ {t - 1} | \boldsymbol {L} _ {t - 1}, \boldsymbol {F} _ {t - \frac {1}{2}}, \boldsymbol {A} _ {t - 1}) \cdot p _ {t, t - 1} ^ {\boldsymbol {A}} (\boldsymbol {A} _ {t - 1} | \boldsymbol {M} _ {t}).\tag{6}
$$

Basically, the lattice, and atomic type components got denoised by their respective model to get $\pmb { L } _ { t - 1 }$ , and $\mathbf { A } _ { t - 1 }$ , respectively. For the fractional coordinate components, the predictor denoises them to the half-time-step point $\pmb { F } _ { t - \frac { 1 } { 7 } }$ , and the corrector uses $\pmb { F } _ { t - \frac { 1 } { 7 } } , \pmb { L } _ { t - 1 }$ , and $\mathbf { A } _ { t - 1 }$ to predict $\pmb { F } _ { t - 1 }$ . Because of this additional prediction of $\pmb { F } _ { t - \frac { 1 } { 7 } }$ , algorithm 1 need to be slightly modified to accommodate the constraints that are also imposed on the $\pmb { F } _ { t - \frac { 1 } { 2 } }$ as shown in algorithm 2.

## Pre-screening procedure to retrieve stable materials structures

Following the generation of materials constrained by AL structures, it becomes essential to evaluate their stability. Due to the high volume of generated candidates—often reaching into the millions—a rapid yet reliable method is necessary to asses stability. Here, we describe our four-staged pre-screening of materials based on a series of stability criteria.

<div class="mineru-algorithm" style="white-space: pre-wrap; font-family:monospace;">
Algorithm 2 Structural Constraint Integration in Material Generation with DiffCSP
1: Input: constrained structure $M_0^c = (L_0^c, F_0^c, A_0^c)$, constraint mask $m = (m^L, m^F, m^A)$, diffusion inference model $q = (q^L, q^F, q^A)$, denoising generative model $p = (p^L, p^{F,p}, p^{F,c}, p^A)$, number of steps $T$
2: Sample $M_T^u = (L_T^u, F_T^u, A_T^u) \sim \mathcal{N}(0, I)$, $M_T^c = (L_T^c, F_T^c, A_T^c) \sim \mathcal{N}(0, I)$
3: $M_T = (L_T, F_T, A_T) \leftarrow m \odot M_T^c + (1 - m) \odot M_T^u$
4: for $t = T, \ldots, 1$ do
5:    Sample $M_{t-1}^c = (L_{t-1}^c, F_{t-1}^c, A_{t-1}^c) \sim q_{0,t-1}(M_{t-1}^c | M_0^c)$
6:    Sample $L_{t-1}^u \sim p_{t,t-1}^L(L_{t-1}^u | M_t)$, $A_{t-1}^u \sim p_{t,t-1}^A(A_{t-1}^u | M_t)$
7:    $L_{t-1} \leftarrow m^L \odot L_{t-1}^c + (1 - m^L) \odot L_{t-1}^u$
8:    $A_{t-1} \leftarrow m^A \odot A_{t-1}^c + (1 - m^A) \odot A_{t-1}^u$
9:    Sample $F_{t-\frac{1}{2}}^c \sim q_{0,t-1}^F(F_{t-1}^c | F_0^c)$
10:    Sample $F_{t-\frac{1}{2}}^u \sim p_{t,t-1}^{F,p}(F_{t-\frac{1}{2}}^u | M_t)$
11:    $F_{t-\frac{1}{2}} \leftarrow m^F \odot F_{t-\frac{1}{2}}^c + (1 - m^F) \odot F_{t-\frac{1}{2}}^u$
12:    Sample $F_{t-1}^u \sim p_{t,t-1}^{F,c}(F_{t-1}^u | L_{t-1}, F_{t-\frac{1}{2}}, A_{t-1})$
13:    $F_{t-1} \leftarrow m^F \odot F_{t-1}^c + (1 - m^F) \odot F_{t-1}^u$
14: return $M_0 = (L_0, F_0, A_0)$.
</div>

## Charge Neutrality

Materials must be electrically neutral to ensure stability and real-world applicability. We employed the SMACT approach<sup>35</sup> to evaluate the charge neutrality of generated materials. This process, inspired by methodologies described in the CDVAE approach<sup>14</sup>, ensures that only chemically feasible materials are considered in subsequent steps.

## Density and Space Occupancy Ratio

Some generated materials feature densely packed atomic configurations, which are unrealistic in actual crystalline phases. To address this, we compare these materials against a reference dataset (MP-20) to identify and eliminate those with excessively high atom densities. The space occupancy ratio $R _ { o c c }$ is calculated as

$$
R _ {o c c} = \frac {\sum_ {i = 1} ^ {N} \frac {4 \pi r _ {i} ^ {3}}{3}}{V _ {c e l l}}\tag{7}
$$

where $r _ { i }$ is the radius of the i-th atom and $V _ { c e l l }$ is the volume of the unit cell. Materials in MP-20 observed a similar distribution of $R _ { o c c }$ that is independent of $N ,$ as we can find in Supplementary Information 6. We discard materials with an $R _ { o c c }$ value exceeding 1.7, a threshold based on the distribution of $R _ { o c c }$ in the MP-20 dataset.

## Graph Neural Network Classifiers for Stability Evaluation

To rapidly assess the stability of the remaining material candidates, we utilize graph neural networks (GNNs) based on the E3NN<sup>36,37</sup> framework, designed for their efficiency in handling crystallographic data. We develop two models:

• GNN for Stability classification $\Psi _ { 1 } { : }$ : This model predicts whether a material’s energy above the convex hull $( E _ { \mathrm { { h u l l } } } )$ is below a threshold of 0.1 eV, which is indicative of thermodynamic stability. The model is trained using data from the Matbench-discovery<sup>38</sup>.

• GNN for Stability classification $\Psi _ { 2 } { \colon }$ Recognizing the potential for our model to generate materials that diverge from known stable structures, this classifier distinguishes between pristine and diffused structures. Training data includes original structures from the MP-20 dataset and the ones with added Gaussian noise on unit cell matrix L and fractional coordinates F, simulating potential inaccuracies in atomic positions during generation. As the training dataset of $\Psi _ { 2 }$ , we diffuse L and F as $\pmb { L } ^ { \prime } = \pmb { L } + ( l _ { 1 } , l _ { 2 } , l _ { 3 } ) ^ { T } \cdot \mathcal { N } ( 0 , \pmb { \sigma } _ { d } ^ { 2 } I )$ and $\bar { \pmb { F } ^ { \prime } } = w ( \pmb { F } + \mathcal { N } ( \bar { 0 _ { , } } \sigma _ { d } ^ { 2 } I ) )$ ), respectively. Here, $\sigma _ { d }$ regulates the level of diffusion, and $w ( \cdot )$ is a wrapping function that adjust fractional coordinates to fit within [0,1). We decide that 1% diffusion materials $( \sigma _ { d } = 0 . 0 1 )$ are stable, but 5% diffusion materials $( \sigma _ { d } = 0 . 0 5 )$ are unstable. This model helps ensure that even stable materials are not overly distorted or unrealistic.

The two GNN-based classifiers are in simple architecture, but presented high accuracy. We present the confusion matrices of the two models in Supplementary Information 6. The prediction accuracy for the test dataset is 0.83 and 0.99, respectively.

The four-staged pre-screening filters could provide us with an extremely efficient screening tool to evaluate the stability of the generated materials. We argue this stability evaluation is valid, as we observe the materials gain stability as it goes through the denoising process from the noisy structures $( M _ { T } )$ to the pristine ones $( M _ { 0 } )$ . Moreover, more than 50% of pre-screened materials survive DFT relaxation, indicating the efficacy of the pre-screening process. The detail of the stability evaluation is shown in Supplementary Information 6.

## DFT for stability evaluation and structural relaxation

The candidate models are further evaluated with DFT for potential structural stability. Due to the high cost of DFT calculations, it is necessary to balance the accuracy and throughput. In the first stage of DFT screening, we choose to use a relatively coarse treatment of the electronic structure to evaluate as many candidates as possible (up to 26,000). Planewave DFT calculations are performed using the Vienna Ab initio Simulation Package $( \mathrm { V A S P } ) ^ { 3 9 }$ . The calculation used Projector Augmented Wave (PAW) method<sup>40,41</sup> to describe the effects of core electrons and Perdew-Burke-Ernzerhof $( \mathrm { P B E } ) ^ { 4 2 }$ implementation of the Generalized Gradient Approximation (GGA) for the exchange-correlation functional. The energy cutoff is 1.2 max(ENMAX) for the plane-wave basis of the valence electrons. The electronic structure is calculated on Γ-centered mesh for the unit cell (the grid length density is 5 k-points per $\mathrm { n m } ^ { - 1 } )$ . The total energy tolerance for electronic energy minimization is $1 0 ^ { - 6 } \mathrm { e V } ,$ and the energy criterion for structure optimization is $1 0 ^ { - 5 } \mathrm { e V . }$ The maximum number of steps is 60 for electronic self-consistent calculation and 150 for structural optimization. During the structural relaxation, the symmetry of the crystal is maintained while the cell shape/size and all atomic coordinates are allowed to relax. Non-spin-polarized calculation is employed for this initial screening. A small fraction of models failed the electronic structure calculation, which are terminated and the corresponding candidates are considered unstable. For the candidates with completed VASP calculation (either because the energy criterion is reached or the maximum number of relaxation steps is reached), the following quantities are extracted/calculated as indicators of potential stability: (1) maximum interatomic force after relaxation, (2) initial and final total energy, (3) average changes in lattice constants, (4) average changes in atomic coordinates. These quantities are then analyzed and compared to identify potentially stable candidates worth further and more rigorous evaluations.

## Band structure calculation for Lieb-like lattice materials

The DFT band structure calculations for Lieb-like lattice structures are performed using VASP. PAW method and PBE exchangecorrelation functional are used for all DFT calculations. The initial electronic structure calculations are performed on a K-point mesh centered at Gamma point with resolved value $k _ { m e s h } = 0 . 0 3 \cdot 2 \pi / \mathring { \mathrm { A } }$ for each structure. The band structure is subsequently calculated on a high symmetry path generated by the VASPKIT code<sup>43</sup>.

## Data visualization

We use $\mathrm { V E S T A } ^ { 4 4 }$ to visualize the materials structures presented in the main article. For Supplementary Information, we utilize $\mathrm { O V I T O ^ { 4 5 } }$ to visualize the materials structures.

## Data Availability Statement

We compile a comprehensive database of AL materials generated by SCIGEN. The dataset provides the folders of the entire generated materials (7.87 million), the survived materials after the four-staged pre-screening process (790 thousand materials), and DFT-relaxed structures (24,743). The folder with DFT calculation contains materials structures before and after relaxation. The Supplementary dataset is available in Figshare repository<sup>46</sup>.

## Code Availability Statement

The source code is available at (https://github.com/RyotaroOKabe/SCIGEN).

## Acknowledgements

RO and ML thank C Batista, A Christianson, F Frenkel, A May, R Moore, B Ortiz, and F Ronning for the helpful discussion. RO acknowledges the support from the U.S. Department of Energy (DOE), Office of Science (SC), Basic Energy Sciences (BES), Award No. DE-SC0021940 and Heiwa Nakajima Foundation. AC acknowledges support from National Science Foundation (NSF) Designing Materials to Revolutionize and Engineer our Future (DMREF) Program with Award No. DMR-2118448. BH and YC are partially supported by the Artificial Intelligence Initiative as part of the Laboratory Directed Research and Development (LDRD) program of Oak Ridge National Laboratory (ORNL), managed by UT-Battelle, LLC, for the US Department of Energy under Contract DE-AC05-00OR22725. Computing resources for a portion of the work were made available through the VirtuES project, funded by the LDRD Program and Compute and Data Environment for Science (CADES) at ORNL. Another portion of simulation results were obtained using the Frontera computing system at the Texas Advanced

Computing Center. ML acknowledges the support from NSF ITE-2345084, the Class of 1947 Career Development Chair, and the support from R. Wachnik.

## References

1. Fu, L. Topological Crystalline Insulators. Phys. Rev. Lett. 106, 106802. https://link.aps.org/doi/10.1103 PhysRevLett.106.106802 (10 Mar. 2011).

2. Rashba-like physics in condensed matter - Nature Reviews Physics — nature.com https://www.nature.com/ articles/s42254-022-00490-y. [Accessed 11-06-2024].

3. Martin, L. & Rappe, A. Thin-film ferroelectric materials and their applications. Nature Reviews Materials 2, 16087. https://www.nature.com/articles/natrevmats201687 (Nov. 2017).

4. Hung, N. T. et al. Symmetry breaking in 2D materials for optimizing second-harmonic generation. Journal ofPhysics D: Applied Physics 57, 333002. https://dx.doi.org/10.1088/1361-6463/ad4a80 (May 2024).

5. Armitage, N. P., Mele, E. J. & Vishwanath, A. Weyl and Dirac semimetals in three-dimensional solids. Rev. Mod. Phys. 90, 015001. https://link.aps.org/doi/10.1103/RevModPhys.90.015001 (1 Jan. 2018).

6. Hashimoto, M., Vishik, I. M., He, R.-H., Devereaux, T. P. & Shen, Z.-X. Energy gaps in high-transition-temperature cuprate superconductors. Nature Physics 10, 483–495. ISSN: 1745-2481. https://doi.org/10.1038/nphys3009 (July 2014).

7. Savary, L. & Balents, L. Quantum spin liquids: a review. Reports on Progress in Physics 80, 016502. https://dx. doi.org/10.1088/0034-4885/80/1/016502 (Nov. 2016).

8. Broholm, C. et al. Quantum spin liquids. Science 367, eaay0668 (2020).

9. Kang, M. et al. Topological flat bands in frustrated kagome lattice CoSn. Nature Communications 11, 4004. ISSN: 2041-1723. https://doi.org/10.1038/s41467-020-17465-1 (Aug. 2020).

10. Slot, M. R. et al. Experimental realization and characterization of an electronic Lieb lattice. Nature physics 13, 672–676 (2017).

11. Checkelsky, J. G., Bernevig, B. A., Coleman, P., Si, Q. & Paschen, S. Flat bands, strange metals and the Kondo effect. Nature Reviews Materials. ISSN: 2058-8437. https://doi.org/10.1038/s41578-023-00644-z (Feb. 2024).

12. Van Speybroeck, V. et al. Advances in theory and their application within the field of zeolite chemistry. Chem. Soc. Rev. 44, 7044–7111. http://dx.doi.org/10.1039/C5CS00029G (20 2015).

13. Chamorro, J. R., McQueen, T. M. & Tran, T. T. Chemistry of Quantum Spin Liquids. Chemical Reviews 121, 2898–2934. ISSN: 0009-2665. https://doi.org/10.1021/acs.chemrev.0c00641 (Mar. 2021).

14. Xie, T., Fu, X., Ganea, O.-E., Barzilay, R. & Jaakkola, T. Crystal diffusion variational autoencoder for periodic materia generation. arXiv preprint arXiv:2110.06197 (2021).

15. Yang, M. et al. Scalable diffusion for materials generation. arXiv preprint arXiv:2311.09235 (2023).

16. Jiao, R. et al. Crystal structure prediction by joint equivariant diffusion. Advances in Neural Information Processing Systems 36 (2024).

17. Merchant, A. et al. Scaling deep learning for materials discovery. Nature 624, 80–85 (2023).

18. Jiao, R., Huang, W., Liu, Y., Zhao, D. & Liu, Y. Space Group Constrained Crystal Generation. arXiv preprint arXiv:2402.03992 (2024).

19. Zeni, C. et al. Mattergen: a generative model for inorganic materials design. arXiv preprint arXiv:2312.03687 (2023).

20. Cao, Z., Luo, X., Lv, J. & Wang, L. Space Group Informed Transformer for Crystalline Materials Generation. arXiv preprint arXiv:2403.15734 (2024).

21. Martinez, J. Archimedean lattices. Algebra Universalis 3, 247–260 (1973).

22. Eddi, A., Decelle, A., Fort, E. & Couder, Y. Archimedean lattices in the bound states of wave interacting particles. Europhysics Letters 87, 56002 (2009).

23. Zimmermann, N. E. & Jain, A. Local structure order parameters and site fingerprints for quantification of coordination environment and crystal structure similarity. RSC advances 10, 6063–6081 (2020).

24. Yin, J.-X., Lian, B. & Hasan, M. Z. Topological kagome magnets and superconductors. Nature 612, 647–657 (2022).

25. Kang, M. et al. Topological flat bands in frustrated kagome lattice CoSn. Nature communications 11, 4004 (2020).

26. Tsai, W.-F., Fang, C., Yao, H. & Hu, J. Interaction-driven topological and nematic phases on the Lieb lattice. New Journal ofPhysics 17, 055016 (2015).

27. Mukherjee, S. et al. Observation of a localized flat-band state in a photonic Lieb lattice. Physical review letters 114, 245504 (2015).

28. Vicencio, R. A. et al. Observation of localized states in Lieb photonic lattices. Physical review letters 114, 245503 (2015).

29. Xie, T. & Grossman, J. C. Crystal graph convolutional neural networks for an accurate and interpretable prediction of material properties. Physical review letters 120, 145301 (2018).

30. Jain, A. et al. Commentary: The Materials Project: A materials genome approach to accelerating materials innovation. APL materials 1, 011002 (2013).

31. Pan, H. et al. Benchmarking coordination number prediction algorithms on inorganic crystal structures. Inorganic chemistry 60, 1590–1603 (2021).

32. Zachariasen, W. Metallic radii and electron configurations of the 5f- 6d metals. Journal of Inorganic and Nuclear Chemistry 35, 3487–3497 (1973)

33. Lugmayr, A. et al. Repaint: Inpainting using denoising diffusion probabilistic models in Proceedings ofthe IEEE/CVF conference on computer vision and pattern recognition (2022), 11461–11471.

34. Song, Y. et al. Score-based generative modeling through stochastic differential equations. arXiv preprint arXiv:2011.13456 (2020).

35. Davies, D. W. et al. Smact: Semiconducting materials by analogy and chemical theory. Journal of Open Source Software 4, 1361 (2019).

36. Geiger, M. & Smidt, T. e3nn: Euclidean neural networks. arXiv preprint arXiv:2207.09453 (2022).

37. Chen, Z. et al. Direct prediction of phonon density of states with Euclidean neural networks. Advanced Science 8, 2004214 (2021).

38. Riebesell, J. et al. Matbench Discovery–An evaluation framework for machine learning crystal stability prediction. arXiv preprint arXiv:2308.14920 (2023).

39. Kresse, G. & Furthmüller, J. Efficient iterative schemes for ab initio total-energy calculations using a plane-wave basis set. Physical review B 54, 11169 (1996).

40. Blöchl, P. E. Projector augmented-wave method. Physical review B 50, 17953 (1994).

41. Kresse, G. & Joubert, D. From ultrasoft pseudopotentials to the projector augmented-wave method. Physical review b 59, 1758 (1999).

42. Perdew, J. P., Burke, K. & Ernzerhof, M. Generalized gradient approximation made simple. Physical review letters 77, 3865 (1996).

43. Wang, V., Xu, N., Liu, J.-C., Tang, G. & Geng, W.-T. VASPKIT: A user-friendly interface facilitating high-throughput computing and analysis using VASP code. Computer Physics Communications 267, 108033 (2021).

44. Momma, K. & Izumi, F. VESTA 3 for three-dimensional visualization of crystal, volumetric and morphology data. Journal of applied crystallography 44, 1272–1276 (2011).

45. Stukowski, A. Visualization and analysis of atomistic simulation data with OVITO–the Open Visualization Tool. Modelling and simulation in materials science and engineering 18, 015012 (2009).

46. Okabe, R. Structural Constraint Integration in Generative Modelfor Discovery ofQuantum Material Candidates 2024. https://doi.org/10.6084/m9.figshare.c.7283062.v1.

![](images/26a1e638d8deab522664db4664fb2e9c200abca436bffb0a61b18ffb80a3ec19.jpg)  
Figure 1. Schematic overview of material generation with geometric patterns as constraints. a. Three primary classes of Archimedean lattices with hexagonal unit cells: triangular, honeycomb, and kagome. b. Guideline for structure initialization for diffusion model, with magnetic atoms at Archimedean lattice vertices. Required components include: (1) lattice types, (2) magnetic atom types, (3) nearest-neighbor distances, and (4) total number of atoms per unit cell. c. Methodology of crystal structure generation via diffusion denoising probabilistic model with geometrical pattern as constraints. The initialized structures are iteratively made noisy (σ), to prepare predefined pathway of the constrained structure $M _ { t } ^ { c } , t \in [ 1 , T ]$ . For each denoising step $t ,$ an unconstrained structure $\pmb { M } _ { t } ^ { u }$ is combined with constrained structure $\pmb { M } _ { t } ^ { c }$ to get an integrated structure $\pmb { M } _ { t } .$ $\pmb { M } _ { t }$ is passed to the denoising model $\Phi _ { \theta }$ and denoised to become the unconstrained structure $\pmb { M } _ { t - 1 } ^ { u }$ . By repeating this process, we obtain the final crystal structure $M _ { 0 } ,$ which is guided by the geometrical pattern constraints $\pmb { M } _ { 0 } ^ { c }$ but remains realistic with a fair chance to maintain stability

![](images/4c94db920e8fca5778a847da6d5655aa2b3984da80e61028e87058afc5d56cb5.jpg)

![](images/4045eaa4a3a61be23e95cd3ae9714b80dcbf1501db153662ce598240ed1808e2.jpg)

![](images/5404364c23f6466b311aef5e9b929428842016fb22a44791afb0d7bc946264d2.jpg)

d  
![](images/ad470619e804e3cb820520bb29444b699a17f59552289551cdc2d82304b5a099.jpg)

e  
![](images/281c02062ccefd73cbf419dfa828f661d73eca9c267ffa0dfc78c9492ffcb8a0.jpg)  
Figure 2. Generated materials with three primary types of archimedean lattices. Archimedean lattice patterns and generated material structures are displayed for a. Triangular, b. Honeycomb, and c. Kagome lattices. d. The sampling profile of the number of atoms per unit cell N, generated by measuring the survival ratio from a uniform sampling of N. e. The number of materials remaining after pre-screening is presented for the common magnetic atom types in each of the primary geometrica patterns.

![](images/b22c6c0e6e9b05f30a446d69f05b1a20fd437c321eb8f649b6764009264bfef7.jpg)  
Figure 3. Generated materials with other Archimedean lattice structures. Materials examples covering the rest of Archimedean lattices are presented, with a. Square b. Elongated triangular c. Snub square d. Truncated square e. Small rhombitrihexagonal f. Snub hexagonal g. Truncated hexagonal. In each subplot, the AL pattern and two examples of generated materials are displayed.

![](images/a64ec00d5d8b3250a2f73ad7f919811f08aff3a61e48c0440a55143b389a6266.jpg)

![](images/daf5457011a4b58906d095536ec397da9e368c43d05cc5229a6a20f726af275e.jpg)  
Figure 4. Generated materials of a Lieb-like lattice. a. The Lieb lattice pattern that we integrate into the generated structures. The supercell of the Lieb-like lattice materials and the flat band structures of b. $\mathrm { C e } _ { 3 } \mathrm { N a T b } _ { 4 }$ and c. $\mathrm { C e D y _ { 3 } N d Y b }$ . We plot the band structures by setting the Fermi level $E _ { F }$ to $0 \mathrm { e V } ,$ and the flat bands in both examples are slightly $( 0 . 1 - 0 . 2 \ : \mathrm { e V } )$ above the Fermi level.

# Structural Constraint Integration in Generative Model for Discovery of Quantum Material Candidates: Supplementary Information

Ryotaro Okabe<sup>1,2,</sup> <sup>\*</sup>, Mouyang Cheng<sup>1,3,4</sup>, Abhijatmedhi Chotrattanapituk<sup>1,5</sup>, Nguyen Tuan Hung<sup>1,6,7</sup>, Xiang Fu<sup>5</sup>, Bowen Han<sup>8</sup>, Yao Wang<sup>9</sup>, Weiwei Xie<sup>10</sup>, Robert J. Cava<sup>11</sup>, Tommi S. Jaakkola<sup>5</sup>, Yongqiang Cheng<sup>8,\*\*</sup>, and Mingda Li<sup>1,6,\*\*\*</sup>

<sup>1</sup>Quantum Measurement Group, Massachusetts Institute of Technology, Cambridge, MA, USA

<sup>2</sup>Department of Chemistry, Massachusetts Institute of Technology, Cambridge, MA, USA

<sup>3</sup>Department of Materials Science and Engineering, Massachusetts Institute of Technology, Cambridge, MA, USA <sup>4</sup>Center for Computational Science & Engineering, Massachusetts Institute of Technology, Cambridge, MA, USA <sup>5</sup>Department of Electrical Engineering and Computer Science, Massachusetts Institute of Technology, Cambridge, MA, USA

<sup>6</sup>Department of Nuclear Science and Engineering, Massachusetts Institute of Technology, Cambridge, MA, USA <sup>7</sup>Frontier Research Institute for Interdisciplinary Sciences, Tohoku University, Sendai 980-8578, Japan

<sup>8</sup>Chemical Spectroscopy Group, Spectroscopy Section, Neutron Scattering Division Oak Ridge National Laboratory, Oak Ridge, TN, USA

<sup>9</sup>Department of Chemistry, Emory University, Atlanta, Georgia, USA

<sup>10</sup>Department of Chemistry, Michigan State University, East Lansing, MI, USA

<sup>11</sup>Department of Chemistry, Princeton University, Princeton, NJ, USA

e-mail: rokabe@mit.edu

<sup>\*\*</sup>e-mail: chengy@ornl.gov

\*\*\* e-mail: mingda@mit.edu

## Contents

I Archimedean and Lieb lattices as geometrical pattern constraints 2  
II Initialization of the constraint of structures 5  
III The details of materials generation with geometrical constraint 13  
IV SCIGEN from a probability perspective 15  
V Training of the generative model 17  
VI Stability pre-screening procedures of generated materials 18  
VII Generated materials with Archimedean Lattice constraints 21

## I Archimedean and Lieb lattices as geometrical pattern constraints

Archimedean lattices $( \mathrm { A L s } ) ^ { 1 , 2 }$ , commonly referred to as Archimedean tilings, are distinctive for their planar, uniform tiling, where each vertex configuration is identical. Unlike regular tilings, which utilize only one type of regular polygon, Archimedean lattices incorporate multiple types of regular polygons but are arranged uniformly at each vertex. A key feature of ALs is their vertex-transitivity, which allows any vertex to be mapped to any other through a series of reflections, rotations, and translations, thus preserving the arrangement’s overall symmetry.

There are exactly 11 types of ${ \mathrm { A L s } } ,$ each uniquely defined by the types and sequences of polygons that meet at each vertex. Each AL can be described both as a descriptive name and the numerical name called by the list of the polygons surrounding one vertex. These include the Triangular $( 3 ^ { 6 } )$ , Honeycomb $( 6 ^ { 3 } )$ , and Kagome (3, 6, 3, 6) lattices, which are composed of triangles and hexagons in different configurations. The Square lattice $( 4 ^ { 4 } )$ consists solely of squares. The Elongated triangular $( 3 ^ { 3 } , 4 ^ { 2 } )$ and Snub square $( 3 ^ { 2 } , 4 , 3 , 4 )$ lattices mix triangles and squares in varied layouts. Other forms include the Truncated square $( 4 , 8 ^ { 2 } )$ Small rhombitrihexagonal $( 3 , 4 , 6 , 4 )$ , Snub hexagonal $( 3 ^ { 4 } , 6 )$ , Truncated hexagonal $( 3 , 1 2 ^ { 2 } )$ , and the Great rhombitrihexagonal $( 4 , 6 , 1 2 ) ,$ which involve combinations of squares, hexagons, and dodecagons, each offering complex geometric arrangements.

The Lieb lattice is a unique two-dimensional lattice structure characterized by its three sites per unit cell configured in a square shape. The vertices of this lattice are positioned at each corner and at the midpoint of each edge, forming a bipartite lattice. This specific arrangement allows the lattice to be divided into two interpenetrating sublattices, where each site on one only interacts with sites on the other sublattice. The configuration of the Lieb lattice is particularly significant in research areas focusing on optical, magnetic, and transport properties due to its potential for facilitating unusual localized states. These attributes make the Lieb lattice a valuable model in theoretical physics and the practical development of materials with tailored electronic properties.

Table S1 lists the characteristics of Archimedean and Lieb-like lattices. It covers the header that we used for giving file names to each output material, the property of the unit cell, the number of nodes forming AL per unit cell $N ^ { c }$ , and the fractional coordinates. Here, we write six lattice parameters as $l _ { 1 } , l _ { 2 } , l _ { 3 } , \alpha , \beta , \gamma .$ SCIGEN imposes constraints for the lattice parameters that reflect the AL structures $( l _ { 1 } , l _ { 2 } , \gamma )$ , while there are no constraints on the other lattice parameters $( l _ { 3 } , \alpha , \beta )$ . We also included the constants $k _ { l a t t } = l _ { 1 } / d ^ { c } \left( \mathrm { o r } l _ { 2 } / d ^ { c } \right)$ as the ratio of lattice vector length $( l _ { 1 } , l _ { 2 } )$ to the bond length between neighboring vertices $( d ^ { c } )$ , indicating the relative size of the AL unit cell. Figure S1 visualizes all types of AL and a Lieb-like lattice. The unit cell area is highlighted with blue areas, and the red vertices represent the required positions within the unit cell.

Table S1. Profile of Archimedean lattice and Lieb Lattice

<table><tr><td>Archimedean lattice</td><td>header</td><td>Unit cell</td><td> $N^c$ </td><td> $k_{latt}$ </td><td> $F_0^c$ </td></tr><tr><td>Triangular (36)</td><td>tri</td><td>Hexagonal ( $l_1 = l_2, \gamma = 2\pi/3$ )</td><td>1</td><td>1.0000</td><td>(0.0000, 0.0000, z)</td></tr><tr><td>Honeycomb (63)</td><td>hon</td><td>Hexagonal ( $l_1 = l_2, \gamma = 2\pi/3$ )</td><td>2</td><td>1.7321</td><td>(0.3333, 0.6667, z)(0.6667, 0.3333, z)</td></tr><tr><td>Kagome (3,6,3,6)</td><td>kag</td><td>Hexagonal ( $l_1 = l_2, \gamma = 2\pi/3$ )</td><td>3</td><td>2.0000</td><td>(0.0000, 0.0000, z)(0.5000, 0.0000, z)(0.0000, 0.5000, z)</td></tr><tr><td>Square (44)</td><td>sqr</td><td>Square ( $l_1 = l_2, \gamma = \pi/2$ )</td><td>1</td><td>1.0000</td><td>(0.0000, 0.0000, z)</td></tr><tr><td>Elongated triangular (33,42)</td><td>elt</td><td>Parallelogram ( $l_2 = 1.932l_1, \gamma = \pi/3$ )</td><td>2</td><td>1.0000,1.9319</td><td>(0.0000, 0.0000, z)(0.2679, 0.4641, z)</td></tr><tr><td>Snub square (32,4,3,4)</td><td>sns</td><td>Square ( $l_1 = l_2, \gamma = \pi/2$ )</td><td>4</td><td>1.9319</td><td>(0.3170, 0.1830, z)(0.1830, 0.6830, z)(0.6830, 0.8170, z)(0.8170, 0.3170, z)</td></tr><tr><td>Truncated square (4,82)</td><td>tsq</td><td>Square ( $l_1 = l_2, \gamma = \pi/2$ )</td><td>4</td><td>2.4142</td><td>(0.2929, 0.0000, z)(0.7071, 0.0000, z)(0.0000, 0.2929, z)(0.0000, 0.7071, z)</td></tr><tr><td>Small rhombitrihexagonal (3,4,6,4)</td><td>srh</td><td>Hexagonal ( $l_1 = l_2, \gamma = 2\pi/3$ )</td><td>6</td><td>2.7321</td><td>(0.4226, 0.2113, z)(0.7887, 0.2113, z)(0.7887, 0.5774, z)(0.2113, 0.4226, z)(0.2113, 0.7887, z)(0.5774, 0.7887, z)</td></tr><tr><td>Snub hexagonal (34,6)</td><td>snh</td><td>Hexagonal ( $l_1 = l_2, \gamma = 2\pi/3$ )</td><td>6</td><td>2.6458</td><td>(0.4286, 0.1429, z)(0.8571, 0.2857, z)(0.2857, 0.4286, z)(0.7143, 0.5714, z)(0.1429, 0.7143, z)(0.5714, 0.8571, z)</td></tr><tr><td>Truncated hexagonal (3,122)</td><td>trh</td><td>Hexagonal ( $l_1 = l_2, \gamma = 2\pi/3$ )</td><td>6</td><td>3.7321</td><td>(0.5774, 0.1547, z)(0.8453, 0.4226, z)(0.5774, 0.4226, z)(0.1547, 0.5774, z)(0.4226, 0.8453, z)(0.4226, 0.5774, z)</td></tr><tr><td>Great rhombitrihexagonal (4,6,12)</td><td>grt</td><td>Hexagonal ( $l_1 = l_2, \gamma = 2\pi/3$ )</td><td>12</td><td>4.7321</td><td>(0.8780, 0.3333, z)(0.8780, 0.5447, z)(0.6667, 0.5447, z)(0.4553, 0.3333, z)(0.4553, 0.1220, z)(0.6667, 0.1220, z)(0.3333, 0.8780, z)(0.5447, 0.8780, z)(0.5447, 0.6667, z)(0.3333, 0.4553, z)(0.1220, 0.4553, z)(0.1220, 0.6667, z)</td></tr><tr><td>Lieb</td><td>lieb</td><td>Square ( $l_1 = l_2, \gamma = \pi/2$ )</td><td>3</td><td>2.0000</td><td>(0.0000, 0.0000, z)(0.5000, 0.0000, z)(0.0000, 0.5000, z)</td></tr></table>

h  
g  
![](images/f02576bb733493164a89577ce0c24b7882316abf1dd9dd5a81e50f8e7759f152.jpg)

b  
![](images/de1bb5e891678266759bd099ecab041f19a5e223322322dcaa35cb4b454a16a4.jpg)

c  
![](images/9ca977f8aa95f5e186adedba74c5f62e5eabc33f297b5b0daa3c4a68e5678a70.jpg)

d  
![](images/f47587c3080224ac1364c15a8e8574b55b789cea55979e24eb52e0f35873c619.jpg)

e  
![](images/4c79b45d68f04339c52257343e20028ebfcea5417968128b731801386419c390.jpg)

f  
![](images/955ffe7be2b474d8f63fa2870339656daa7d896996e6c2a71c179993e3652cba.jpg)

![](images/8e8120f43c54b9027c6f12e71fa7e9de08ae79232f899b6feb23afa7dbb3db57.jpg)

![](images/78e079eef8c698936d0eec9cc8a78285506ecdd9fd38d27b36c48536efaf920e.jpg)

i  
![](images/6f78585b499fc6afd2d108ba996159721d036920ce54da5b3dd5e36e14b0db49.jpg)

![](images/b248135eebc996b5e461fbc7b4d6a481ec1b0bc063c91edf77fe388afad26c2b.jpg)

l  
![](images/d47494f147be36543cdbdc2caea881c51f4939292d3632d2c024f374b0500ef0.jpg)

![](images/0cb1bed99d933be64235fea8a2c746337d1f50183714bb5d41e47be961c4ba0c.jpg)  
Figure S1. The geometric patterns of Archimedean and Lieb lattices. The geometric pattern is drawn with white lines. The unit cells (blue shaded area) contain nodes (orange dots) for each lattice type. a. Triangular b. Honeycomb c. Kagome d. Square e. Elongated triangular f. Snub square g. Truncated square h. Small rhombitrihexagonal i. Snub hexagonal j. Truncated hexagonal k. Great rhombitrihexagonal l. Lieb lattice.

## II Initialization of the constraint of structures

We seek to give constraints to the diffusion model so that the output materials have Archimedean lattice (AL) structures formed with magnetic atoms. Here we present the detailed method of initializing the AL layers, which supplements Fig. 1b of the main article. To begin with, we can arbitrarily choose the AL type we want to impose. In our approach to discovering new materials with unique magnetic characteristics, we aim to place magnetic atoms at the vertices of the AL structures. Specifically, we select ten candidate atoms for these vertices: Mn, Fe, Co, Ni, Ru, Nd, Gd, Tb, Dy, and Yb. Once the vertex atom types ${ \mathcal { A } } ^ { c }$ are sampled, their known magnetic properties and electronic configuration affect the coordination environment, which guides the generative process to form stable lattice structures. Next, we consider the bond lengths $d ^ { c }$ of vertices within the lattice, which highly depend on the atom type ${ \mathcal { A } } ^ { c }$ of the AL vertices. Using CrystalNN<sup>3</sup>, we identify the bonds of nearest neighbors and then employ kernel density estimation (KDE) to fit the sampled bond lengths, taking into account the metallic $\mathrm { r a d i i } ^ { 4 }$ of the atoms as the minimum thresholds. Figure S2 illustrates the sampled distribution $p _ { d ^ { c } } ( \mathcal { A } ^ { c } )$ of nearest-neighbor distances $d ^ { c }$ for each magnetic atom type ${ \mathcal { A } } ^ { c }$ , providing a comprehensive overview of the expected bond lengths. The number of atoms per unit cell, denoted as $N ,$ is another crucial parameter. We generate a profile of N by sampling from a normal distribution. For each AL and magnetic atom type, we sampled 3000 materials from a uniform distribution with N ranging from $N ^ { c } + 1$ to $N _ { \mathrm { m a x } }$ . Here, $N ^ { c }$ is the number of vertices forming the unit cell of AL lattices. $N _ { \mathrm { m a x } }$ is the maximum number of atoms per unit cell, and we set it to 20 for profiling the N distribution.

To ensure the generated materials were stable, we apply pre-screening filters to evaluate the reasonableness of the chosen parameters. These filters measure the survival ratios based on charge neutrality, space occupation ratio, and GNNbased classification models. Detailed explanations of the pre-screening procedures are provided in the Methods section and Supplementary Information 5. Figures S3-S6 present $p _ { N } ( \mathcal { A } ^ { c } )$ , the probability distribution of N presenting stable materials with magnetic atom ${ \mathcal { A } } ^ { c }$ as AL vertices. Note that $p _ { N } ( \mathcal { A } ^ { c } )$ is normalized, so that $\begin{array} { r } { \sum _ { N } p _ { N } ( \mathcal { A } ^ { c } ) = 1 } \end{array}$ . By averaging the histogram $p _ { N } ( \mathcal { A } ^ { c } )$ ) over all ${ \mathcal { A } } ^ { c }$ cases, we build a probability distribution of N as $p _ { N } = \mathrm { m e a n } _ { \mathcal { A } ^ { c } } ( p _ { N } ( \mathcal { A } ^ { c } ) )$ . We can sample N from probability distribution $p _ { N }$ , which equally takes all of magnetic atom types ${ \mathcal { A } } ^ { c }$ into account. Figure S7 shows $p _ { N }$ as the sampling profile of N for initialization of the generation process. Furthermore, Figure S8 presents the survival ratio of materials for each magnetic atom type as vertices. By rigorously specifying the AL types and sampling the vertex atom types from a uniform distribution, we generate structures with magnetic atoms forming AL structures.

![](images/a1239e05b445337e363fd4bf372fb3cfea9d9a5856ab5c15efbc6a02e87fe737.jpg)

![](images/85f1ed04c9d0a86744efda514bdea3ff4f57617ada9c236502b1230cfb0e4130.jpg)

![](images/4ca6715743d36a05d77b1da20812b8a898266185f1cdae983526d5d614daf721.jpg)

![](images/b3cb18075f782923c5b1fd3efe466e10c6879fd4aa035a25c952aae9bb1c14ad.jpg)

![](images/89656cfbcf3a4999b54318e2e54aa8d0a1003270636f93549d4ee5c07b753523.jpg)

![](images/f710037120a1c405c87513900b85e0d25572e06ec4585fa3a08d45046a345023.jpg)

![](images/e35dc4aefb61b4d5b1c938928e017930a26a683b6eed8218d8c53431f40c3a20.jpg)

![](images/c4ba086381a3bcb70f35099b05a3d788d9ef766ee05908c67bad5eb2e4d02373.jpg)

i  
![](images/b4d31fd9abe008c989f4f0d6c961a85a84fe33bbf90ca7123cd13849ede4fb5e.jpg)

![](images/7873c3477ae31e896f5b3c94432e184595f92721721a82dff18de4883ead3818.jpg)  
Figure S2. The distribution of bond length $p _ { d ^ { c } } ( \mathcal { A } ^ { c } )$ sampled from MP-20 dataset. The same atom types located in nearest-neighbor positions are captured, and their distances are measured. The blue histogram (blue) and the red line indicate the sampled distribution and the KDE-fitted curve for a. Mn, b. Fe, c. Co, d. Ni, e. Ru, f. Nd, g. Gd, h. Tb, i. Dy, j. Yb.

![](images/21c33faeff1270120dd9e2559069cdd86fb63d3f7cecccae38c855af3cd11dbb.jpg)

b  
![](images/c3d53825fae6128d3d81cd23ff9d1b2c9dc6fb3e747e62a43994c249440e46e6.jpg)

c  
![](images/b61de160bdaeefe2815d7476c85ccea67f29e90c2b23f22a7e78f6d3ddcc47d6.jpg)  
Figure S3. The probability distribution $p _ { N } ( \mathcal { A } ^ { c } )$ for the number of atoms per unit cell N in case of ${ \mathcal { A } } ^ { c }$ as AL vertices. 3000 materials are generated for each type of lattice and each type of magnetic atoms. $N \in [ N ^ { c } + 1 , 2 0 ]$ values are sampled from the uniform distribution, and pre-screening filters are applied to evaluate stable materials. a. Triangular b. Honeycomb c. Kagome.

![](images/57447ec46b06fe3450eea3cb8d7618fe38caaa7410e87d34c65dbd2e7843af8e.jpg)  
Figure S4. The probability distribution $p _ { N } ( \mathcal { A } ^ { c } )$ for the number of atoms per unit cell N in case of ${ \mathcal { A } } ^ { c }$ as AL vertices. 3000 materials are generated for each type of lattice and each type of magnetic atoms. $N \in [ N ^ { c } + 1 , 2 0 ]$ values are sampled from the uniform distribution, and pre-screening filters are applied to evaluate stable materials. a. Square b. Elongated triangular c. Snub square.

a  
![](images/0ee769ff496ef97a5d896d265bf2acf1109276c0babe1199fbf5e78352812f94.jpg)

b  
![](images/bb7a2c4bed7d9b9372370bb6dd16d66fb4382a9a3bd458c723908f42e9a42423.jpg)

![](images/25f48a60a1ddfb9a85614c85154b8588f436e952b4d70083537a8c2a1b5e0818.jpg)

c  
![](images/19aa18786f1cd017ee26a52331c510030971ea30b9b68d6702228c82b8cf5ce4.jpg)  
Figure S5. The probability distribution $p _ { N } ( \mathcal { A } ^ { c } )$ for the number of atoms per unit cell N in case of ${ \mathcal { A } } ^ { c }$ as AL vertices. 3000 materials are generated for each type of lattice and each type of magnetic atoms. $N \in [ N ^ { c } + 1 , 2 0 ]$ values are sampled from the uniform distribution, and pre-screening filters are applied to evaluate stable materials. a. Truncated square b. Small rhombitrihexagonal c. Snub hexagonal.

a  
![](images/e8b17713be9f14d09ee0776eade72a0ad35622fc7f64029cbf4463b1b755ddc0.jpg)

b  
![](images/331cc49ae49cb7f83b0fbbb5afa840b19bc128eb5c22b07198a4403615df9972.jpg)

![](images/22d0970dcb47f26e870f25f625b6a15f88ad3feb0ed3dabac48734e5db00043a.jpg)

c  
Lieb  
![](images/e2228fb1af29062f76ef96bb3df73501fcc24c7fb832ec25cf0950ca768f3325.jpg)

![](images/adf6fa2cf31b733c5e4cadede35f1c57a206c2f9d89f57566715645ded960ab1.jpg)  
Figure S6. The probability distribution $p _ { N } ( \mathcal { A } ^ { c } )$ for the number of atoms per unit cell N in case of ${ \mathcal { A } } ^ { c }$ as AL vertices. 3000 materials are generated for each type of lattice and each type of magnetic atoms. $N \in [ N ^ { c } + 1 , 2 0 ]$ values are sampled from the uniform distribution, and pre-screening filters are applied to evaluate stable materials. a. Truncated hexagonal b. Great rhombitrihexagonal c. Lieb

![](images/26ae7c9aad066bc8839d24f3c3610c5030575e4597f814ea4b8c2e3c12558405.jpg)

![](images/0ab4609c5bbf162b8145b383459dafe61b23f5963233ac60ceb15d59521f699c.jpg)

![](images/ee339a964c8abc8b6a13cb439413b76cf80147c9c20d9f4e677c8404a1158771.jpg)

d  
![](images/e35051d0dbad3fe312145d99e573d17146f799b3c6f84902c9002a8d0245c42d.jpg)

![](images/f7e31a44a9050ae0411f2bdfb7f63549ad22564c5cff813720ff9d0b6cbc8705.jpg)

![](images/23ca8eb743b847e77efd926de8885e8b55ebe2441553406a8b090272d64367f6.jpg)

![](images/2ed77453a3001ab170e85bc0576504dea1d3787c99919b3f81d333861d234451.jpg)

![](images/f4f841ab1a458149ee1b13311e46269a3e64042e16ebb5bbcb5a96cfacfd2147.jpg)

![](images/96ee882c0a544a4054b2842de645b1cf1e483167dd618a71c7ed4c748ae37286.jpg)

![](images/e310df4c06a62481f0903ba3b1a9c492ad84774900392d92294675dac58ebdee.jpg)

![](images/071a9ee55d470a38dc8df967e5d77f6a397a8ba00ea2a21bc201686865668d4f.jpg)

![](images/0c134d97c2a63e8c61def569fe3176623c35782f11c38faef0ab7973d3ecf6ba.jpg)  
Figure S7. The probability distribution $p _ { N }$ of the number of atoms per unit cell N. The probability distributions $p _ { N } ( \mathcal { A } ^ { c } )$ are averaged over all magnetic atom types ${ \mathcal { A } } ^ { c }$ . a. Triangular b. Honeycomb c. Kagome d. Square e. Elongated triangular f. Snub square g. Truncated square h. Small rhombitrihexagonal i. Snub hexagonal j. Truncated hexagonal k. Great rhombitrihexagonal l. Lieb.

![](images/0ff9d1a0a0aed7d77082e303e570c57782322a34ce4d0794e808ade808d50205.jpg)

![](images/e13f6ed992fee417d8fd664db87309e40c9e8877305225a9b96ca89bbd1aae1d.jpg)

![](images/9607aed1b1b2eaf5130967f6eb6744913126a640be577a557900fd6d1a883103.jpg)

![](images/106baed0f1929847d44e193c2153bab542adaa3e9da8f68db5ee863e38abe897.jpg)

![](images/5a5547c371bf5eb5d84a3f5bd95041d70fd6d062a575faaef4af842d4012b884.jpg)

![](images/a1d238e1d93d8c7f0a1d0dd3f8cdd87a72c2be74cef171f78fd6de91ebabc2d6.jpg)

![](images/c4a605d972efeb33c2d6984a86a12b7c2e417be59593760a42e8660b7413f5bb.jpg)

![](images/9a42fb022cf85382e3101e0b2046ac4e3d95086f2d6b608c330ef8d9df182b4a.jpg)

![](images/9fe37cb0bf58b53c8565a641ab4d4bc0340f693e77ad94fbe08f797739ac3b6d.jpg)

![](images/1c5c471dfaa6e4d0e32e1c902b805a1da3c8eedb5f967c2135087cbfdecb8e00.jpg)

![](images/8310349e898d38b0e0c0e4f049d93475bbbaaeff4607dca47f2e49f55f1a2471.jpg)

![](images/e09f5211f67f3444db9d2293b4d03e7f81ebf6d81aca6dba89198920778b6e41.jpg)  
Figure S8. Atom type distribution. The survival ratio was calculated for each of the magnetic atoms forming AL structures. a. Triangular b. Honeycomb c. Kagome d. Square e. Elongated triangular f. Snub square g. Truncated square h. Small rhombitrihexagonal i. Snub hexagonal j. Truncated hexagonal k. Great rhombitrihexagonal l. Lieb

## III The details of materials generation with geometrical constraint

Figure 1 in the main manuscript presents the detailed algorithm of our material generation method with structural constraints. Our generative model is implemented based on $\operatorname { D i f f C S P } ^ { 5 }$ . Figure S9 elucidates the overview of the denoising method used in this process. Initially, we input the structure $\pmb { M } _ { t } ^ { u } = \left( \pmb { L } _ { t } , \pmb { F } _ { t } , \pmb { A } _ { t } \right)$ , where each component is denoised to become $\pmb { M } _ { t - 1 } ^ { u } = ( \pmb { L } _ { t - 1 } ^ { u } , \pmb { F } _ { t - 1 } ^ { u } , \pmb { A } _ { t - 1 } ^ { u } )$ . This transformation is achieved by predicting the denoising terms $\hat { \pmb { \varepsilon } } _ { F } , \hat { \pmb { \varepsilon } } _ { L } .$ , and $\hat { \pmb { \varepsilon } } _ { \pmb { A } }$

Figure S10 illustrates the procedure to integrate the constrained structure with the unconstrained components to guide the material generation forming AL structures. For each timestamp t of the denoising process, whenever we have $\pmb { M } _ { t } ^ { u }$ , we obtain $\pmb { M } _ { t }$ by guiding the structure with the constrained component $\pmb { M } _ { t } ^ { c }$ . The constrained structure is represented as $\pmb { M } _ { t } ^ { c } = ( \pmb { L } _ { t } ^ { c } , \pmb { F } _ { t } ^ { c } , \pmb { A } _ { t } ^ { c } )$ , and the unconstrained structure is $\pmb { M } _ { t } ^ { u } = ( \pmb { L } _ { t } ^ { u } , \pmb { F } _ { t } ^ { u } , \pmb { A } _ { t } ^ { u } )$ . We utilize masks to distinguish between the constrained and unconstrained parts of the structure. The first $N ^ { c }$ . atoms are the constrained atoms and the other atoms are unconstrained. The mask for lattice, coordinates, and atom types are $m _ { L } .$ m<sub>F</sub> and $\pmb { m _ { A } }$ respectively. These masks are equal to 1 for the constrained components, which we aim to impose on the generated materials. In SCIGEN, $\pmb { m } _ { L }$ is 1 for the $\boldsymbol { l } _ { 1 }$ and $\iota _ { 2 } ,$ as these two lattice vectors define the unit cell of AL layer and they need to result in the lattice vectors we impose. On the other hand, $\pmb { m } _ { L }$ is equal to 0 for $\iota _ { 3 } ,$ as $\iota _ { 3 }$ does not involve in the formation of AL structure directly and we can let the model to generate $\mathbf { \ } _ { l _ { 3 } }$ . For fractional coordinates, $m _ { F }$ is equal to 1 for the atoms indexed from first to $N ^ { c }$ -th atoms, which form AL layer structures. The same rule applies for $\pmb { m _ { A } }$ the mask for atom types.

![](images/f6be1d51c4c8e123e540d2ac6743b7049b20da9189f951fc275aed47ef1144af.jpg)  
Figure S9. Method of generative model for denoising material. We apply the denoising term prediction implemented in DiffCSP. We input a diffused crystal structure $\pmb { M } _ { t } ^ { u }$ to get the denoising term for the lattice, the fractional coordinates, and the atom type.

![](images/01adfcd3a6b069a1a08ee98c45cb59cf034ff729c0c207ce80292f53a0fd1d22.jpg)  
Figure S10. Method of generative model for denoising material. Both the constrained structures $\pmb { M } _ { t } ^ { c }$ and unconstrained ones $\pmb { M } _ { t } ^ { u }$ are decomposed to the lattice, atom types, and coordinates. After applying the masks to select the components to care for, structural components are integrated.

## IV SCIGEN from a probability perspective

By design, because of the masking mechanics of SCIGEN, given the constrained structure $\pmb { M } _ { 0 } ^ { c } ,$ , the generated structure $\pmb { M } _ { 0 }$ would has m $\odot \pmb { M } _ { 0 } = \pmb { m } \odot \pmb { M } _ { 0 } ^ { c }$ . However, for the scheme to be useful, the distribution of the generated structure $P ( \pmb { M } _ { 0 } | \pmb { M } _ { 0 } ^ { c } )$ needs to reflect the actual distribution of the stable material conditional on the constraints imposed. Let’s assume that the trained model has $q$ as its diffusion inference model, and $p$ as its denoising generative model. For a given constrained structure $\pmb { M } _ { 0 } ^ { c }$ , we can independently sample diffused constrained structure at every time step with

$$
P (\boldsymbol {M} _ {t} ^ {c} | \boldsymbol {M} _ {0} ^ {c}) = q _ {0, t} (\boldsymbol {M} _ {t} ^ {c} | \boldsymbol {M} _ {0} ^ {c}).
$$

For compactness, let’s define $\overline { { { \pmb { M } } } }$ as the masked part of $\pmb { M } , \pmb { m } \odot \pmb { M } .$ , and $\widetilde { \pmb { M } }$ as the unmasked part of $\pmb { M } , ( 1 - \pmb { m } ) \odot \pmb { M }$ . This means that

$$
\begin{array}{c} \boldsymbol {M} _ {t} ^ {c} = \overline {{\boldsymbol {M}}} _ {t} ^ {c} + \widetilde {\boldsymbol {M}} _ {t} ^ {c} \\ \boldsymbol {M} _ {t} ^ {u} = \overline {{\boldsymbol {M}}} _ {t} ^ {u} + \widetilde {\boldsymbol {M}} _ {t} ^ {u} \\ \boldsymbol {M} _ {t} = \overline {{\boldsymbol {M}}} _ {t} ^ {c} + \widetilde {\boldsymbol {M}} _ {t} ^ {u} \end{array}
$$

Then, consider a generation of a structure $\pmb { M } _ { 0 }$ given $\pmb { M } _ { t } ^ { c }$ for every time step $t \in [ 0 . . T ] , M _ { 0 : T } ^ { c }$ , the distribution of $\pmb { M } _ { 0 }$ is

$$
\begin{array}{l} P (\boldsymbol {M} _ {0} | \boldsymbol {M} _ {0: T} ^ {c}) = P (\overline {{\boldsymbol {M}}} _ {0} ^ {c}, \widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {M}}} _ {0: T} ^ {c}, \widetilde {\boldsymbol {M}} _ {0: T} ^ {c}) \\ \qquad = P (\widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {M}}} _ {0: T} ^ {c}, \widetilde {\boldsymbol {M}} _ {0: T} ^ {c}) \\ \qquad = \int P (\overline {{\boldsymbol {M}}} _ {0} ^ {u}, \widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {M}}} _ {0: T} ^ {c}, \widetilde {\boldsymbol {M}} _ {0: T} ^ {c}) d \overline {{\boldsymbol {M}}} _ {0} ^ {u} \\ \qquad = \int p _ {1, 0} (\overline {{\boldsymbol {M}}} _ {0} ^ {u}, \widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {M}}} _ {1} ^ {c}, \widetilde {\boldsymbol {M}} _ {1} ^ {u}) \cdot P (\overline {{\boldsymbol {M}}} _ {1} ^ {c}, \widetilde {\boldsymbol {M}} _ {1} ^ {u} | \overline {{\boldsymbol {M}}} _ {0: T} ^ {c}, \widetilde {\boldsymbol {M}} _ {0: T} ^ {c}) d \overline {{\boldsymbol {M}}} _ {0} ^ {u} d \widetilde {\boldsymbol {M}} _ {1} ^ {u} \\ \qquad = \int p _ {1, 0} (\overline {{\boldsymbol {M}}} _ {0} ^ {u}, \widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {M}}} _ {1} ^ {c}, \widetilde {\boldsymbol {M}} _ {1} ^ {u}) \cdot P (\widetilde {\boldsymbol {M}} _ {1} ^ {u} | \overline {{\boldsymbol {M}}} _ {0: T} ^ {c}, \widetilde {\boldsymbol {M}} _ {0: T} ^ {c}) d \overline {{\boldsymbol {M}}} _ {0} ^ {u} d \widetilde {\boldsymbol {M}} _ {1} ^ {u} \\ \dots \\ \qquad = \int \left[ \prod_ {t = 1} ^ {T} p _ {t, t - 1} (\overline {{\boldsymbol {M}}} _ {t - 1} ^ {u}, \widetilde {\boldsymbol {M}} _ {t - 1} ^ {u} | \overline {{\boldsymbol {M}}} _ {t} ^ {c}, \widetilde {\boldsymbol {M}} _ {t} ^ {u}) \right] \cdot P (\widetilde {\boldsymbol {M}} _ {T} ^ {u} | \overline {{\boldsymbol {M}}} _ {0: T} ^ {c}, \widetilde {\boldsymbol {M}} _ {0: T} ^ {c}) d \overline {{\boldsymbol {M}}} _ {0: T - 1} ^ {u} d \widetilde {\boldsymbol {M}} _ {1: T} ^ {u} \\ \qquad = \int \left[ \prod_ {t = 1} ^ {T} p _ {t, t - 1} (\overline {{\boldsymbol {M}}} _ {t - 1} ^ {u}, \widetilde {\boldsymbol {M}} _ {t - 1} ^ {u} | \overline {{\boldsymbol {M}}} _ {t} ^ {c}, \widetilde {\mathbf {\Pi}} _ {\mathbf {\Pi}} ^ {\mathbf {\Pi}}) \right] \cdot P (\widetilde {\boldsymbol {\Pi}} _ {\mathbf {\Pi}} ^ {\mathbf {\Pi}}) d \overline {{\mathbf {\Pi}}} _ {\mathbf {\Pi}} ^ {\mathbf {\Pi}} d \widetilde {\mathbf {\Pi}} _ {\mathbf {\Pi}} ^ {\mathbf {\Pi}} \\ \qquad = \int p _ {1: T, 0: T - 1} (\overline {{\boldsymbol {\Pi}}} _ {\mathbf {\Pi}} ^ {\mathbf {\Pi}}) d \widetilde {\mathbf {\Pi}} _ {\mathbf {\Pi}} ^ {\mathbf {\Pi}} d \widetilde {\mathbf {\Pi}} _ {\mathbf {\Pi}} ^ {\mathbf {\Pi}} \\ = p _ {1: T, 0} (\widetilde {\boldsymbol {\Pi}} _ {\mathbf {\Pi}} ^ {\mathbf {\Pi}}) d \widetilde {\boldsymbol {\Pi}} _ {\mathbf {\Pi}} ^ {\mathbf {\Pi}}. \end{array}
$$

The fourth equality is from the Markov structure of the generative model. The sixth equality is from recursively apply second to fifth equalities. Since $\pmb { M } _ { T } ^ { u }$ was randomly sampled, it is independent of $\pmb { M } _ { 0 : T } ^ { c }$ . Hence, the seventh equality holds. Then, the Markov structure gives the eighth equality, and marginal integration gives the last. However, this result is for a specific sequence $\pmb { M } _ { 0 : T } ^ { c }$ . By taking average over $\pmb { M } _ { 1 : T } ^ { c }$ for a given constrained structure $\pmb { M } _ { 0 } ^ { c } ,$

$$
\begin{array}{c} P (\boldsymbol {M} _ {0} | \boldsymbol {M} _ {0} ^ {c}) = \int p _ {1: T, 0} (\widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {M}}} _ {1: T} ^ {c}) \cdot q _ {0, 1: T} (\boldsymbol {M} _ {1: T} ^ {c} | \boldsymbol {M} _ {0} ^ {c}) d \boldsymbol {M} _ {1: T} ^ {c} \\ = \int p _ {1: T, 0} (\widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {M}}} _ {1: T} ^ {c}) \cdot q _ {0, 1: T} (\overline {{\boldsymbol {M}}} _ {1: T} ^ {c} | \overline {{\boldsymbol {M}}} _ {0} ^ {c}) d \overline {{\boldsymbol {M}}} _ {1: T} ^ {c} \\ \approx q _ {0, 0} (\widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {M}}} _ {0} ^ {c}) \end{array}
$$

where the approximation holds if p from the underlying generative model is well-trained, so that p can approximate the diffusion pathway of $q$ in a reverse order. This implies that the SCIGEN structure generation given ${ \pmb M } _ { 0 } ^ { c }$ is equivalent to conditiona generation of the underlying generative model by constraining $\overline { { \pmb { M } } } _ { 0 }$ with $\overline { { \pmb { M } } } _ { 0 } ^ { c }$ and filling in $\widetilde { \pmb { M } } _ { 0 }$

eOne might also ask whether this result would still valid when the base model contain predictor-corrector mechanism like in DiffCSP used in our demonstration since the prediction at half-time-step points require additional masking from diffused constrained structure. Similar to above, but we also given $\pmb { M } _ { t } ^ { c }$ for every half-time step $t \in [ \frac { 1 } { 2 } . . T - \frac { 1 } { 2 } ]$ , i.e., given $\pmb { M } _ { 0 : \frac { 1 } { 2 } : T } ^ { c } ,$

$$
\begin{array} { r l } & P ( \bm { M } _ { 0 } | \bm { M } _ { 0 : \frac { 1 } { 2 } : T } ^ { c } ) = P ( \bm { L } _ { 0 } , \bm { F } _ { 0 } , \bm { A } _ { 0 } | \bm { M } _ { 0 : \frac { 1 } { 2 } : T } ^ { c } ) \\ & \quad = P ( \bm { L } _ { 0 } , \overline { { \bm { F } } } _ { 0 } ^ { c } , \widetilde { \bm { F } } _ { 0 } ^ { u } , \bm { A } _ { 0 } | \bm { M } _ { 0 : \frac { 1 } { 2 } : T } ^ { c } ) \\ & \quad = P ( \bm { L } _ { 0 } , \widetilde { \bm { F } } _ { 0 } ^ { u } , \bm { A } _ { 0 } | \bm { M } _ { 0 : \frac { 1 } { 2 } : T } ^ { c } ) \\ & \quad = \int P ( \bm { L } _ { 0 } , \bm { F } _ { 0 } ^ { u } , \bm { A } _ { 0 } | \bm { M } _ { 0 : \frac { 1 } { 2 } : T } ^ { c } ) d \overline { { \bm { F } } } _ { 0 } ^ { u } \\ & \quad = \int p _ { 1 , 0 } ^ { \bm { F } , c } ( \bm { F } _ { 0 } ^ { u } | \bm { L } _ { 0 } , \bm { F } _ { \frac { 1 } { 2 } } , \bm { A } _ { 0 } ) P ( \bm { L } _ { 0 } , \bm { F } _ { \frac { 1 } { 2 } } , \bm { A } _ { 0 } | \bm { M } _ { 0 : \frac { 1 } { 2 } : T } ^ { c } ) d \overline { { \bm { F } } } _ { 0 } ^ { u } d \widetilde { \bm { F } } _ { \frac { 1 } { 2 } } ^ { u } \\ & \quad = \int p _ { 1 , 0 } ^ { \bm { F } , c } ( \bm { F } _ { 0 } ^ { u } | \bm { L } _ { 0 } , \bm { F } _ { \frac { 1 } { 2 } } , \bm { A } _ { 0 } ) P ( \bm { L } _ { 0} , \widetilde { \bm { F } } _ { \frac { 1 } { 2 } } ^ { u } , \bm { A } _ { 0 } | \bm { M } _ { 0 : \frac { 1 } { 2 } : T } ^ { c } ) d \overline { { \bm { F } } } _ { 0 } ^ { u } d \widetilde { \bm { F } } _ { \frac { 1 } { 2 } } ^ { u } \\ & \quad = \int P _ { 1 , 0 } ^ { \bm { F } , c } ( \bm { F } _ { 0 } ^ { u } | \bm { L } _ { 0 } , \bm { F } _ { \frac { 1 } { 2 } } , \bm { A } _ { 0 } ) P ( \bm { L } _ { 0 } , \bm { F } _ { \frac { 3}{ 2} } ^ { u } , \bm { A } _ { 0 } | \bm { M } _ { 0 : \frac { 1 } { 2 } : T} ^ { c } ) d \overline { { \bm { F } } } _ { 0 } ^ { u } d \overline { { \bm { F } } } _ { \frac { 1}{ 2} } ^ { u } d \widetilde { \bm { F } } _ { \frac { 1}{ 2} } ^ { u } \\ & \quad = \int p _ { 1 , 0 } ^ { \bm { F } , c } ( \bm { F } _ { 0 } ^ { u } | \bm { L } _ { 0 } , \bm { F } _ { \frac { 1}{ 2} } , \bm { A } _ { 0} ) P ( \widetilde { \bm { L } } _ { 0 } ^ { u} , \bm { F } _ { \frac { 1}{ 2} } ^ { u} , \widetilde { \bm { A } } _ { 0} ^ { u} | \bm { M } _ { 0 : \frac { 1}{ 2} : T} ^ { c} ) d \overline { { \bm { F } } } _ { 0 } ^ { u } d \boldsymbol {\cal F} _ { \frac { 1}{ 2} }
$$

where fifth, and last equality are from corrector, and predictor mechanisms, respectively. We can combine the product of the first four terms as $\begin{array} { r } { p _ { 1 , 0 } ( \pmb { L } _ { 0 } ^ { u } , \pmb { F } _ { 0 } ^ { u } , \pmb { A } _ { 0 } ^ { u } , \pmb { F } _ { \frac { 1 } { s } } ^ { u } | \overline { { \pmb { L } } } _ { 0 } ^ { c } , \overline { { \pmb { A } } } _ { 0 } ^ { c } , \overline { { \pmb { F } } } _ { \frac { 1 } { s } } ^ { c } , \pmb { M } _ { 1 } ) = p _ { 1 , 0 } ( \pmb { M } _ { 0 } ^ { u } , \pmb { F } _ { \frac { 1 } { s } } ^ { u } | \overline { { \pmb { L } } } _ { 0 } ^ { c } , \overline { { \pmb { A } } } _ { 0 } ^ { c } , \overline { { \pmb { F } } } _ { \frac { 1 } { s } } ^ { \bar { c } } , \pmb { M } _ { 1 } ) } \end{array}$ . We can apply this recursively:

$$
\begin{array}{l} P (\boldsymbol {M} _ {0} | \boldsymbol {M} _ {0: \frac {1}{2}: T} ^ {c}) = \int \prod_ {t = 0} ^ {T - 1} \left[ p _ {t + 1, t} (\boldsymbol {M} _ {t} ^ {u}, \boldsymbol {F} _ {t + \frac {1}{2}} ^ {u} | \overline {{\boldsymbol {L}}} _ {t} ^ {c}, \overline {{\boldsymbol {A}}} _ {t} ^ {c}, \overline {{\boldsymbol {F}}} _ {t + \frac {1}{2}} ^ {c}, \boldsymbol {M} _ {t + 1}) \right] \cdot P (\boldsymbol {M} _ {T} | \boldsymbol {M} _ {0: \frac {1}{2}: T} ^ {c}) d \overline {{\boldsymbol {M}}} _ {0: T - 1} ^ {u} d \boldsymbol {F} _ {\frac {1}{2}: T - \frac {1}{2}} ^ {u} d \widetilde {\boldsymbol {M}} _ {1: T} ^ {u} \\ = \int \prod_ {t = 0} ^ {T - 1} \left[ p _ {t + 1, t} (\boldsymbol {M} _ {t} ^ {u}, \boldsymbol {F} _ {t + \frac {1}{2}} ^ {u} | \overline {{\boldsymbol {L}}} _ {t} ^ {c}, \overline {{\boldsymbol {A}}} _ {t } ^ {c}, \overline {{\boldsymbol {F}}} _ {t + \frac {1}{2}} ^ {c}, \boldsymbol {M} _ {t + 1}) \right] \cdot P (\widetilde {\boldsymbol {M}} _ {T} ^ {u}) d \overline {{\boldsymbol {M}}} _ {0: T - 1} ^ {u} d \boldsymbol {F} _ {\frac {1}{2}: T - \frac {1}{2}} ^ {u} d \widetilde {\boldsymbol {M}} _ {1: T} ^ {u} \\ = \int p _ {1: T, 0: T - 1} (\boldsymbol {M} _ {0: T - 1} ^ {u}, \boldsymbol {F} _ {\frac {1}{2}, T - \frac {1}{2}} ^ {u} | \overline {{\boldsymbol {L}}} _ {0} ^ {c}, \overline {{\boldsymbol {A}}} _ {0} ^ {c}, \overline {{\boldsymbol {M}}} _ {1: T} ^ {c}, \overline {{\boldsymbol {F}}} _ {\frac {1}{2}: T - \frac {1}{2}} ^ {c}, \widetilde {\boldsymbol {M}} _ {T} ^ {u}) \cdot P (\widetilde {\boldsymbol {M}} _ {T} ^ {u}) d \overline {{\boldsymbol {M}}} _ {0: T - 1} ^ {u} d \boldsymbol {F} _ {\frac {1}{2}: T - \frac {1}{2}} ^ {u} d \widetilde {\boldsymbol {M}} _ {1: T} ^ {u} \\ = \int p_{1: T, 0: T - 1} (\boldsymbol{M}_{0: T - 1}^{u},\boldsymbol{F}_{\frac{1}{2},T - \frac{1}{2}}^{u}| \overline {{\boldsymbol{L}}} _{0}^{c},\overline {{\boldsymbol{A}}} _{0}^{c},\overline {{\boldsymbol{M}}} _{1: T}^{c},\overline {{\boldsymbol{F}}}_{\frac{1}{2}:T - \frac{1}{2}}^{c},\widetilde{\boldsymbol{M}}_{T}^{u})\cdot P(\widetilde{\boldsymbol{M}}_{T}^{u})d\widetilde{\boldsymbol{M}}_{T}^{u}d\overline {{\boldsymbol{M}}}_{0}^{u}d\boldsymbol{M}_{1: T - 1}^{u}d\boldsymbol{F}_{\frac{1}{2}:T - \frac{1}{2}}^{u}\\ = \int p_{1: T, 0: T - 1} (\widetilde{\boldsymbol{M}}_{0}^{u}| \overline {{\boldsymbol{L}}}_{0}^{c},\overline {{\boldsymbol{A}}}_{0}^{c},\overline {{\boldsymbol{M}}}_{1: T}^{c},\overline {{\boldsymbol{F}}}_{\frac{1}{2}:T - \frac{1}{2}}^{c},\widetilde{\boldsymbol{M}}_{T}^{u})\cdot P(\widetilde{\boldsymbol{M}}_{T}^{u})d\widetilde{\boldsymbol{M}}_{T}^{u}\\ = p_{1: T, 0} (\widetilde{\boldsymbol{M}}_{0}^{u}| \overline {{\boldsymbol{L}}}_{0}^{c},\overline {{\boldsymbol{A}}}_{0}^{c},\overline {{\boldsymbol{M}}}_{1: T}^{c},\overline {{\boldsymbol{F}}}_{\frac{1}{2}:T - \frac{1}{2}}^{c}) \end{array}
$$

where the second equality is from the independence of ${ \pmb M } _ { T } ^ { u }$ with respected to $\pmb { M } _ { 0 : \frac { 1 } { 7 } : T } ^ { c }$ . Then, the Markov structure gives the third equality, and marginal integration gives the last two equalities. By taking average over ${ \pmb { M } } _ { 1 : \frac { 1 } { 2 } : T } ^ { c }$ for a given constrained structure $\pmb { M } _ { 0 } ^ { c } ,$

$$
\begin{array}{l} P (\boldsymbol {M} _ {0} | \boldsymbol {M} _ {0} ^ {c}) = \int p _ {1: T, 0} (\widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {L}}} _ {0} ^ {c}, \overline {{\boldsymbol {A}}} _ {0} ^ {c}, \overline {{\boldsymbol {M}}} _ {1: T} ^ {c}, \overline {{\boldsymbol {F}}} _ {\frac {1}{2}: T - \frac {1}{2}} ^ {c}) \cdot q _ {0, \frac {1}{2}: \frac {1}{2}: T} (\boldsymbol {M} _ {\frac {1}{2}: \frac {1}{2}: T} ^ {c} | \boldsymbol {M} _ {0} ^ {c}) d \boldsymbol {M} _ {\frac {1}{2}: \frac {1}{2}: T} ^ {c} \\ = \int p _ {1: T, 0} (\widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {L}}} _ {0} ^ {c}, \overline {{\boldsymbol {A}}} _ {0} ^ {c}, \overline {{\boldsymbol {M}}} _ {1: T} ^ {c}, \overline {{\boldsymbol {F}}} _ {{\frac {1}{2}: T - \frac {1}{2}}} ^ {c}) \cdot q _ {0, \frac {1}{2}: \frac {1}{2}: T} (\overline {{\boldsymbol {L}}} _ {0} ^ {c}, \overline {{\boldsymbol {A}}} _ {0} ^ {c}, \overline {{\boldsymbol {M}}} _ {1: T} ^ {c}, \overline {{\boldsymbol {F}}} _ {\frac {1}{2}: T - \frac {1}{2}} ^ {c} | \overline {{\boldsymbol {M}}} _ {0} ^ {c}) d \overline {{\boldsymbol {L}}} _ {0} ^ {c} d \overline {{\boldsymbol {A}}} _ {0} ^ {c} d \overline {{\boldsymbol {M}}} _ {1: T} ^ {c} d \overline {{\boldsymbol {F}}} _ {\frac {1}{2}: T - \frac {1}{2}} ^ {c} \\ \approx q _ {0, 0} (\widetilde {\boldsymbol {M}} _ {0} ^ {u} | \overline {{\boldsymbol {M}}} _ {0} ^ {c}), \end{array}
$$

i.e., the conclusion we have before also hold for the DiffCSP case where there is Predictor-Corrector mechanism in the denoising generative model.

## V Training of the generative model

To train DiffCSP architecture, we used the MP-20<sup>6,7</sup> dataset of 45231 materials from the Materials Project database. MP-20 covers 89 elements, as Figure S11 shows the element distribution for each of the train, validation, and test datasets. MP-20 includes most experimentally known materials with up to 20 atoms per unit cell. All materials are selected from the stable ones after DFT relaxation. MP-20 includes materials with energy above the hull $( E _ { \mathrm { { h u l l } } } )$ smaller than 0.08 eV/atom and formation energy smaller than 2 eV/atom.

![](images/8bd8c771429198b647037f1a8425725ea9943bebbc2f7f6f5f5aa82ea46d660b.jpg)

![](images/f5c4d87516836a5bc8740ca4d14f2d88ae2f81cb9c99ae688c82b4a4f6005c69.jpg)  
Figure S11. Training and testing data by elements in the MP-20 dataset. The number of appearances by each chemical element in the training (blue), validation (orange), and testing (green) datasets.

## VI Stability pre-screening procedures of generated materials

It is crucial to investigate whether the generated materials are stable to determine the candidate materials for density functiona theory (DFT) calculations and for further practical application. In our work, we present a four-staged stability screening that is quick and efficiently removes unrealistic samples. The first two filters are straightforward: charge neutrality and the ratio of unit cell space occupied by atoms. Each crystal needs to be neutral about its electrical charge. We used the $\mathrm { S M A C T ^ { 8 } }$ library to search if each material could meet this requirement. Additionally, we considered the ratio of the space occupied by the atoms per the volume of the unit cell. As the violin plots in Fig. S12 show, the space occupation ratio $R _ { o c c }$ ranges in a similar manner over different N values in the MP-20 dataset. Among the materials generated by SCIGEN, some exhibit excessively high $R _ { o c c }$ values, indicating that too many or large atoms are confined within a narrow space of the unit cells. We set $R _ { 0 } = 1 . 7$ as the threshold, which is slightly higher than the maximum $R _ { o c c }$ for each N in Figure S12, and discarded the materials with higher R values than $R _ { 0 }$

![](images/ffb523a2371d389641023480f8be04964770d12a2fb5108358c2a9e25ea94134.jpg)  
Figure S12. Space occupancy distribution of MP-20 dataset. We surveyed the space occupancy ratio of the 45229 materials in the MP-20 dataset. The highest value is 1.578.

Next, we built classification models based on Graph Neural Networks (GNN) that take crystal structures as input. Evaluation of the crystal structure stability needs to take the atom types and their geometric relations into account, and GNNs are capable of dealing with these together. To learn the stable phases from the existing material database, we trained two GNN models, $\Psi _ { 1 }$ and $\Psi _ { 2 }$ , as simple and fast tools. $\Psi _ { 1 }$ was trained to classify whether the given materials present energy above the convex hull $( E _ { \mathrm { { h u l l } } } )$ higher or lower than 0.1 eV. We set $E _ { \mathrm { h u l l } }$ lower than 0.1 eV as the stable samples. We accessed the materials with the $E _ { \mathrm { h u l l } }$ values from the Matbench Discovery<sup>9</sup>. Ψ<sub>2</sub> was designed to evaluate if the input materials are pristine and distinctive from diffused structures. This model was trained to classify pristine materials in the $\mathrm { M P } { - } 2 0 ^ { 6 , 7 }$ dataset and those diffused by Gaussian noise with 5% deviation. We implemented GNN models $\Psi _ { 1 }$ and $\Psi _ { 2 }$ using E3NN library<sup>10,11</sup>. Figure S13 shows the confusion matrices for the two GNN models, which confirm their capabilities for stability classification.

a  
![](images/1835328e2b0ba83e85720fba53d9b8bc60f98d5fdd791ba92965b0e1204994ff.jpg)

b  
![](images/08d423600bf896db5b7a21abce082df211057c009bfd2153745b5b1d9c14afe6.jpg)

c  
![](images/f13cb920f383fe5c8883baaab2f5ec84e05f717291caabf04b4941d8da57be8e.jpg)

d  
![](images/0cbdaa94a4b88f5a2e9f0c38448445258c96ecb04e6edaf0f20797d88484fa4f.jpg)  
Figure S13. Confusion matrix of GNN-based stability classifier. The class labels $\ ' _ { 1 } \ '$ and $\overrightarrow { \mathbf { \nabla } } 0 ^ { \circ }$ indicate stable and unstable, respectively. a. Training data of $E _ { \mathrm { h u l l } }$ classification $( \Psi _ { 1 } )$ . b. Test data of $E _ { \mathrm { h u l l } }$ classification $( \Psi _ { 1 } )$ . c. Training data of diffused structure classification $( \Psi _ { 2 } )$ . d. Test data of diffused structure classification $( \Psi _ { 2 } )$

Using the criteria described above, we pre-screened the generated materials. Table S2 provides the ratio of survived materials relative to the total generated material structures after each filter. We named the pre-screening procedures of charge neutrality, space occupation ratio, $\Psi _ { 1 }$ , and $\Psi _ { 2 }$ as Filters 1 through 4, respectively. Approximately 6 to 8 percent of the generated materials passed the filters when we imposed the geometry of Triangular, Honeycomb, and Kagome lattice layers. Compared to DiffCSP, the survival ratio is lower by an order. This difference arises from the constraints of specific geometry within the crystal structures, which can lead to higher failure rates compared to the vanilla model without rigorous imposition of structures. However, we were able to generate new materials with AL geometries, which are rare and can potentially expand the boundaries of the existing material database.

Table S2. Pre-screening evaluation

<table><tr><td>AL</td><td>Triangular</td><td>Honeycomb</td><td>Kagome</td><td>DiffCSP</td></tr><tr><td>Filter 1</td><td>92.14</td><td>83.90</td><td>66.44</td><td>81.43</td></tr><tr><td>Filter 2</td><td>86.13</td><td>83.15</td><td>65.99</td><td>81.43</td></tr><tr><td>Filter 3</td><td>40.89</td><td>24.24</td><td>19.91</td><td>64.38</td></tr><tr><td>Filter 4</td><td>6.13</td><td>7.33</td><td>8.35</td><td>62.54</td></tr></table>

For the three AL types (Triangular, Honeycomb, Kagome), we tracked the ratio of materials passing the pre-screening filters at each timestamp $t \in [ T , 0 ]$ . More materials could pass the filters as the structures are denoised, or in other words, as t gets smaller. This trend indicates that the denoising method optimizes the components of $\pmb { M } _ { t } = \left( \pmb { F } _ { t } , \pmb { L } _ { t } , \pmb { A } _ { t } \right)$ into suitable values. Especially with high enough t close to ${ \cal T } { = } 1 0 0 0$ , the elements of the lattice matrix $\mathbf { } L _ { t }$ can be approximated to follow a normal distribution. Consequently, the volume of the unit cell is significantly smaller than that of actual crystals. Therefore, almost no samples pass the criteria of space occupation ratio (Filter 2), resulting in a narrow area below the green line with a large t region.

![](images/1992d4d1e603952e0f6229ee57b6ad685face384d81566561e2532cb904ba023.jpg)

![](images/c908ad0e658d3b1a2546c0bef02c4d28637526fde7e9c3e9322bdb433fdb38ed.jpg)

![](images/d127879dd2309a63a35a1d0b3255fe2671ca62c33cca096795342ec626b91e1a.jpg)  
Figure S14. The survival ratio of materials under pre-screening through denoising process. Filter 1, Filter 2, Filter 3, and Filter 4 represent the criteria of charge neutrality, density, energy above the convex hull, and diffusiveness, respectively.

## VII Generated materials with Archimedean Lattice constraints

We present the database of the generated materials based on Archimedean lattice (AL) structures. This involves mass generation of materials, pre-screening, density functional theory (DFT) calculations, and evaluation of the stability and novelty of the generated materials.

To create the material database, we first generated materials with AL constraints using our SCIGEN framework. For each sample, we sampled the atom types as the AL vertices ${ \mathcal { A } } ^ { c }$ from the uniform distribution of the 10 magnetic atoms (Mn, Fe, Co, Ni, Ru, Nd, Gd, Tb, Dy, and Yb). We then sampled the distances $d ^ { c }$ between the nearest neighbor vertices from the KDE in Fig. S2. We sampled the number of atoms per unit cell N from the generated profile in Fig. S7. To regulate the complexity of generated materials, we specified $N _ { \mathrm { m a x } }$ , the maximum value of N, as min(4N<sup>c</sup>, 20) for each AL. After all, the whole dataset contains 7.87 million materials.

We pre-screened the initially generated materials to ensure a manageable and diverse dataset for further analysis by DFT. We first applied the four-layered pre-screening filters, which we mentioned in Supplementary Information 5, to narrow down the outputs to 790 thousand. Subsequently, we employed DFT for the structure relaxation of these materials. The DFT calculations were performed on 26,000 materials down-sampled from the 790 thousand, resulting in 13.8 thousand stable phases. Stability was evaluated based on three primary metrics derived from the DFT results: maximum interatomic force after relaxation $( F _ { \mathrm { m a x } } ) .$ average changes in lattice constants $( d _ { \mathrm { l a t t } } )$ , and average changes in atomic coordinates $( d _ { \mathrm { x y z } } )$ . For a material to be considered stable, we set the upper bound for $F _ { \mathrm { m a x } }$ to 0.01 eV/A˚. To evaluate the degree of structural changes through DFT, the thresholds for $d _ { \mathrm { l a t t } }$ and $d _ { \mathrm { x y z } }$ were determined specifically for each class of AL structures. To ensure the novelty of the generated materials, we filtered out duplicates from the dataset. This process involved two main steps: first, identifying structural matches with the MP-20 training dataset. We used StructureMatcher from Pymatgen<sup>12</sup> to evaluate the correspondence of the structures. Second, we removed materials with identical structures within the generated set. When multiple outputs presented the same crysta structures, we retained the one with the lowest $d _ { \mathrm { x y z } }$ value to ensure the highest precision in atomic positioning.

Table S3 presents the threshold values of $d _ { \mathrm { l a t t } }$ and $d _ { \mathrm { x y z } } \left( \hat { A } \right)$ and the number of materials that remained after each filtration step. Our analysis revealed that materials with square lattice structures exhibited relatively lower novelty due to the prevalence of similar structures in the dataset, typically consisting of 2 atoms per unit cell with a cubic lattice. Conversely, other AL types demonstrated significantly higher novelty, indicating that our generative method effectively produced materials outside the known distribution. Furthermore, materials that passed all the criteria are presented in Fig. S15-S218. For Lieb-like lattice materials, we present the calculated band structures of each material structure. We cover all of the stable materials $( F _ { \operatorname* { m a x } } < 0 . 0 1$ eV/A˚) in Table S4-S14. Note that the bold IDs in these tables mean the materials meeting the criteria of $F _ { \mathrm { m a x } } , d _ { \mathrm { l a t t } }$ and $d _ { \mathrm { x y z } } ,$ which we display the crystal structures in Fig. S15-S218.

Finally, it is noteworthy that generating stable materials with the Great rhombitrihexagonal (grt) lattice structures proved to be particularly challenging under the current constraints. As such, further work is required to address these difficulties and is planned for future studies.

Table S3. The threshold values of distortion $( d _ { \mathrm { l a t t } }$ and $d _ { \bf x y z } )$ and the counts of materials survive after DFT

<table><tr><td>Archimedean lattice</td><td> $d_{\text{latt}}$ </td><td> $d_{xyz}$ </td><td>(1) Stable ( $F_{\text{max}}$ )</td><td>(2) Small distortion ( $d_{\text{latt}}, d_{xyz}$ )</td><td>(3) Novel structures (wrt MP-20 train)</td><td>(4) Remove duplicates</td></tr><tr><td>Triangular</td><td>1.0</td><td>0.5</td><td>2584</td><td>1692</td><td>1544</td><td>765</td></tr><tr><td>Honeycomb</td><td>1.0</td><td>0.5</td><td>1829</td><td>250</td><td>245</td><td>235</td></tr><tr><td>Kagome</td><td>1.0</td><td>0.5</td><td>1489</td><td>452</td><td>439</td><td>392</td></tr><tr><td>Square</td><td>1.0</td><td>0.5</td><td>2754</td><td>2363</td><td>1679</td><td>538</td></tr><tr><td>Elongated triangular</td><td>1.0</td><td>0.5</td><td>1356</td><td>127</td><td>127</td><td>125</td></tr><tr><td>Snub square</td><td>1.0</td><td>0.5</td><td>957</td><td>134</td><td>132</td><td>131</td></tr><tr><td>Truncated square</td><td>2.0</td><td>1.0</td><td>553</td><td>143</td><td>143</td><td>143</td></tr><tr><td>Small rhombitrihexagonal</td><td>2.0</td><td>1.0</td><td>736</td><td>305</td><td>305</td><td>268</td></tr><tr><td>Snub hexagonal</td><td>2.0</td><td>1.0</td><td>668</td><td>212</td><td>212</td><td>191</td></tr><tr><td>Truncated hexagonal</td><td>3.0</td><td>1.5</td><td>125</td><td>40</td><td>40</td><td>40</td></tr><tr><td>Lieb</td><td>1.0</td><td>0.5</td><td>829</td><td>213</td><td>205</td><td>190</td></tr></table>