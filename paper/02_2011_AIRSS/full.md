# Ab initio Random Structure Searching

Chris J Pickard<sup>1</sup> and R J Needs<sup>2</sup>

<sup>1</sup> Department of Physics and Astronomy, University College London,

Gower St, London WC1E 6BT, United Kingdom

<sup>2</sup> Theory of Condensed Matter Group, Cavendish Laboratory, J J Thomson Avenue, Cambridge CB3 0HE, United Kingdom

Abstract. It is essential to know the arrangement of the atoms in a material in order to compute and understand its properties. Searching for stable structures of materials using first-principles electronic structure methods, such as density functional theory (DFT), is a rapidly growing field. Here we describe our simple, elegant and powerful approach to searching for structures with DFT which we call ab initio random structure searching (AIRSS). Applications to discovering structures of solids, point defects, surfaces, and clusters are reviewed. New results for iron clusters on graphene, silicon clusters, polymeric nitrogen, hydrogen-rich lithium hydrides, and boron are presented.

Submitted to: J. Phys.: Condens. Matter

## 1. Introduction

Finding the most stable (lowest in energy or free energy) structure of a large assembly of atoms is a very dificult problem. The number of minima in the potential energy surface (PES) of a large system increases exponentially with the number of atoms. Finding the global minimum energy structure with certainty presumably involves visiting every local minimum and consequently the computational cost also increases exponentially with the number of atoms. This efectively prohibits an exact solution for large systems. Although the problem of structure prediction remains very dificult, steady progress has been made over the years. Advances in computing power, methods for calculating accurate energies of assemblies of atoms, and progress in searching methodologies has led to numerous successful predictions.

Predicting structure is important for a number of reasons. Structure prediction is relevant to all areas of science in which one would like to know the relative positions of atoms. Computational searching can be much easier and cheaper than experiments since a range of systems can quickly be searched, often obtaining interesting results and sometimes discovering promising new materials. The low-energy metastable minima are also interesting as they can be accessed at finite temperatures, or under pressure. Structures may also be trapped in metastable minima during growth or processing. Computational searches can augment experimental studies when the data is of poor quality or incomplete. For example, powder difraction data may be insuficient for a complete structural determination but may sufice to yield information such as the dimensions of the unit cell and an indication of its likely space group. The experimental data can then be used as constraints in a structural search. The positions of hydrogen atoms within a crystal cannot easily be determined from x-ray difraction data, and here one can use the positions of the heavier atoms and the dimensions of the unit cell as constraints. Computational searches can also be used to investigate materials under conditions which cannot currently be accessed experimentally, for example, the pressures within the deep interiors of massive planets. Perhaps the most exciting possibility is the discovery of new materials in the computer which can be synthesised and have useful applications.

We have used our searching strategy, AIRSS, to predict stable and metastable structures of crystals and clusters and the atomic positions at point defects in solids, and we are beginning applications to surfaces and interfaces. Only fully quantum mechanical calculations sufice to deliver the required level of accuracy because of the wide range of inter-atomic bonding that may be encountered during the searches. We calculate the energetics using first-principles density-functional-theory (DFT) methods [1, 2, 3] which ofer a high-level description of the electronic structure at a cost which is afordable for the many thousands of structures which must be considered in the course of a reliable search.

There is a rich literature on computational searching for structures. It is not our purpose here to review the entire field, although in Appendix A we briefly summarise other approaches to structure searching and give references to the literature. In this article we describe our preferred approach in detail, illustrating the discussion with a variety of examples.

## 2. Potential energy surfaces and the global searching problem

The exponential increase of the number of local minima with system size was derived and discussed by Stillinger [4]. The basic idea can be gleaned from the following simple argument. Suppose that a large system of $N$ atoms can be divided into M equivalent subsystems, each of $N / M$ atoms. If the subsystems are large enough they will have independent stable configurations. The total number of locally stable configurations of the system $n _ { s }$ therefore satisfies

$$
n _ {s} (N) = n _ {s} ^ {M} (N / M).\tag{1}
$$

The solution to equation (1) is

$$
n _ {s} (N) = e ^ {\alpha N},\tag{2}
$$

where $\alpha$ is a constant. Computational studies of Lennard-Jones (LJ) clusters support the exponential dependence [5, 6].

The exponential increase in the number of local minima suggests that it will be very dificult to devise a reliable approach for finding the global minimum energy state of a large system. Perhaps clever methods can be found for eliminating the exponential scaling? Although it is not currently possible to give a definitive answer to this question, the prospects appear bleak. Determining the global minimum of a PES is classed as an NP-hard (non-deterministic polynomial-time hard) problem. These are problems for which it is widely suspected (but not proven) that it is impossible to find an algorithm which works without fail in polynomial time. Reducing the strength of the exponential scaling (i.e., reducing the value of α in equation (2)) is a more realistic goal, but theory also provides us with a warning about this. Wolpert and Macready have proved a “no free lunch theorem” for searching and optimisation which shows that all algorithms that search for the global minimum of an energy function perform exactly the same when averaged over all possible energy functions [7]. The implication is that it may be extremely dificult or even impossible to find a smart algorithm which works well in all circumstances.

We are interested in the energy functions which represent the PES of assemblies of atoms, and these form only a very small subset of all possible energy functions. Much of the PES of a reasonably large assembly of atoms corresponds to very high energy structures in which some atoms are much closer than an equilibrium bond length. This can readily be verified by calculating the energies of an ensemble of “random” structures, each formed by placing atoms at random positions within a box whose size gives a physically reasonable density. The average energy will be far higher than even the highest energy local minimum because of the strong short-range atomic repulsion. Other parts of the PES will correspond to fragmented structures. These may contain interesting energy minima, but if we are only interested in fully connected structures we can disregard them.

A basin of attraction of a PES is defined as the set of points for which downhill relaxation leads to the same energy minimum. A PES can therefore be divided into basins of attraction. Some rather general features of the PES of an assembly of atoms and its basins of attraction are known:

(i) The substantial fraction of the PES in which some atoms are very close together contains almost no minima.

(ii) The basins are normally arranged such that if one moves from a basin to a neighbour it is more likely that the neighbour will have a lower energy minimum if the barrier between the basins is small. This is a consequence of the relative smoothness of the PES at low energies and is related to the Bell-Evans-Polanyi principle which states that highly exothermic chemical reactions have low activation energies [8].

(iii) Another implication of the Bell-Evans-Polanyi principle is that low energy basins are expected to occur near other low energy basins. Of course low energy basins can occur in widely separated “clumps”, which are normally referred to as “funnels”.

(iv) The probability distribution of the energies of the local minima of a PES is close to Gaussian for large systems, as would apply for the model which leads to equation (2).

(v) Various studies have shown that basins with lower energy minima tend to have larger hyper-volumes in the “structure space” than higher energy minima [9, 10].

(vi) The probability distribution of the hyper-volumes of the basins appear to decrease as a power law in the minimum energy of a basin [11]. It seems that the power law behaviour must derive from some type of order in the arrangement of basins of diferent sizes, with smaller basins filling the gaps between larger ones [12]. The power law distribution does not occur in a simple model PES formed by arranging Gaussians of random width [12].

(vii) Both very-low (and very-high) energy minima tend to correspond to symmetrical structures. The tendency of low-energy minima to be symmetrical is supported by the ubiquity of crystals and is related to Pauling’s “rule of parsimony” which states that “The number of essentially diferent kinds of constituents in a crystal tends to be small” [13]. The symmetry of both very-low and high energy minima is also supported by calculations [14, 15].

(viii) It has been observed that some space group symmetries are much more common than others in crystals formed from small organic molecules [16, 17, 18]. Inorganic systems show diferent space group frequencies [19, 20].

(ix) As well as general features of the PES of assemblies of atoms, there are particular features which arise from chemical considerations. In fact we normally know a great deal about the chemistry of the systems we study. We often know which atomic types prefer to bond to one another and the approximate lengths of the bonds, and the likely coordination numbers of the atoms.

## 3. Random Structure Searching

If nothing is known about the likely low-energy structures it is reasonable to start searching by relaxing random structures, which gives the widest coverage of the PES and an unbiased sampling. The notion of “random structures” is explored in Section 3.1, and it will turn out that we must impose limits on the initial structures for reasons of eficiency, so that our “random structures” might better be described as “random sensible structures”. Using random sensible structures is a useful approach which we have used successfully in several of the applications described in Section 8. Given (iv) (that the distribution of the energies of the local minima is approximately Gaussian), it may seem surprising that random structure searching works at all. However, features (i) (there are almost no minima at high energies), (v) (low-energy minima have large hyper-volumes), and (vi) (the distribution of the hyper-volumes of the basins follow a power law), act in favour of the searcher.

These features imply that even random sampling has a good chance of finding low energy basins and that the wide coverage of the PES gives a chance of sampling the diferent “funnels” mentioned in (iii). We exploit features (vii) and (viii) by imposing symmetry constraints as explained in Section 4.4. We make use of the proximity of low-energy basins of (iii) by “shaking” structures so that they fall into nearby minima, see Section 4.6. Following (ix), we also make extensive use of chemical understanding of the system, as described in Section 4.3.

Our approach is very simple as it requires very few parameters and is very easy to implement. The biases are largely controllable, understandable, and based on sound principles. The searches run very eficiently on modern parallel computers. Our experience with the primitive method has been that we can perform highly reliable searches for the global minimum with up to at least 12 atoms (of one or two species) and often more. When imposing constraints we can search successfully on much larger systems. Information from experiments, and chemical and structural information for the system in question or similar systems, and information generated by previous searches are combined to help design searches. The most successful approaches to searching are those which make the best use of the available information to bias the search towards finding the desired structures.

Our searches find many local minima, particularly if constraints are not imposed. As mentioned in Section 1, it is not only the ground state structure which is of interest, higher energy structures can also be important. For example, technologies such as molecular beam epitaxy (MBE) and Metal-Organic Chemical Vapour Deposition (MOCVD) allow controlled epitaxial growth of materials, which can result in structures far from equilibrium. Structure searching allows the discovery of many possible stable and metastable materials, which can then be ranked according to any property of interest such as the band gap or bulk modulus. In our work we emphasise the possibilities of discovering low-energy structures rather than designing structures with particular properties, because only low-energy structures can normally be synthesised.

Random structure searching also teaches us chemistry. For example, we threw hydrogen atoms (H) and oxygen atoms (O) in the ratio 2:1 into a box and relaxed, finding the most stable structures to consist of $\mathrm { H _ { 2 } O }$ molecules. Of course we expected this but, studying the higher-energy structures, we found other low-energy small molecules composed of H and O atoms [21].

## 3.1. Generating random structures

What do we mean by the term “random structure”? The atomic arrangements in real materials are not at all random because the diameters of atoms and the bond lengths between them lie within a rather small range of roughly 0.75 to 3 <sup>˚</sup>A. An assembly of atoms therefore has a “natural volume” which is proportional to the number of atoms present but only rather weakly dependent on the identities of the atoms and the external conditions. We start searches from fully-connected structures because separate fragments do not “see” each other and are unlikely to join up during relaxation. We adopt diferent procedures for generating initial structures for bulk solids, clusters and point defects in solids. Procedures can easily be devised for other purposes such as finding surface or interface structures, see figure 1.

## 3.2. Periodic solids

A random set of unit cell lengths $( a , b , c )$ and angles $( \alpha , \beta , \gamma )$ is chosen and the cell volume is renormalised to a random value within ±50% (or thereabouts) of a chosen mean volume. An appropriate mean volume can be determined from known structures composed of the same atoms, by adding up atomic volumes, or by relaxing a few “handmade” structures. The results are not very sensitive to the mean volume and range chosen. It turns out that a unit cell with very large or small angles can be transformed into an entirely equivalent unit cell with angles in the range $6 0 ^ { \circ } - 1 2 0 ^ { \circ }$ . The more compact transformed cells are helpful for choosing eficient grids for Brillouin zone integrations and in visualising structures. We transform to more compact cells whenever possible.

## 3.3. Clusters

To generate initial structures for clusters we choose a box/sphere of a reasonable size to enclose the cluster and insert the atoms at random, as in a calculation for a periodic solid. We then place the box/sphere inside a considerably larger unit cell and impose periodic boundary conditions. An example of searching in clusters is described in figure 2.

## 3.4. Point defects

We start from a supercell of the perfect host crystal. In our work on defects in diamondstructure semiconductors (see Section 8) we have mostly used 32-atom supercells, although some defects may require larger cells. We remove a few neighbouring atoms from the crystal to make a “hole”, into which we place at random the desired host and impurity atoms.

![](images/ca819747680585a2998ce078e5c85222b37221f6d0a5fd743457ebcac8e5f2d4.jpg)  
Figure 1. Iron clusters on graphene. A (non-magnetic) four-atom iron cluster of random shape was placed at a random position on top of a graphene sheet represented by a 24-atom supercell, and all the atomic positions were relaxed. The lowest energy structure obtained after relaxing 69 structures is shown. Note the distorted tetrahedron of the iron cluster and how well the iron cluster matches the graphene lattice.

## 3.5. Keeping atoms/molecules apart

Random structures may contain atoms which are very close together. Such occurrences are often harmless as the forces on the atoms are very large and they quickly move apart under relaxation. We have, however, sometimes encountered problems when transition metal atoms are nearly on top of one another which can make it very dificult to achieve self-consistency so that accurate forces cannot be obtained. A related problem occurs in searching for the structures of molecular crystals, where starting from randomly placed molecules can lead to unwanted chemical reactions. These dificulties can be avoided by rejecting starting structures in which atoms or molecules are too close. For very large systems the fraction of structures rejected will approach unity and a more eficient procedure should be used in which atoms or molecules are “nudged” apart.

![](images/bde22a21a3f4906313294012577b60742caa8e7ef5ea1543f9adccca81cd5156.jpg)  
Figure 2. Silicon clusters were generated by placing atoms randomly within a small box inside a large unit cell and relaxing within DFT. The algorithm generated the same lowest-energy structures obtained in previous DFT studies [22], including the two “magic” number clusters with seven and ten atoms. We also found many local minima. The highest-energy minimum for each cluster size is only about 0.25 eV per atom higher in energy than the minimum energy structure.

## 4. Biasing the searches

## 4.1. Choosing stoichiometries

Does element A react with element B to form the compound AB, or perhaps $\mathrm { A _ { 2 } B }$ , or $\mathrm { A _ { 2 } B _ { 3 } }$ etc., or is the compound $\mathrm { A _ { 2 } B _ { 3 } }$ unstable to the formation of $\mathrm { A _ { 2 } B + 2 B }$ , or 2AB $+ \textrm { B } ?$ These questions can be answered by determining the energies of the most stable structures of each compound, which allows the thermodynamically most stable state of a mixture of A and B to be determined. This problem involves searching a larger structure space than is required for determining the most stable structure of a particular stoichiometry, but it can be tackled by carrying out structural searches for a range of stoichiometries. Searching with a particular stoichiometry may give hints about more stable stoichiometries as phase separation can occur within the unit cell. We have often noticed such behaviour although the limited size of the cells means that calculations with other stoichiometries and cell sizes may be necessary to unambiguously identify phase separation. An example of searches over diferent stoichiometries is described in figure 17. The first source of bias in studying a system is therefore the choice of stoichiometries.

## 4.2. Choosing the number of units

When searching for crystalline phases of a given stoichiometry one does not a priori know how many formula units the primitive unit cell contains, and one should perform searches with diferent numbers of units. Searching using “usual” numbers of formula units, such as 2, 4, 6, and 8, will normally be an efective way to bias the search. However, it will preclude unexpected results, for example the 11 and 21 atom hostguest phases of aluminium (discussed in Section 8.15). We are fighting a computational cost that grows rapidly with system size and performing nearly exhaustive searches with more formula units rapidly becomes impracticable. Random structures are a perfectly reasonable starting point if one has no knowledge of the likely structures, but with a little thought one can often greatly improve the eficiency of the search by biasing it towards finding low energy structures. This makes it possible to perform more comprehensive searches with larger numbers of atoms.

## 4.3. Imposing chemical ideas

Extensive knowledge of the chemistry of a system is often available, even if we know little about the actual structures which are favoured. Under these circumstances one can use chemical ideas to bias the searching. We already mentioned the idea of choosing initial structures composed of molecular units, and other examples of imposing chemical ideas are discussed in Section 3. Even if the system is non-molecular it is often possible to use chemical units to increase the eficiency of the search. For example, if one is interested in structures of silicon dioxide one can make initial structures from O–Si–O units. This has the efect of making the densities of the Si and O atoms much more uniform than a random structure, which becomes increasingly important for larger system sizes, and biasing towards the correct bonding. Another important chemical idea is that of coordination number. For example, we can generate initial structures of carbon with $s p ^ { 2 }$ bonding by creating random structures and rejecting all those which are not 3-fold coordinated, as illustrated in figure 3.

![](images/bbe5e442d63c51ce3ae8428a78e1ca88a4c80b2a1a33da76de44acbf73951490.jpg)  
Figure 3. Left: A structure built by placing carbon atoms randomly within a small sub-box, subject to symmetry constraints. Random structures were generated and then screened to determine whether the atoms were three-fold coordinated. If not, the structure was rejected and another one was generated. Right: relaxation of this structure within DFT gave the well-known $\mathrm { C _ { 6 0 } }$ “buckyball”.

## 4.4. Imposing symmetry

As noted in Section 2, minima with very low or very high energies tend to correspond to symmetrical structures. Imposing a degree of symmetry on the initial structures and maintaining it during relaxation therefore eliminates a large amount of the PES while (hopefully) still allowing the global minimum energy structure to be found. We implement this strategy by searching randomly over all space groups with $N _ { s }$ symmetry operations. Such a search also allows structures to relax into space groups which are super-groups of those with $N _ { s }$ symmetry operations. Symmetry constraints have often been used in searching for crystalline polymorphs composed of small molecules such as the drug molecules developed within the pharmaceutical industry [23].

## 4.5. Using experimental data

We already mentioned in Sections 1 and 2 the possibility of using experimental data to bias a search. It may turn out that a powder difraction spectrum is obtained with quite a few well defined peaks which, however, are insuficient for a full structural determination. In such cases it is often possible to determine the dimensions of the unit cell and perhaps an indication of the most likely space groups from the data. Such information is extremely useful when performing a structural search, and an example of this type of constrained search is described in Section 8.8 for a high-pressure phase of ammonia monohydrate, and a test calculation for a dipeptide is illustrated in figure 4. Knowledge of the diferent space group frequencies, which we mentioned in Section 2, could also be used to bias searches.

## 4.6. Shaking

In Section 2 we encountered the idea that low energy basins may be clustered together. This motivates the “shake”, a random displacement of the atoms and, if appropriate, a random adjustment of the unit cell. Atomic displacements of a large fraction of a bond length have a reasonable chance of pushing the system into a nearby basin of attraction. We have also used shaking to look for distortions of structures into doubled (or larger) unit cells [24]. The shake is the same as a step in the basin hopping algorithm [25, 26, 27] (see also, Appendix A), although we have used it only with zero temperature and after considerable searching has already located low-energy structures. Shaking can also be integrated into searching strategies as in “relax and shake” (RASH), see Section 7.

![](images/bc086103694ce04c0cf19b2656f9f03437240f8263886bc6dc936dc0a53dea92.jpg)  
Figure 4. The crystal structure of the beta-L-aspartyl-L-alanine dipeptide is known experimentally. In this test we made structures from the experimental unit cell shown on the right and the $P 2 _ { 1 } 2 _ { 1 } 2 _ { 1 }$ space group of the crystal and the structure of the beta-L-aspartyl-L-alanine molecule (top left). Carbon atoms are shown in grey, oxygen in red, nitrogen in blue and hydrogen in white. A single molecule was placed randomly in the unit cell and the positions of the other three molecules were determined by the space group symmetry. The structure was rejected if two molecules overlapped and a new one was generated. Each non-overlapping structure was relaxed within DFT while maintaining the size and shape of the unit cell and the $P 2 _ { 1 } 2 _ { 1 } 2 _ { 1 }$ symmetry. The correct molecular packing (bottom left) was found after relaxing 18 structures.

A related idea is to calculate the harmonic phonon modes of a structure. The phonon modes at zero wave vector of a fully relaxed structure found from unconstrained random searching must be stable, and the structure must also be stable against elastic distortions. The phonon modes at non-zero wave vectors may, however, be unstable, so that the energy can be reduced by a distortion in a larger unit cell. Calculating the second derivatives of the energy to obtain the phonon frequencies and displacement patterns is expensive and we only perform such calculations on a few structures of interest after extensive searching. If unstable phonon modes are found then the energyreducing distortions of the corresponding phonon eigenvectors can be followed to find

more stable structures.

## 5. Have we found the global minimum?

The searching is not exhaustive and therefore we cannot be sure that we have found the global minimum. One way to gauge the quality of a search is to look for known “marker” structures (if available). We happily terminate searches when the same lowest-energy structure has been found several times. This criterion is reasonable because we relax a very wide range of initial structures. When we apply constraints to the initial structures and maintain them during the relaxation we obviously cannot obtain structures which violate the constraints. When we apply constraints to the initial structures but allow free relaxation we are biasing the search, presumably towards structures which obey the initial constraints, but also perhaps in ways which we cannot predict. When we bias a search it is important to understand as well as possible which parts of the PES are being excluded or de-emphasised. This allows the user to assess the strengths and weaknesses of a search and, if required, to design further searches. It is therefore important that the efects of the “knobs” of the search (the parameters which can be varied) are as transparent as possible. The simplicity of our searching procedures results in a relatively small number of understandable and useful knobs. This makes it easy to decide on appropriate values for any variable parameters of the search, so that costly trials are not required to optimise the search procedure.

## 6. Some technical aspects of the calculations

## 6.1. First-principles DFT calculations

DFT calculations are much more expensive than empirical potential ones and the number of structures whose energies may be evaluated is therefore greatly fewer. Many first-principles DFT codes are available, and we use the CASTEP package [28] which uses a plane wave basis set, periodic boundary conditions, and pseudopotentials. The code returns the total energy of a structure and the forces on the atoms and stresses on the unit cell. We use the forces and stresses to relax structures to the nearest local minimum in the PES. The second derivatives of the energy may be calculated by linear response or finite displacement methods [29], and although these methods are very useful in checking for unstable phonons/elastic distortions and in calculating thermal efects in stable structures, they are far too expensive to be used routinely as part of the search strategy.

## 6.2. Pseudopotentials

Accurate results at very high pressures can be obtained using pseudopotentials, but they must be constructed with suficiently small core radii and with the appropriate electrons treated explicitly. The pseudopotentials provided with standard codes may be inadequate at the high pressures we often work at. Lithium is an unusually dificult case. It is standard to treat all three electrons of lithium explicitly, but the pseudopotential core radii must still be small [30] in high-pressure studies. We use ultrasoft pseudopotentials [31] and find them to be accurate when the distance between neighbouring atoms is about equal to or greater than the sum of the core radii of the atoms. We recommend that pseudopotentials be tested for each application by generating them with diferent core radii and checking that energy diferences are accurate for the shortest inter-atomic distances that will be encountered. For some of the applications described in Section 8 we have treated some core and semi-core states explicitly. For example, we used pseudopotentials with 11 electrons treated explicitly for our work on aluminium [32] and 16 electrons for iron [33].

## 6.3. k-point sampling

We use quite good Brillouin sampling and basis sets when searching because we find that poor quality calculations can lead to strong biases. We have come across modulated phases when searching in metals which went away when we relaxed them further with denser k-point sampling. We use Monkhorst-Pack (MP) meshes of k-points [34] which are defined by choosing the smallest MP mesh for which the smallest separation between k-points is less than some distance $\Delta k$ . We often use $\Delta k = 2 \pi \times 0 . 0 7 \mathring { \mathrm { A } } ^ { - 1 }$ when searching and then perhaps $\Delta k = 2 \pi \times 0 . 0 3 ~ \mathrm { \AA ^ { - 1 } }$ when refining the structures and their energetics. We deform the k-point mesh with the changes in the cell shape and occasionally recalculate the integer parameters of the MP mesh.

## 6.4. Predicting stability over a range of pressures

In our high-pressure studies we search at constant pressure, although one can just as easily search at constant volume. A search at pressure $p _ { \mathrm { s } }$ may give many diferent structures. The structure with the lowest enthalpy $H ( p _ { \mathrm { s } } )$ is the most stable at $p _ { \mathrm { s } }$ , but diferent structures may be more stable at another pressure $p .$ To investigate this we can use the thermodynamic relation

$$
H (p) \simeq H (p _ {\mathrm{s}}) + (p - p _ {\mathrm{s}}) \left. \frac {d H}{d p} \right| _ {p _ {\mathrm{s}}} + \frac {1}{2} (p - p _ {\mathrm{s}}) ^ {2} \left. \frac {d ^ {2} H}{d p ^ {2}} \right| _ {p _ {\mathrm{s}}}\tag{3}
$$

$$
= H (p _ {\mathrm{s}}) + (p - p _ {\mathrm{s}}) V _ {\mathrm{s}} - \frac {1}{2} (p - p _ {\mathrm{s}}) ^ {2} \frac {V _ {\mathrm{s}}}{B _ {\mathrm{s}}} ,\tag{4}
$$

where $V _ { \mathrm { s } }$ and $B _ { \mathrm { s } }$ are the volume and bulk modulus at It may be possible to use the quadratic form of equation (4) with an empirical relationship between the bulk modulus and volume, but we have not explored this further. We have found the simple linear approximation

$$
H (p) \simeq H (p _ {\mathrm{s}}) + (p - p _ {\mathrm{s}}) V _ {\mathrm{s}}\tag{5}
$$

to be particularly convenient because the quantities required $( H ( p _ { \mathrm { s } } ) , p _ { \mathrm { s } } , V _ { \mathrm { s } } )$ are calculated for each relaxed structure obtained in a search. The data can then be used to estimate the stability regions of the diferent structures over a wide range of pressures, which gives the approach a “far sightedness”.

The application of equation (5) to two structures, A and B, found at $p _ { \mathrm { s } }$ is illustrated in figure 5. Equation (5) tells us that if $V _ { \mathrm { s } } ^ { \mathrm { A } } < V _ { \mathrm { s } } ^ { \mathrm { B } }$ then structure A will become more favourable with respect to structure B at $p > p _ { \mathrm { s } }$ and less favourable for $p ~ < ~ p _ { \mathrm { s } }$ . If B is more stable than A at $p _ { \mathrm { s } }$ a phase transition from B to A could occur at some $p \ > \ p _ { \mathrm { s } }$ . Equations (4) and (5) can be applied to results obtained in both constant volume and constant pressure calculations, although we often use a simple scatterdiagram representation in our constant pressure calculations, as explained in figure 6.

![](images/4e05192d83868f4640c62977828655bce40ec38194101849bac80a4ea53ce2dd.jpg)  
Figure 5. The solid lines show the variation of the enthalpy H with pressure $p$ for two phases A and B. The search is performed at pressure $p _ { \mathrm { s } }$ and the phase transition from B to A occurs at pressure $p _ { \mathrm { t } }$ . The enthalpies predicted by the linear approximation of equation (5) are shown as dashed lines. The linear approximation gives a transition pressure close to $p _ { \mathrm { t } }$

## 7. Lessons from searching with simple potentials

This review is concerned with searching for structures using first-principles electronic structure calculations, but the much lower cost of computing with simple inter-atomic potentials allows more detailed investigations of the PES and searching algorithms. Figure 7 shows data for the variation of the mean number of attempts required to find the global minimum-energy structure, $n _ { a }$ , with the number of atoms per unit cell, N. The mean numbers of attempts were obtained by relaxing many structures. The probability $P ( n )$ of first obtaining the global minimum after n attempts follows a geometric distribution which, if the probability of obtaining the global minimum in one attempt is small, tends to an exponential distribution,

$$
P (n) \simeq \frac {1}{n _ {a}} \exp (- n / n _ {a}).\tag{6}
$$

![](images/9d49c99e31f44721ba6632d5ae85a4736d9be750a563334b907f13a5f1b55400.jpg)  
Figure 6. Scatter plot of the relative enthalpies against volume for a search at $p _ { \mathrm { s } }$ $= 1 \ \mathrm { G P a }$ with 4 silicon atoms $\mathrm { p e r }$ cell. Both the enthalpies and volumes are given for 4 atoms. The diamond structure (cd) is the most stable at this pressure and was found 49 times from a total of 1000 relaxed structures. The positions of the observed high-pressure phases [35], beta-Sn, Imma, sh (simple hexagonal) and Cmca-like, are also indicated on the figure. The hexagonal-close-packed (hcp) and face-centred-cubic (fcc) phases which are observed in experiments at pressures beyond the Cmca phase [35] were not found in the searches and we presume they are mechanically unstable at 1 GPa. Equation (5) shows that the stable phases can be found by drawing lines underneath the data points as shown in the figure. The stable phases at pressures greater than 1 GPa can then be read of the figure as those through which the dotted lines pass, and it can be seen that these are the experimentally observed ones at positive pressures where the dotted line has a negative slope. The slope of the line joining the cd and beta-Sn phases corresponds to a pressure of about 10 $\mathrm { G P a }$ , which is similar to the coexistence pressure [35]. The phases above the dotted lines are not the most stable at any pressure. The $P 6 _ { 3 } /$ mmc phase difers from cd only in the stacking of layers.

The mean number of attempts required to find the global minimum is therefore

$$
\int_ {0} ^ {\infty} n P (n) d n = n _ {a}.\tag{7}
$$

The variance of the mean is

$$
\int_ {0} ^ {\infty} n ^ {2} P (n) d n - \left(\int_ {0} ^ {\infty} n P (n) d n\right) ^ {2} = n _ {a} ^ {2},\tag{8}
$$

which is large when it takes many attempts to find the global minimum.

We have investigated the PES of systems described by some simple inter-atomic potentials. We first studied the LJ potential which has been widely studied as a model of weakly interacting atoms. Results for LJ systems are universal because the potential contains only an energy and a length scale. We searched for the hcp ground state of LJ solids with diferent number of atoms N in the unit cell using RSS (AIRSS without the $\ " \mathrm { A I } ^ { \prime \prime } \big )$ and relaxing “random sensible structures” as described in Section 3.1. Our results are shown in figure 7, where the black dots give the mean number of attempts $n _ { a }$ to find the ground state hcp structure for N = 2, 4, 8, 16, 32, 64, and 128 atoms. The value of $n _ { a }$ varies approximately linearly with N up to $N = 1 2 8$ . As well as the hcp ground state, we found the fcc structure and other stackings of close-packed layers, and structures containing vacancies and line and planar defects. Note that it is slightly easier to find the ground state structure with 4 atoms than with 2. We also performed unconstrained searches using the sequence $N = 6$ , 12, 24, 48, and 96 atoms, which gave similar results but with a slightly smaller slope.

The fraction of times the ground state structure is found by relaxing randomly chosen structures is equal to the fraction of the total volume of structure space occupied by the ground state structure. A periodic solid with a unit cell volume of about $N a ^ { 3 }$ has a structure-space volume of roughly $( N a ^ { 3 } ) ^ { N }$ . The almost linear variation of the LJ $\mathrm { A } _ { \mathrm { n } }$ curve in figure 7 shows that the volume of structure space occupied by the hcp structure must increase very rapidly with N up to $N = 1 2 8$ atoms. Increasing the number of atoms in the unit cell allows more freedom to relax into the ground state. Beyond $N = 1 2 8$ the mean number of attempts required to find the ground state starts to increase more rapidly, making it costly to obtain accurate statistics, although we were able to find the hcp structure with 256 and 512 atoms.

We speculate that, for $N > 1 2 8$ , widely separated regions of the unit cell tend to become independent and the mean number of attempts required to find the ground state increases rapidly with cell size, possibly exponentially. This implies that the fraction of the volume of structure space occupied by the hcp ground state falls very rapidly for $N > 1 2 8$ . Oganov and Glass [36] tested their evolutionary algorithm (EA) on LJ solids, but they did not find the hcp ground state structure with 256 or 512 atoms.

We have studied the performance of RSS using other potentials which have diferent inter-atomic bonding and more than one atomic species. We considered an AB compound with inter-atomic potential [32]

$$
V _ {i j} (r) = \left(\frac {\sigma_ {i j}}{r _ {i j}}\right) ^ {1 2} - \beta_ {i j} \left(\frac {\sigma_ {i j}}{r _ {i j}}\right) ^ {6},\tag{9}
$$

where $\sigma _ { \mathrm { A A } } = 2 , \sigma _ { \mathrm { B B } } = 1 . 7 5 , \sigma _ { \mathrm { A B } } = ( 2 + 1 . 7 5 ) / 2 , \beta _ { \mathrm { A A } } = - 1 , \beta _ { \mathrm { B B } } = - 1 , \beta _ { \mathrm { A B } } = 1 .$

This potential models an ionic compound whose ground state has the NaCl structure.

![](images/cdf9de736473adaa219afc50ee9753840ab486e71aff46ba72d6b8a385b8f67d.jpg)  
Figure 7. Data for the mean number of attempts (number of relaxed structures) required to find the ground state hcp structure of the LJ solid (labelled $\mathrm { A } _ { N } )$ and the ground state $\mathrm { N a C l }$ structure of an “ionic” solid described by the inter-atomic potential of equation (9) (labelled $\mathrm { A } _ { N / 2 } \mathrm { B } _ { N / 2 } )$ . We used random starting structures and unconstrained searching for the LJ solid. The ionic solid was studied with unconstrained searching, and with symmetry constraints consisting of 2, 4, or 8 spacegroup symmetry operations (s.o.). Structures with 2 space group operations were generated by (i) choosing a space group randomly from those with 2 operations (ii) choosing the positions of $N / 2$ atoms randomly and generating the positions of the other atoms using the symmetry operations. For both the LJ and ionic potentials, the initial cell volumes were renormalised to a random value within ±50% of the equilibrium volumes of the global minimum energy structures. The 66% confidence intervals correspond to about ±10 for the largest values of $n _ { a }$ and much smaller uncertainties for the other data.

The LJ potential and the “ionic” LJ potential of equation (9) were truncated at particle separations of $2 . 5 ~ \sigma _ { i j }$ . Figure 7 shows data for unconstrained searches and for constrained searches where we impose 2, 4, or 8 symmetry operations. The ground state NaCl structure is found with very few attempts at small N, whether or not symmetry is imposed but, for the unconstrained search, it “takes of” very rapidly at larger N.

Imposing symmetry constraints dramatically reduces $n _ { a }$ at large $N .$ , so that the global minimum can on average be found in many fewer attempts. The values of $n _ { a }$ obtained for the ionic system with $N < 6 4$ are much smaller than for the LJ system. We speculate that this is because structures with adjacent atoms of the same type are likely to be unstable, so that the number of stable structures is smaller than for the LJ system. The value of $n _ { a }$ increases rapidly for $N > 6 4$ . We believe this arises from the strong repulsion between like atoms, which reduces the freedom of the structures to relax, implying that the volume of structure-space occupied by the ground state is increasing very much less rapidly than the size of the structure space itself.

We saw that it was rather easy to find the global minimum of the LJ solid, but it turns out that clusters are much more challenging because they exhibit geometrical frustration due to the presence of surface and bulk material. We performed searches for the LJ26, 38, 55, 75, 98, 100, and 150 clusters. LJ26 and 55 are easy systems, LJ38 and 75 have double funnels and are more dificult systems, LJ98 is also a dificult system, and while LJ100 and LJ150 do not have intrinsically dificult PES, they are quite large. We were able to find the global minima of LJ26, 38, and 55 fairly easily with RSS and, with some efort, LJ100, but we did not find the global minima of LJ75, 98, or 150.

RSS is the simplest possible searching algorithm as it contains no variable parameters. Parameters can be added to the algorithm and their values optimised for a particular set of systems. The modified algorithm may work eficiently for these systems and others, but the cost of optimising the parameters can be large. Our aim is therefore to choose a few variable parameters which give substantial eficiency gains over a wide variety of systems. A simple two parameter extension of RSS is to “shake” each relaxed structure a number of times with some mean amplitude, see Section 4.6. If a lower energy minimum is found then the shake procedure is repeated. Leary [37] has shown that this algorithm works quite well for LJ clusters. We chose reasonable values of the two parameters of this RASH algorithm (see Section 4.6) for LJ clusters and were able to find the global minimum of each cluster listed above, although lengthy runs were required for LJ75 and 98 and, to a lesser extent, LJ150. Adding a third parameter which allows the occasional acceptance of moves to higher energy minima leads to a basin hopping algorithm [25, 26, 27]. One can improve the eficiency for LJ systems by adding more parameters such as sophisticated types of atomic displacement, but optimising the parameters will become more costly and the eficiency for other types of system may well decline. In our searches we prefer to make extensive use of symmetry constraints and prepare initial structures using chemical units etc., as described in Section 4. These powerful ideas are widely applicable and using them does not involve optimising parameters.

## 8. Survey of AIRSS calculations to date

## 8.1. Silane:

In our first AIRSS paper we studied high pressure phases of silane $\mathrm { ( S i H _ { 4 } ) }$ [38]. This group IVB hydride is a metastable compound under ambient conditions, but above about 50 GPa it becomes stable against decomposition into its elements. Our work was motivated by a theoretical study [39] which used chemical intuition to predict interesting high pressure non-molecular phases of silane. We found more-stable phases, most notably an insulating phase of $I 4 _ { 1 } / a$ symmetry, shown in figure 8, which was the most-stable structure from about 50 GPa to over 200 GPa. Each Si atom is bonded to eight H atoms which form bridges between neighbouring Si atoms. Each of the Si and H sites are equivalent in this high-symmetry structure. All of the bonds are electrondeficient three-centre-two-electron “banana” bonds, similar to those linking the boron atoms in diborane $\mathrm { ( B _ { 2 } H _ { 6 } ) }$ . Interestingly, Feng et al [39] predicted structures with some Si-H-Si banana bonds, and their chemical intuition was essentially correct, but our structure is totally bananas. The $I 4 _ { 1 } / a$ phase has subsequently been observed in $\mathrm { x - }$ ray difraction studies [40] and its insulating behaviour was verified. We also found a slightly-less-stable phase of I<sup>¯</sup>42d symmetry only 0.1 eV per $\mathrm { S i H _ { 4 } }$ unit above $I 4 _ { 1 } / a$ at 100 GPa. The I<sup>¯</sup>42d phase of silane has also been identified in experiments by Degtyareva et al [41]. An impressive debut for AIRSS!

## 8.2. Aluminium hydride:

The silane studies were motivated by the quest for metallic hydrogen. Although metallic hydrogen has been formed fleetingly in shock wave experiments and must exist within planets such as Jupiter, it has not been produced in static compression experiments, where it could be studied in detail. Hydrides have been thought of as containing “chemically pre-compressed” hydrogen which might become metallic at pressures achievable in diamond anvil cells and might exhibit phonon-mediated hightemperature superconductivity [42]. The group IVB hydrides contain 80% hydrogen atoms, but the group IIIB hydrides contain nearly as much (75%). We studied aluminium hydride $\mathrm { ( A l H _ { 3 } ) }$ and predicted the stability of a metallic $P m \bar { 3 } n$ phase at pressures readily achievable in diamond anvil cells [43]. The structure of the Pm<sup>¯</sup>3n phase is illustrated in figure 9. Hydrogen atoms are considerably more electronegative than aluminium ones, so the electron density on the hydrogen atoms is large, which suggests that the high-frequency hydrogen-derived phonon modes could provide substantial electron-phonon coupling and promote superconductivity. However, the Pm<sup>¯</sup>3n phase of $\mathrm { A l H _ { 3 } }$ is a semimetal at the transition pressure with a relatively small electronic density of states at the Fermi energy, which strongly militates against superconductivity. $P m \bar { 3 } n$ develops a band gap on further compression but, on the other hand, reducing the pressure increases the density of states at the Fermi energy which would promote superconductivity. The semi-metallic $P m \bar { 3 } n$ phase was subsequently observed in highpressure x-ray difraction experiments [44], but it was not found to be a superconductor.

![](images/7ca89045a8d5632aba7e4c8d9c6df88099716d3dcfd203d4f2418a23772cd2b7.jpg)  
Figure 8. The $I 4 _ { 1 } / a$ structure of silane (left) and the slightly less stable I<sup>¯</sup>42d structure (right). Silicon atoms are shown in gold and hydrogen atoms are in white. All of the bonds in $I 4 _ { 1 } / a$ and I<sup>¯</sup>42d are of the Si–H–Si type. Both phases were subsequently found experimentally.

## 8.3. Hydrogen:

Pure hydrogen has been compressed to over 300 GPa in a diamond anvil cell [45], but it stubbornly remains insulating. It is expected that a non-molecular and presumably metallic phase will become stable somewhere in the range 400-500 GPa [46], and such pressures will probably be achieved in static experiments in the near future. The metallic phase is expected to be a high-temperature superconductor, perhaps even a room-temperature superconductor. The structure of the low-pressure phase I of solid molecular hydrogen is well established [47]. Phase II is stable above 110 GPa, and probably consists of molecules arranged on a distorted close-packed lattice, and a molecular phase III of unknown structure appears above 150 GPa. Our AIRSS studies [48, 49] have shown there to be several candidate structures for phase II consisting of packings of molecules on distorted hexagonal-close-packed lattices. These structures are almost degenerate in enthalpy and quantum motion of the protons could mean that several significantly diferent local molecular configurations contribute to the overall structure of phase II. Prior to our work, the DFT phase diagram showed a transition to a metallic phase below 200 GPa, in strong disagreement with experiment. We predicted new insulating molecular phases which are stable up to pressures well above 300 GPa.

![](images/9bd3d210ad090d23823894dff297fa1b59f4868f25c555b89e42d67d02c97161.jpg)  
Figure 9. The Pm<sup>¯</sup>3n phase of aluminium hydride. The Al cations are shown in purple and the H anions are in white. The linear chains of H atoms can clearly be seen. This structure is also adopted by niobium stannide $\mathrm { ( N b _ { 3 } S n ) }$ which is a superconductor used in high magnetic field applications.

In particular, the predicted vibrational properties of our $C 2 / c$ molecular phase (which has 24 atoms in the primitive unit cell and is shown in figure 10) agree with the available experimental data for phase III [48].

## 8.4. Nitrogen:

The phase diagram of nitrogen has been much studied, with a number of apparently stable and metastable molecular phases having been reported [52, 53, 54], although their structures are mostly unknown. We found a new class of molecular structures which we predicted to be more stable than previously suggested ones over a wide range of pressures [55], see figure 11. The dissociation energy of a nitrogen molecule is more than twice that of a hydrogen molecule, and yet nitrogen molecules dissociate at far lower pressures [56]. The reason for this is simply that nitrogen atoms can form up to three covalent bonds so that molecular, polymeric and dense framework structures are possible, whereas a hydrogen atom can form only one covalent bond. The structure of the high-pressure singly-bonded “cubic gauche” phase formed on molecular dissociation was in fact predicted using DFT calculations [57] over a decade before it was observed experimentally [58], a triumph for chemical intuition. Computational searches for the phases beyond cubic gauche have also been performed [55, 59]. Ma et al [59] used DFT and a genetic algorithm to predict the phase beyond cubic gauche to be a singly-bonded layered structure of Pba2 symmetry with 16 atoms in the primitive unit cell. This structure is slightly more favourable than the very similar $P \bar { 4 } 2 _ { 1 } m$ structure we found with 8 atoms. Unfortunately we did not perform searches with more than 12 atoms, so we could not have found the P ba2 phase. This serves as a warning to all searchers - there could always be a better structure in a larger unit cell.

![](images/c32d0f7692047be436de1060f65b95d012f4c2fdb0cad7cefbbfc8fdf1bd9961.jpg)  
Figure 10. A slice through the charge density of a layer of the $C 2 / c$ molecular hydrogen phase which we predicted to be the most stable in the pressure range 105–270 GPa [48]. Note that the two ends of the molecules are inequivalent so they have dipole moments and the crystal has infra-red (IR) active vibron modes. The calculations show intense IR vibron activity with strong absorption peaks which are close in frequency and would appear as a single peak in experiments [48]. The IR activity of the strong IR active vibrons in $C 2 / c$ increases with pressure, as is observed in phase III [50]. The variation with pressure of the strong IR peak and the Raman active vibron frequency of $C 2 / c$ are in good agreement with experiment [51].

![](images/1311bc79748949546e2ab3c595aaf3141255998d35a3b5fc735591d60962b762.jpg)  
Figure 11. The $P 4 _ { 1 } 2 _ { 1 } 2$ molecular phase of nitrogen which we predict to be the most stable from ∼9.5 GPa up to molecular dissociation at about 56 GPa [55].

## 8.5. Polymeric Nitrogen:

The “polymeric” nitrogen mentioned above can in fact be recovered to ambient conditions as a metastable high-energy-density material (HEDM) [58]. The experimental material is amorphous and is far too unstable to be a useful HEDM. An ordered phase could, however, be significantly more stable. We therefore set out to find the most stable non-molecular phase of pure nitrogen at zero pressure. When we performed searches close to zero pressure we almost always obtained structures containing $\mathrm { N _ { 2 } }$ molecules, so we searched at 50 GPa instead, where molecular, polymeric and framework structures are almost degenerate in enthalpy, and then studied the most promising structures at zero pressure. Our best structures are polymers consisting of $\mathrm { N } _ { 5 }$ rings linked by a bridging atom, see figure 12. At zero pressure this structure is about 0.09 eV per N atom lower in energy than the previous best non-molecular nitrogen crystal structure, which is the Cmcm phase predicted by Mattson et al [60, 61]. The molecular structures are about 1 eV per atom lower in energy. We calculate our polymer to be semiconducting with a band gap of about 1.6 eV. Joining up the ends of such a nitrogen polymer with four $\mathrm { N } _ { 5 } \mathrm { N }$ units costs very little energy and results in a porphin-type structure, which can bind species such transition metal atoms at its centre. Alternatively one could add H atoms to the polymer and porphin-type structures to saturate the bonding. The cyclic $\mathrm { N } _ { 5 } ^ { + }$ ion, which is the cation of the key element of our polymer, has already been synthesised, and it does not seem unreasonable that the polymer or porphin-type structure could be synthesised.

![](images/841df367a2d5328d44c224ae5fd12dda3ce46515976a8290710e6be665cf118a.jpg)  
Figure 12. Nitrogen polymer chain consisting of $\mathrm { N } _ { 5 }$ rings linked by a bridging N atom. Packings of these polymers had the lowest energies at zero pressure of all the non-molecular phases of nitrogen we found.

## 8.6. Water:

Our work on structures of $\mathrm { H _ { 2 } O }$ [21] was motivated by an experimental study [62] in which a new metastable form of $\mathrm { H _ { 2 } O }$ was synthesised. Mao et al subjected water to an applied pressure of about 20 GPa and 10 keV x-ray radiation for many hours within a diamond anvil cell, producing a crystalline phase which does not consist of water molecules. Mao et al [62] concluded that they had synthesised an alloy of $\mathrm { O _ { 2 } }$ and $\mathrm { H _ { 2 } }$ molecules. We performed a AIRSS study at 20 GPa, finding that the structures obtained consisted almost entirely of weakly bonded $\mathrm { H _ { 2 } O , H _ { 3 } O , H _ { 2 } O _ { 2 } , H _ { 2 } O H \cdot \cdot O H , H _ { 2 } }$ , and $\mathrm { O _ { 2 } }$ species. O–H bonds are the most energetically favourable at 20 $\mathrm { G P a } .$ , so that the most stable phases consist of $\mathrm { H _ { 2 } O }$ molecules and the highest enthalpy metastable phases consist of an “alloy” of $\mathrm { H _ { 2 } }$ and $\mathrm { O _ { 2 } }$ molecules (rocket fuel!). We argued [21] that the experimental x-ray difraction, energy loss, Raman spectroscopy and other data were best rationalised not by an $\mathrm { H _ { 2 } / O _ { 2 } }$ alloy but by a much more stable mixture of $\mathrm { H _ { 3 } O , O _ { 2 } }$ and $\mathrm { H _ { 2 } }$ species, no doubt containing amounts of the other low-enthalpy species.

## 8.7. Ammonia:

Compressed ammonia $\left( \mathrm { N H } _ { 3 } \right)$ plays a significant role in planetary science. Ammonia forms hydrogen-bonded solids at low pressures, but we predict that at high pressures it will form ammonium amide ionic solids [63]. These structures, consisting of alternate layers of ammonium cations $\left( \mathrm { N H _ { 4 } ^ { + } } \right)$ and amide $\left( \mathrm { N H } _ { 2 } ^ { - } \right)$ anions are expected to be stable over a wide range of pressures readily obtainable in diamond anvil cells, although experimental verification of our prediction is still lacking. The ionic Pma2 phase, which is illustrated in figure 13, is predicted to be stable above 90 GPa. The driving force for the proton transfer reaction is that the ionic solid is substantially denser than the molecular one. The proton transfer costs energy under ambient conditions, but at high pressures the cost is overcome by the lower value of the $p V$ term in the enthalpy. A proton transfer between water molecules, forming OH<sup>−</sup> and $\mathrm { H _ { 3 } O ^ { + } }$ ions, costs more energy than in ammonia and water molecules pack better than ammonia molecules, so that proton transfer is not predicted to occur in compressed water. Proton transfer is even more favourable in water/ammonia mixtures which are expected to form OH<sup>−</sup> and $\mathrm { N H _ { 4 } ^ { + } }$ ions at moderate pressures [64].

## 8.8. Ammonia monohydrate:

The properties of compressed ammonia monohydrate $\left( \mathrm { N H _ { 3 } \cdot H _ { 2 } O } \right)$ are of direct relevance to models of the formation of Titan, Saturn’s largest moon. Fortes and coworkers performed neutron difraction experiments under pressure which yielded the unitcell parameters and the candidate space groups (Pcca, Pnca and Pbca) of phase II of ammonia monohydrate, which is formed at pressures of a few tenths of a GPa [65, 66]. The cell parameters indicated that the unit cell contains 16 $\mathrm { N H _ { 3 } \cdot H _ { 2 } O }$ formula units, giving a total of 112 atoms. We performed AIRSS calculations using the experimental unit cell with the further assumption that the crystal consisted of weakly hydrogen-bonded $\mathrm { N H _ { 3 } }$ and $\mathrm { H _ { 2 } O }$ molecules. Each of the candidate space-groups contains eight symmetry operations, so the asymmetric unit contains two formula units. The initial structures were generated by inserting two $\mathrm { { H _ { 2 } N H \cdot \cdot \cdot O H _ { 2 } } }$ units at random, generating the rest of the structure using the symmetry operations and rejecting initial configurations in which the molecules overlapped strongly. Searches were performed using each of the three candidate space groups, and the lowest enthalpy structure was obtained with space group Pbca, see figure 14, which allowed a refinement based on the original data to be performed. These results motivated new experiments which yielded difraction data which, with additional insights from our predicted structure, were of suficient quality to allow a full structural determination. A structure of space group Pbca was determined whose hydrogen bonding network is almost identical to that of the computationally-derived structure [65, 66]. Subsequent DFT calculations have shown that the experimentally determined structure is about 0.01 eV per seven-atom formula unit lower in enthalpy than the theoretically predicted one [67]. This project shows the power of constrained searches. The size of the parameter space was enormously reduced by using the cell parameters and candidate space groups from experiment and the $\mathrm { { H _ { 2 } N H \cdot \cdot \cdot O H _ { 2 } } }$ unit assumed on chemical grounds. One can never be sure when it is safe to stop searching, and in this case the search was terminated before the correct structure was found. It would certainly have been possible to carry out many more searches in which the correct structure might well have been found, but the experimental determination made this redundant. This project is a nice example of synergy between experimental and computational structure determination.

![](images/6c06625280e8961937a1fb5f7d0353d6245ac39c75bd8e3aaf15f37ac3424619.jpg)  
Figure 13. The ionic Pma2 phase of ammonia is predicted to be stable above 90 GPa and consists of alternate layers of $\mathrm { N H _ { 4 } ^ { + } }$ and $\mathrm { N H _ { 2 } ^ { - } }$ ions. This view shows the three layers of the crystal structure. The top layer consists of $\mathrm { N H _ { 2 } ^ { - } }$ ions with orientation , the second layer consists of tetrahedrally bonded $\mathrm { N H _ { 4 } ^ { + } }$ ions and bottom layer consists of $\mathrm { N H _ { 2 } ^ { - } }$ ions with orientation

## 8.9. Graphite intercalation compounds:

Superconductivity was observed in some graphite intercalation compounds (GICs) in the 1960s. Interest in GICs was rekindled by the discovery of substantial superconducting transition temperatures in $\mathrm { C _ { 6 } C a }$ and $\mathrm { C _ { 6 } Y b }$ which increase with pressure [68, 69]. The occupation of an inter-layer state is correlated with the occurrence of superconductivity [70].

![](images/a1880ba105f1ac5479831c48fc93a63c7cd7f7ddce256dc690bcc95d63641d30.jpg)  
Figure 14. The structure of phase II of ammonia monohydrate predicted using AIRSS. Oxygen atoms are shown in red, nitrogen atoms in blue, and hydrogen in white. The dashed lines indicate close contacts between the molecules. The structure illustrated above and the structure obtained from the neutron difraction data are very similar and both have P bca symmetry, but they have slightly diferent proton orderings.

Cs´anyi et al [71] searched for low-enthalpy structures of $\mathrm { C _ { 6 } C a }$ under pressure. Energetically competitive structures were found at low pressures in which the sixmembered rings of the graphene sheets buckle to accommodate Ca atoms within the troughs. Stone-Wales bond rotations [72] within the graphene sheets become favourable at higher pressures, leading to structures with five-, six-, seven- and eight-membered rings, with the Ca atoms sitting within the larger-diameter rings, see figure 15. The occurrence of large rings accommodating the intercalate atoms might be a general features of highly-compressed GICs, and suggests a route to synthesising novel layered carbon structures.

## 8.10. Hypothetical group IVB clathrate:

AIRSS produces many structures and the metastable ones are often interesting. Looking at the results of a search on carbon we noticed a low-density high-symmetry $s p ^ { 3 } \mathrm { - }$ bonded structure which was unfamiliar to us [73]. This structure (figure 16) has a six-atom primitive unit cell with all atoms equivalent, and it is chiral, so that it cannot be superimposed on its mirror image. We have named this the “chiral framework structure” (CFS). It is only 112 meV per atom higher in energy than carbon diamond, while in silicon it is 53 meV per atom higher in energy than the diamond structure [73]. Further investigation revealed it to be the elemental analogue of a zeolite-type structure and it is also related to clathrate structures. Recently we have been made aware that DFT calculations for the CFS in silicon and germanium had previously been reported by Conesa [74], who obtained similar values for the energy diferences from the diamond structures. Clathrate structures of several diferent types have been synthesised consisting of silicon, germanium and tin (but not carbon) [75, 76]. The synthesis can only be performed by including “guest” atoms such as Na, K, Rb, Cs or Ba, which act as templates for the self-assembly of the nano cages forming the structures, although in some cases the guest atoms can largely be removed. The clathrate II structures of silicon and carbon are calculated to be about 52 meV per silicon and 72 meV per carbon atom higher in energy than the corresponding diamond structures. Considering that the silicon clathrate II structure has been synthesised [77], might it be possible to synthesise the silicon CFS? A suitable template would have to be found, but it is an intriguing possibility.

![](images/d1a4b68c98dcfab6789a0a41f9d19ad18a0319c98e21cc59d189708ae1ea4a36.jpg)  
Figure 15. A $\mathrm { C a C _ { 6 } }$ graphite intercalation compound of Cmmm symmetry. The carbon atoms are shown in grey and the calcium atoms in green. In the Cmmm structure the hexagonal rings of the graphene sheets are replaced by five- and eightmembered carbon rings. This phase is very favourable at high pressures because the cost of the Stone-Wales bond rotations is ofset by a large volume reduction as the metal ions are accommodated within the larger rings [71].

## 8.11. Tellurium dioxide:

Metal dioxides with large cation radii often form cotunnite phases under high pressures, and presumably these transform to post-cotunnite structures at higher pressures. Tellurium dioxide $\left( \mathrm { { T e O } _ { 2 } } \right)$ is apparently the only dioxide in which a post-cotunnite phase has been observed [78], and it is therefore a candidate for the post-cotunnite structure of other metal dioxides. Unfortunately the quality of the x-ray difraction data obtained by Sato et al for post-cotunnite $\mathrm { T e O _ { 2 } }$ was insuficient to allow a structural determination, although it was possible to eliminate the known post-cotunnite structures of dihalides [78]. Our AIRSS study [79] found a transition to a post-cotunnite phase of $\mathrm { T e O _ { 2 } }$ at 130

![](images/e04edd1737ff0094162395f7d09620ad7b230f572a17cf96507da59db6120f00.jpg)  
Figure 16. View of the “chiral framework structure” (CFS) along the axis of the helices [73]. The CFS is a low-energy hypothetical structure of group IVB elements which is only a little higher in energy than the diamond structure. The CFS has six atoms per primitive unit cell which are all equivalent by symmetry. The atoms are arranged in five-membered rings and are four-fold coordinated. The CFS has three bond angles slightly smaller than the perfect tetrahedral angle of $1 0 9 . 5 ^ { \circ }$ and one bond angle of about 125<sup>◦</sup>. The structure consists of a hexagonal packing of helices which are crosslinked to satisfy four-fold coordination. The helices all twist either to the left or right, so that the crystal is chiral and cannot be superimposed on its mirror image.

GPa, which is a little higher than the experimental transition pressure of 80-100 GPa. The calculated x-ray difraction data for the predicted phase of $P 2 _ { 1 } / m$ symmetry is in reasonable agreement with experiment. Interestingly we found that the cotunnite phase shows re-entrant behaviour, becoming more stable than $P 2 _ { 1 } / m$ again above 260 GPa. We tried our $P 2 _ { 1 } / m$ structure in other metal dioxides but it was never the most stable phase [79]. Higher quality x-ray difraction data are required to test our identification of the $P 2 _ { 1 } / m$ structure as post-cotunnite $\mathrm { T e O _ { 2 } }$

## 8.12. Lithium-beryllium alloys:

AIRSS was adopted by Feng et al [80] for exploring lithium-beryllium (Li-Be) alloys under pressure. These elements are immiscible under ambient conditions, but the calculations show they can react under pressure, with LiBe<sub>2</sub> becoming more stable than the separated elements above about 15 GPa, and $\mathrm { L i _ { 3 } B e }$ , LiBe and $\mathrm { L i B e _ { 4 } }$ having regions of stability at higher pressures. The electronic structure of the most stable LiBe compound shows two-dimensional character, with a characteristic step-like feature at the bottom of the valence band. The changes in the electronic structure which allow the formation of Li-Be alloys under compression arise from overlap of the Li 1s core electrons which leads to charge transfer towards the Be atoms.

In this work [80] the relative stabilities of the diferent stoichiometries was displayed using a “convex hull” diagram. An example of a convex hull diagram constructed using data obtained from our random searches for the Li-H system is shown in figure 17.

![](images/e2c2e3fbdd434d6cd43a8a2c544aed9688606f2db3bd3bdd6aa6bf96b31012a4.jpg)  
Figure 17. Zurek et al have found that $^ { 6 6 } \mathrm { a }$ little bit of lithium does a lot for hydrogen”[81]. In more extensive variable stoichiometry searches we find that even less lithium will do the trick of “metallising hydrogen”. We determined the low enthalpy structures of $\mathrm { L i H } _ { 2 n }$ for $n = 3 - 1 0$ at 100 GPa using AIRSS, displaying the results on a convex hull. $\mathrm { L i H _ { 1 6 } }$ (shown) is stable against decomposition into $\mathrm { L i H _ { 8 } }$ and $\mathrm { H _ { 2 } }$ . It is metallic and is based on a body-centred-tetragonal (bct) packing of lithium atoms “coated” in $\mathrm { H _ { 2 } }$ molecules. The structure of $\mathrm { L i H _ { 1 6 } }$ is given in Appendix B. We have found similar structures for Na, K, Rb and Cs at lower pressures.

## 8.13. Lithium:

One of the surprises in high pressure physics in recent years has been the discovery that sp-bonded elements often adopt complex non-close-packed structures under suficient compression. The ionic cores take up a larger fraction of the total volume under pressure and some of the valence charge is pushed away from the atoms and into interstitial regions forming “blobs” which are rather isolated from one another. The resulting structure can be thought of as an “electride” in which the interstitial electrons are the anions. The valence electronic energy bands consequently become narrower than the free-electron bands [82, 83]. Lithium (Li) adopts the fcc structure under ambient conditions, but it transforms to a three-fold coordinated structure at about 40 GPa [84]. We searched for structures of Li at high pressures, finding two new candidate phases of P bca and Aba2 symmetry which are predicted to have small regions of stability around 100 GPa [30] and are distortions of the Cmca-24 structure found in a previous theoretical study [85]. All of these structures have substantial dips in their electronic densities of states (e-DOS) around the Fermi level. This is consistent with, but does not fully explain, the significant increase in electrical resistivity and change in its temperature dependence near 80 GPa observed by Matsuoka and Shimizu [86]. The occupied valence bandwidths of the Pbca, Aba2 and Cmca-24 phases are substantially narrower than the corresponding free-electron values, demonstrating their electride nature. The low (threefold) coordination number of these structures arises from Jahn-Teller-like distortions which lower the e-DOS around the Fermi level, and we predicted that the coordination will increase to four-fold above about 450 GPa [30], with the diamond structure, see figure 18, becoming stable above ∼500 GPa. A first-principles study was also performed by Yao et al [87], who found similar results using random structure searching and an evolutionary algorithm. Overall we are, however, left with the impression that there are many nearly-degenerate structures around 100 GPa, and more twists in the story of compressed Li are likely.

## 8.14. Boron:

Under ambient conditions the α and $\beta$ phases of boron are almost degenerate in energy, but α-boron is more dense and is favoured at higher pressures. The structure of a high-pressure γ-phase of boron was recently solved by combining x-ray difraction data with an evolutionary structure-prediction algorithm using first-principles calculations [88, 89], and from x-ray difraction data alone [90, 91]. The P nnm-symmetry $\gamma$ phase has 28 atoms in the primitive unit cell and consists of $\mathrm { B _ { 1 2 } }$ icosahedra and $\mathrm { B _ { 2 } }$ dimers. The α phase was found to be unstable to the $\gamma$ phase above 19 GPa, and DFT calculations show that the $\gamma$ phase gives way to the α-Ga structure of Cmca symmetry above 89 GPa [92].

We have searched for the phase beyond Cmca and found a structure of $P 6 _ { 3 } / m c m$ symmetry with 10 atoms per primitive unit cell which we find to be the most stable phase above 383 GPa. The volume of $P 6 _ { 3 } / m c m$ is 3.5% smaller than Cmca at the transition, and therefore it rapidly becomes more stable at higher pressures. The atoms of the metallic $P 6 _ { 3 } / m c m$ host-guest structure occupy the Mn sites of the $\mathrm { M n _ { 5 } S i _ { 3 } Z }$ ternary compound, where Z can be a variety of atoms [93, 94], as shown in figure 19. The structure is of electride type with the valence electrons sitting on the Si and Zn sites. We found that varying the number of atoms in the guest chains increased the enthalpy, so this phase of boron is locked into a commensurate structure, although it might be incommensurate in another element. A phase of symmetry I4/mcm with 10 atoms in the primitive cell is found to be about 0.1 eV/atom less stable than $P 6 _ { 3 } / m c m$ I4/mcm is also a host-guest electride based on the $\mathrm { W _ { 5 } S i _ { 3 } }$ binary compound, and it is the commensurate analogue of the host-guest phase found in aluminium [32].

![](images/20afd119112a08d540aeb9497e71e02697b508164c27a3e6dfbfc5cf6c9b234d.jpg)  
Figure 18. The diamond-structure electride phase of Li, which is predicted to be stable above 383 GPa. The Li atoms are shown as purple balls and nearest neighbour contacts are shown as sticks. The charge isosurface in blue shows electrons also located on a diamond lattice, in the voids between the lithium ions.

It appears that there are many energetically competitive phases in boron, and we have uncovered a number of metastable phases at lower pressures. We found a Cmcm structure illustrated in figure 20, which is a polymorph of α-boron, difering in the connectivity of the icosahedral units and just 0.01 eV/atom less stable. We also found a family of structures more dense than γ-boron but less dense than Cmca, which commonly appeared in our searches, an example of which with 16 atoms in the primitive cell is shown in figure 21.

## 8.15. Aluminium:

Aluminium is used as a standard material in shock wave experiments, for which purpose an accurate equation of state must be available. Aluminium adopts the fcc structure under ambient conditions and transforms to hcp at 0.217 terapascals (TPa) [95], and a further transition to a body-centred-cubic (bcc) structure has been predicted at 0.38 TPa using DFT methods [96]. Our searches have identified a transformation from bcc to the Ba-IV non-close-packed incommensurate host-guest structure at 3.2 TPa and a further transition to a simple hexagonal structure at 8.8 TPa [32]. The nonclose-packed structures have smaller volumes than bcc and their occurrence significantly alters the high-pressure equation of state. An important feature of our searches was that we studied cells containing 2, 4 and 8–21 atoms. Such a systematic search can yield interesting results and we found commensurate analogues of the host-guest structures in cells of 11, 16, and 21 atoms. The physics behind the occurrence of non-close-packed structures in highly compressed aluminium is similar to that described above for lithium at much lower pressures. The simple hexagonal structure consists of alternate layers of aluminium ions and electrons. There are two “blobs” of electronic charge for every ion and, considering the aluminium ions as the cations and the electron blobs as the anions, the structure is that of magnesium diboride $\left( \mathrm { M g B _ { 2 } } \right)$ , which is well known in ionic compounds of $\mathrm { A B _ { 2 } }$ stoichiometry. We described the stability of the diferent structures under pressure using empirical inter-atomic potentials to describe the aluminium ions and electron blobs. The potential parameters were tuned to stabilise the host-guest structure, and it then gave the bcc structure at lower pressures and the simple hexagonal structure at higher pressures. We also found a duality between the Ba-IV structure and the other incommensurate host-guest structure found in the elements, the Rb-IV structure, as explained in figure 22.

![](images/8c870e4d17f79c0dca515eb5760a4d4fb91b6bd0751291772290daba296b4aeb.jpg)

Figure 19. The $P 6 _ { 3 } / m c m$ “host-guest” structure of boron, which we predict to be the most stable phase above 383 GPa. The structure is that of the Mn atoms in the $\mathrm { M n } _ { 5 } \mathrm { S i } _ { 3 } \mathrm { Z }$ ternary compound. The picture on the left shows the positions of the boron atoms in $P 6 _ { 3 / }$ /mcm viewed along the guest chains, and the picture on the right shows the “bonds” or close contacts between atoms. The host atoms form tubes which can be seen in the figure as hexagons while the other atoms form guest chains.  
![](images/f07ed6d3f8451dfb6d65cc593a958bdb652bb8c88df32dd4b4a17057509f8215.jpg)  
Figure 20. The α and low-pressure Cmcm structures of boron at 10 GPa. The low-pressure Cmcm structure is only slightly higher in enthalpy than α-boron.

![](images/dc1d25892739350f7ce0a78f2d58b971e460dd49f95d750930d0d9e1eaee0fbd.jpg)  
Figure 21. End and side views of a member of a family of boron structures with densities intermediate between γ-boron and the high-pressure Cmca phase. These phases are very close in enthalpy to γ-boron and high-pressure Cmca around 90 GPa, but they are never the most stable. They are based on various supercells of a structure of space group P6<sub>3</sub>/mmc, c/a'0.6 and atoms on the (2/3,1/3,1/4) Wyckof position, giving two atoms per primitive cell. So as to satisfy electron counting rules, either one atom in nine is missing, or planar defects are present. The example illustrated here has 16 atoms per primitive cell and space group $C 2 / c .$

## 8.16. Iron:

The Earth’s core is largely composed of iron. Other planets, including many of the recently-discovered extrasolar planets (or exoplanets), are expected to possess ironrich cores. Pressures similar to those at the centre of the Earth have been achieved in static diamond anvil cell experiments, but the multi-terapascal (TPa) pressures expected at the centres of more massive planets can currently be achieved only in shockwave experiments, which give very limited structural information. Indeed, there are no materials whose structures have been determined experimentally at pressures of 1 TPa or more. At low pressures the electronic configuration of the iron atoms can be described as $3 d ^ { 6 } 4 s ^ { 2 }$ , but the more extended 4s orbitals are pushed up in energy with respect to the 3d orbitals under compression and the 4s charge slowly drains into the 3d orbitals, leading to a $3 d ^ { 8 } 4 s ^ { 0 }$ configuration at multi-TPa pressures. AIRSS showed that only the standard close-packed phases are energetically competitive at multi-TPa pressures [33], see figure 23. The bcc structure is stabilised at low pressures by its ferromagnetic spin ordering, but it transforms to a hcp structure at pressures well below 100 GPa. We found a transition from hcp to fcc and back to hcp at TPa pressures (see figure 23), although these structures have similar enthalpies in the range 5–30 TPa. The most outstanding result was our prediction that the bcc phase, and a small bct distortion of it, become much more stable than hcp and fcc at extremely high pressures [33]. The reason for this is that the density of bct/bcc is about 0.6 % higher than hcp at the phase transition, which amounts to a very large enthalpy gain at pressures of around 30 TPa. We also studied harmonic phonon modes and the efects of electronic excitations at finite temperatures, but the overall efect on the relative stabilities of the phases is not large [33].

![](images/e90d59e9fef5994161e35e1f792e730c0cc13ebd1478854715fb6e10f6d5b19d.jpg)  
Figure 22. A representation of the Ba-IV incommensurate host-guest structure is shown on the left, with the host atoms in purple and the guest atoms in blue. The Ba-IV structure is also found in compressed Sr, Sc, As, Sb and Bi, and we predict it to be stable in aluminium in the range 3.2–8.8 TPa. A representation of the Rb-IV incommensurate host-guest structure is shown on the right with the guest atoms in red and the host atoms in white. The Rb-IV structure is found in Rb, K and Na at high pressures. Both structures consist of positively charged ions and negatively charged electron blobs located within interstitial regions. The Ba-IV and Rb-IV structures show a remarkable duality. The electron blobs in the Ba-IV structure occupy the atomic positions of the Rb-IV structure, while in the Rb-IV structure the electron blobs occupy the atomic positions of the Ba-IV structure [32]. The figure shows a view along the axis of the guest chains. As we scan the picture from left to right the structure changes from Ba-IV to Rb-IV.

![](images/45cf0f4f8a1712e0d96d53cc861a9423afa9da7eeab33e6d3aa0a4b8fa608f48.jpg)  
Figure 23. Variation with pressure of the enthalpies of various phases of iron with respect to the hcp phase. The dashed lines indicate ferromagnetic (FM) phases and the solid lines indicate non-magnetic phases.

## 8.17. Defects in silicon:

We have used AIRSS to study defect complexes in Si consisting of combinations of H, N, and O impurity atoms and Si self-interstitials and vacancies [97, 98]. Most of the searches were performed with 32-atom supercells, although we used larger cells for a few searches. We embedded the most interesting defects in larger cells and relaxed them with a higher energy cutof and better k-point sampling. We found almost all of the previously-known point defects containing these impurity atoms, and we also found a number of new lowest-energy defects for some stoichiometries, such as {I, H} (an interstitial Si atom and an H impurity atom) [97], and {3O} (three interstitial O impurity atoms) [98]. It is possible to automate the search procedure so that one needs specify only the host crystal, the impurity atoms to be included and the size and location of the “hole” in the host compound into which the impurity atoms are placed. The number of diferent combinations of impurity atoms need not be excessive. For example, using three diferent types of impurity atom and a total number of impurity atoms of $\leq 4$ requires searching over only 34 possible cell contents, and using five diferent types of impurity atom and a total number of impurity atoms of $\leq 4$ requires searching over only 125. We estimate that if we were presented with the crystalline structure of a new material containing up to, say, three atomic species and we took into account three possible impurity species (H, N, and O, for example), we could determine the important point defects and their physical and electronic structures within a few weeks. Of course we could also have predicted the structure of the host material.

## 9. Conclusions

The diferent searching methods which have been used in conjunction with DFT methods should be judged by the results obtained. We believe that the AIRSS results presented here are impressive and that they make a strong case for the method. Our approach is pragmatic, we start from the most random method for generating structures that we can think of and introduce biases based on chemical, experimental and/or symmetry grounds. The starting structures are then relaxed while preserving the experimental and symmetry constraints. Sometimes we perform shaking and/or phonon calculations on the relaxed structures to look for energy lowering distortions.

We like the simplicity of our approach as it has a rather limited number of “knobs” to turn whose efects are simple to understand. This makes it easier to decide which knobs to turn and how far to turn them, which allows more time for searching.

We concentrate our computational eforts on relaxing a very wide variety of initial structures, which means that our stopping criterion of obtaining the same lowest-energy structure several times gives a good chance of finding the global minimum of the PES.

Our searching strategy will work very well on the petascale computers which are becoming available now and the exascale computers which will be available in a few years time. Such computing resources will be able to generate enormous databases of structures which will be useful for many purposes, such as fitting and testing empirical force fields, determining structures from difraction data and determining structures using data mining [99]. The eficient handling and analysis of the huge amounts of data produced by structure searches will pose challenges for the electronic structure community.

Searching for structures with first-principles electronic structure methods has already made an impact in various branches of science and we imagine that it will become an integral part of materials design and discovery. Indeed it is reasonable to suppose that it will become important in all fields in which it is relevant to know the relative positions of atoms.

## 10. Acknowledgements

This work has been supported by the Engineering and Physical Sciences Research Council (EPSRC) of the UK.

## Appendix A. Summary of other computational searching methods

Although this article only deals with the AIRSS approach in detail, it is appropriate to mention other techniques which have been used to predict structures described by empirical or first-principles inter-atomic forces. There are many excellent reviews which describe structure prediction methods for clusters and solids [100, 27, 101, 102, 103, 104].

Simulated Annealing (SA) is a Monte Carlo technique devised by Kirkpatrick et al [105]. The name derives from an analogy with annealing in metallurgy, in which heating and cooling is used to remove defects from a metal. In this method the current approximate solution or state is replaced by a randomly chosen nearby state. The probability of accepting the new state is 1 if it is lower in energy than the initial state, and $e ^ { - \Delta E / T }$ if it is higher, where $\Delta E$ is the energy of the final state minus the initial state. If the temperature $T$ is chosen to be zero then only states of lower energy than the current state are accessible and the algorithm normally becomes trapped in a local minimum. To avoid this, the temperature $T$ is gradually reduced during the simulation and, if the cooling is slow enough, the system will eventually find the lowest energy state.

SA with $T > 0$ allows the system to jump out of local minima. However, the basic algorithm is normally ineficient as it often gets stuck in local minima and many variants of it have been devised and tested in the quest for higher eficiency. There is considerable freedom to alter the proposed moves and the form of the acceptance probability, and to use more complicated “annealing schedules” in which the temperature is sometimes raised during the run.

SA requires only the energies of diferent configurations of the system, energy derivatives (forces and stresses) are not required. It is, however, straightforward to calculate energy derivatives using empirical potentials and, with a little more efort, within first-principles methods. Energy derivatives can be used to replace the Monte Carlo algorithm by classical molecular dynamics (MD).

The most widespread use of energy derivatives in structure searching is to relax a structure to the minimum of its basin of attraction.

Methods have also been devised which evolve ensembles of structures rather than evolving a single structure. The simplest such idea is to run entirely separate searches with diferent starting points. Ensemble SA methods have been developed in which an adaptive annealing schedule is controlled by ensemble averages of thermodynamic information [106]. Another idea is to use parallel runs at diferent temperatures, such as in the parallel tempering algorithm which derives from the work of Swendsen and Wang [107, 108]. The particle swarm method was inspired by the collective behaviour of a flock of birds [109]. In this MD-based method each member of the ensemble or swarm is accelerated towards its own previous “best solution” and towards the swarm’s previous “best solution”.

Locating the global minimum is dificult because the energy surface contains many basins which may be separated by high barriers. One approach is to transform the energy surface to one which is easier to search. Perhaps the simplest such idea is to increase the range of the inter-atomic potential [110] which has the efect of removing many local minima [111]. Such an unphysical potential may of course have a significantly diferent global minimum. Consider instead a transformed energy surface obtained by setting the energy throughout each basin of attraction to the minimum energy of the basin. Obviously this transformation does not afect the relative energies of the minima. We now have to search the transformed energy surface. A simple Monte Carlo procedure known as “basin hopping” [25, 26, 27] is to start at a random position, relax to the basin minimum, propose a random move and relax to the new minimum. The move is accepted if the energy is lowered and accepted with probability $e ^ { - \Delta E / T }$ if the energy is raised. The simplest version of the algorithm has two parameters, the length of the move which may be adjusted to give a reasonable acceptance ratio, and the temperature T. The minima hopping method [112] is related to basin hopping.

EAs are optimisation techniques inspired by biological evolution, involving concepts such as reproduction, mutation and recombination, fitness and selection [113]. Genetic algorithms are a subset of EAs in which a genetic representation of approximate solutions (structures) is used, normally a bit array [114]. An ensemble or population of structures is generated and each member is assigned a “fitness” which, for our purposes, is its energy or enthalpy. A fraction of the population is selected for reproduction, with a bias towards the fittest, and they are paired up for “recombination”, the splicing together of the parental genes. A “mutation” step may also be performed. The new population is then subjected to selection and the whole process is repeated. When using EAs for structure searching it is standard to relax structures to the minimum of their basin of attraction before reproduction, so that the inheritance might be described as Lamarckian rather than Darwinian. EAs have been applied to many optimisation problems, including LJ solids [36, 115] and clusters, and a review of the design and use of EAs for determining the structures of atomic clusters described by empirical potentials is given by Johnston [100].

The set of algorithms for predicting structures described above is of course far from complete and interesting alternatives have been pursued. For example, crystalline network structures, such as zeolites and carbon polymorphs, have been enumerated systematically using graph theory [116, 117, 118]. Faken et al [119] have sought high-dimensional barrier-less pathways between local minima in the physical three-dimensional space, and methods using quantum delocalisation have also been investigated [120, 121, 122]. Metadynamics is a powerful sampling technique for reconstructing the free-energy surface as a function of a set of collective variables, and this method can be used to study phase transitions at finite temperatures [123, 124].

Some of the strategies described above can clearly be combined, and many additional refinements have been suggested. There is often a substantial overlap between the various diferent methods, and it can be dificult to determine where one method ends and the next begins. On reading the description of our AIRSS approach in Section 3, the reader will recognise elements from the searching methods described in this appendix.

Almost all of the methods described above were first used in searching for structures with empirical potentials, although they have since been used with first-principles methods. Jones and coworkers used molecular dynamics simulated annealing with first-principles DFT to study the structures of numerous clusters from the late 1980s [125, 126]. Deaven and Ho searched for cluster geometries using an EA and a tightbinding model [127], and this work was important in bringing the possibilities of such methods to the attention of the “first-principles” community. Predicting crystal structures with first-principles methods is growing in popularity. Sch¨on, Jansen and coworkers have used Hartree-Fock theory and DFT to search for stable structures and study the PES of various crystals [128, 104]. Zunger and coworkers [129, 130] and Oganov and coworkers [131, 89] have used EAs to search for crystal structures with DFT methods. Wang et al [132] have recently reported an application of a particle swarm algorithm [109] to crystal structure prediction using DFT methods.

Appendix B. Details of new structures discussed in the text

<table><tr><td>Pressure (GPa)</td><td>Space group</td><td colspan="3">Lattice parameters (Å, °)</td><td colspan="4">Atomic coordinates (fractional)</td></tr><tr><td colspan="9">Boron</td></tr><tr><td rowspan="5">10</td><td rowspan="5">Cmcm</td><td>a=4.801</td><td>b=8.710</td><td>c=7.917</td><td>B1</td><td>0.3176</td><td>0.5052</td><td>0.25 00</td></tr><tr><td>α=90.00</td><td>β=90.00</td><td>γ=90.00</td><td>B2</td><td>0.5000</td><td>0.5634</td><td>0.07 50</td></tr><tr><td></td><td></td><td></td><td>B3</td><td>0.2017</td><td>0.6685</td><td>0.13 82</td></tr><tr><td></td><td></td><td></td><td>B4</td><td>0.5000</td><td>0.7650</td><td>0.06 72</td></tr><tr><td></td><td></td><td></td><td>B5</td><td>0.3223</td><td>0.8328</td><td>0.25 00</td></tr><tr><td rowspan="4">50</td><td rowspan="4">C2/c</td><td>a=6.943</td><td>b=4.669</td><td>c=9.392</td><td>B1</td><td>0.1858</td><td>0.0859</td><td>0.14 39</td></tr><tr><td>α=90.00</td><td>β=143.17</td><td>γ=90.00</td><td>B2</td><td>0.0054</td><td>0.4219</td><td>0.09 09</td></tr><tr><td></td><td></td><td></td><td>B3</td><td>0.3275</td><td>0.4141</td><td>0.18 82</td></tr><tr><td></td><td></td><td></td><td>B4</td><td>0.3368</td><td>0.5821</td><td>0.02 90</td></tr><tr><td rowspan="3">100</td><td rowspan="3">C2/m</td><td>a=5.164</td><td>b=2.599</td><td>c=7.568</td><td>B1</td><td>0.0527</td><td>0.5000</td><td>0.13 07</td></tr><tr><td>α=90.00</td><td>β=143.36</td><td>γ=90.00</td><td>B2</td><td>0.7062</td><td>0.5000</td><td>0.54 70</td></tr><tr><td></td><td></td><td></td><td>B3</td><td>0.5192</td><td>0.5000</td><td>0.77 65</td></tr><tr><td colspan="9">Nitrogen</td></tr><tr><td rowspan="6">10</td><td rowspan="6">Cmc21</td><td>a=5.336</td><td>b=5.190</td><td>c=7.930</td><td>N1</td><td>0.5000</td><td>0.3502</td><td>0.00 08</td></tr><tr><td>α=90.00</td><td>β=90.00</td><td>γ=90.00</td><td>N2</td><td>0.5000</td><td>0.1559</td><td>0.11 36</td></tr><tr><td></td><td></td><td></td><td>N3</td><td>0.5000</td><td>0.2647</td><td>0.26 18</td></tr><tr><td></td><td></td><td></td><td>N4</td><td>0.5000</td><td>0.5184</td><td>0.23 41</td></tr><tr><td></td><td></td><td></td><td>N5</td><td>0.5000</td><td>0.5821</td><td>0.07 03</td></tr><tr><td></td><td></td><td></td><td>N6</td><td>0.5000</td><td>0.7155</td><td>0.34 07</td></tr><tr><td colspan="9">LiH16</td></tr><tr><td rowspan="3">100</td><td rowspan="3">I42m</td><td>a=3.400</td><td>b=3.400</td><td>c=7.167</td><td>Li1</td><td>0.5000</td><td>0.5000</td><td>0.00 00</td></tr><tr><td>α=90.00</td><td>β=90.00</td><td>γ=90.00</td><td>H1</td><td>0.3780</td><td>0.2173</td><td>0.18 73</td></tr><tr><td></td><td></td><td></td><td>H2</td><td>0.7236</td><td>0.1164</td><td>0.07 73</td></tr></table>

## References

[1] Hohenberg P and Kohn W 1964 Phys. Rev. 136 864

[2] Kohn W and Sham L J 1966 Phys. Rev. 145 561

[3] Payne M C, Teter M P, Allan D C, Arias T A and Joannopoulos J D 1992 Rev. Mod. Phys. 64 1045

[4] Stillinger F H 1999 Phys. Rev. E 59 48

[5] Hoare M R and McInnes J 1976 Faraday Discuss. Chem. Soc. 61 12

[6] Tsai C J and Jordan K D 1993 J. Phys. Chem. 97 11227

[7] Wolpert D H and Macready W G 1997 IEEE Transactions on Evolutionary Computation 1 67

[8] Jensen F 1999 Computational Chemistry (New York: Wiley)

[9] Doye J P K, Wales D J and Miller M A 1998 J. Chem. Phys. 109 8143

[10] Doye J P K and Massen C P 2005 J. Chem. Phys. 122 084105

[11] Massen C P and Doye J P K 2007 Phys. Rev. E 75 037101

[12] Massen C P, Doye J P K and Nash R W 2007 Physica A 382 683

[13] Pauling L 1929 J. Am. Chem. Soc. 51 1010

[14] Wales D J 1998 Chem. Phys. Lett. 285 330

[15] Wales D J 1998 Chem. Phys. Lett. 294 262

[16] Nowacki M 1943 Helv. Chim. Acta 26 459

[17] Mighell A D, Himes V L and Rodgers J R 1983 Acta Cryst. A 39 737

[18] Donohue J 1985 Acta Cryst. A 41 203

[19] Mackay A L 1967 Acta Crystallogr. 22 29

[20] Urusov V S and Nadezhina T N 2009 J. Struct. Chem. 50 S22

[21] Pickard C J and Needs R J 2007 J. Chem. Phys. 127 244503

[22] http://www-wales.ch.cam.ac.uk/∼wales/CCD/Si.html

[23] Price S L 2009 Acc. Chem. Res. 42 117

[24] Le Page Y and Rodgers J R 2006 Comp. Mater. Sci. 37 537

[25] Li Z and Scheraga H A 1987 Proc. Natl. Acad. Sci. USA 84 6611

[26] Wales D J and Scheraga H A 1999 Science 285 1368

[27] Wales D J 2003 Energy Landscapes (Cambridge: Cambridge University Press)

[28] Clark S J, Segall M D, Pickard C J, Hasnip P J, Probert M I J, Refson K and Payne M C 2005 Z. Kristallogr. 220 567

[29] Baroni S, de Gironcoli S, Dal Corso A and Giannozzi P 2001 Rev. Mod. Phys. 73 515

[30] Pickard C J and Needs R J 2009 Phys. Rev. Lett. 102 146401

[31] Vanderbilt D 1990 Phys. Rev. B 41 7892

[32] Pickard C J and Needs R J 2010 Nature Materials 9 624

[33] Pickard C J and Needs R J 2009 J. Phys.: Condensed Matter 21 452205

[34] Monkhorst H J and Pack J D 1976 Phys. Rev. B 13 5188

[35] Mujica A, Rubio A, Mu˜noz A and Needs R J 2003 Rev. Mod. Phys. 75 863

[36] Oganov A R and Glass C W 2008 J. Phys.: Condens. Matter 20 064210

[37] Leary R H 2000 J. Glob. Optim. 18 367

[38] Pickard C J and Needs R J 2006 Phys. Rev. Lett. 97 045504

[39] Feng J, Grochala W, Jaro´n T, Hofmann R, Bergara A and Ashcroft N W 2006 Phys. Rev. Lett. 96 017006

[40] Eremets M I, Trojan I A, Medvedev S A, Tse J S and Yao Y 2008 Science 319 1506

[41] Degtyareva O, Proctor J E, Guillaume C L, Gregoryanz E and Hanfland M 2009 Sol. State Commun. 149 1583

[42] Ashcroft N W 2004 Phys. Rev. Lett. 92 187002

[43] Pickard C J and Needs R J 2007 Phys. Rev. B 76, 144114

[44] Goncharenko I, Eremets M I, Hanfland M, Tse J S, Amboage M, Yao Y and Trojan I A 2008 Phys. Rev. Lett. 100 045504

[45] Loubeyre P, Occelli F and LeToullec R 2002 Nature 416 613

[46] Mao H-K and Hemley R J 1994 Rev. Mod. Phys. 66 671

[47] Loubeyre P, LeToullec R, Hausermann D, Hanfland M, Hemley R J, Mao H-K and Finger L W 1996 Nature 383 702

[48] Pickard C J and Needs R J 2007 Nature Physics 3 473

[49] Pickard C J and Needs R J 2009 Physica Status Solidi (b) 246 536

[50] Hemley R J, Mazin, I I, Goncharov, A F and Mao, H-K 1997 Europhys. Lett. 37 403

[51] Goncharov A F, Gregoryanz E, Hemley, R J and Mao H-K 2001 Proc. Natl. Acad. Sci. USA 98 14234

[52] Bini R, Ulivi L, Kreutz J and Jodl H J 2000 J. Chem. Phys. 112 8522

[53] Gregoryanz E, Goncharov A F, Hemley R J, Mao H-K, Somayazulu M and Shen G 2002 Phys. Rev. B 66 224108

[54] Gregoryanz E, Goncharov A F, Sanloup C, Somayazulu M, Mao H-K and Hemley R J 2007 J. Chem. Phys. 126 184505

[55] Pickard C J and Needs R J 2009 Phys. Rev. Lett. 102 125702

[56] Martin R M and Needs R J 1986 Phys. Rev. B 34 5082

[57] Mailhiot C, Yang L H and McMahan A K 1992 Phys. Rev. B 46 14419

[58] Eremets M I, Gavriliuk A G, Trojan I A, Dzivenko D A and Boehler R 2004 Nature Materials 3 558

[59] Ma Y M, Oganov A R, Li Z W, Xie Y and Kotakoski J 2009 Phys. Rev. Lett. 102 065501

[60] Mattson W D, Sanchez-Portal D, Chiesa S and Martin R M 2004 Phys. Rev. Lett. 93 125501

[61] Wang X, F. Tian, Wang L, Cui T, Liu B and Zou G (2010) J. Chem. Phys. 132 024502

[62] Mao W L, Mao H-K, Meng Y, Eng P J, Hu M Y, Chow P, Cai Y Q, Shu J and Hemley R J 2006 Science 314 636

[63] Pickard C J and Needs R J 2008 Nature Materials 10 757

[64] Fortes A D, Brodholt J P, Wood I G, Vocadlo L and Jenkins H D B 2001 J. Chem. Phys. 115 7006

[65] Fortes A D, Suard E, Lem´e-Cailleau M-H, Pickard C J and Needs R J 2009 J. Am. Chem. Soc. 131 13508

[66] Fortes A D, Suard E, Lem´e-Cailleau M-H, Pickard C J and Needs R J 2009 J. Chem. Phys. 131 154503

[67] Grifiths G I G, Fortes A D, Needs R J and Pickard C J unpublished

[68] Weller T, Ellerby M, Saxena S S, Smith R and Skipper N 2005 Nature Physics 1 39

[69] Emery N, H´erold C, d’Astuto M, Garcia V, Bellin Ch, Marˆech´e J F, Lagrange P and Loupias G 2005 Phys. Rev. Lett. 95 087003

[70] Cs´anyi G, Littlewood P B, Nevidomskyy A H, Pickard C J and Simons B D 2005 Nature Physics 1 42

[71] Cs´anyi G, Pickard C J, Simons B D and Needs R J 2007 Phys. Rev. B 75 085432

[72] Stone A J and Wales D J 1986 Chem. Phys. Lett. 128 501

[73] Pickard C J and Needs R J 2010 Phys. Rev. B 81 014106

[74] Conesa J C 2002 J. Phys. Chem. B 106 3402

[75] Kasper J S, Hagenmuller P, Pouchard M and Cros C 1965 Science 150 1713

[76] San-Miguel A and Toulemonde P 2005 High Pressure Research 25 159

[77] Beekman M and Nolas G S 2008 J. Mater. Chem. 18 842

[78] Sato T, Funamori N, Yagi T and Miyajima N 2005 Phys. Rev. B 72 092101

[79] Grifiths G I G, Needs R J and Pickard C J 2009 Phys. Rev. B 80 184115

[80] Feng J, Hennig R G, Ashcroft N W and Hofmann R 2008 Nature 451 445

[81] Zurek E, Hofmann R, Ashcroft N W, Oganov A R and Lyakhovc A O 2009 Proc. Natl. Acad. Sci. USA 2009 106 17640

[82] Neaton J B and Ashcroft N W 1999 Nature 400 141

[83] Rousseau B and Ashcroft N W 2008 Phys. Rev. Lett. 101 046407

[84] Hanfland M, Syassen K, Christensen N E and Novikov D L 2000 Nature 408 174

[85] Rousseau R, Uehara K, Klug D D and Tse J S 2005 Chem. Phys. Chem. 6 1703

[86] Matsuoka T and Shimizu K 2009 Nature 458 186

[87] Yao Y, Tse J S and Klug D D 2009 Phys. Rev. Lett. 102 115503

[88] Solozhenko V L, Kurakevych O O and Oganov A R 2008 J. Superhard Mater. 30 428

[89] Oganov A R, Chen J, Gatti C, Ma Y, Ma Y, Glass C W, Liu Z, Yu T, Kurakevych O O and Solozhenko V L 2009 Nature 457 863

[90] Zarechnaya E Y, Dubrovinsky L, Dubrovinskaia N, Miyajima N, Filinchuk Y, Chernyshov D and Dmitriev V 2008 Sci. Tech. Adv. Mater. 9 044209

[91] Zarechnaya E Y, Dubrovinsky L, Dubrovinskaia N, Filinchuk Y, Chernyshov D, Dmitriev V, Miyajima N, El Goresy A, Braun H F, Van Smaalen S, Kantor A, Prakapenka V, Hanfland M, Mikhaylushkin A S, Abrikosov I A and Simak S I 2009 Phys. Rev. Lett. 102 185501

[92] H¨aussermann U, Simak S I, Ahuja R and Johansson B 2003 Phys. Rev. Lett. 90 065701

[93] Corbett J D, Garcia E, Guloy A M, Hurng W-M Kwon Y-U and Leon-Escamilla E A 1998 Chem. Mater. 10 2824

[94] Rogera J, Yahia M B, Babizhetskyy V, Bauer J, Cordiera S, Gu´erin R, Hiebl K, Rocquefelte X, Saillard J-Y and Halet J-F 2006 J. Sol. State Chem. 179 2310

[95] Akahama Y, Nishimura M, Kinoshita K and Kawamura H 2006 Phys. Rev. Lett. 96 045505

[96] Tambe M J, Bonini N and Marzari N 2008 Phys. Rev. B 77 172102

[97] Morris A J, Pickard C J and Needs R J 2008 Phys. Rev. B 78 184102

[98] Morris A J, Pickard C J and Needs R J 2009 Phys. Rev. B 80 144112

[99] Fischer C C, Tibbetts K J, Morgan D and Ceder G 2006 Nature Materials 5 641

[100] Johnston R L 2003 Dalton Trans. 22 4193

[101] Baletto F and Ferrando R 2005 Rev. Mod. Phys. 77 371

[102] Woodley S M and Catlow R 2008 Nature Materials 7 937

[103] Rossi G and Ferrando R 2009 J. Phys.: Condensed Matter 21 084208

[104] Sch¨on J C, Doll K, and Jansen M 2010 Phys. Stat. Solidi B 247 23

[105] Kirkpatrick S, Gelatt Jr C D and Vecchi M P 1983 Science 220 671

[106] Ruppeiner G, Pedersen J M and Salamon P 1991 J. de Physique I 1 455

[107] Swendsen R H and Wang J-S 1986 Phys. Rev. Lett. 57 2607

[108] Earl D J and Deem M W 2005 Phys. Chem. Chem. Phys. 7 3910

[109] Shi Y H and Eberhart R 1998 Proceedings of the IEEE Congress on Evolutionary Computation (CEC 1998), Piscataway, NJ. 69

[110] Stillinger F H and Stillinger D K 1990 J. Chem. Phys. 93 6106

[111] Doye J P K and Wales D J 1997 J. Chem. Soc. Faraday Trans. 93 4233

[112] Goedecker S 2004 J. Chem. Phys. 120 9912

[113] B¨ack T 1990 Evolutionary Algorithms in Theory and Practice: Evolution Strategies, Evolutionary Programming, Genetic Algorithms, (Oxford: Oxford University Press)

[114] Holland J, Adaptation in Natural and Artificial Systems (University of Michigan Press, Ann Arbor, MI, 1975)

[115] Abraham N L and Probert M I J 2008 Phys. Rev. B 77 134117

[116] Mackay A L and Terrones H 1991 Nature 352 762

[117] Friedrichs O D, Dress A W M, Huson D H, Klinowski J and Mackay A L 1999 Nature 400 644

[118] Winkler B, Pickard C J, Milman V and Thimm G 2001 Chem. Phys. Lett. 337 36

[119] Faken D B, Voter A F, Freeman D L and Doll J D 1999 J. Phys. Chem. A 103 9521

[120] Amara P, Hsu D and Straub J E 1993 J. Phys. Chem. 97 6715

[121] Finnila A B, Gomez M A, Sebenik C, Stenson C and Doll J D 1994 Chem. Phys. Lett. 219 343

[122] Lee Y H and Berne B J 2000 J. Phys. Chem. A 104 86

[123] Laio A and Parrinello M 2002 Proc. Natl. Acad. Sci. USA 99 12562

[124] Barducci A, Bussi G and Parrinello M 2008 Phys. Rev. Lett. 100 020603

[125] Hohl D, Jones R O, Car R and Parrinello M 1987 Chem. Phys. Lett. 139 540

[126] Hohl D, Jones R O, Car R and Parrinello M 1988 J. Chem. Phys. 89 6823

[127] Deaven D M and Ho K-M 1995 Phys. Rev. Lett. 75 288

[128] Sch¨on J C and Jansen M 2001 Z. Kristallogr. 216 307

[129] Hart G L W, Blum V, Walorski M J and Zunger A 2005 Nature Materials 4 391

[130] Zhang X W and Zunger A 2010 Phys. Rev. Lett. 104 245501

[131] Oganov A R and Glass C W 2006 J. Chem. Phys. 124 244704

[132] Wang Y, Lv J, Zhu L and Ma Y 2010 Phys. Rev. B 82 094116