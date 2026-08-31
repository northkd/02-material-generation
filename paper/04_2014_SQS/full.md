# Special quasirandom structure in heterovalent ionic systems

Atsuto Seko<sup>1,</sup> <sup>2,</sup> <sup>∗</sup> and Isao Tanaka<sup>1,</sup> <sup>2,</sup> <sup>3</sup>

<sup>1</sup>Department of Materials Science and Engineering, Kyoto University, Kyoto 606-8501, Japan <sup>2</sup>Center for Elements Strategy Initiative for Structure Materials (ESISM), Kyoto University, Kyoto 606-8501, Japan <sup>3</sup>Nanostructures Research Laboratory, Japan Fine Ceramics Center, Nagoya 456-8587, Japan (Dated: June 24, 2021)

The use of a special quasirandom structure (SQS) is a rational and eficient way to approximate random alloys. A wide variety of physical properties of metallic and semiconductor random alloys have been successfully estimated by a combination of an SQS and density functional theory (DFT) calculation. Here, we investigate the application of an SQS to the ionic multicomponent systems with configurations of heterovalent ions, including point-charge lattices, $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and ZnSnP . It is found that the physical properties do not converge with the supercell size of the SQS. This is ascribed to the fact that the correlation functions of long-range clusters larger than the period of the supercell are not optimized in the SQS. However, we demonstrate that the physical properties of the perfectly disordered structure can be estimated by linear extrapolation using the inverse of the supercell size.

## I. INTRODUCTION

## A. Special quasirandom structure (SQS)

Density functional theory (DFT) calculation[1, 2] enables us to compute a wide variety of physical properties. However, it is not directly applicable to random alloys since they are expressed only by average occupancies of constituent atoms. The use of a special quasirandom structure (SQS)[3] is one approach to approximating random alloys. In this approach, a periodic ordered structure having a similar atomic configuration to the perfectly disordered structure is used as mentioned below. By replacing the perfectly disordered structure with a periodic ordered structure, physical properties can be easily computed by DFT calculation. Owing to the convenience, a combination of DFT calculation and an SQS has been widely used to estimate the physical properties of random alloys such as the mixing enthalpy[4–16], lattice parameters[4–7], elastic properties[17], magnetic properties[4, 18], paramagnetism[19, 20], lattice vibrational properties[12, 21], electronic structure and related properties such as the band gap[8, 22–35], optical absorption spectrum[22] and piezoelectric properties[36].

The idea of the SQS was derived from the cluster expansion (CE) method[37–39]. Within the formalism of the CE method for binary alloys, a physical property Λ for an alloy configuration is written as

$$
\Lambda = \sum_ {\alpha} V _ {\alpha} \cdot \varphi_ {\alpha},\tag{1}
$$

where $V _ { \alpha }$ and $\varphi _ { \alpha }$ are called the efective cluster interaction (ECI) and the correlation function of cluster α, which ranges from −1 to +1, respectively. The correlation function is used to find an SQS similar to the perfectly disordered structure. The similarity of two alloy configurations is usually measured by the squared norm of the diference of the correlation functions. The similarity of a candidate structure and the perfectly disordered structure is expressed as

$$
\sum_ {\alpha} \left| \varphi_ {\alpha} - \varphi_ {\alpha} ^ {(\mathrm{disorder})} \right| ^ {2},\tag{2}
$$

where $\varphi _ { \alpha } ^ { ( \mathrm { d i s o r d e r } ) }$ denotes the correlation function of cluster α for the perfectly disordered structure that is analytically given according to its composition.

## B. Cluster truncation for SQS

The definition of similarity given by Eq. (2) can be composed of an infinite number of clusters. However, a small number of truncated pairs has been practically adopted to find the SQS. For instance, in the original paper by Zunger et al.[3], SQSs were obtained by minimizing a similarity defined by pairs up to the fourth nearest neighbor (NN) with a constraint that the correlation function of the first NN pair is exactly the same as that of the perfectly disordered structure. Generally, the similarity must be defined without any a priori knowledge of ECIs. Therefore, the cluster truncation has been determined from an empirical consideration or occasionally from a convergence test of the physical properties with increasing number of pairs.

In the general case of optimizing the correlation functions of only a small number of pairs, an SQS with a small number of atoms can be adopted. Such an SQS can be explored exhaustively by calculating the correlation functions of all candidate alloy configurations expressed by a small number of atoms, which are obtained by a search for derivative structures[40, 41]. Among the candidates, the alloy configuration with the closest correlation functions to those of the perfectly disordered structure is regarded as the best SQS.

![](images/e7ddfd1459f864bd3f34b959866821c5aa925e0478b19b65bb8aa3afbc0a0bb3.jpg)  
FIG. 1. Correlation functions of SQS with the composition of 0.5 in binary systems with the simple cubic lattice. The analytical correlation functions of the perfectly disordered structure are exactly zero. The SQS is constructed by optimizing the correlation functions of pairs up to the fifth NN within $4 \times 4 \times 4$ supercell. The correlation functions of the 15th and 34th NN pairs are exactly one because the 15th and 34th NN pairs are always composed of the same types of atoms owing to the periodicity of the supercell.

To guarantee the accuracy of the SQS, however, the numbers of atoms and clusters used for the SQS should be determined very carefully. Let us consider an SQS with a composition of 0.5 in a binary system with the simple cubic lattice. This SQS is constructed by optimizing the correlation functions of pairs up to the fifth NN by simulated annealing[42, 43] within the $4 \times 4 \times 4$ supercell of the simple cubic lattice. The correlation functions of pairs up to 40th NN of the SQS are shown in Fig. 1. As can be seen in Fig. 1, the correlation functions of several pairs deviate from those of the perfectly disordered structure. In particular, the correlation functions of the 15th NN and 34th NN pairs are exactly unity owing to the periodicity of the supercell. When the ECIs of these pairs are not negligible, the deviation of the correlation functions generates systematic errors. To improve the accuracy of the SQS, it is necessary to increase the number of atoms of the SQS and/or the number of pair clusters used for the optimization.

With the exception of multicomponent metallic or isovalent ionic systems, the contributions of long-range ECIs to configurational energetics are not negligible in heterovalent ionic systems, which is ascribed to long-range electrostatic interactions[44]. Therefore, careful validation of the convergence of long-range interactions is necessary to find an SQS in such systems. In this study, we examine the error resulting from the use of an SQS for the calculation of physical properties in heterovalent ionic systems. The dependence of the SQS energy on the numbers of atoms and pairs used to optimize the SQS will be demonstrated. As heterovalent ionic systems, model systems described only with point charges on the spinel and zincblende lattices are first examined, hereafter called the “point-charge spinel lattice” and “pointcharge zincblende lattice”, respectively. The use of such model systems makes it easier to discuss the error of the SQS energy because the exact energy of the perfectly disordered structure can be easily computed. Then, the SQS is applied to the DFT calculation of the energy, volume and band gap in actual $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ systems.

## II. ENERGY OF DISORDERED STRUCTURE IN POINT-CHARGE LATTICE SYSTEMS

## A. Point-charge spinel and zincblende lattices

To begin with, we consider cation disordering on a point-charge spinel lattice with the formula $\mathrm { { A B _ { 2 } C _ { 4 } } }$ and a point-charge zincblende lattice with the formula $\mathrm { A B C _ { 2 } } .$ where A and B are cations and C is an anion. The spinel structure has two types of cation site, namely tetrahedral fourfold-coordinated and octahedral sixfold-coordinated sites. The number of octahedral sites is double the number of tetrahedral sites. When all the tetrahedral sites are occupied by cation A, the spinel is called “normal”. When all the tetrahedral sites are occupied by cation B, the spinel is called “inverse”. In the zincblende lattice, cations occupy half of the fourfold-coordinated tetrahedral sites and form the face-centered cubic (fcc) lattice. When cations A and B have the $\mathrm { D 0 _ { 2 2 } }$ configuration, the configuration is called the chalcopyrite structure.

In point-charge lattices, interatomic interactions are described only by the electrostatic interactions between point charges. The electrostatic energy $E _ { \mathrm { e s } }$ for a pointcharge configuration is expressed by

$$
E _ {\mathrm{es}} = \frac {1}{2} \sum_ {i, j} \frac {q _ {i} q _ {j}}{r _ {i j}},\tag{3}
$$

where $q _ { i }$ and $r _ { i j }$ denote the charge of lattice site i and the distance between lattice sites i and $j ,$ respectively. We adopt a point-charge spinel lattice with $q _ { \mathrm { A } } = + 2 ,$ $q _ { \mathrm { B } } = + 3$ and $q _ { \mathrm { C } } = - 2$ , where only the cation disordering is considered. The unit-cell shape is kept cubic. The lattice constant and internal parameter are fixed to 8 <sup>˚</sup>A and 0.3855, respectively. For the point-charge zincblende lattice, charges of $q _ { \mathrm { A } } = + 2 , q _ { \mathrm { B } } = + 4$ and $q _ { \mathrm { C } } = - 3$ are used. The lattice constant of the point-charge zincblende lattice is set to 5.5 <sup>˚</sup>A. The electrostatic energy is evaluated by the Ewald method[45–47] using the clupan code[48– 50].

The electrostatic energy of the perfectly disordered structure can be exactly evaluated using the average point charges of cation and anion sites, $q _ { \mathrm { c a t i o n } }$ and q<sub>anion</sub>. In the perfectly disordered structure of the point-charge spinel lattice, $q _ { \mathrm { c a t i o n } } ~ = ~ + 8 / 3$ and $q _ { \mathrm { a n i o n } } = - 2$ . Similarly, for the point-charge zincblende lattice, the average point charges are $q _ { \mathrm { c a t i o n } } = + 3$ and $q _ { \mathrm { a n i o n } } = - 3$ . The exact electrostatic energies of the perfectly disordered structure for the point-charge spinel and zincblende lattices are −78.206 and −89.139 eV/cation, respectively, as listed in Table I.

TABLE I. Exact electrostatic energy of the perfectly disordered structure for the point-charge spinel and zincblende lattices (Unit: eV/cation). Energies extrapolated from average Monte Carlo (MC) energies and SQS energies are also shown.

<table><tr><td></td><td>Exact</td><td>MC</td><td colspan="2">SQS</td></tr><tr><td>Spinel</td><td>-78.206</td><td>-78.215</td><td>-78.194 (60th NN)</td><td>-78.249 (300th NN)</td></tr><tr><td>Zincblende</td><td>-89.139</td><td>-89.176</td><td>-89.097 (10th NN)</td><td>-89.118 (50th NN)</td></tr></table>

## B. Supercell approaches

To estimate the energy of the perfectly disordered structure, we adopt two types of supercell approach: Monte Carlo (MC) simulations[51–53] at an extremely high temperature and SQS calculations. In the MC simulations, several types of supercell are constructed by isotropic expansions of the primitive cell up to $8 \times 8 \times 8$ (7162 atoms) and $1 2 \times 1 2 \times 1 2$ (3456 atoms) for the point-charge spinel and zincblende lattices, respectively. The MC simulations are performed at $1 0 ^ { 1 \dot { 5 } }$ K. Thermodynamic properties are evaluated using canonical MC simulations with the Metropolis algorithm[54]. Thermodynamic averages are calculated for 5000 MC steps per cation after equilibration. Even when considering a large number of MC steps, numerical errors for the thermodynamic average are small. However, the MC simulation is not practically applicable to estimating the energy of the perfectly disordered structure by DFT calculation.

On the other hand, it is practical to use the SQS to estimate the energy of the perfectly disordered structure by DFT calculation. SQSs are explored within a fixed size of supercell using simulated annealing instead of by computing correlation functions for all possible configurations. In this scheme, the accuracy of the SQS is determined by the supercell size L and the number of clusters m used to optimize the SQS. Since a unique solution cannot be obtained by simulated annealing, the simulated annealing is repeated ten times for each L and $m .$ . SQSs for the spinel and zincblende lattices are searched for using several types of supercell that are up to $6 \times 6 \times 6$ and $1 2 \times 1 2 \times 1 2$ expansions of the primitive cells, respectively. Moreover, several pairs up to the 300th and 55th NNs are adopted to optimize the SQS in the point-charge spinel and zincblende lattices, respectively. The MC simulations and SQS explorations are performed using the clupan code.

![](images/337ccf26452e92fc8b264fbca32b850972900116cb11aae955bd5c6a4facbe16.jpg)  
FIG. 2. (a)-(c) Diferences in the correlation functions between the perfectly disordered structure and the average MC structure and between the perfectly disordered structure and an SQS with a $4 \times 4 \times 4$ supercell for the spinel lattice. (d)-(f) Diferences in the correlation functions between the perfectly disordered structure and the average MC structure and between the perfectly disordered structure and an SQS with a $8 \times 8 \times 8$ supercell for the zincblende lattice.

## C. Correlation functions by supercell approaches

Figure 2 shows the diferences between the average correlation functions of pairs obtained from an MC simulation at $1 0 ^ { 1 5 }$ K and the correlation functions of the perfectly disordered structure for the spinel and zincblende lattices. The diferences in the correlation functions between the SQSs with $4 \times 4 \times 4$ and $8 \times 8 \times 8$ supercells and the perfectly disordered structure for the spinel and zincblende lattices, respectively, are also shown. For the spinel lattice, the correlation functions are optimized up to the 15th NN and 120th NN pairs, as respectively shown in Figs. 2 (b) and (c). For the zincblende lattice, the correlation functions are optimized up to the 5th NN and 55th NN pairs, as respectively shown in Fig. 2 (e) and (f). As can be seen in Fig. 2 (a), the diference in the correlation functions between the average MC structure and the perfectly disordered structure is small and hardly any dependence on the number of pairs is observed. On the other hand, the correlation functions of only pairs up to the 15th NN are well optimized in the SQS (15th NN) as shown in Fig. 2 (b). Although they are closer to those of the perfectly disordered structure than those of the average MC structure, the correlation functions of pairs longer than the 15th NN deviate considerably from those of the perfectly disordered structure. The SQS (120th NN) also has a slightly large deviation of the correlation functions as shown in Fig. 2 (c). Upon increasing the supercell size, the deviation is found to be reduced. The same tendency can be seen for the zincblende lattice.

![](images/f0364b4af71fd37aab35677fb881a196d1e7265de2efd4e3623fc52cfdb2aa0c.jpg)  
FIG. 3. Average energies obtained from MC simulations at $1 0 ^ { 1 5 }$ K for (a) the point-charge spinel lattice and (d) the point-charge zincblende lattice, shown by closed circles. The fitted line and the estimated energy of the perfectly disordered structure are shown by the solid line and closed square, respectively. SQS energies for (b)(c) the point-charge spinel lattice and $\mathrm { ( e ) ( f ) }$ the point-charge zincblende lattice are also shown.

## D. Average energy in MC simulation

The deviation of the correlation functions from those of the perfectly disordered structure causes the error in the energy estimation of the perfectly disordered structure. Figures 3 (a) and (d) show the dependence of the average MC energy on the inverse of the supercell size $1 / L$ for the point-charge spinel and zincblende lattices, respectively. For the point-charge spinel lattice, even for the $L = 8$ supercell (7162 atoms), the average MC energy does not converge. Similarly, the average MC energy does not converge even for the $L = 1 2$ supercell (3456 atoms) for the point-charge zincblende lattice. To accurately estimate the energy of the perfectly disordered structure, extrapolation of the average MC energy to $L \to \infty$ is indispensable. Since the average MC energy and the inverse of the supercell size are likely to have a linear relationship, the energy of the perfectly disordered structure can be estimated by extrapolation with linear regression from a set of average MC energies. The linear relationship is expressed as $E _ { \mathrm { a v e } } = a L ^ { - 1 } + b$ , where the y-intercept of the fitted line b corresponds to the energy of the disordered structure. The regression coeficients a and b are estimated using the standard leastsquares technique. As listed in Table I, the estimated energy of the disordered structure for the point-charge spinel lattice is −78.215 eV/cation, which is very close to the exact energy of −78.206 eV/cation. In a similar manner, the estimated energy of the perfectly disordered structure for the point-charge zincblende lattice is −89.176 eV/cation, which is also close to the exact energy of −89.139 eV/cation. These results indicate that the energy of the perfectly disordered structure can be accurately estimated from the linear extrapolation of the energies of random configurations with supercells of several sizes.

## E. SQS energy

Next, the energy of the perfectly disordered structure is estimated from a set of SQS energies. Figures 3 (b) and (c) show the SQS energies obtained using pairs up to the 60th NN and 300th NN, respectively, for the pointcharge spinel lattice. Figures 3 (e) and (f) show the SQS energies obtained using pairs up to the 10th NN and 50th NN, respectively, for the point-charge zincblende lattice. Similar to the average MC energy, the SQS energy does not converge at $L = 8$ and $L = 1 2$ for the point-charge spinel and zincblende lattices, respectively. In addition, the situation does not change upon increasing the number of pairs used to optimize the SQS, hence the selection of the number of pairs is practically less important than that of the supercell size in this case. In contrast to the average MC energy, the SQS energies are scattered even for a fixed supercell size. These results mean that the supercell used here is too small to find an ordered structure that can be regarded as the perfectly disordered structure. Therefore, linear extrapolation is needed to estimate the energy of the perfectly disordered structure for both the point-charge spinel and zincblende lattices.

Linear fittings of the SQS energies are shown in Figs. 3 (b), (c), (e) and (f). The estimated energies of the disordered structure for the point-charge spinel and zincblende lattices are listed in Table I. For both the point-charge spinel and zincblende lattices, the estimated energies are close to the exact energy and slightly dependent on the choice of the number of pairs used to optimize the SQS. To more accurately estimate the energy of the perfectly disordered structure, SQSs with larger supercells are needed.

## III. APPLICATIONS TO REAL SYSTEMS

So far, the energy of the perfectly disordered structure has been estimated for point-charge lattices where the exact energy of the perfectly disordered structure is known. Next, we attempt to estimate the physical properties of the perfectly disordered structure in real systems, where the exact properties are unknown. Here the energy and band gap of the perfectly cation-disordered structure in $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ are estimated in analogy with the point-charge lattices.

DFT calculations are performed by the projector augmented-wave (PAW) method[55, 56] within the Perdew-Burke-Ernzerhof(PBE) exchange-correlation functional[57] as implemented in the $\mathrm { V A S P }$ code[58, 59]. The plane-wave cutof energy is set to 300 eV. The total energies converge to less than $1 0 ^ { - 2 }$ meV. The atomic positions and lattice constants are relaxed until the residual forces become less than $1 0 ^ { - 2 } \mathrm { e V / \mathring { A } }$ . DFT calculations are performed for SQSs constructed by simulated annealing using supercells. The similarity of the SQS and the perfectly disordered structure is defined by pairs up to the 120th and 50th NNs for $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ , respectively. Supercells are constructed by isotropic expansion of the primitive lattices up to $6 \times 6 \times 6$ in both $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ . Similar to the case of point-charge lattices, a unique solution cannot be obtained by simulated annealing, hence simulated annealing is repeated ten times for each supercell size. Only in the case of a $6 \times 6 \times 6$ supercell for $\mathrm { M g A l _ { 2 } O _ { 4 } }$ is single simulated annealing performed owing to the high computational cost.

Figure 4 shows the excess energies of the SQSs with several types of supercell for $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ 2 which are measured from those of the normal spinel and chalcopyrite cation configurations, respectively. Similar to the point-charge lattices, the SQS energy does not converge with increasing supercell size. Therefore, linear extrapolation is carried out to estimate the excess energy of the perfectly disordered structure. The estimated excess energies of the perfectly disordered structure for $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ are 0.15 and 0.21 eV/cation, which are about $0 . 0 2$ and 0.05 eV/cation larger than those of the SQSs with a $6 \times 6 \times 6$ supercell, respectively. This indicates that the energy of the perfectly disordered structure cannot be accurately estimated from a single SQS by DFT calculation with a practical computational load. In addition to the excess energy, the volumes of the SQSs for $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ are also shown in Fig. 4. The volume also does not converge with increasing supercell size. By linear extrapolation of the volumes of the SQSs, the volumes of the perfectly disordered structures are estimated to be 21.306 and 47.309 $\mathrm { \AA ^ { 3 } } /$ cation for $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ , respectively.

The band gaps of the SQSs for $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ are also shown in Fig. 4. In both $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } } .$ the band gap also does not converge with increasing supercell size. By linear extrapolation of the band gaps of the SQSs, the band gap is estimated to disappear in the perfectly disordered structure. In addition to the wellknown underestimation of the band gap by the PBE functional, it should be noted that the band gaps estimated in this way do not necessarily correspond to those observed in experiments. To compare the computed band gap with the optical band gap typically used to measure the gap, one needs to compute the optical absorption spectrum and obtain the gap by fitting to an empirical equation. Also, Scanlon and Walsh estimated the band gap of cation-disordered $\mathrm { Z n S n P _ { 2 } }$ using a 64-atom SQS[35]. Their band gap of cation-disordered $\mathrm { Z n S n P _ { 2 } }$ was 0.75 $\mathrm { e V } ,$ obtained using the screened hybrid functional developed by Heyd, Scuseria and Ernzerhof (HSE06). On the basis of the results of the present study, the larger band gap in their study can be ascribed not only to the use of the HSE06 functional but also to the use of a 64-atom SQS without considering the efect of the supercell size.

![](images/68231cf4f139eba161567ff97704a220f96c96f4fb74bfd0d7dbd33618bf8e56.jpg)  
FIG. 4. Supercell size dependences of the excess energies, volumes and band gaps of the SQSs in $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ The SQSs are constructed by optimizing the correlation functions of pairs up to the 50th and 120th NNs for $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ , respectively. The energies of the SQSs are measured from those of the normal spinel and chalcopyrite configurations in $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ , respectively.

## IV. CONCLUSION

In this study, the physical properties of the perfectly disordered structure were estimated from SQS techniques for heterovalent ionic systems such as the point-charge spinel and zincblende lattices, $\mathrm { M g A l _ { 2 } O _ { 4 } }$ and $\mathrm { Z n S n P _ { 2 } }$ Then, their accuracy was discussed. We found that the physical properties of the SQSs show a clear supercell size dependence and do not converge even when using a supercell considerably larger than that generally used for metallic alloys. This originates from the fact that a large number of long-range ECIs should be considered in heterovalent ionic systems. Therefore, to accurately estimate the physical properties of the perfectly disordered structure using the SQS, it is important to examine the

[1] P. Hohenberg and W. Kohn, Phys. Rev. 136, B864 (1964).

[2] W. Kohn and L. J. Sham, Phys. Rev. 140, A1133 (1965).

[3] A. Zunger, S. H. Wei, L. G. Ferreira, and J. E. Bernard, Phys. Rev. Lett. 65, 353 (1990).

[4] C. Jiang, C. Wolverton, J. Sofo, L.-Q. Chen, and Z.-K. Liu, Phys. Rev. B 69, 214202 (2004).

[5] D. Shin, R. Arr´oyave, Z.-K. Liu, and A. Van de Walle, Phys. Rev. B 74, 024204 (2006).

[6] P. Olsson, I. Abrikosov, and J. Wallenius, Phys. Rev. B 73, 104416 (2006).

[7] B. Alling, A. V. Ruban, A. Karimi, O. E. Peil, S. I. Simak, L. Hultman, and I. A. Abrikosov, Phys. Rev. B 75, 045123 (2007).

[8] S.-H. Wei, L. G. Ferreira, J. E. Bernard, and A. Zunger, Phys. Rev. B 42, 9622 (1990).

[9] D. Shin, A. van de Walle, Y. Wang, and Z.-K. Liu, Phys. Rev. B 76, 144204 (2007).

[10] Y. Zhu, G. Chen, H. Ye, A. Walsh, C. Moon, and S.-H. Wei, Phys. Rev. B 77, 245209 (2008).

[11] A. Chroneos, H. Bracht, C. Jiang, B. P. Uberuaga, and R. W. Grimes, Phys. Rev. B 78, 195201 (2008).

[12] C. K. Gan, Y. P. Feng, and D. J. Srolovitz, Phys. Rev. B 73, 235214 (2006).

[13] C. Jiang, D. J. Sordelet, and B. Gleeson, Phys. Rev. B 72, 184203 (2005).

[14] M. Sanati, G. L. Hart, and A. Zunger, Phys. Rev. B 68, 155210 (2003).

[15] C. Wolverton and V. Ozoli¸nˇs, Phys. Rev. B 73, 144104 (2006).

[16] C. R. Stanek, C. Jiang, B. P. Uberuaga, K. E. Sickafus, A. R. Cleave, and R. W. Grimes, Phys. Rev. B 80, 174101 (2009).

[17] J. von Pezold, A. Dick, M. Fri´ak, and J. Neugebauer, Phys. Rev. B 81, 094203 (2010).

[18] J. L. Xu, M. van Schilfgaarde, and G. D. Samolyuk, Phys. Rev. Lett. 94, 097201 (2005).

[19] F. K¨ormann, A. Dick, B. Grabowski, T. Hickel, and J. Neugebauer, Phys. Rev. B 85, 125104 (2012).

[20] Y. Ikeda, A. Seko, A. Togo, and I. Tanaka, unpublished.

[21] O. Gr˚an¨as, B. Dutta, S. Ghosh, and B. Sanyal, J. Phys.: Condens. Matter 24, 015402 (2012).

convergence of the SQS properties with respect to the number of atoms. In addition, it is found that each physical property and the inverse of the supercell size of the SQS have a linear relationship. Therefore, the physical properties of the perfectly disordered structure can be estimated by linear extrapolation.

## ACKNOWLEDGMENTS

This study was supported by a Grant-in-Aid for Scientific Research on Innovative Areas “Nano Informatics” (grant number 25106005) from Japan Society for the Promotion of Science (JSPS).

[22] T. Yokoyama, F. Oba, A. Seko, H. Hayashi, Y. Nose, and I. Tanaka, Appl. Phys. Express 6, 061201 (2013).

[23] K. C. Hass, L. C. Davis, and A. Zunger, Phys. Rev. B 42, 3757 (1990).

[24] S. Chen, X. G. Gong, A. Walsh, and S.-H. Wei, Appl. Phys. Lett. 94, 041903 (2009).

[25] Z. W. Lu, S.-H. Wei, and A. Zunger, Phys. Rev. B 44, 3387 (1991).

[26] A. M. Saitta, S. de Gironcoli, and S. Baroni, Phys. Rev. Lett. 80, 4939 (1998).

[27] F. Wang, S.-S. Li, J.-B. Xia, H. Jiang, J. Lin, J. Li, and S.-H. Wei, Appl. Phys. Lett. 91, 061125 (2007).

[28] S.-H. Wei and A. Zunger, Phys. Rev. Lett. 76, 664 (1996).

[29] S.-H. Wei, S. Zhang, and A. Zunger, Appl. Phys. Lett. 72, 3199 (1998).

[30] S.-H. Wei, S. Zhang, and A. Zunger, J. Appl. Phys. 87, 1304 (2000).

[31] L. Bellaiche, S.-H. Wei, and A. Zunger, Appl. Phys. Lett. 70, 3558 (1997).

[32] X. Gao and M. S. Daw, Phys. Rev. B 77, 033103 (2008).

[33] J. Ma and S.-H. Wei, Phys. Rev. B 87, 241201 (2013).

[34] Y.-L. Lee, J. Kleis, J. Rossmeisl, Y. Shao-Horn, and D. Morgan, Energy Environ. Sci. 4, 3966 (2011).

[35] D. O. Scanlon and A. Walsh, Appl. Phys. Lett. 100, 251911 (2012).

[36] F. Tasn´adi, B. Alling, C. H¨oglund, G. Wingqvist, J. Birch, L. Hultman, and I. A. Abrikosov, Phys. Rev. Lett. 104, 137601 (2010).

[37] J. M. Sanchez, F. Ducastelle, and D. Gratias, Physica A 128, 334 (1984).

[38] D. de Fontaine, in Solid State Physics, Vol. 47 (Academic Press, New York, 1994) pp. 33–176.

[39] F. Ducastelle, Order and Phase Stability in Alloys (Elsevier Science, 1994).

[40] G. L. W. Hart and R. W. Forcade, Phys. Rev. B 77, 224115 (2008).

[41] G. L. W. Hart and R. W. Forcade, Phys. Rev. B 80, 014120 (2009).

[42] S. Kirkpatrick, C. D. Gelatt, and M. P. Vecchi, Science 220, 671 (1983).

[43] S. Kirkpatrick, J. Stat. Phys. 34, 975 (1984).

[44] A. Seko and I. Tanaka, J. Phys.: Condens. Matter 26, 115403 (2014).

[45] P. P. Ewald, Ann. Phys. 369, 253 (1921).

[46] C. Kittel, Introduction to Solid State Physics, 8th ed. (John Wiley & Sons, Inc., New York, 2004).

[47] J. Ziman, Principles of the Theory of Solids, 2nd ed. (Cambridge University Press, London, 1979).

[48] A. Seko, clupan, http://sourceforge.net/projects/clupan. [49] A. Seko, J. Am. Ceram. Soc. 93, 1201 (2010).

[51] M. E. J. Newman and G. T. Barkema, Monte Carlo Methods in Statistical Physics (Oxford University Press, 1999).

[50] A. Seko and I. Tanaka, Phys. Rev. B 83, 224111 (2011).

[52] K. Binder and D. W. Heermann, Monte Carlo Simulation in Statistical Physics (Springer, 1988).

[53] M. H. Kalos and P. A. Whitlock, Monte Carlo Methods (John Wiley, 1986).

[54] N. Metropolis, A. W. Rosenbluth, M. N. Rosenbluth, A. H. Teller, and E. Teller, J. Chem. Phys. 21, 1087 (1953).

[55] P. E. Bl¨ochl, Phys. Rev. B 50, 17953 (1994).

[59] G. Kresse and J. Furthm¨uller, Phys. Rev. B 54, 11169 (1996).

[57] J. P. Perdew, K. Burke, and M. Ernzerhof, Phys. Rev. Lett. 77, 3865 (1996).

[56] G. Kresse and D. Joubert, Phys. Rev. B 59, 1758 (1999).

[58] G. Kresse and J. Hafner, Phys. Rev. B 47, 558 (1993).