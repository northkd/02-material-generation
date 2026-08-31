Advanced search | Recent history

Abstract

Figures (3)

Free full text 

1. Introduction

2. Results

3. Conclusion

4. Experimental Section

Conflict of Interest

Acknowledgements

Data Availability Statement

Supporting information

References (73)

Full text links

Citations & impact

Data

Similar Articles

Funding

# Learning Crystallographic Disorder: Bridging Prediction and Experiment in Materials Discovery.

Jakob KS 1, Walsh A ², Reuter K 1©, Margraf JT 1

Author information 

Advanced Materials (Deerfield Beach, Fla.), 23 Oct 2025, 38(5):e14226 https://doi.org/10.1002/adma.202514226 PMID: 41128259 PMCID: PMC12822528

Free full text in Europe PMC

Share this articlef

## Abstract

Recent computational materials discovery efforts have led to an enormous number of predictions of previousl unknown, potentially stable inorganic, crystalline compounds. In particular, both high-throughput screenings and generative models have benefited tremendously from recent advances in computational resources and available data However, these efforts are currently limited to predicting pristine crystalline materials. As a consequence, many of these predictions cannot be realized in experiments, where kinetic effects, defects, and crystallographic disorder can b crucial. To address this shortcoming, the current work aims to introduce disorder into computational materials discovery with machine learning (ML) based classification models. Trained on the inorganic crystal structure databas (ICSD), these classifiers capture the chemical trends of crystallographic disorder and estimate the prevalence of disorder in computational databases produced by the Materials Project or Graph Networks for Materials Scienc (GNoME) initiatives. This opens the door toward disorder-aware computational materials discovery workflows bridging the gap between prediction and experiment

Figures (3)  
![](images/1d1febdc534912cef04e75510f1bfeea399a774f3bad40582e4dc7d5208df150.jpg)

![](images/e7045ae4402186bbf55e6b865c39466a4d3c1db6ea851efb865f9f759054f82d.jpg)

Free full text

![](images/267bebf7204454be65ed4c4fd6d7ff13c3e58bf0c7a8ea70134103989a95a9e4.jpg)

WI LEY Open Access Collection

Adv Mater. 2025 Oct; 38(5): e14226

Published online 2025 Oct 23.

PMCID: PMC12822528 PMID: 41128259

https://doi.org/10.1002/adma.202514226

Learning Crystallographic Disorder: Bridging Prediction and Experiment in Materials Discovery

Article notes 

Copyright and license information 

Associated Data

Supplementary Materials 

## Abstract

Recent computational materials discovery efforts have led to an enormous number of predictions of previously unknown, potentially stable inorganic, crystalline compounds. In particular, both high‐throughput screenings and generative models have benefited tremendously from recent advances in computational resources and available data. However, these efforts are currently limited to predicting pristine crystalline materials. As a consequence, many of these predictions cannot be realized in experiments, where kinetic effects, defects, and crystallographic disorder can be crucial. To address this shortcoming, the current work aims to introduce disorder into computational materials discovery with machine learning (ML) based classification models. Trained on the inorganic crystal structure database (ICSD), these classifiers capture the chemical trends of crystallographic disorder and estimate the prevalence of disorder in computational databases produced by the Materials Project or Graph Networks for Materials Science (GNoME) initiatives. This opens the door toward disorder‐aware computational materials discovery workflows, bridging the gap between prediction and experiment

Keywords: disorder, ICSD, machine learning, materials discovery

Machine learning based computational materials discovery workflows have recently proposed thousands of potentiall stable crystalline materials. However, the experimental realization of these predictions is often challenging because the models assume perfectly ordered structures. This work introduces machine learning classification models that predict how likely a novel material is to display crystallographic disorder, opening the door toward disorder‐aware materials discovery workflows.

## 1. Introduction

In recent years, the field of materials discovery has profited immensely from the development of large‐scale databases and novel machine learning (ML) tools.<sup>[</sup> <sup>1</sup> , <sup>2</sup> , <sup>3</sup> , <sup>4</sup> , <sup>5</sup> <sup>]</sup> This advance has catalyzed the development of a variety of discovery workflows, ranging from the computational screening of large databases to structure generation using element substitution methods,<sup>[</sup> <sup>1</sup> , <sup>6</sup> <sup>]</sup> random structure search,<sup>[</sup> <sup>4</sup> , <sup>7</sup> <sup>]</sup> or (deep) generative models. The latter includes a staggering diversity of ML architectures such as variational autoencoders,<sup>[</sup> <sup>8</sup> , <sup>9</sup> <sup>]</sup> generative adversarial networks,<sup>[</sup> <sup>10</sup> , <sup>11</sup> <sup>]</sup> diffusion models,<sup>[</sup> <sup>12</sup> , <sup>13</sup> , <sup>14</sup> , <sup>15</sup> <sup>]</sup> autoregressive transformers,<sup>[</sup> <sup>16</sup> , <sup>17</sup> , <sup>18</sup> <sup>]</sup> or evolutionary algorithms.<sup>[</sup> <sup>19</sup> , <sup>20</sup> <sup>]</sup> In addition, the emergence of generally applicable machine learning interatomic potentials (MLIPs) such as M3GNet,<sup>[</sup> <sup>21</sup> <sup>]</sup> MACE‐MP‐0,<sup>[</sup> <sup>22</sup> <sup>]</sup> or SevenNet‐0,<sup>[</sup> <sup>23</sup> <sup>]</sup> has further accelerated materials discovery efforts drastically compared to purely first‐principles based workflows.<sup>[</sup> <sup>4</sup> , <sup>6</sup> <sup>]</sup>

At their core, most computational materials discovery efforts at least indirectly rely on density functional theory (DFT) based relative energies of ordered crystal structures at 0 K, to estimate the thermodynamic stability of a proposed material. This approach gives rise to the so‐called convex hull of thermodynamically stable compositions.<sup>[</sup> <sup>24</sup> <sup>]</sup> As it allows predicting a materials stability (relative to other known phases) from a single DFT relaxation, this concept is convenient from a computational point of view. Unfortunately, it is well known that many materials that lie on the DFT convex hull are not readily synthesizable, while some systems that lie above the hull occur naturally.<sup>[</sup> <sup>25</sup> , <sup>26</sup> , <sup>27</sup> <sup>]</sup> This discrepancy can have numerous causes, from errors in the DFT potential energy surface,<sup>[</sup> <sup>25</sup> <sup>]</sup> to kinetic factors in crystallization,<sup>[</sup> <sup>28</sup> <sup>]</sup> to effects of finite temperature and pressure.<sup>[</sup> <sup>25</sup> <sup>]</sup> One particular aspect (related to finite temperature) that has come into view recently is crystallographic disorder, which we will focus on here.<sup>[</sup> <sup>29</sup> <sup>]</sup>

Disorder is a common feature of real materials, especially when going from 0 K to realistic conditions during synthesis, characterization, or operation.<sup>[</sup> <sup>30</sup> <sup>]</sup> Disordered materials have gained considerable attention in literature, for instance in high‐performance, light‐weight solar cells,<sup>[</sup> <sup>31</sup> <sup>]</sup> ferroelectrics,<sup>[</sup> <sup>32</sup> <sup>]</sup> catalytic applications,<sup>[</sup> <sup>33</sup> , <sup>34</sup> , <sup>35</sup> , <sup>36</sup> , <sup>37</sup> <sup>]</sup> and as small‐gap semiconductors.<sup>[</sup> <sup>38</sup> <sup>]</sup> (Cation‐)disordered rock salt (DRX) materials, such as Li<sub>1.211</sub>Mo<sub>0.467</sub>Cr<sub>0.3</sub>O<sub>2</sub> are investigated as promising cathode materials for Li‐ion batteries due to positive impacts on capacity, conductivity, and stability of the resulting batteries.<sup>[</sup> <sup>39</sup> , <sup>40</sup> , <sup>41</sup> <sup>]</sup> Hence, crystallographic disorder in realistic materials is increasingly turning into a design parameter in applications, and there is a severe need for materials discovery workflows to include and recognize disordered materials.

The computational description of disordered materials remains challenging. It generally requires sampling an ensemble of configurations and evaluating their energy distribution to estimate the entropic contribution to the formation enthalpy.<sup>[</sup> <sup>42</sup> <sup>]</sup> Furthermore, large supercells can be required to host the stoichiometric ratio of complex compositions and avoid finite size effects.<sup>[</sup> <sup>42</sup> <sup>]</sup> Due to the large computational cost of DFT calculations, a brute force treatment of crystallographic disorder therefore becomes intractable even for small materials spaces. To overcome this limitation, methods like the virtual crystal approximation (VCA) can be employed,<sup>[</sup> <sup>43</sup> <sup>]</sup> where disordered sites in a crystal are approximated by an averaged Hamiltonian. This approximation leads to a neglect of important short‐range correlations and the specific interactions that the disordered sites share, however. More sophisticated approaches focus on increasing the system size, for instance by generating large, disordered supercells and ensembles thereof to accurately take interactions of specific arrangements of disorder into account.<sup>[</sup> <sup>44</sup> , <sup>45</sup> , <sup>46</sup> <sup>]</sup> For example, the alloy

sizes drastically with reasonable computational cost.<sup>[</sup> <sup>45</sup> <sup>]</sup> However, the computational demands of such approaches remain unfeasible for large‐scale discovery efforts. As a result, crystallographic disorder remains largely neglected in this context.

In this study, we first address the question about the relevance of crystallographic disorder for materials discovery. To this end, we analyze chemical trends of crystallographic disorder in the Inorganic Crystal Structure Database (ICSD), a diverse data set containing ca. 220 000 ordered and disordered experimental crystal structures.<sup>[</sup> <sup>48</sup> <sup>]</sup> Furthermore, we exploit these patterns and trends by developing ML classification models to recognize compositions that are prone to displaying disorder. Finally, we reevaluate predictions of large‐scale materials discovery efforts on the examples of the Materials Project (MP) and GNoME in the context of disorder and attempt to quantify the fraction of disordered materials in such databases.

## 2. Results

## 2.1. Disorder in the ICSD

To develop an intuition about the prevalence for disorder in real crystalline materials, we analyze the ICSD. The ICSD is currently the largest database of fully resolved inorganic crystal structures determined from experiment, giving rise to a chemically diverse set of materials with known disorder. Importantly, the ICSD is also the basis for the Materials Project (MP) database, a widely used computational database and starting point for many materials discovery efforts At the time of our data collection, the ICSD contained 219 719 crystal structures of 138 426 unique compositions in th form of Crystallographic Information Files (cif). These files contain the structure itself (i.e., atomic positions, site occupancies, and crystal symmetry information), as well as metadata such as synthesis and measurement conditions. Of these 220 000 entries, 102 637 (47%) are disordered. From this number, it is clear that disorder is an important phenomenon that must be considered in materials discovery.

In Figure 1A, we show the distribution of materials in the ICSD as a function of the number of elements in th composition for all (dark blue), ordered (green), and disordered (light blue) materials. The total distribution of material peaks for ternary compounds, indicating that these materials are most frequent in the ICSD. Ordered materials follow this trend and contribute most to the distribution for ternaries and below. Disordered systems, however, are most prominent in the ICSD for quaternary compositions and dominate the distribution more and more with an increasing number of elements in the chemical system. This behavior is intuitive as more elements increase the likelihood for tw elements sharing a crystallographic site, for instance due to a higher likelihood of hosting similar elements as well as a generally higher expected configurational entropy. At the same time, this shift between ordered and disordered distribution shows that ‐ especially when designing complex materials with many elements ‐ disorder can dominate the equilibrium crystal structures in the materials space

![](images/a1b3470ff7c9e61544b4b452cec74f514e27ec256a13f6c595f6c37c1908bb76.jpg)  
C

![](images/f3a479d029907edec84f33ef48807a6511abe27775d6f31e910805cc63c5c9e7.jpg)

![](images/5be336d0a5a221ad05626641c196a5d34e0325c8a2c378af85fce991e0a78be1.jpg)  
Open in a separate window  
Figure 1  
Visualization of disordered materials in the Inorganic Crystal Structure Database $( \mathsf { I C S D } ) . ^ { [ 4 8 ] } \mathsf { A } )$ Distribution of materials as a function of the number of elements for the entire ICSD (dark blue), ordered materials only (light green), and disordered materials only (light blue). Most ordered materials are ternary compounds, most disordered materials are quaternary compounds. The fraction of ordered materials decreases with the number of elements. B) Examples for disorder in the ICSD. Materials can display substitutional disorder (left, $N a S b S _ { 2 } ) ,$ where two or more elements share a crystallographic site, and positional disorder (right, $( N H _ { 4 } ) _ { 3 } Z r F _ { 7 } )$ ), where elements occupy a site only partially, e.g., due to rotation of a polyhedron. Hydrogens are shown in dark grey to differentiate them from vacancies shown in white. We find more substitutionally (73%) than positionally (46%) disordered materials in the ICSD. C) Probability of disorder for elements and element pairs in materials of the ICSD. Shown are the probability for an element to exhibit positional disorder (diagonal), and to share a crystallographic site with another element in substitutional disorder (off‐diagonal). Elements are arranged by modified Pettifor number.<sup>[</sup> <sup>49</sup> <sup>]</sup> High probabilities for disorder are shown in blue, while low probabilities are shown in red. The grey background indicates elements and element combinations that do not occur in the ICSD.

Disordered systems in the ICSD can be further categorized into materials with positional disorder and materials with substitutional disorder. Positional disorder describes crystal structures in which a single species is statistically split across several mutually exclusive sites or partially occupies a single symmetry‐averaged site. Examples for positional

A

An example from the ICSD for either type is provided in Figure 1B. We find that 74 610 (73%) of the 102 637 disordered materials display substitutional disorder, while 46 996 (46%) show positional disorder (with 18 969 (18%) showing both forms of disorder). These numbers indicate that both forms of disorder are relevant in the ICSD, though substitutional disorder is more frequent.

To visualize the chemical origins behind this disorder, we determine a probability for two elements to share a crystallographic site in a disordered crystal over all entries of the ICSD. This probability can be obtained by counting the number of materials in which two elements share a crystallographic site, and then normalizing over the total occurrences of the specific element pair. For positional disorder, the same method can be applied, however, the element in question then shares a site with a vacancy. The probability matrix for arbitrary element pairs to occur in disordered structuresis shown for the full periodic table in Figure 1C. Here, the elements are arranged on both axe according to the modified Pettifor numbe $Z _ { \mathsf { m P } } , ^ { [ 4 9 ] }$ <sup>]</sup> a one‐dimensional representation of the periodic table where chemically similar elements are close to each other. Probabilities of positional disorder are included on the diagonal of the matrix.

Analysis of this probability matrix reveals several chemical trends driving the prevalence of disorder. First, the highest probability of substitutional disorder is found close to the diagonal, i.e., substitutional disorder occurs mainly if two fairly similar elements are present in the same material. This raises the question, whether simple elemental propertie such as electronegativities or atomic radii are sufficient to predict the presence of disorder. Using the disorde probabilities from Figure 1C, we find that similarity in terms of these descriptors is a necessary but not sufficient condition for the presence of disorder, highlighting the need for more sophisticated classification models (see Figure S4, Supporting Information). The trend toward element similarity is for example pronounced for rare earth metals $( Z _ { \mathsf { m P } }$ 18–30), as indicated by a large red area in the top left corner of Figure 1C. This behavior matches chemical intuition, given that rare earth metals are often used as dopants or in stoichiometric mixtures.<sup>[</sup> <sup>50</sup> , <sup>51</sup> , <sup>52</sup> <sup>]</sup> Second, we find that the probability for anions and cations to share a crystallographic site is virtually $0 ,$ as can be seen from the blue, horizontal bands on the bottom left of the matrix. Again, these probabilities are intuitive, as site mixing between anions and cations would violate local charge neutrality in the crystal. Finally, we find that carbon and nitrogen (Z $\mathsf { m P }$ 86 and 87 respectively) rarely partake in substitutional disorder. We speculate that this behavior is related to thei small ionic radius, that can rarely be matched by other anions.

## 2.2. Classification Models

The trends in Section 2.1 demonstrate that some compositions are more prone to crystallize in disordered structures than others. These findings motivate us to develop ML classifiers to distinguish ordered and disordered materials reliably. Such classifiers could serve as post‐processing tools in materials discovery to differentiate those materials fo which the 0 K convex hull approximation is likely valid from those that are potentially disordered.

To this end, we first prepare a curated data set from the full ICSD. In particular, we exclude systems with positiona disorder from further analysis. This decision is rooted in the fact that positional disorder frequently occurs in systems with non‐integer stoichiometries that can easily be separated from potentially ordered compositions. Furthermore, positional disorder is often caused by rotation of small molecular units (or solvent molecules) in a crystal structure, such as $\mathsf { H } _ { 2 } \mathsf { O } , \mathsf { N } \mathsf { H } _ { 4 } ^ { + } , \mathsf { o r } \mathsf { P } \mathsf { O } _ { 4 } ^ { 3 } \cdot$ <sup>−</sup>. These represent a special class of systems, which are not usually the main target of large‐scale materials discovery efforts. Finally, it is worth pointing out that the position of hydrogen atoms determined by X‐ray diffraction carries a large uncertainty regardless and that these are sometimes placed according to potentia coordination environments, leading to additional uncertainty in terms of positional disorder. From the remaining systems, we consider only structures measured at normal temperature and pressure (NTP) conditions, i.e., 293 K and 101.325 kPa, to ensure a consistent and homogeneous data set. This curation is especially important since disorder is a function of the thermodynamic conditions. Further details about the data set and our curation are given in the Experimental Section and the Supporting Information (Figures S1–S3). The curated data set contains 118 684 crysta structures with 79 788 unique compositions. Of these crystal structures, 77 571 (65%) have no shared crystallographic sites and are considered as ordered, whereas 41 113 (35%) are disordered. For model training and validation, this set is randomly split into training, validation, and test sets with a ratio of 60%: 10%: 30%.

The neural network (NN) classification models used in the following are based on pre‐trained element embeddings.<sup>[</sup> <sup>53</sup> <sup>]</sup> These embeddings are vectorial representations of chemical elements that incorporate general information about the chemical nature of each element in a composition.<sup>[</sup> <sup>53</sup> , <sup>55</sup> <sup>]</sup> They can thus be understood as higher dimensional generalizations of the (modified) Pettifor scale. Specifically, we considered the Matscholar, Mat2Vec, and cgnf embeddings.<sup>[</sup> <sup>56</sup> , <sup>57</sup> , <sup>58</sup> <sup>]</sup> To transform these element embeddings into representations of materials (or rather their compositions), they need to be pooled. Herein, we pursue two model architectures shown in Figure 2A, consisting of a representation block and a readout block. In the first case, we choose a simple mean pooling of the element embeddings. In the second case, a trainable pooling layer based on a recurrent neural network (RNN) (specifically a long short‐term memory, LSTM, network) is used.<sup>[</sup> <sup>54</sup> <sup>]</sup> This architecture enables a more sophisticated consideration of the context in which elements are combined, compared to mean pooling. More details about the models and optima hyperparameters are presented in Classification Models Section

B  
![](images/b2121a6f387718bb08ba3d0d495f7699606168c5b0f2588fc70c4550c3a47556.jpg)

![](images/9f4df0e85927eca5bf600626de946179a2b6d457dcfb78fa241f7056759bd181.jpg)

![](images/da00149a4b9719f2c8c4ca43991796a0d952da2b107ae4797e89e78e579a6dbc.jpg)

Classification models for disorder based on inorganic compositions. A) Model architectures of the two neural network classifiers. The models both consist of an embedding (blue/green background) and a readout (orange background) block. The mean pooling model (top, blue) uses compositionally pooled element embeddings, the recurrent neural network model (bottom, green) combines element embedding vectors sequentially using a long short‐term memory (LSTM) block.<sup>[</sup> <sup>53</sup> , <sup>54</sup> <sup>]</sup> B) Test set accuracy of the classifiers. The neural network classifiers with mean (light blue) and RNN pooled (light green) element embeddings show significantly higher accuracy than a trivial classifier that predicts only ordered labels (dashed line) and than a baseline using pair‐wise probabilities (dark blue) with probabilities derived from Figure 1. The maximum possible accuracy of 99% is indicated by the solid black line. C) Receiver operating characteristic for the baseline model (dark blue), the mean pooled embeddings (light blue), and the RNN model (light green). The RNN classifier has the highest area under the curve (ROC‐AUC score) of 0.96. The two models used in Section 2.3 are highlighted by the orange crosses.

In Figure 2B, the test set accuracy of these ML models is shown along with two baseline classifiers. On the one hand, a trivial classifier that simply labels all materials as ordered would achieve a performance of 65% accuracy. Thi performance is equivalent to an NN classifier suffering from mode collapse. On the other hand, a data‐driven classification baseline can be constructed from the matrix shown in Figure 1. To this end, we predict the probability of disorder based on the maximum likelihood of disorder for any element pair in a given composition. This baseline reaches a better accuracy of 75%, but shows a tendency to overestimate the prevalence of disorder (see confusion matrices in Figure S6, Supporting Information).

Both ML models reach a higher accuracy on the test set, with 84% in the case of the mean‐pooled NN and 90% in the case of the RNN. This improvement demonstrates that both models profit from knowledge about all elements in the composition as opposed to the data‐driven baseline, where only one specific element pair contributes to the decision. On the other hand, the stronger performance of the RNN classifier compared to mean pooling shows that the trainable pooling layer benefits from being able to assign composition‐dependent weights to individual elements. The composition‐based RNN model can be further improved slightly by incorporating CrystalNN site fingerprints,<sup>[</sup> <sup>59</sup> <sup>]</sup> an exclusively geometric descriptor for the coordination environment of each crystallographic site (see Supporting Information for details). This indicates that higher accuracy can be achieved with structure‐aware models, though the applicability of these models is limited to cases where the crystal structure is known. It should also be noted that the pre‐trained element embedding vectors are used without further refinement, leaving room for further optimization of both classifiers.

To further analyze the performance, receiver operating characteristics (ROC)<sup>[</sup> <sup>60</sup> <sup>]</sup> of the baseline model (dark blue), the mean pooling model (light blue), and the RNN model (light green) are shown in Figure 2C. The ROC curve shows the true positive and false positive rates for different classification thresholds (i.e. different classifier probabilities above which a composition is predicted to be disordered), with a larger area under the curve (ROC‐AUC score) being desirable. The RNN model has a ROC‐AUC of 0.96 and significantly outperforms both the baseline (ROC‐AUC 0.87) and the mean pooling model (ROC‐AUC 0.90). The ROC also allows for calibrating the threshold of classification, according to the desired false positive rate. Varying the classification threshold thus also provides some degree of uncertainty estimation of our predictions. In the following, we use two distinct thresholds for the RNN model, a balanced version with a threshold of 50%, and a conservative one with a threshold of 70%. The latter was chosen such that the false positive rate on the ICSD test set is just below 5%, with the drawback of a lower true positive rate. This choice gives some benefit of the doubt to computational predictions. To further mitigate the risk of over‐ or underfitting, more complex techniques such as committee approaches for uncertainty estimation or additional validation of the predictions with Monte‐Carlo sampling techniques could be applied.

Overall, these results show that substitutional disorder in inorganic crystals can be predicted with reasonable accuracy from the composition of the material alone. Materials discovery workflows can profit from this classification in two ways: First, the classifiers can serve as a post‐processing tool of newly proposed materials, serving as an indicator of possible competing disordered phases. In other words, the classification models can effectively distinguish those materials, where a computational structure prediction based on first‐principles methods is sufficient, from those, where more sophisticated modeling of phase equilibria (e.g., with Monte–Carlo simulations) is required. Second, the classifiers can also guide discovery efforts into domains of the chemical space where substitutional disorder is unlikely and where the 0 K picture of the convex hull is often sufficient, in particular if disorder is not desired in the application of the material.

## 2.3. Disorder in Computational Materials Databases

In recent years, computational materials discovery efforts have suggested a large number of novel, potentially stable crystal structures. Two prominent examples of this are the MP and GNoME databases.<sup>[</sup> <sup>1</sup> , <sup>4</sup> <sup>]</sup> The MP database consists of over 155 000 structures corresponding to ca. 105 000 unique compositions.<sup>[</sup> <sup>1</sup> <sup>]</sup> Initially, the MP was derived from an ordered subset of the ICSD, but it has been subsequently expanded with computational predictions, e.g. based on element substitution or other materials discovery approaches. In contrast, the GNoME database consists of computational predictions that have been produced in a high‐throughput, active learning effort. As part of this work, ca. 381 000 new configurations which form a new convex hull below the MP reported systems have been reported as new discoveries. Given the above mentioned challenges in experimentally validating such computational predictions (and the fact that disordered systems are a blind spot in the MP), we now apply the RNN classifier to both databases

In this analysis, we predict that 39–47% of the configurations in the MP database are likely to display substitutional disorder (excluding the overlap with the ICSD), using the conservative and balanced classification thresholds, respectively. This rate is slightly above the fraction of disordered materials in the curated ICSD (35%, see above). Thus the MP has accumulated a sizable fraction of potentially disordered systems through computational predictions, given that the MD

Furthermore, the materials predicted by the GNoME project intentionally focus on compositions that are not included in other computational databases, such as the MP or the Open Quantum Materials Database (OQMD).<sup>[</sup> <sup>61</sup> , <sup>62</sup> <sup>]</sup> Given that these databases are based on ordered ICSD subsets, their exclusion can lead to a bias toward potentially disordered materials in GNoME.

The differences between these data sets are further illustrated in Figure 3 , which displays the two principa components of the RNN latent space representations of compositions from the curated ICSD (left), MP (center), and GNoME (right). Here, the principal components are determined for the curated ICSD, while MP and GNoME compositions are projected into the same 2D space. A kernel density estimation (KDE) of the distribution of ordered (orange) and disordered materials (blue) illustrates that these are more or less cleanly separated by the first principa component of the latent space of the model. Notably, this is not the case when using a simple two‐dimensional embedding based on electronegativities and atomic radii (see Figure S7, Supporting Information). The curated ICSD and the MP display fairly similar distributions, consistent with their related origin and comparable degrees of disorder. Fo GNoME, the situation is drastically different with the highest probability density found in the disordered domain, at th boundary of the latent space.

![](images/aa4388d8e998fd41db207b3a2f292a24b7b470dbd3e2943a541917a645602644.jpg)  
Figure 3  
Open in a separate window

Principal component analysis of RNN pooled composition representations. Shown is a kernel density estimation of ordered (red) and disordered (blue) compositions of the curated ICSD (left), the Materials Project excluding materials also contained in the ICSD (center), and the GNoME discovery data set (right). The principal components are determined based on the RNN pooled composition representations for materials of the ICSD, while materials from MP and GNoME are projected into the space spanned by the ICSD principal components. We predict the rate of disorder in the database using the thresholds 50% (upper bound) and 70% (lower bound) and find values of 39– 47% for MP and 80–84% for GNoME.

The differences between these distributions are consistent with our hypothesis that a high degree of disorder in the GNoME convex hull is due to a bias in the investigated compositions. On the other hand, the disjoint nature of the respective sets of compositions also represents a sizable covariate shift with respect to the training set of the classifier, so that our predictions here are attached with a significant degree of uncertainty. Nevertheless, even the conservative estimate of 80% is much higher than the ICSD and MP values. Additionally, it should be emphasized that the classifie currently does not consider positional disorder, so that the overall degree of disorder may also be underestimated

These findings illustrate that substitutional disorder is an important, underappreciated factor in computational materials discovery. Our classifiers predict a sizable fraction of disorder in MP and GNoME, with the latter potentially being dominated by disordered systems. This finding underlines that predictions presented in such efforts should always be taken with a grain of salt and ultimately require stronger experimental or computational evidence to back up claimed discoveries of novel, ordered phases. As a case in point, while some of the computationally predicted M materials were experimentally validated with an autonomous synthesis setup,<sup>[</sup> <sup>63</sup> <sup>]</sup> Leeman et al. subsequently found that known disordered phases exist for 23 of the 35 synthesized materials.<sup>[</sup> <sup>29</sup> <sup>]</sup> For these, the balanced RNN model predicts that 16 (70%) are likely disordered. In the same way, Cheetham and Seshadri analyzed 10 random examples from the original GNoME database and found structural analogues in the ICSD that suggest artificial atomic ordering in all 10 computationally predicted structures.<sup>[</sup> <sup>64</sup> <sup>]</sup> Again, the RNN model (with the balanced 50% classification threshold) predicts 9 of these 10 materials (90%) to be likely disordered, with the exception of $\mathsf { A c } _ { 4 } \mathsf { P } _ { 8 } \mathsf { S } _ { 2 } \mathsf { \otimes } \mathsf { T } \mathsf { I } _ { 8 } .$ . Actinoids are severely underrepresented in the ICSD however, so that this claim cannot be made with high confidence. These tests provide a limited validation of the model in an out‐of‐domain setting and indicate that it could be an important component in automated materials discovery (and synthesis) efforts.

## 3. Conclusion

This work investigates the importance of crystallographic disorder for computational materials discovery. Analyzing the ICSD,<sup>[</sup> <sup>48</sup> <sup>]</sup> we demonstrate that disorder is a common phenomenon in real materials. We also find that disorder is closely linked to element similarity on the modified Pettifor scale, as also recently noted by Antypov et al.<sup>[</sup> <sup>65</sup> <sup>]</sup> Substitutional disorder in particular follows distinct chemical patterns. Based on this insight, ML classifiers are developed that identify the occurrence of substitutional disorder from the composition alone with an accuracy of 90%. Applying these classification tools to large computational databases such as the Materials Project (MP) or GNoME,<sup>[</sup> <sup>1</sup> , <sup>4</sup> <sup>]</sup> we can estimate the prevalence of substitutional disorder in these materials spaces. In MP, the ML models predict that this is the case in 39–47% of systems, on a similar order to what is observed in the ICSD itself. In contrast, the more recent GNoME convex hull is estimated to display substitutional disorder in 80–84% of the cases

This result aligns well with recent reports that 23 of the 35 synthesized materials from MP (that are also persistent on the GNoME convex hull) indeed have known disordered phases [29 6366 1as well as other reports of 10 random

<sup>[</sup> <sup>12</sup> , <sup>67</sup> <sup>]</sup> Similarly, Cerqueira et al. predicted LiMoN<sub>2</sub> to be a promising candidate for a high‐temperature conventional superconductor in a high‐throughput screening, but subsequently found that the material displays positional disorder, which thwarts its beneficial properties.<sup>[</sup> <sup>68</sup> <sup>]</sup> These examples underscore the importance of developing ML models tha can predict the likelihood of disorder in computationally predicted materials.

It is important to note that our results should not be interpreted to mean that computational predictions of ordered crystals are not useful. To the contrary, databases like MP or GNoME are invaluable resources that have delivered important insights into the structure and properties of real and potential solid materials. Even when a material has a propensity for disorder, the ordered phase can be used to estimate its properties to some extent. Nevertheless, future research should explicitly account for the existence of crystallographic disorder in materials design. The classification models provided in this study can easily be integrated into computational or experimental discovery workflows Another interesting approach that was presented very recently is Dis‐CSP, a generative model proposed by Petersen et al.,<sup>[</sup> <sup>69</sup> <sup>]</sup> that is trained on the ICSD to specifically generate ordered and disordered crystal information files as appropriate, enabling the design of disordered materials, e.g., for novel disordered rock salt cathode (DRX) materials. However, both the current approach and Dis‐CSP are limited by the scarcity of data on disordered materials beyond the ICSD. Here, computational work (e.g. using Monte Carlo simulations and universal ML potentials) could play a important role to further improve the ML models presented here, essentially forming a closed loop between firstprinciples modelling and ML prediction

## 4. Experimental Section

## ICSD Preparation and Curation

The ICSD is accessed via the custom API provided by the FIZ Karlsruhe. We use the ICSDClient tool to query all 225 365 crystallographic information files (cif),<sup>[</sup> <sup>70</sup> <sup>]</sup> and process them using ase and the cif parser pycodcif.<sup>[</sup> <sup>71</sup> , <sup>72</sup> <sup>]</sup> Skipping invalid elements such as M, X, or L, we arrive at 219 719 structures for 138 426 unique compositions.

These materials are then further curated to ensure a homogeneous data set for classification. First, we select only materials measured at normal temperature and pressure, i.e., a temperature of 293 K and a pressure of 101.325 kPa. This criterion is fairly restrictive and removes 70 432 entries from the data set. In addition, we limit the data set to substitutional disorder and remove materials with positional disorder. This is achieved by removing structures in which a crystallographic site is occupied by only one element and with an occupation <1. In this step, we remove another 30 603 entries, leaving us with the final data set containing 118 684 structures of 79 788 unique compositions. Of these structures, 77 571 (65%) are ordered and 41 113 (35%) are disordered. The entries in this curated data set are divided into a training, validation, and test split with a ratio of 60%: 10%: 30%. The full workflow is shown in the Supporting Information (Figure S3).

## Classification Models

The models presented in the following are implemented using pytorch. To generate the composition representations, we access element embeddings using the elementembeddings package.<sup>[</sup> <sup>53</sup> <sup>]</sup> We optimize the ML models using the Adam optimizer and binary cross entropy loss. Hyperparameters are optimized with raytune by minimizing the loss on the validation set using a random search with 50 trials for each classifier and element embedding.<sup>[</sup> <sup>73</sup> <sup>]</sup> The full search space of hyperparameters is shown in the Supporting Information alongside a number of performance metrics for the final classification model (see Tables S1–S3 and Figures S5 and S6). The optimal hyperparamters for each model ar outlined in Table 1 . The code behind all models is available at: https://thgitlab.rz‐berlin.mpg.de/jakob/disorderclassification.

Table 1 Set of optimized parameters determined with ray tune.

<table><tr><td>Parameter</td><td>Mean pooling</td><td>RNN pooling</td></tr><tr><td>Embedding</td><td>Mat2Vec[57]</td><td>Mat2Vec[57]</td></tr><tr><td>Scaled</td><td>False</td><td>False</td></tr><tr><td> $N_{hidden}$ </td><td>256</td><td>64</td></tr><tr><td> $N_{epochs}$ </td><td>400</td><td>300</td></tr><tr><td>Batch size</td><td>500</td><td>500</td></tr><tr><td>Learning rate</td><td> $5 \cdot 10^{-4}$ </td><td> $1 \cdot 10^{-3}$ </td></tr></table>

Open in a separate window

## Classification Models—Baseline Model

The baseline model uses the pair probability matrix shown in Figure 1 in order to classify compositions into ordered and disordered. Hence, we generate an identical matrix for the training set to avoid a prediction bias. Entries with no information are treated as 0, i.e., it is assumed that element pairs that have not been observed experimentally do not contribute to the prediction of disorder. For the prediction, we enumerate the element pairs present in each of the materials and evaluate the probability for these pairs. The maximum then determines the probability of disorder of the entire composition.

Classification Models—Mean pooling model optimized as such. The composition embedding (i.e., the result of the pooling) is fed to a two‐layer multi‐laye perceptron (MLP) using a rectified linear unit activation between the layers. Finally, the output is processed with a sigmoid activation to obtain a probability of disorder.

## Classification Models—RNN pooling model

For the RNN model, we first sort elements in the composition by ascending electronegativity. Consequently, element tokens are converted into element embeddings and weighted with the composition‐normed molar fraction of the specific element. We pad the representation to a length of 16 elements and truncate compositions with more than 16 elements for practical reasons. The weighted element embeddings are then processed sequentially using a long shortterm memory (LSTM) unit as RNN. The last output of the LSTM is then fed through a two‐layer MLP readout as in case of the mean pooling model, combined with a rectified linear unit activation and finally a sigmoid activation to obtain a probability.

## Prediction of GNoME and Materials Project

The MP is accessed through the corresponding API.<sup>[</sup> <sup>1</sup> <sup>]</sup> The version of MP used in this work contains 155 361 materials corresponding to 105 807 unique compositions. We remove compositional duplicates and predict disorder using the RNNs operated with two different thresholds of 50% and 70% for disorder. In this subset, we find 41 671 (39%) compositions with a matching entry in the ICSD (identified using the MP API search field database\_IDs) and the sligh majority of 64 136 (61%) compositions without.

In case of GNoME, we download the current version of the discovery data set available on GitHub (accessed on Feb 2025).<sup>[</sup> <sup>4</sup> <sup>]</sup> This data set comprises 554 054 structures within 1 meV of the convex hull, all of which correspond to unique compositions. We do not curate GNoME any further and generate the representation for the RNN to predict the disorder labels in the same way as for MP.

## Experimental Data Curation

In this work, we discuss combined experimental insights from refs. [63] and [29] using the ML classifiers. The respective data set was generated manually by collecting successful synthesis attempts from ref. [63]. These materials were labeled as ordered or disordered according to the evidence presented in ref. [29]. This means that compositions are labeled as disordered if no evidence supporting cation order was presented and a known disordered phase for th same composition exists. Out of the 36 materials marked as successful candidates, 35 were analyzed in ref. [29] and are thus analyzed herein. Note that also an unsuccessful synthesis attempt (Y<sub>3</sub>In<sub>2</sub>Ga<sub>3</sub>O<sub>1 2</sub>) was labeled as successfully synthesized and thus analyzed in ref. [29]. However, we omit this composition in our analysis.

## Conflict of Interest

The authors declare no conflict of interest

## Supporting information

 Download source data

Supporting Information

## Acknowledgements

The authors thank the Thomas Young Centre for a Junior Research Fellowship that enabled K. S. J. to visit Imperia College London. This work uses computational resources from the Max Planck Computing and Data Facility (MPCDF). This work was supported by the Max Planck Society.

Open access funding enabled and organized by Projekt DEAL.

Jakob K. S., Walsh A., Reuter K., and Margraf J. T., “Learning Crystallographic Disorder: Bridging Prediction and Experiment in Materials Discovery.” Adv. Mater. 38, no. 5 (2026): e14226. 10.1002/adma.202514226

## Data Availability Statement

The data that support the findings of this study are openly available in MPCDF gitlab at, https://thgitlab.rzberlin.mpg.de/jakob/disorder‐classificationl , reference number 0

## References

Jain A., Ong S. P., Hautier G., Chen W., Richards W. D., Dacek S., Cholia S., Gunter D., Skinner D., Ceder G., Persson1. K. A., APL Mater. 2013, 1, 011002.[Google Scholar]

Schmidt J., Hoffmann N., Wang H.‐C., Borlido P., Carriço P. J., Cerqueira T. F., Botti S., Marques M. A., Adv. Mater.2. 2023, 35, 2210788.[DOI] [Abstract] [Google Scholar]

Schmidt J., Cerqueira T. F., Romero A. H., Loew A., Jäger F., Wang H.‐C., Botti S., Marques M. A., Mater. Today Phys3.

Merchant A., Batzner S., Schoenholz S. S., Aykol M., Cheon G., Cubuk E. D., Nature 2023, 624, 80. [DOI] [Europe4. PMC free article] [Abstract] [Google Scholar]

Barroso‐Luque L., Shuaibi M., Fu X., Wood B. M., Dzamba M., Gao M., Rizvi A., Zitnick C. L., Ulissi Z. W., arXiv 2024,5. https://arxiv.org/abs/2410.12771.

Jakob K., Reuter K., Margraf J. T., Chemrxiv 2025, https://chemrxiv.org/engage/chemrxiv/article‐6. details/67c32744fa469535b977cb88.

Zhu B., Lu Z., Pickard C. J., Scanlon D. O., APL Materials 2021, 9, 121111.[Google Scholar]7.

Xie T., Fu X., Ganea O.‐E., Barzilay R., Jaakkola T., arXiv 2022, https://arxiv.org/abs/2110.06197.8.

Zhu R., Nong W., Yamazaki S., Hippalgaonkar K., Matter 2024, 7, 3469.[Google Scholar]9.

Nouira A., Sokolovska N., Crivello J.‐C., arXiv 2019, https://arxiv.org/abs/1810.11203.10.

Long T., Fortunato N. M., Opahle I., Zhang Y., Samathrakis I., Shen C., Gutfleisch O., Zhang H., npj Comput. Mater.11. 2021, 7, 66.[Google Scholar]

Zeni C., Pinsler R., Zügner D., Fowler A., Horton M., Fu X., Wang Z., Shysheya A., Crabbé J., Ueda S., Sordillo R., Sun12. L., Smith J., Nguyen B., Schulz H., Lewis S., Huang C.‐W., Lu Z., Zhou Y., Yang H., Hao H., Li J., Yang C., Li W., Tomioka R., Xie T., Nature 2025, 1.[DOI] [Europe PMC free article] [Abstract] [Google Scholar]

Jiao R., Huang W., Lin P., Han J., Chen P., Lu Y., Liu Y., Adv. Neural Inf. Process. Syst. 2023, 36, 17464.[Google13. Scholar]

Yang S., Cho K., Merchant A., Abbeel P., Schuurmans D., Mordatch I., Cubuk E. D., arXiv 2024,14. https://arxiv.org/abs/2311.09235.

Park H., Onwuli A., Walsh A., Chemrxiv 2024, https://chemrxiv.org/engage/chemrxiv/article‐15. details/6728e27cf9980725cf118177.

Antunes L. M., Butler K. T., Grau‐Crespo R., Nat. Commun. 2024, 15, 1. [DOI] [Europe PMC free article] [Abstract]16. [Google Scholar]

Flam‐Shepherd D., Aspuru‐Guzik A., arXiv 2023, https://arxiv.org/abs/2305.0570817.

Gruver N., Sriram A., Madotto A., Wilson A. G., Zitnick C. L., Ulissi Z., arXiv 202418. https://arxiv.org/abs/2402.04379.

Woodley S., Battle P., Gale J., Catlow C. A., Phys. Chem. Chem. Phys. 1999, 1, 2535.[Google Scholar]19.

Glass C. W., Oganov A. R., Hansen N., Comput. Phys. Commun. 2006, 175, 713.[Google Scholar]20.

Chen C., Ong S. P., Nat. Comput. Sci. 2022, 2, 718. [DOI] [Abstract] [Google Scholar]21.

Batatia I., Benner P., Chiang Y., Elena A. M., Kovács D. P., Riebesell J., Advincula X. R., Asta M., Avaylon M., Baldwin22. W. J., Berger F., Bernstein N., Bhowmik A., Blau S. M., Cărare V., Darby J. P., De S., Pia F. D., Deringer V. L., Elijošius R., El‐Machachi Z., Falcioni F., Fako E., Ferrari A. C., Genreith‐Schriever A., George J., Goodall R. E. A., Grey C. P., Grigorev P., Han S., et al., arXiv 2024, https://arxiv.org/abs/2401.00096

Park Y., Kim J., Hwang S., Han S., J. Chem. Theory Comput. 2024, 20, 4857. [DOI] [Abstract] [Google Scholar]23.

Ong S. P., Wang L., Kang B., Ceder G., Chem. Mater. 2008, 20, 1798.[Google Scholar]24.

Sun W., Dacek S. T., Ong S. P., Hautier G., Jain A., Richards W. D., Gamst A. C., Persson K. A., Ceder G., Sci. Adv25. 2016, 2, e1600225. [DOI] [Europe PMC free article] [Abstract] [Google Scholar]

Oganov A. R., Pickard C. J., Zhu Q., Needs R. J., Nat. Rev. Mater. 2019, 4, 331.[Google Scholar]26.

Aykol M., Hegde V. I., Hung L., Suram S., Herring P., Wolverton C., Hummelshøj J. S., Nat. Commun. 2019, 1027. 2018. [DOI] [Europe PMC free article] [Abstract] [Google Scholar]

De Yoreo J. J., Gilbert P. U., Sommerdijk N. A., Penn R. L., Whitelam S., Joester D., Zhang H., Rimer J. D., Navrotsk28. A., Banfield J. F., Wallace A. F., Michel F. M., Meldrum F. C., Cölfen H., Dove P. M., Science 2015, 349, aaa6760. [DOI] [Abstract] [Google Scholar]

Leeman J., Liu Y., Stiles J., Lee S. B., Bhatt P., Schoop L. M., Palgrave R. G., PRX Energy 2024, 3, 011002.[Google29. Scholar]

Yu S., Qiu C.‐W., Chong Y., Torquato S., Park N., Nat. Rev. Mater. 2021, 6, 226.[Google Scholar]30.

Wang Y., Kavanagh S. R., Burgués‐Ceballos I., Walsh A., Scanlon D. O., Konstantatos G., Nat. Photonics 2022, 1631. 235.[Google Scholar]

Simonov A., Goodwin A. L., Nat. Rev. Chem. 2020, 4, 657. [DOI] [Abstract] [Google Scholar]32.

Tian F.‐X., Zhu M., Liu X., Tu W., Han Y.‐F., J. Catal. 2021, 401, 115.[Google Scholar]33.

Xia G., Yin Y., Willis W., Wang J., Suib S., J. Catal. 1999, 185, 91.[Google Scholar]34.

Lu B.‐A., Shen L.‐F., Liu J., Zhang Q., Wan L.‐Y., Morris D. J., Wang R.‐X., Zhou Z.‐Y., Li G., Sheng T., Gu L., Zhang P.,35. Tian N., Sun S.‐G., ACS Catal. 2020, 11, 355.[Google Scholar]

Schlögl R., Angew. Chem. Int. Ed. 2015, 54, 3465.[DOI] [Abstract] [Google Scholar]36.

Reuter K., Catal. Lett. 2016, 146, 541.[Google Scholar]37.

Schnepf R. R., Cordell J. J., Tellekamp M. B., Melamed C. L., Greenaway A. L., Mis A., Brennecka G. L., Christensen S.,38. Tucker G. J., Toberer E. S., Lany S., Tamboli A. C., ACS Energy Lett. 2020, 5, 2027.[Google Scholar]

Lee J., Urban A., Li X., Su D., Hautier G., Ceder G., Science 2014, 343, 519. [DOI] [Abstract] [Google Scholar]39.

Ji H., Kitchaev D. A., Lun Z., Kim H., Foley E., Kwon D. H., Tian Y., Balasubramanian M., Bianchini M., Cai Z., Clément40.

Yang K., Oses C., Curtarolo S., Chem. Mater. 2016, 28, 6484.[Google Scholar]42.

Bellaiche L., Vanderbilt D., Phys. Rev. B 2000, 61, 7877.[DOI] [Abstract] [Google Scholar]43.

Li W., Ando Y., Minamitani E., Watanabe S., J. Chem. Phys. 2017, 147, 214106. [DOI] [Abstract] [Google Scholar]44.

Deringer V. L., Caro M. A., Csányi G., Adv. Mater. 2019, 31, 1902765.[DOI] [Abstract] [Google Scholar]45.

Squires A. G., Scanlon D. O., J. Mater. Chem. A 2023, 11, 13765.[Google Scholar]46.

Ångqvist M., Muñoz W. A., Rahm J. M., Fransson E., Durniak C., Rozyczko P., Rod T. H., Erhart P., Adv. Theory Simul47. 2019, 2, 1900015.[Google Scholar]

Zagorac D., Müller H., Ruehl S., Zagorac J., Rehme S., J. Appl. Crystallogr. 2019, 52, 918. [DOI] [Europe PMC free48. article] [Abstract] [Google Scholar]

Glawe H., Sanna A., Gross E., Marques M. A., New J. Phys. 2016, 18, 093011.[Google Scholar]49.

Zheng B., Fan J., Chen B., Qin X., Wang J., Wang F., Deng R., Liu X., Chem. Rev. 2022, 122, 5519. [DOI] [Abstract]50. [Google Scholar]

Malavekar D., Magdum V., Khot S., Kim J., Lokhande C., J. Alloys Compd. 2023, 960, 170601.[Google Scholar]51.

Sammes N., Phillips R., Smirnova A., J. Power Sources 2004, 134, 153.[Google Scholar]52.

Onwuli A., Hegde A. V., Nguyen K. V., Butler K. T., Walsh A., Digital Discovery 2023, 2, 1558.[Google Scholar]53.

Hochreiter S., Schmidhuber J., Neural Comput. 1997, 9, 1735. [DOI] [Abstract] [Google Scholar]54.

Park H., Onwuli A., Butler K. T., Walsh A., Faraday Discuss. 2025, 256, 601. [DOI] [Abstract] [Google Scholar]55.

Weston L., Tshitoyan V., Dagdelen J., Kononova O., Trewartha A., Persson K. A., Ceder G., Jain A., J. Chem. Inf.56. Model. 2019, 59, 3692. [DOI] [Abstract] [Google Scholar]

Tshitoyan V., Dagdelen J., Weston L., Dunn A., Rong Z., Kononova O., Persson K. A., Ceder G., Jain A., Nature 201957. 571, 95. [DOI] [Abstract] [Google Scholar]

Jang J., Noh J., Zhou L., Gu G. H., Gregoire J. M., Jung Y., Matter 2024, 7, 2294.[Google Scholar]58.

Zimmermann N. E., Jain A., RSC Adv. 2020, 10, 6063. [DOI] [Europe PMC free article] [Abstract] [Google Scholar]59.

Fawcett T., Pattern Recognit. Lett. 2006, 27, 861.[Google Scholar]60.

Saal J. E., Kirklin S., Aykol M., Meredig B., Wolverton C., JOM 2013, 65, 1501.[Google Scholar]61.

Kirklin S., Saal J. E., Meredig B., Thompson A., Doak J. W., Aykol M., Rühl S., Wolverton C., npj Comput. Mater. 201562. 1, 1.[Google Scholar]

Szymanski N. J., Rendy B., Fei Y., Kumar R. E., He T., Milsted D., McDermott M. J., Gallant M., Cubuk E. D., Merchant63. A., Kim H., Jain A., Bartel C. J., Persson K., Zeng Y., Ceder G., Nature 2023, 624, 86. [DOI] [Europe PMC free article] [Abstract] [Google Scholar]

Cheetham A. K., Seshadri R., Chem. Mater. 2024, 36, 3490. [DOI] [Europe PMC free article] [Abstract] [Google64. Scholar]

Antypov D., Collins C. M., Dyer M. S., Claridge J. B., Rosseinsky M. J., J. Appl. Cryst. 2025, 58, 659. [DOI] [Europe65. PMC free article] [Abstract] [Google Scholar]

Widdowson D. E., Kurlin V. A., arXiv 2024, https://arxiv.org/abs/2410.13796.66.

Juelsholt M., Chemrxiv 2025, https://chemrxiv.org/engage/chemrxiv/article‐details/685057d9c1cb1ecda05e9aec.67.

Cerqueira T. F., Sanna A., Marques M. A., Adv. Mater. 2024, 36, 2307085.[DOI] [Abstract] [Google Scholar]68.

Petersen M. H., Zhu R., Dai H., Aggarwal S., Nong W., Chen A. P., Bhowmik A., Garcia‐Lastra J. M., Hippalgaonkar K.,69. Dis‐CSP: Disordered crystal structure predictions 2025, https://openreview.net/forum?id=QAtKMi5epl.

Hargreaves C., Patyukova E., Antypov D., Icsdclient: A python interface for the icsd api clients with the requests70. library, https://github.com/lrcfmd/ICSDClient (accessed: April 2025).

Larsen A. H., Mortensen J. J., Blomqvist J., Castelli I. E., Christensen R., Dułak M., Friis J., Groves M. N., Hammer B.,71. Hargus C., D Hermes E., C Jennings P., Jensen P. B., Kermode J., R Kitchin J., Kolsbjerg E. L., Kubal J., Kaasbjerg K., Lysgaard S., Maronsson J. B., Maxson T., Olsen T., Pastewka L., Peterson A., Rostgaard C., Schiøtz J., Schütt O., Strange M., S Thygesen K., Vegge T., et al., J. Phys.: Condens. Matter 2017, 29, 273002. [DOI] [Abstract] [Google Scholar]

Merkys A., Vaitkus A., Butkus J., Okulič‐Kazarinas M., Kairys V., Gražulis S., J. Appl. Crystallogr. 2016, 49, 292. [DOI]72. [Europe PMC free article] [Abstract] [Google Scholar]

Liaw R., Liang E., Nishihara R., Moritz P., Gonzalez J. E., Stoica I., arXiv 2018, https://arxiv.org/abs/1807.05118.73.

## Full text links

![](images/dab4912705bf90783191e0e4614654743dfb5cdf2090827488dcc4a49d27dc1b.jpg)

## Similar Articles

To arrive at the top five similar articles we use a word-weighted algorithm to compare words from the Title and Abstract of each citation.

New developments in the Inorganic Crystal Structure Database (ICSD): accessibility in support of materials research and design. Belsky A, Hellenbrandt M, Karen VL, Luksch P Acta Crystallogr B, 58(pt 3 pt 1):364-369, 29 May 2002 Cited by: 383 articles | PMID: 12037357

Discovery of Crystalline Inorganic Solids in the Digital Age. Antypov D, Vasylenko A, Collins CM, Daniels LM, Darling GR, Dyer MS, Claridge JB, Rosseinsky MJ Acc Chem Res, 58(9):1355-1365, 17 Apr 2025 Cited by: 2 articles | PMID: 40243388 | PMCID: PMC12060266 a Free full text in Europe PMC

![](images/1947f2e544bc9481eac7c0ae9f150a89f6098c25696cb78ab13590a9b6224f3f.jpg)

Structure-Based Synthesizability Prediction of Crystals Using Partially Supervised Learning. Jang J, Gu GH, Noh J, Kim J, Jung Y J Am Chem Soc, 142(44):18836-18843, 26 Oct 2020 Cited by: 48 articles | PMID: 3310433

Artificial Intelligence for Materials Discovery, Development, and Optimization.

Madika B, Saha A, Kang C, Buyantogtokh B, Agar J, Wolverton CM, Voorhees P, Littlewood P, Kalinin S, Hong S ACS Nano, 19(30):27116-27158, 25 Jul 2025

Cited by: 22 articles | PMID: 40711807

Review

## Funding

## Follow us

![](images/8d4f164d9e3c297f9ff999ae941a8f829d76acdd8de7d2104c80f6c8fa81bf3f.jpg)  
News blog

![](images/99e527fd71f0ced39e002989787643f1b49238878b6b925e7a17aa1b0003da2e.jpg)  
Technical blog

![](images/1bf661db6f530096d4aa862acfd5a5fc460532c90dc079dbdcd637108499e2bb.jpg)  
Bluesky

![](images/e8b945a03a0fe3b11a0ad23b875cc41ce593bf77920c68d6b66e03687d5a53a6.jpg)  
YouTube

## Partnerships & funding

Europe PMC is developed by EMBL-EBI with support from the Europe PMC Funders' Group, in collaboration with the National Library of Medicine (NLM), as part of the PubMed Central International archive network.

![](images/f9beb2f44d1a12f4df84a2553d4f228d98210267ad2acf974ec4305152c6d765.jpg)

![](images/2778fffe80e86f8d53d5a96b7e9c80d5763e720381fe9a9642f92e972a583d06.jpg)

GLOBALBIODATACOALITION

EMBL-EBI

![](images/ceafe9ee39b777c8ce1ead1c21635fb94c8d65f3fc2af11b6840c421ef676aa6.jpg)

Europe PMC is an ELIXIR Core Data Resource, Global Core Biodata Resource, and conforms with EMBL-EBI’s long term data preservation policies