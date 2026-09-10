# 路线查新：一手来源、能力边界与修订记录

核验截止：2026-09-10。以下保留 9 月 9 日本地阅读和联网核验底稿；9 月 10 日的定稿复查修正在前，发生冲突时以复查为准。所有方法均未在本轮安装、训练或复现，公开入口不等于权重已下载、数据许可已取得或结果已验证。

## 定稿判断与证据等级

首选“内部发现多个候选骨架，再进行条件探索与集合建模”，备选“联合生成组成、晶胞和坐标并加入跨构型观测”。前者仍必须让程序补全组成、晶胞和坐标，不能要求用户给母体 CIF。现有证据支持进入小规模、可证伪实现，**不支持已确立算法新颖性或效率优势**。

材料领域已经覆盖元素/化学体系条件、坐标与晶胞联合生成、局域配位引导、无模板观测辅助结构求解；统计领域已经覆盖残差驱动支持扩张和混合建议分布。潜在贡献只能具体到：集合失配能否帮助找到普通结构生成预算遗漏的有效骨架，并使后续可计算建议分布的采样在全成本下更有效。实现成功也不等于首次，必须显示非平凡效果。

本文件分开记录四类证据：**论文正文声称**、**官方接口/源码可见**、**本轮实际执行**、**据此作出的设计推断**。本轮实际执行包括文件阅读、网页核查与书目 helper；不包括生成器推理、材料实验、权重下载或复现。

### 2026-09-10 最新版本复查：覆盖旧底稿的三项更正

1. ACG 最新公开记录为 **arXiv:2604.13354v3，2026-06-25**，不是旧底稿采用的 v1。已再次打开[版本记录](https://arxiv.org/abs/2604.13354)与[v3 正文](https://arxiv.org/html/2604.13354v3)，其 §2.2–2.3 仍以预测清洁结构上的近似 guidance 为基础，不能据此称精确条件后验。[当前官方仓库](https://github.com/link-lab3629/scout-matter)由 v3 正文直接链接；Inirius 地址仅保留作旧入口历史。
2. scout-matter 当前 README 已有 `mean_coordination`、`target_coordination_share`、`ranked_coordination` 三类目标，并支持元素组。最后一类通过周期近邻排序的 softplus 边界惩罚控制整数配位，第二类鼓励目标配位占比；所以不能把“配位比例/整数配位引导”包装成项目新增。它们仍是软目标和采样接口，本轮未执行硬条件通过率测试；结构内部的均值/占比不能直接改称跨构型实验平均。README/代码入口已读，模型完整权重与数据实体未拉取。
3. [JANUS 最新记录](https://arxiv.org/abs/2608.19116)仍仅 v1（2026-08-19）。已重读[正文 Overview 与 Eq.1](https://arxiv.org/html/2608.19116v1)：身份、位移、体积可变，但参考位点数与 crystalline basin 有限制；不同 fcc/bcc 使用各自模型。它是最接近的无序热力学采样竞争工作，不能淡化成“只做占位”。本轮未找到作者确认的代码/权重入口，状态是未确认而非未公开。

蛋白集合 guidance 的最近正式工作应引用 **Nature Biotechnology 2026**，不是只引用 2024 预印本。[正式文献](https://www.nature.com/articles/s41587-026-03166-5)已重新访问，发布日期 2026-06-29；集合平均观测的联合引导直接重叠路线 B 的外层机制。其“测量一致的解释集合”也不能直接当成热力学总体。下文保留 2024→ICML2025→Nature2026 的关联与版本差异。

### 查新循环：候选机制 → 第一轮反证 → 修订 → 第二轮复查

|阶段|检查的主张|最接近证据|实际修订|
|---|---|---|---|
|能力拆解|无需 CIF；必备元素；局域条件；无序集合|AIRSS/PyXtal、MatterGen/FlowMM、ACG、Dis-GEN/DMFlow、JANUS|这些是必须实现的能力，不能各自称创新；单结构、平均占位、显式集合分开|
|机制第一轮|集合残差驱动新结构搜索及扩池|ADCG/exchange、BER/BioEn、EPSR|撤去“首次残差反馈/支持扩张”；有限池优化只解释池内权重|
|第一轮补查|无初始晶格，靠观测和物理势生成；多个样本联合匹配实验|MaxEnt 液固、FEAR/ECMR；2024/2025/2026 蛋白 guidance|撤去“首次无晶格观测驱动成结构”和“首次跨样本引导”|
|修订机制|发现阶段利用集合缺口；生产阶段冻结可计算的全局混合 proposal，再作 MH 校正|标准 independence MH / adaptive mixture MCMC|不把校正公式和冻结动作称创新；发现阶段样本与生产阶段频率分开|
|定稿复查|上述方法用于组成/骨架变化的无序晶体是否还留有效差异|最新 ACG v3、JANUS v1、Nature2026；AIMM|仅保留跨骨架发现效率的待验证假设。证明不替代混合速度；稀有局域 motif/低接收率可能否定方案|

第二轮实际检索以三项核心为单位，每项三种表述；没有把候选算法名称作为唯一查询词。原始查询如下（2026-09-10，web 检索；搜索发现后只以论文/官方页面作结论证据）：

|核心|查询 1|查询 2|查询 3|回到的一手来源|
|---|---|---|---|---|
|元素与局域输入|`crystal generation required elements local coordination constraint guidance 2026`|`inorganic crystal generation chemical system bond lengths coordination training free 2025 2026`|`crystal structure generation elemental composition coordination motifs scout matter`|ACG v3 与当前官方 README；MatterGen generator.py|
|集合缺口驱动发现|`ensemble observable residual adaptive sampling structure discovery maximum entropy crystal 2026`|`missing support ensemble refinement crystal polymorph adaptive conditional gradient`|`joint ensemble diffusion guidance experiment averaged observation protein crystal 2026`|ADCG/exchange、MaxEnt 液固、Nature2026 蛋白集合；下文按方法定位|
|冻结可计算全局 proposal|`adaptive independence Metropolis Hastings mixture proposal freeze adaptation multimodal crystal sampling`|`ensemble residual trained proposal Metropolis Hastings crystal composition polymorph sampling`|`neural sampler disordered materials JANUS lattice global proposal detailed balance 2026`|AIMM 原始预印本/出版社条目、JANUS 方法；不能用搜索未命中证明没有前例|

五项必要能力对应的检索范围为：组成确定（chemical system / variable composition / de novo composition），骨架坐标晶胞（AIRSS / Wyckoff / joint lattice-coordinate generation），局域条件（coordination / bond distance / local motif），无序排列（occupancy / short-range order / vacancy / neural thermodynamic sampler），统计解释（ensemble average / Bayesian refinement / MaxEnt / reverse Monte Carlo）。第一轮底稿记录方法与访问边界，但未完整保存每个历史查询，不能补造历史日志。第二轮上述 9 条查询为本文件新执行记录。

### 冻结混合 proposal 的直接统计先例

Florian Maire, Nial Friel, Antonietta Mira, Adrian Raftery，*Adaptive Incremental Mixture Markov chain Monte Carlo*：[arXiv:1604.08016](https://arxiv.org/abs/1604.08016)，[正式 DOI 10.1080/10618600.2019.1598872](https://www.tandfonline.com/doi/abs/10.1080/10618600.2019.1598872)。作者摘要明确用独立 MH 混合高斯建议分布，在目标与 proposal 局部失配大时新增分量，分量数不预定。本轮已核验摘要和正式条目；PMC 正文验证码、arXiv HTML Cache miss，未完整复核其定理或官方代码。不引用其收敛结论来担保项目算法。

更早的 Giordani–Kohn，[Adaptive Independent Metropolis-Hastings by Fast Estimation of Mixtures of Normals](https://arxiv.org/abs/0801.1864)，也明确学习混合高斯并作独立 MH。本轮读作者摘要，未核查全部证明及代码。两者足以否定“学习混合 proposal＋MH 本身新颖”；不证明集合观测引导的晶体空间效率已被研究完。

对首选机制的评价为 **PROCEED WITH CAUTION**：可以实现探索性机制，但必须对比同预算无反馈发现、固定池重加权、局域采样和已知混合 proposal 基线。未发现单篇论文完全覆盖本项目最小输入与拟议全流程，因此不把整个方向判为已被完成；也没有证据给它打已确立新颖性的分数。

### 可实际引用的公开审稿

[Nature Biotechnology 2026 的 6 页 Peer Review file](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41587-026-03166-5/MediaObjects/41587_2026_3166_MOESM3_ESM.pdf)已通过正式页附件重新获取文本。直接旧 URL 首次 Internal Error 后，点击正式页的 Peer Review 链接成功；这不是“文件不存在”。

- PDF 第 1 页 Reviewer 1：数据一致不等于 Boltzmann 平衡群体，建议检查能量/重加权；第 1–2 页 Reviewer 2：要求与其他集合模型比较并考虑实验条件。第 2 页 Reviewer 3：要求原生 AF3 基线、引导权重副作用、未解结构案例及许可可访问性。
- 第 3 页作者回复：承认热力学解释尚有问题，讨论能量重加权并增加比较；这些是作者回复和评估声称，不是数学充分条件。正文已限定其解释集合语义。
- 文件首页说明部分审稿内容因未获发布许可而删节。只引用可见部分，不猜测接收原因。其他 OpenReview 抓取受浏览器验证影响的具体页面列在下文；没有伪称已读评论。

### 书目 helper 执行记录与限制

已先读取 `verify_papers.py --help` 及输入模式，2026-09-10 经正常网络审批运行 `/home/ubuntu/Auto-claude-code-research-in-sleep/tools/verify_papers.py`。输入仅为公开 arXiv ID/DOI，未外发研究设想；命令采用 `--input verify_papers_input.json --output verify_papers_output.json --cache-dir verify_cache`，三者实际均在本次 `/tmp/tqpc-route-20260909-Mjp1mU/` 暂存目录。

第一批 17 条结果为 **PASS，17 verified，0 pending**：ACG、JANUS、MatterGen、DMFlow、Dis-GEN、SCIGEN、ADCG、Exchange、BioEn、BER、Metainference、RMCProfile7、EPSR、MaxEnt 液固、Experiment-guided AF3、2024 Protein ensemble、ECMR。arXiv 或 Crossref 确认的是标识符存在；输入未送题名，所以 helper 不证明题名/作者/版本一一对应，更不证明正文支持本报告结论。关联关系仍由上述一手页面人工阅读判断。

第二批另以 `verify_papers_second_input.json` / `verify_papers_second_output.json` 核验 AIMM、Giordani–Kohn、FEAR-aSi、FEAR-silicate，四条亦为 PASS/verified。合计 21 条存在性确认。未进入这两批的本地候选暂标 **[UNVERIFIED-helper]**，不等同于已证伪或未找到论文；正文/官方入口能否访问另记。下文“本地阶段外网待核验”是历史状态，不覆盖这 21 条已完成的存在性检查。脚本成功不把全部文献自动升级为复现可用。

### Metainference 的实际可复用边界

Bonomi、Camilloni、Cavalli、Vendruscolo，*Metainference: A Bayesian inference method for heterogeneous systems*，Science Advances 2，e1501177（2016），[DOI](https://doi.org/10.1126/sciadv.1501177)。[原始预印本摘要](https://arxiv.org/abs/1509.05684)及[PLUMED v2.10 官方实现文档](https://www.plumed.org/doc-v2.10/user-doc/html/_m_e_t_a_i_n_f_e_r_e_n_c_e.html)已核验；PMC 正文当前验证码，不谎称此次完整重读了推导。

官方接口默认跨 replicas 平均前向观测，区分有限副本均值误差与实验/模型噪声参数，提供 Gaussian、outlier 等噪声模型；有偏采样重加权需知道实际 bias，不能只把残差最小权重当后验。其前向观测由外部动作传入，仍需粒子状态和可运行物理引擎；不是只给元素就产生未知晶体。

[PLUMED-NEST 19/004 归档](https://www.plumed-nest.org/eggs/19/004/)列出论文、PLUMED 2.0 及 MI-UBQ 示例包。页面可读，未下载包或运行；这个官方资产入口可作为小型已知体系强基线的起点，跨组成/多骨架仍需实现与验证。有限副本误差项不自动提供完整结构模型不确定性。

## A. 从项目 paper/ 出发的核查

### 2026-09-10 补充的基础组件资源核验

- **AIRSS**：Pickard–Needs，*Ab initio Random Structure Searching*，[论文记录](https://arxiv.org/abs/1101.3987)。9月9日已读[作者机构软件页](https://www.mtg.msm.cam.ac.uk/Codes/AIRSS)，说明合理密度/间距的随机结构加弛豫，并提供GPL2源码下载；9月10日重开该页遇到Internal Error，不能据此说软件不可获得。[结构构造文档](https://airss-docs.github.io/technical-reference/building-structures/)再次可读。没有神经权重要求；未下载编译发行包。调用它前由本程序生成 `.cell` 搜索规则，无需用户提供结构CIF。
- **PyXtal**：[官方仓库](https://github.com/MaterSim/PyXtal)已由旧 `qzhu2017/PyXtal` 重定向核验；[官方使用文档](https://pyxtal.readthedocs.io/en/latest/Usage.html)展示 `from_random`，输入维度、空间群、元素与计数并可设晶胞/距离公差。代码/文档可读，无需训练权重；未安装运行。它不自动推断全部组成，也不保证实验集合统计，本程序需在外层补全计数和群选择。
- **FlowMM**：Miller、Chen、Sriram、Wood，*FlowMM: Generating Materials with Riemannian Flow Matching*，ICML2024；[准确标识符为2406.04713](https://arxiv.org/abs/2406.04713)，不是模型记忆输出的2406.04716。[官方代码](https://github.com/facebookresearch/flowmm)已读，README明确CSP与DNG两类训练/评估，CSV数据在 `data/`，评估要求 `PATH_TO_CHECKPOINT`；本次未确认预训练权重下载条目，未取数据实体/推理。代码CC-BY-NC，子模块有独立许可。它是两路线都可复用的结构来源，模型频次不自动等于物理人口。
- **GenMS**：Yang等，*Generative Hierarchical Materials Search*，NeurIPS2024；[正式论文方法§2及Algorithm1](https://proceedings.neurips.cc/paper_files/paper/2024/file/447d012bd95b6767a4bfdebf96cdfcc9-Paper-Conference.pdf)、[准确arXiv记录2409.06762](https://arxiv.org/abs/2409.06762)。先从语言产生化学式，再扩散生成、属性打分和树搜索，已经自动补全部分结构信息。[作者项目页](https://generative-materials.github.io/)9月9日可读，9月10日抓取空文本；未定位全套官方代码/权重/数据可复现包，不能说已有可直接调用的完整开源GenMS。未取得公开审稿文本。
- **Dis-GEN作者拼写复核**：本地转录文本写 `Martin Hofmann Petersen`，但[arXiv官方作者及提交者记录](https://arxiv.org/abs/2507.18275)均为 `Martin Hoffmann Petersen`；下文统一采用官方双f拼写，保留本差异说明，不改原始文献。

这些补充条目的网页/文档核验与21条helper存在性核验分开；未在helper批次中的条目不虚报helper通过。

范围：按委派只读读取 `paper/`，已阅读 research-lit SKILL.md。本报告是本地证据提取，不是完成联网查新；全部书目外网核验状态为 `verify_pending`，不能以目录年份代替出版年。没有调用 agy，也未写入 FUSE。下列能力是论文声称或本地正文所载；未运行其公开实现。优先阅读既有 full.md 的标题、摘要、引言；另外用 pypdf 提取所选 PDF 前三页到 `/tmp/tqpc_local_lit_pages/`（pdftotext 不可用）。

PDF补核进度：12份前三页已成功提取（02/04/05/06/07/09/13/14/15/16/32/34）；08/20/22/33/35的PDF直接读取仍等待FUSE，已通过既有全文Markdown阅读其摘要/引言。10只有摘要。不能称全部所选论文的PDF前三页均已读取。

## 首要结论

1. “不要求用户 CIF，联合生成组成/晶胞/坐标”已被 MatterGen、FlowMM 等覆盖，不能作为创新；“局域配位/键长的免训练引导”已有 Adaptive Constraint Guidance/scout-matter，必须正面对照。
2. AIRSS 早已用化学键长、配位、对称性知识构造和筛选无模板随机结构；PyXtal 从组成及空间群产生随机结构。因此路线 A 的内部骨架生成有现成强基线，不能把串联称新方法。
3. Dis-GEN、DMFlow 的平均占位/概率向量不是经验证的相关原子排列集合。这里确有对象差异，但是否形成方法贡献仍须与 JANUS、RMC、BioEn/MaxEnt、Metainference 比较，不可凭对象差异断言新颖。
4. 本地材料存在错配：`18_2020_Ceder_Disordered_SRO/full.md` 实际是行列式随机估计论文；不得引用成 Ceder/SRO。`04_2014_SQS` 正文首页日期 2021；不得采用目录年份。`10_2025_Dis-CSP` 仅摘要且作者/内容与 Dis-GEN 高度重叠，需查版本关系。

## 本地相关文献与实际能力

|目录（各目录 full.md 为主要文本入口）|正文精确题名/作者|能力、输入与局限|
|---|---|---|
|02_2011_AIRSS|Ab initio Random Structure Searching — Chris J Pickard, R J Needs|随机初始坐标/晶胞加能量松弛；可施加化学及实验约束。搜索多个低能极小值，不等于热力学集合。重要非学习强基线。|
|04_2014_SQS|Special quasirandom structure in heterovalent ionic systems — Atsuto Seko, Isao Tanaka|固定晶格与组成上使相关函数接近随机合金。正文指出超胞周期造成长程相关误差，物性不一定随常用大小收敛。不能代替无模板生成或相关无序后验。|
|05_2019_PyXtal|PyXtal: a Python Library for Crystal Structure Generation and Symmetry Analysis — Scott Fredericks, Kevin Parrish, Dean Sayre, Qiang Zhu|输入组成及对称群，自动找 Wyckoff 组合；可指定最短距离、晶胞等。无需用户 CIF，但元素集合到整数计数/空间群仍需外层补全。|
|06_2021_CDVAE|Crystal Diffusion Variational Autoencoder for Periodic Material Generation — Tian Xie, Xiang Fu, Octavian-Eugen Ganea, Regina Barzilay, Tommi Jaakkola|生成周期材料，latent 预测整体结构性质，再迭代坐标及原子类型；训练数据物理先验，不是用户局域硬条件或实验平均推断。|
|07_2023_DiffCSP|Crystal Structure Prediction by Joint Equivariant Diffusion — Rui Jiao et al.|主任务已知组成，联合产生晶胞与分数坐标；正文也扩展 ab initio generation，不应说只能已知组成。github.com/jiaor17/DiffCSP 为论文给出的代码地址，待现网确认权重。|
|08_2023_MatterGen|MatterGen: a generative model for inorganic materials design — Claudio Zeni, Robert Pinsler, Daniel Zügner et al.|联合去噪 atom types、coordinates、lattice；adapter 加标签微调后化学体系、对称性、标量性质条件。训练数据 Alex-MP-20，正文写 607684 个最多20原子结构。该数字仅记录论文版本，非本轮实验。多生成样本是模型样本，不自动为有限温度无序集合。|
|09_2024_Dismai-Bench|Dismai-Bench: Benchmarking and designing generative models using disordered materials and interfaces — Adrian Xiao Bin Yong, Tianyu Su, Elif Ertekin|固定材料体系分别训练，包含256–264原子无序合金、界面、非晶硅；有结构对照基准。适合提出超胞及独立结构统计，不能证明开放元素输入通用能力。首页 DOI 为模板占位符，不可引用。|
|10_2025_Dis-CSP|Dis-CSP: Disordered crystal structure predictions — Martin Petersen et al.|本地只有摘要，生成部分占位与空位，ICSD 训练；可能是 Dis-GEN 早期版本。|
|13_2025_Dis-GEN|Dis-GEN: Disordered crystal structure generation — Martin Hoffmann Petersen et al.（官方拼写；本地转录有差异）|Wyckoff-based VAE，显式部分占位，保持晶体学对称性；基于 ICSD。不是显式相关超胞集合。全文未检出代码或数据公开地址；不可据此宣称不可获得，需要官网查。|
|14_2025_Learning_Crystallographic_Disorder|Learning Crystallographic Disorder: Bridging Prediction and Experiment in Materials Discovery — Jakob KS, Walsh A, Reuter K, Margraf JT|判别组成易发生无序的分类器，不是结构生成器。正文有 DOI 10.1002/adma.202514226。可用于讨论理想有序0K稳定性的局限。|
|15_2026_DMFlow|DMFLOW: DISORDERED MATERIALS GENERATION BY FLOW MATCHING — Liming Wu et al.|统一有序/替位/位置无序表示；联合 lattice、fractional coordinates、disorder weights、PD displacement；simplex 权重球面重参数化；两阶段离散化。CSP与DNG，COD数据。占位权重和离散化 ensemble voting 不能直接当作实验平均约束下微观分布。未在全文检出公开代码地址，需联网。|
|16_2026_DynaCrys|DYNACRYS: CRYSTAL GENERATION WITH DYNAMIC SPACE-GROUP DIFFUSION — Zhuotao Jin et al.|两阶段生成；symbolic阶段空间群、Wyckoff占据、元素共同变化，再产生几何。不要求生成始终固定初始空间群。但仍不见集合观测推断；两阶段并不等于必须用户给母体。|
|20_2024_MACE_MP0_Universal_Potential|A foundation model for atomistic materials chemistry — Ilyes Batatia et al.|通用机器学习势，可作为能量/力先验候选。不能因低模型能量声称真实材料；当前子任务未核查目标化学环境的域外可靠性。|
|22_2024_FlowMM_Riemannian_Flow_Matching|FlowMM: Generating Materials with Riemannian Flow Matching — Benjamin Kurt Miller, Ricky T. Q. Chen, Anuroop Sriram, Brandon M. Wood|CSP给计数和元素，DNG同时产生组成和结构；联合 lattice、fractional coords、atom types。生成概率是数据分布，需要另定义条件和物理解释。|
|32_2026_Adaptive_Constraint_Guidance|Fine-tuning-Free Diffusion Model with Adaptive Constraint Guidance for Inorganic Crystal Structure Generation — Auguste de Lambilly et al.|免重训可微 guidance 已包括 atomic volume、local coordination environments、near-neighbor motifs，MatterGen实现。最接近局域输入控制；引导强度手调且故意不过度严格，说明硬条件保证与引导不同，但后验过滤本身非创新。|
|33_2025_LeMat-GenBench|LeMat-GenBench: A Unified Evaluation Framework for Crystal Generative Models — Siddharth Betala et al.|标准评估12模型，稳定/新颖/多样性权衡；论文给 github.com/LeMaterial/lemat-genbench 与HF榜单。可用于物理与覆盖评估，不应只以低残差验收。|
|34_2026_Symmetry_Aware_Conditional_Crystal_Diffusion|Symmetry-aware Conditional Generation of Crystal Structures Using Diffusion Models — Takanori Ishii, Kaoru Hisama, Kohei Shinohara|WyckoffDiff-Adaptor先生成对称原型，再经 PyXtal 产生坐标/晶胞；条件元素与能量。正文承认不合理化学键与Wyckoff预测局限。是路线A近邻。|
|35_2025_SCIGEN|Structural Constraint Integration in Generative Model for Discovery of Quantum Material Candidates — Ryotaro Okabe et al.|预训练扩散上逐步mask指定结构分量，可控制图案/元素/晶胞部分；初始化约束结构无需本身稳定。论文声称条件采样证明，需读假设，不应推广到任意非线性配位与集合平均。代码 github.com/RyotaroOKabe/SCIGEN，数据 DOI 10.6084/m9.figshare.c.7283062.v1。|

## 可直接定位的本地证据

- PDF前三页额外核验：DMFlow §4.1 的PD仅支持每site至多两个候选位置；DynaCrys前3页称符号解码的rejection仅对其factorized clean-state distribution条件于合法性精确，非任意物理目标。Adaptive Guidance本地PDF为arXiv:2604.13354v3（2026-06-25）；WyckoffDiff-Adaptor本地PDF为arXiv:2601.08115v1（2026-01-13）。

- `paper/02_2011_AIRSS/full.md:63`：化学知识包括偏好键合元素、近似键长、配位数。`:115–118`：O–Si–O units与三配位碳筛选；`:130` shake 同时原子位移和晶胞调整；`:141` 保留约束会限制搜索，释放约束会产生偏置且不保证全局最优。
- `paper/07_2023_DiffCSP/full.md:59`：主任务分布 `p(L,F|A)`。
- `paper/08_2023_MatterGen/full.md:23–35`：adapter与三组件联合去噪。
- `paper/32_2026_Adaptive_Constraint_Guidance/full.md:57`：off-the-shelf guidance；明确 interatomic distances / coordination numbers；公开实现 https://github.com/link-lab3629/scout-matter。`:257`：少量候选强度测试，保留较低强度而非严格强制。`:403`：代码；`:554,858`出现旧地址 https://github.com/Inirius/scout-matter，需核实重定向/版本。
- `paper/35_2025_SCIGEN/full.md:63`：coordination numbers和short-range ordering仍列未来方向；`:75,79`：近邻磁性键距及分量mask；`:119`输入 constrained structure、mask、diffusion model；`:215`官方代码声明；`:557`补充材料条件分布证明开始，应核对其成立条件。

## 仅笔记来源，不可当作已读正文

- `paper/36_2015_Bayesian_Ensemble_Refinement/SOURCE.md`：Hummer & Köfinger, Bayesian ensemble refinement by replica simulations and reweighting, JCP143243150(2015), DOI https://doi.org/10.1063/1.4937786, arXiv https://arxiv.org/abs/1509.04447。笔记提示该类方法也支持自适应采样，不应描述为仅固定池重加权。
- `paper/37_2016_Metainference/SOURCE.md`：Bonomi et al., Metainference: A Bayesian inference method for heterogeneous systems, Sci Adv2e1501177(2016), https://doi.org/10.1126/sciadv.1501177。需读误差模型与副本有限样本项。
- `paper/40_2026_JANUS/SOURCE.md`：JANUS: A Multi-modal Foundation Neural Sampler for Disordered Materials，Blessing et al., https://arxiv.org/abs/2608.19116。本地笔记声称联合身份/坐标/体积的能量神经采样，必须读官方正文及代码，这可能比通用晶体生成更接近本任务。

## 外网补查优先序

1. JANUS 原文、N变化/组成范围、先验、路径权重、条件引导究竟单构型还是集合平均、代码/权重及训练成本。
2. scout-matter原文与代码：约束是否硬保证、组成化学体系输入确切语义、局域环境分布是不是对每结构而非对生成集合拟合。
3. GenMS及RMC/RMCProfile、EPSR、ECMR/FEAR、MaxEnt/BioEn：从化学知识/观测组装初始结构与采样、物理先验、实验误差和跨组成模型。未在本地找到独立全文，不能遗漏。
4. MatterGen化学体系约束是否强制每个必需元素出现、模型支持原子数范围、代码权重当前可获取性；DiffCSP-CSP与DNG权重分别核查。
5. DMFlow/Dis-GEN/DynaCrys官方元数据、代码权重数据；ICSD许可与COD可获取性；不要把公开论文等同训练资产可复用。
6. SCIGEN补充条件采样证明，以及路径mask的因子化/精确反向过程假设；不可把论文宣传句当一般概率正确性。

## 算法设计启示（本地证据后的推断，非新颖性结论）

选择内部生成骨架再扩展无序采样可以保持无需用户CIF；但必须保留跨组成/骨架多个候选与未覆盖范围记录。局域硬条件需要在最终构型重验，观测平均需要独立约束模块。微观池不足导致的拟合失败，应与约束冲突和物理先验失配分开。可贡献方向更可能是可证伪的“约束集合暴露缺失结构支持后有针对性地新增候选”的机制，而不是通用联合生成或残差引导本身；此方向也须对照已有自适应最大熵采样/column generation才能判断。

## B. 联合生成与约束生成底稿

核验时间：2026-09-09。本子任务核验论文方法、官方仓库和资源入口；未安装模型，未下载完整权重/数据，未运行生成。网页抓取成功仅证明入口可访问。没有把批量生成、位点占据概率或单晶胞内部的配位分布称为跨构型集合统计约束。

## 1. Adaptive Constraint Guidance / scout-matter

- Auguste de Lambilly 等，**Finetuning-Free Diffusion Model with Adaptive Constraint Guidance for Inorganic Crystal Structure Generation**, 2026，arXiv:2604.13354v1，4月14日；本次未核实正式期刊接收。
- 方法已读：正文 §2.2–2.3 与 SI §D.1–D.4。在 MatterGen 的预测清洁结构上计算可微损失，加入前向/反向 guidance、重加噪自循环和梯度归一化；§2.2.3 明说理论保证需要进一步研究，不能写成精确条件后验采样。[方法全文](https://arxiv.org/html/2604.13354v1)
- 输入无需 CIF；官方示例输入 `chemical_system: Li-Co-O`、Co-O 环境目标 `[6,2.6]` 和引导参数，组成计量、坐标及晶胞由底层模型处理。可针对体积、近邻类型/数目、能量等多目标引导。SI D.1 首先是**一个结构内部**A位点的平均B近邻数，还提出配位分布散度以防平均掩盖2/6配位混合；这不是跨多个候选的实验集合均值约束，也不是硬保证。[官方使用接口](https://github.com/Inirius/scout-matter)
- 论文给的 `https://github.com/Inirius/mattergenbis` 实际重定向到 `Inirius/scout-matter`，入口可读。README 指向 MatterGen 风格 checkpoints/data-release，尚未逐文件确认独立完整权重及案例数据；未运行。无具体公开审稿意见取得。
- 对 TQPC：不能再声称“无需训练地用局域配位约束引导联合晶体生成”本身新颖；可争取的差异必须是清楚定义的无序集合目标、跨构型观测及有效性验证。

## 2. DMFlow

- Liming Wu, Rui Jiao, Qi Li, Mingze Li, Songyou Li, Shifeng Jin, Wenbing Huang，**DMFlow: Disordered Materials Generation by Flow Matching**, arXiv:2602.04734v1，2026-02-04。[论文](https://arxiv.org/html/2602.04734v1)；官方仓库引用条目标为 KDD 2026 AI for Sciences Track，但未从会议官网独立核对接收。
- 已读 §4.1–4.4、§5。DNG 联合生成晶胞L、替位占据S、坐标F、位置占据W及第二坐标F′。主体是二位置无序，附录E讨论高阶扩展。CSP 的输入比“必备元素”更强：§4.2固定S、W，不能概括成仅化学式。DNG无需用户 CIF，但本次没看到“必含元素集合+局域/集合实验约束”的现成接口。
- 占据概率在单纯形上，球面重参数化进行流匹配，再离散化。方法中的 ensemble voting 是离散化步骤，**不等于物理构型集合后验/实验集合观测拟合**。从边缘位点概率到相关超胞构型仍有语义鸿沟。
- [官方代码](https://github.com/GLAD-RUC/DMFlow)已公开，默认 release 分支，含训练/采样/评估。README Data 明列 COD SD/SPD、最多20位点子集，CSV经Git LFS获取。Sampling接受 `/path/to/checkpoint.ckpt`；本次README未找到预训练权重下载入口，故写“代码和数据入口公开，预训练权重未确认”，不能写“代码未发布”。许可证CC BY-NC 4.0；未下载运行。
- [ICLR2026投稿页](https://openreview.net/forum?id=hECemWeuhT)访问被浏览器验证挡住，未获得审稿文本，不推断评分/拒稿原因。

## 3. Dis-GEN / Dis-CSP 方法族

- Martin Hoffmann Petersen 等，**Dis-GEN: Disordered crystal structure generation**, 2025，arXiv:2507.18275v1（7月24日）；[方法全文](https://arxiv.org/html/2507.18275v1)。**Dis-CSP: Disordered crystal structure predictions** 是同团队 ICLR2025 AI4MAT 工作坊工作，[会议官方条目](https://iclr.cc/virtual/2025/32986)，OpenReview QAtKMi5epl。本次证据支持视作同一团队同技术路线的前后版本族；未获得作者明确“改名”声明，勿说完全相同版本或算作两个独立算法。
- 已读Dis-GEN §4.4–4.5：Wyckoff表示VAE生成对称一致的部分占据、空位结构。无需用户CIF的latent生成成立；§4.5可优化组成/空间群/部分占据，但明确尚不能按期望物性条件生成；讨论指出超胞配置与集合平均仍需外部方法。
- 实际代码 [latent_space_optimization.py](https://github.com/mahpe/Dis-GEN/blob/main/latent_space_optimization.py) 定义Zn/V/O及occupaction，KDE采样latent，Adam优化解码的元素损失；`decode` 返回元素、Wyckoff multiplicity/letter、坐标、空间群、晶格与disordered_site。它已与“从元素补全结构”重叠，但软latent损失不证明每个候选必含所有元素。批均值loss也不等于集合实验统计约束。
- [官方仓库](https://github.com/mahpe/Dis-GEN)可读；[DTU模型条目](https://data.dtu.dk/articles/software/The_models_used_in_i_Dis-GEN_Disordered_Crystal_Structure_Generation_i_/29827481)可读，DOI 10.11583/DTU.29827481，下载入口标263.88 MB，包括best/exit checkpoint、配置日志及ICSD split IDs。**split IDs不是ICSD原始CIF开放下载许可**；未下载运行。
- OpenReview PDF入口被浏览器验证挡住，未取得具体审稿。

## 4. SCIGEN

- Ryotaro Okabe 等，**Structural constraint integration in a generative model for the discovery of quantum materials**, Nature Materials 2025，DOI 10.1038/s41563-025-02355-y。预印本arXiv:2407.04557初版标题为 *Structural Constraint Integration in Generative Model for Discovery of Quantum Material Candidates*。期刊入口本次抓取失败；正式标题/DOI由[作者官方仓库](https://github.com/RyotaroOKabe/SCIGEN)交叉确认。
- 已读[预印本方法及SI II–IV](https://arxiv.org/html/2407.04557v1)：给定几何motif的约束结构与mask，对L/F/A分别融合约束噪声路径与基础扩散输出。用户不必给CIF，但需指定/构造部分motif，剩余元素坐标晶胞分量生成。不能把它称为固定完整骨架；也不能把结构mask约束扩张成一般实验集合统计。其conditional-sampling论证需要单独检查假设，不能转赠给TQPC。
- [gen_mul.py](https://github.com/RyotaroOKabe/SCIGEN/blob/main/gen_mul.py)实际指定 `sc_list`、`atom_list`、各motif原子数范围、c轴选项、frac_z；支持自定义SC类。默认示例范围不是用户元素约束的硬验证器。
- 官方README给权重地址 `https://figshare.com/ndownloader/articles/27778134/versions/1` 和数据合集 DOI 10.6084/m9.figshare.c.7283062。代码入口可读；权重URL通过web尝试返回Internal Error，故仅确认作者提供入口，不能声称下载可用。本次未运行、未得具体公开审稿。

## 5. MatterGen

- Claudio Zeni 等，**A generative model for inorganic materials design**, Nature 2025，DOI 10.1038/s41586-025-08628-5；预印本标题 *MatterGen: a generative model for inorganic materials design*，arXiv:2312.03687。[官方代码与引用](https://github.com/microsoft/mattergen)
- 本次论文全文入口受抓取错误/验证码影响，补读[generator.py](https://github.com/microsoft/mattergen/blob/main/mattergen/generator.py)：输出由坐标、atomic_numbers、晶胞长度角度与num_atoms构建；`num_atoms_distribution`默认ALEX_MP_20；`generate`断言所有条件键必须为模型训练过的字段。`target_compositions_dict`要求CSP模型，不是通用DNG模型直接接收固定组成。
- 官方README给chemical_system、能量、磁密度及联合条件的预训练例子；无需用户CIF。chemical_system不等于逐候选必含元素硬保证。未看到现成局域配位与跨构型实验集合接口；前者已被上面的scout-matter补充。评估使用disordered structure matcher不能证明生成的是显式相关无序集合。
- 代码、checkpoints和数据Git LFS入口可达，README说明Linux/CUDA环境；本次未拉取LFS实体、未推理，不把入口公开当复现完成。具体公开审稿内容未取得。

## 决策含义

上述证据已足够否定宽泛“首次无CIF/首次元素条件/首次联合生成/首次局域约束/首次无序生成”的立项口号。仍待验证的窄问题是：在可变组成和骨架空间中，让**显式构型集合**满足用户必备元素、逐构型硬条件与带误差的集合观测，同时检验未输入统计及物理适用性。这里的“仍待验证”是研究空间推断，不是无人做过的查新结论。

## C. 集合目标与主动扩张底稿

核验日期：2026-09-09。范围：读取本地 FABLE 报告相关定义与来源后，重新访问以下论文方法和官方软件入口；未运行软件，未调用 agy。结论属此次范围内的比较，不是穷尽查新。

## 最重要的判断

“用当前集合残差/对偶变量寻找新结构，再扩张支持、重拟合权重”本身已有直接的数学先例。把观测向量记为 f(x)，把当前均值记为 m，搜索 argmin_x <f(x),∇D(m−y)> 正是测度上的 conditional gradient / exchange 方法。可发展的是晶体空间里的可执行搜索 oracle、有效约束、搜索成本与独立验证，不能把这条循环本身冠为新原理。

## 1. 最接近支持扩张：ADCG

Nicholas Boyd, Geoffrey Schiebinger, Benjamin Recht. *The Alternating Descent Conditional Gradient Method for Sparse Inverse Problems*. SIAM J. Optim. 27(2), 616–639 (2017). DOI 10.1137/15M1035793。

- 正式元数据：https://epubs.siam.org/doi/abs/10.1137/15M1035793
- 方法全文：https://arxiv.org/html/1507.01562
- 定位：Algorithm 3，步骤1计算残差梯度；步骤2搜索新source；步骤3增支持；步骤4交替重估权重、删除零权重和局部移动支持。§5.2 Eq5.2与Theorem5.3允许满足定量精度条件的近似oracle。
- 作者正文§6直接指向官方实现：https://github.com/nboyd/SparseInverseProblems.jl 。README可读，旧Julia0.4安装说明；raw源文件工具访问失败，未声称代码审计/可即开即跑。
- 本项目对应（推断）：将source参数换成组成、晶胞、坐标，measurement model换成材料前向观测，并不创造新的外层循环。它没有提供自动晶体生成器；可微局部支持优化也不能无条件覆盖变粒子数与离散组成。

## 2. 对偶与缺失支持完全对应的来源

Armin Eftekhari, Andrew Thompson. *Sparse Inverse Problems Over Measures: Equivalence of the Conditional Gradient and Exchange Methods*. 本次访问 arXiv:1804.10243v4，2019-03-05。

- 全文：https://arxiv.org/html/1804.10243
- 版本记录：https://arxiv.org/abs/1804.10243
- 定位：Eq1测度优化；§3 Algorithm1 Eq10用残差梯度找atom，Eq11有限支持全校正；§4对偶交换增添最大违反约束；§5给出等价性。§3 Eq12后的说明明确：观测空间最优投影不等于恢复底层稀疏测度。
- 本项目对应（推断）：支持缺失与对偶残差的联系是现有优化框架，不构成独立新颖性；且前向观测不识别微观分布时，收敛也不能证明真分布恢复。该文的紧致域、凸光滑损失、oracle条件不能自动套到任意晶体空间。
- 未核验其期刊版本与独立官方实现；引用宜先用准确arXiv版本。未获得公开审稿文本。

## 3. JANUS：能变组成与体积，但仍规定参考晶格

Denis Blessing et al. *JANUS: A Multi-modal Foundation Neural Sampler for Disordered Materials*. arXiv:2608.19116v1，2026-08-19。

- 记录：https://arxiv.org/abs/2608.19116 （本轮Submission history只有v1）
- 全文：https://arxiv.org/html/2608.19116v1
- 定位：Overview of JANUS，Eq1前后，明确位移相对 prescribed lattice sites，目标限制在参考晶格对应 crystalline basin；site数固定，允许元素/vacancy token、组成与体积变化。Thermodynamic sampling段说明NiCr的fcc和bcc分别用lattice-specific模型。
- Eq4条件引导用每个构型的SRO目标平方reward，再用SMC；这与观测只约束集合均值的损失一般不同。
- 本轮没有找到经作者确认的代码/权重入口或公开review；不宣称不存在。不把摘要的性能倍数当本项目效率依据。

## 4. RMCProfile7与多相PDF：已有集合结构约束，未知相权重没有自动求解

Wojciech A. Sławiński et al. *RMCProfile7: reverse Monte Carlo for multiphase systems*. J. Appl. Cryst. 57,1251–1262 (2024), DOI10.1107/S1600576724004175。

- 正文：https://journals.iucr.org/j/issues/2024/04/00/yr5127/index.html
- 官方软件入口：https://rmcprofile.ornl.gov/
- 定位：§1 Eq1–4，多相PDF含相分数、密度及散射长度；不能把异组成CIF任意同权平均。§2.3明确各相摩尔分数必须输入、当前不能精修；假设相间贡献可忽略或单建界面box。§2.9以RMCCreate构建初始配置。§2.10使用Rietveld Bragg信息。
- 本项目对应（推断）：支持局域与宏观散射联合约束、多box精修，不等同于只输入元素自动发现所有骨架/组成或完整分布后验。若模型漏相，会扭曲主相以拟合；这是需要检查缺失支持的材料层证据。
- 正文可访问；本轮未下载运行发行包，未核验版本7之后变更或公开review。

## 5. Hummer–Köfinger / BioEn：主动采样＋权重优化已是现有机制

Gerhard Hummer, Jürgen Köfinger. *Bayesian ensemble refinement by replica simulations and reweighting*. JCP143,243150(2015), DOI10.1063/1.4937786。

- 全文：https://arxiv.org/html/1509.04447
- 定位：Sampling from the Bayesian posterior functional段区分分布函数后验与离散簇权重；Appendix A Eq49–52，按运行均值相对实验的偏差自洽更新generalized forces，并直接采样最优分布。全局收敛证明限Gaussian例；另例为数值观察。
- 本项目对应（推断）：不能把“残差形成势、继续找新构型”说成首次；也不能把该特例证明升级为任意自适应晶体生成正确性。

Jürgen Köfinger et al. *Efficient Ensemble Refinement by Reweighting*. JCTC15,3390–3401(2019), DOI10.1021/acs.jctc.8b01231。

- 全文：https://pmc.ncbi.nlm.nih.gov/articles/PMC6727217/
- 正式页：https://pubs.acs.org/doi/10.1021/acs.jctc.8b01231
- 官方代码：https://github.com/bio-phys/BioEn
- 定位：Introduction区分biased sampling改善覆盖与reweighting依赖覆盖；Theory以log weights或generalized forces优化；Discussion谈WHAM/MBAR还原reference weights。官方README明确optimize包是重加权优化，未见仅元素输入的晶体生成承诺。raw forces.py访问失败。
- 本项目对应（推断）：有限池权重是条件于所选池和参考权重的推断；去重后均匀权重不是一般的原先验，未访问状态也不会由权重优化产生。这里至少需要把生成支持与估计概率两层分清。

## 6. EPSR：观测残差修改势后重新采样的老先例

A. K. Soper. *Empirical potential Monte Carlo simulation of fluid structure*. Chemical Physics202,295–306(1996), DOI10.1016/0301-0104(95)00357-6。

- 出版社摘要：https://www.sciencedirect.com/science/article/pii/0301010495003576
- 官方软件及手册入口：https://www.isis.stfc.ac.uk/Pages/Empirical-Potential-Structure-Refinement.aspx
- 官方手册：https://www.isis.stfc.ac.uk/OtherFiles/Disordered%20Materials/EPSR26%20Manual%202019-11-27.pdf
- 摘要说明从reference interaction出发迭代修正势、Monte Carlo生成新配置以匹配pair correlations，同时警示这些势当时并不重现内能/压力。官方页面同样说明以衍射差异校正pair potentials，列EPSR26和2024 workshop。
- 本轮只核验摘要/官方说明，未逐页读手册或源码；不把EPSR断言为自动组成/晶格发现器。其对新颖性最强的作用是打破“残差反馈势→新构型”这一宽泛主张。

## 需要严格保留的边界

以上论文不证明元素输入的完整无模板无序晶体生成已经被解决；同样，前端接生成器、后端接BioEn/ADCG的组合也不会自动成为新算法。需明确本项目究竟输出经验池、满足观测的优化分布、物理平衡分布还是分布的后验，选择与之对应的先验、参考测度、误差和验证。含组成变化时，原子分数/相摩尔分数/构型概率及散射强度归一不能互换。

## 7. 追加：跨构型联合扩散引导的直接先例（B路线）

Sai Advaith Maddipatla et al. *Generative modeling of protein ensembles guided by crystallographic electron densities*. arXiv2412.13223v1 (2024)。

- 方法全文：https://arxiv.org/html/2412.13223
- §2 Eq2：观测减去所有构型计算密度的平均，再取平方范数作为联合似然；Eq4：拼接所有构型为联合扩散变量，加入不可分解的似然梯度。这个外层机制与“跨构型集合残差指导扩散”直接重合。不是每个构型各自匹配实验。
- 实验设置用Chroma，并把目标残基之外原子固定在真值位置；后续matching pursuit删除样本。不能据此证明无骨架晶体、变组成生成或正确热力学采样。
- MLSB2024官方日程列同名contributed talk：https://www.mlsb.io/index_2024.html 。未将workshop误称正式ICML主会文章。

后续正式工作：*Inverse problems with experiment-guided AlphaFold*, ICML2025, PMLR267:42366–42393。正式页：https://proceedings.mlr.press/v267/maddipatla25a.html 。这是后续不同题名的工作，不能冒充2024论文同一版本；OpenReview https://openreview.net/forum?id=qzM37nOy3N 返回浏览器验证，未读到其reviews。

再后续：Advaith Maddipatla et al. *Experiment-guided AlphaFold3 resolves measurement-consistent protein ensembles*. Nature Biotechnology，2026-06-29，DOI10.1038/s41587-026-03166-5。

- 全文：https://www.nature.com/articles/s41587-026-03166-5
- Methods Eq6–7继续用集合平均密度；Discussion明确结果是相对数据与AF3先验的解释集合，未校准热力学群体，有限观测不能唯一确定分布，混合权重不能作平衡概率。也明确epistemic uncertainty与thermodynamic entropy仍需区分。
- 官方代码：https://github.com/sai-advaith/guided_alphafold 。本次README可读，论文Code availability称v0.9.1已在Zenodo归档；未运行或审计全部代码。
- 可公开读取6页审稿文件：https://media.springernature.com/original/springer-static/esm/art:10.1038%2Fs41587-026-03166-5/MediaObjects/41587_2026_3166_MOESM3_ESM.pdf 。首页说明一位审稿人的部分内容因授权被删。p1 Reviewer1关注非Boltzmann群体及能量/重加权，Reviewer2关注与AFcluster/AlphaFlow/BioEMU等比较、pH温度和制样条件。这里转述审稿意见，不把“加能量重加权即可正确”当经证明命题。

## 8. 追加：从液态、无晶体骨架起步的MaxEnt成晶先例（A路线）

Lars Dammann, Richard Kohns, Patrick Huber, Robert H. Meißner. *Maximum Entropy-Mediated Liquid-to-Solid Nucleation and Transition*. JCTC21(4),1997–2011(2025), DOI10.1021/acs.jctc.4c01621。

- 正式元数据：https://pubs.acs.org/toc/jctcce/21/4
- 已读方法预印本PDF：https://arxiv.org/pdf/2411.17348 （ACS直达及PMC正文分别失败/验证页，DESY PDF直接读取失败，不能声称正式版每式核验）
- §2.3 Eq28–29：对偶log-partition与目标RDF，运行均值残差更新Lagrange multipliers；§3.2水到冰，§3.3相同液态TiO2分别由已知rutile/anatase的模拟RDF指导成晶，采用NPT、晶胞可变。已不是仅固定母体占位问题。
- 正确限制：固定材料组成、有给定原子势、目标相RDF已提供；不解决只给元素、未知组成范围的通用生成。不能声称真实实验盲解相结构。
- §2.3有“RDF bins相关导致Gamma不凸”表述；这是本轮发现的理论疑点。按固定基准分布的log-partition定义，Hessian是协方差，相关性本身不使其失去凸性；勿直接复制该论证。动力学混合和估计误差仍可令实际优化困难。
- 作者给出的LAMMPS实现：https://collaborating.tuhh.de/m-29/software/maxentrdf 。项目页面可达，仅有限页面文本，未逐文件读或运行。未获得公开review。

## 9. 追加：FEAR / ECMR已从通用或随机原子配置结合散射与物理势

FEAR a-Si：Anup Pandey et al., *Realistic inversion of diffraction data for an amorphous solid: the case of amorphous silicon*, arxiv1610.00065。方法PDF：https://arxiv.org/pdf/1610.00065 。§II明确随机起点→部分RMC→部分DFT conjugate-gradient松弛，循环到结构与能量收敛；此例500次接受RMC/5次CG。不是预给晶体骨架，但固定a-Si组成与盒子模型，不能自动升级为无序晶体联合分布的正确采样。

FEAR sodium silicate：Qi Zhou, Tao Du, Lijie Guo, Morten M. Smedskjaer, Mathieu Bauchy, *Revealing the Atomic Structure of Silicate Glasses by Force-Enhanced Atomic Refinement*, arxiv1910.13996。全文：https://arxiv.org/pdf/1910.13996 。§2.3用高虚拟温度RMC得到随机化起点，交替RMC与CG；每10轮松弛体积至零压力。因此“先无骨架，再用观测和物理势求坐标/胞”也有直接材料先例。固定钠硅酸盐组成；代码为文中in-house LAMMPS fix，本轮未找到可确认完整公开实现。

ECMR：Parthapratim Biswas, De Nyago Tafen, D. A. Drabold, *Experimentally constrained molecular relaxation: The case of glassy GeSe2*, PRB71,054204(2005), DOI10.1103/PhysRevB.71.054204。作者存档全文：https://people.ohio.edu/drabold/pubs/116.pdf 。§II/Fig1交替拟合实验与ab-initio松弛；§III起始generic network已约束Se/Ge配位及初始键角，所以不应写为完全无信息随机生成。§II还明确通常需要ensemble，小盒需要集合平均。它在新颖性中的用途是证明实验约束与物理松弛的外层交替早已存在。

### 追加后对查新的修正

对A：不能再以“无固定晶格＋集合观测修正物理势”作为空白；MaxEnt液固与FEAR是必须比较的直接材料先例。对B：不能仅以“多个生成样本联合满足实验平均值”作为新机制；2024、ICML2025和Nature2026这一脉络已经实现。仍可能剩下的范围需具体到混合离散连续晶体空间、未知组成/相支持、有效oracle、统计目标与验证；不是简单替换领域名或前向模型。
