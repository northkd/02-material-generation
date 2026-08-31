# 晶体结构预测与无序材料生成文献演进图谱 (2006 – 2026)

本目录收录了从**传统物理搜索算法**到**现代 AI 纯序晶体生成**，再到**空间群群论对称性嵌入**、**无序材料连续流匹配生成**以及**前沿数学底座/物理机制（SRO/有限温大势能模型）**的 22 篇经典与前沿文献（包含 PDF 及 MinerU 转换的高精度 Markdown 全文与图表），并标注了各自发表的顶级学术期刊与会议。

---

## 🗺️ 全景演进路线图谱

```mermaid
timeline
    title 晶体预测与无序材料生成 20 年演进路线
    2006 - 2014 : 传统能量驱动搜索 : 01_USPEX (JCP 2006, 遗传进化) : 02_AIRSS (JPCM 2011, 随机搜索) : 03_CALYPSO (CPC 2012, 粒子群PSO) : 04_SQS (PRB 2014, 无序超胞统计)
    2019 - 2023 : 纯序AI生成与基础流 : 05_PyXtal (CPC 2021, 对称性约束) : 06_CDVAE (ICLR 2022, 等变图扩散) : 07_DiffCSP (NeurIPS 2023, 晶格联合去噪) : 08_MatterGen (Nature Mater. 2025, 多属性反向设计) : 17_Bartel (Nat. Commun. 2019, 自由能描述符) : 18_Ceder SRO (Nat. Commun. 2020, 短程有序) : 19_BFN (NeurIPS 2023, 贝叶斯流网络)
    2024 - 2025 : 前沿流匹配与无序单胞 : 09_Dismai-Bench (Digital Discovery 2024, 无序基准) : 20_MACE-MP-0 (2024, 普适力场) : 21_Dirichlet FM (ICML 2024, 单纯形流) : 22_FlowMM (ICML 2024, 黎曼流匹配) : 10_Dis-CSP (ICLR 2025 W) / 13_Dis-GEN (arXiv 2025, 单胞Wyckoff VAE) : 11_WyFormer (ICML 2025, 对称原型自回归) : 12_SymmCD (arXiv 2025, 空间群等变流形) : 14_Learning Disorder (Adv. Mater. 2025, ICSD无序判别)
    2026 : 高维流匹配集大成 : 15_DMFlow (arXiv 2026, SD+PD统一流匹配) : 16_DynaCrys (arXiv 2026, 动态空间群共演化)
```

---

## 📅 文献详细演进与核心亮点

### 阶段一：传统搜索类与统计物理基石 (2006 - 2014)
* **2006 年底**：[01_2006_USPEX](01_2006_USPEX/full.md) *(Oganov 等)*  
  **发表期刊**：*The Journal of Chemical Physics* (JCP, 2006, 124(24): 244704)  
  **核心贡献**：提出基于遗传/进化算法（Evolutionary Algorithm）的晶体结构预测框架，开辟了在第一性原理势能面上通过杂交变异寻找全局能量极小晶体结构的经典搜索范式。
* **2011 年初**：[02_2011_AIRSS](02_2011_AIRSS/full.md) *(Pickard & Needs)*  
  **发表期刊**：*Journal of Physics: Condensed Matter* (JPCM, 2011, 23(5): 053201)  
  **核心贡献**：确立从头算随机结构搜索（Ab Initio Random Structure Searching）基准，证明通过简单的随机均匀位姿采样结合经验物理距离偏置与 DFT 弛豫即可高效发现未知相。
* **2012 年中**：[03_2012_CALYPSO](03_2012_CALYPSO/full.md) *(吉林大学马琰铭团队)*  
  **发表期刊**：*Computer Physics Communications* (CPC, 2012, 183(10): 2063-2070)  
  **核心贡献**：提出基于粒子群优化算法（PSO）与键权矩阵表征的晶体结构预测方法 CALYPSO，大幅提升了对多原子复杂化学计量比晶体在势能面上的群智能搜索收敛速度。
* **2014 年底**：[04_2014_SQS](04_2014_SQS/full.md) *(Zunger 等)*  
  **发表期刊**：*Physical Review B* (PRB, 2014, 90(21): 214201)  
  **核心贡献**：拓展特殊准随机结构（Special Quasirandom Structures）理论，确立了在有限大超胞中通过匹配径向多体关联函数逼近无限大无规固溶体的经典统计物理建模标准。

---

### 阶段二：热力学描述符、物理短程有序与纯序 AI 生成开山 (2019 - 2023)
* **2019 年初**：[17_2019_Bartel_Gibbs_Energy](17_2019_Bartel_Gibbs_Energy/full.md) *(Bartel, Persson 等)*  
  **发表期刊**：*Nature Communications* (2019, 10: 1575)  
  **核心贡献**：提出无机晶体吉布斯自由能 (T) = H - TS$ 的物理描述符，使大批量计算有限温下热力学相稳定性成为可能，为脱离 0 K 焓凸包提供了理论工具。
* **2019 年底**：[05_2019_PyXtal](05_2019_PyXtal/full.md) *(Zhu 等)*  
  **发表期刊**：*Computer Physics Communications* (CPC, 2021, 261: 107810)  
  **核心贡献**：发布首个支持 230 个空间群与 Wyckoff 位置严格约束的晶体随机生成开源库 PyXtal，架起了传统几何生成与晶体学群论不变性之间的重要桥梁。
* **2020 年中**：[18_2020_Ceder_Disordered_SRO](18_2020_Ceder_Disordered_SRO/full.md) *(Ouyang, Ceder 等)*  
  **发表期刊**：*Nature Communications* (2020, 11: 3519)  
  **核心贡献**：揭示阳离子无序材料（DRX电池正极等）中**化学短程有序（SRO）**对离子传输逾渗网络的决定性支配机制，指明了“仅建模平均占有率而忽略局部聚集”的物理缺陷。
* **2021 年底 / 2022 初**：[06_2021_CDVAE](06_2021_CDVAE/full.md) *(MIT Grossman 组)*  
  **发表会议**：*International Conference on Learning Representations* (ICLR 2022)  
  **核心贡献**：发表**周期性材料生成开山作 CDVAE**，首次将等变图神经网络与分数坐标连续扩散去噪引入材料领域，开启了从“势能面物理遍历”到“AI 数据驱动生成”的全新时代。
* **2023 年中**：[07_2023_DiffCSP](07_2023_DiffCSP/full.md) *(清华/人大黄文炳组)*  
  **发表会议**：*Advances in Neural Information Processing Systems* (NeurIPS 2023)  
  **核心贡献**：提出 DiffCSP，首次实现晶格矩阵与分数坐标的**联合等变扩散去噪**，并引入周期傅里叶特征消除晶胞变形奇点，成为纯序材料晶体结构预测（CSP）的经典基线。
* **2023 年夏**：[19_2023_BFN_Bayesian_Flow_Networks](19_2023_BFN_Bayesian_Flow_Networks/full.md) *(Alex Graves 等)*  
  **发表会议**：*Advances in Neural Information Processing Systems* (NeurIPS 2023)  
  **核心贡献**：提出贝叶斯流网络（BFN），在统一的连续时间贝叶斯推断框架下原生支持离散数据（元素类型、空间群）与连续变量（晶格坐标），无需离散扩散加噪。
* **2023 年底**：[08_2023_MatterGen](08_2023_MatterGen/full.md) *(微软 AI4Science)*  
  **发表期刊**：*Nature Materials* (2025) / arXiv: 2312.03687  
  **核心贡献**：推出 MatterGen，打破无条件生成局限，实现基于磁性、力学模量、能带结构等多目标属性联合引导的无机晶体反向定向设计。

---

### 阶段三：普适大势能模型、非欧流匹配与无序单胞表征 (2024 - 2025)
* **2024 年初**：[20_2024_MACE_MP0_Universal_Potential](20_2024_MACE_MP0_Universal_Potential/full.md) *(Batatia 等)*  
  **发表预印本**：arXiv: 2401.00096 (2024)  
  **核心贡献**：发布覆盖周期表 89 种元素的普适高阶等变机器学习原子间相互作用势 MACE-MP-0，使生成材料的毫秒级有限温动力学弛豫与稳定性快速评估成为现实。
* **2024 年初**：[21_2024_Dirichlet_Flow_Matching](21_2024_Dirichlet_Flow_Matching/full.md) *(Stark, Lipman 等)*  
  **发表会议**：*International Conference on Machine Learning* (ICML 2024)  
  **核心贡献**：提出基于狄利克雷分布的概率单纯形流匹配理论，从数学上解决了在概率单纯形 $\Delta^K$ 边界处流匹配速度场数值发散的问题，为多组分无序占有率生成提供了数学底座。
* **2024 上半年**：[09_2024_Dismai-Bench](09_2024_Dismai-Bench/full.md) *(UIUC Ertekin 组)*  
  **发表期刊**：*Digital Discovery* (RSC, 2024, 3(9): 1889-1906)  
  **核心贡献**：构建首个无序与界面生成基准 Dismai-Bench，并在 256 原子的大尺度不锈钢短程有序（SRO）、非晶硅及电池界面体系上评测，**首次发现传统超胞扩散模型（CDVAE/DiffCSP）在处理复杂无序体系时极易崩溃**。
* **2024 年夏**：[22_2024_FlowMM_Riemannian_Flow_Matching](22_2024_FlowMM_Riemannian_Flow_Matching/full.md) *(Miller 等)*  
  **发表会议**：*International Conference on Machine Learning* (ICML 2024)  
  **核心贡献**：发表 **FlowMM**，首次将黎曼流匹配（Riemannian Flow Matching）成功引入周期性晶体生成与 CSP，在采样速度与生成质量上大幅超越扩散模型。
* **2025 年初**：[10_2025_Dis-CSP](10_2025_Dis-CSP/full.md) *(DTU & 新加坡 NTU)*  
  **发表会议**：*ICLR 2025 AI4Mat Workshop*  
  **核心贡献**：在 ICLR Workshop 首次亮相，探索抛弃低效的大超胞展开，转向直接在单胞层面表征无序晶格。
* **2025 年初**：[11_2025_Wyckoff_Transformer](11_2025_Wyckoff_Transformer/full.md) *(剑桥 & TU Berlin)*  
  **发表会议**：*International Conference on Machine Learning* (ICML 2025)  
  **核心贡献**：提出 WyFormer，将晶体结构生成降维为空间群 + Wyckoff 占位语法的离散序列自回归过程，将晶体学理论推至生成模型的核心。
* **2025 年中**：[12_2025_SymmCD](12_2025_SymmCD/full.md) *(哥本哈根大学)*  
  **发表预印本**：arXiv: 2505.10994 (2025)  
  **核心贡献**：提出空间群等变晶体扩散模型（SymmCD），在扩散去噪的每一个马尔可夫链时间步上严格封闭在空间群的对称不变流形上。
* **2025 年中**：[13_2025_Dis-GEN](13_2025_Dis-GEN/full.md) *(DTU & 新加坡 NTU)*  
  **发表预印本**：arXiv: 2507.18275 (2025)  
  **核心贡献**：**单胞无序生成里程碑**。正式发布 Dis-GEN 完整框架，**率先打破“必须用大超胞表示无序”的局限，首次提出基于单胞 Wyckoff 多重度与部分占有率（Partial Occupancy）矩阵的 VAE 模型**，直接支持化学置换无序（SD）与晶格空位生成。
* **2025 年底**：[14_2025_Learning_Crystallographic_Disorder](14_2025_Learning_Crystallographic_Disorder/full.md) *(马普所 FHI & 帝国理工)*  
  **发表期刊**：*Advanced Materials* (2025, 38(5): e14226)  
  **核心贡献**：**无序统计物理与判别里程碑**。系统统计实验数据库 ICSD，**从大数据证实真实世界中 45.6% 的晶体存在无序**，揭示计算数据库（MP/GNoME）长期存在的“0 K 纯序偏差”，开发基于 GNN 的无序分类器，确立了无序材料生成的迫切性。

---

### 阶段四：统一置换/位置无序与高维几何流匹配时代 (2026)
* **2026 初**：[15_2026_DMFlow](15_2026_DMFlow/full.md) *(人大 & 清华 & 中科院物理所)*  
  **发表预印本**：arXiv: 2602.04734 (2026)  
  **核心贡献**：**无序连续生成集大成者**。DMFlow 站在前人肩膀上，指出 Dis-GEN 无法处理位置偏离的缺陷，**提出首个同时统一化学置换无序（SD）与位置分裂无序（PD）的球面重参数化黎曼流匹配框架**，成为当前无序材料生成领域的最新标杆。
* **2026 中**：[16_2026_DynaCrys](16_2026_DynaCrys/full.md) *(2026 前沿研究)*  
  **发表预印本**：arXiv: 2608.07401 (2026)  
  **核心贡献**：提出动态空间群扩散框架，打破以往空间群必须人工给定的硬编码假设，利用群-子群对称破缺树实现几何与对称性的联合动态生成。

---

## 🔬 关键理论机制：为什么生成的材料“带有无序”在实验上更有机会被成功合成？

传统计算数据库（Materials Project、GNoME）仅以 **0 K 形成焓（$\Delta H$）的热力学凸包（Convex Hull）** 筛选材料。

但在真实实验室合成环境（00^\circ\text{C} - 1400^\circ\text{C}$ 高温）中：
1059999\Delta G = \Delta H - T \Delta S_{\text{conf}}1059999
1. **构型熵降自由能**：多组分固溶体与部分占有产生极大的构型熵 $\Delta S_{\text{conf}} = -R \sum x_i \ln x_i$，高温下 hBcT\Delta S_{\text{conf}}$ 可降低自由能数十至上百 meV/atom。许多在 0 K 下处于凸包之上的不稳定结构，在合成温度下因熵稳定（Entropy-Stabilized）反而成为全局热力学基态。
2. **亚稳态动力学冻结**：高温下自发形成的无序相在快速降温冷却时，原子长程扩散被动力学捕获（Kinetically Trapped），从而稳定保留到室温。
3. **AI 的修正作用**：无序材料生成模型（如 Dis-GEN、DMFlow）直接在包含占有率和分裂位的物理真实相空间中采样，消除了 0 K 纯序偏差造成的假阳性与假阴性，大幅提升了对高熵合金、DRX 电池正极、超离子导体等关键材料的可合成性。

---

## 📂 完整 22 篇论文目录索引

| 序号 | 目录名称 | 核心文献题目 | 发表期刊 / 会议 / 来源 | 对应 PDF |
| :--- | :--- | :--- | :--- | :--- |
| 01 | [01_2006_USPEX/](01_2006_USPEX/) | *Crystal structure prediction using evolutionary algorithms* | **J. Chem. Phys. (JCP)** (2006) | [01_2006_USPEX.pdf](01_2006_USPEX.pdf) |
| 02 | [02_2011_AIRSS/](02_2011_AIRSS/) | *Ab initio Random Structure Searching* | **J. Phys.: Condens. Matter** (2011) | [02_2011_AIRSS.pdf](02_2011_AIRSS.pdf) |
| 03 | [03_2012_CALYPSO/](03_2012_CALYPSO/) | *CALYPSO: a method for crystal structure prediction* | **Comput. Phys. Commun. (CPC)** (2012) | [03_2012_CALYPSO.pdf](03_2012_CALYPSO.pdf) |
| 04 | [04_2014_SQS/](04_2014_SQS/) | *Special quasirandom structure in heterovalent ionic systems* | **Phys. Rev. B (PRB)** (2014) | [04_2014_SQS.pdf](04_2014_SQS.pdf) |
| 05 | [05_2019_PyXtal/](05_2019_PyXtal/) | *PyXtal: a Python Library for Crystal Structure Generation and Symmetry Analysis* | **Comput. Phys. Commun. (CPC)** (2021) | [05_2019_PyXtal.pdf](05_2019_PyXtal.pdf) |
| 06 | [06_2021_CDVAE/](06_2021_CDVAE/) | *Crystal Diffusion Variational Autoencoder for Periodic Material Generation* | **ICLR** (2022) | [06_2021_CDVAE.pdf](06_2021_CDVAE.pdf) |
| 07 | [07_2023_DiffCSP/](07_2023_DiffCSP/) | *Crystal Structure Prediction by Joint Equivariant Diffusion* | **NeurIPS** (2023) | [07_2023_DiffCSP.pdf](07_2023_DiffCSP.pdf) |
| 08 | [08_2023_MatterGen/](08_2023_MatterGen/) | *MatterGen: a generative model for inorganic materials design* | **Nature Materials** (2025) | [08_2023_MatterGen.pdf](08_2023_MatterGen.pdf) |
| 09 | [09_2024_Dismai-Bench/](09_2024_Dismai-Bench/) | *Dismai-Bench: Benchmarking and designing generative models using disordered materials and interfaces* | **Digital Discovery (RSC)** (2024) | [09_2024_Dismai-Bench.pdf](09_2024_Dismai-Bench.pdf) |
| 10 | [10_2025_Dis-CSP/](10_2025_Dis-CSP/) | *Dis-CSP: Disordered crystal structure predictions* | **ICLR 2025 AI4Mat Workshop** | [10_2025_Dis-CSP.pdf](10_2025_Dis-CSP.pdf) |
| 11 | [11_2025_Wyckoff_Transformer/](11_2025_Wyckoff_Transformer/) | *Wyckoff Transformer: Generation of Symmetric Crystals* | **ICML** (2025) | [11_2025_Wyckoff_Transformer.pdf](11_2025_Wyckoff_Transformer.pdf) |
| 12 | [12_2025_SymmCD/](12_2025_SymmCD/) | *Space Group Equivariant Crystal Diffusion* | **arXiv: 2505.10994** (2025) | [12_2025_SymmCD.pdf](12_2025_SymmCD.pdf) |
| 13 | [13_2025_Dis-GEN/](13_2025_Dis-GEN/) | *Dis-GEN: Disordered crystal structure generation* | **arXiv: 2507.18275** (2025) | [13_2025_Dis-GEN.pdf](13_2025_Dis-GEN.pdf) |
| 14 | [14_2025_Learning_Crystallographic_Disorder/](14_2025_Learning_Crystallographic_Disorder/) | *Learning Crystallographic Disorder: Bridging Prediction and Experiment in Materials Discovery* | **Advanced Materials** (2025) | [14_2025_Learning_Crystallographic_Disorder.pdf](14_2025_Learning_Crystallographic_Disorder.pdf) |
| 15 | [15_2026_DMFlow/](15_2026_DMFlow/) | *DMFlow: Disordered Materials Generation by Flow Matching* | **arXiv: 2602.04734** (2026) | [15_2026_DMFlow.pdf](15_2026_DMFlow.pdf) |
| 16 | [16_2026_DynaCrys/](16_2026_DynaCrys/) | *DynaCrys: Crystal Generation with Dynamic Space-Group Diffusion* | **arXiv: 2608.07401** (2026) | [16_2026_DynaCrys.pdf](16_2026_DynaCrys.pdf) |
| 17 | [17_2019_Bartel_Gibbs_Energy/](17_2019_Bartel_Gibbs_Energy/) | *A physical descriptor for the Gibbs energy of inorganic crystalline solids* | **Nature Communications** (2019) | [17_2019_Bartel_Gibbs_Energy.pdf](17_2019_Bartel_Gibbs_Energy.pdf) |
| 18 | [18_2020_Ceder_Disordered_SRO/](18_2020_Ceder_Disordered_SRO/) | *Short-range order and its effects in cation-disordered materials* | **Nature Communications** (2020) | [18_2020_Ceder_Disordered_SRO.pdf](18_2020_Ceder_Disordered_SRO.pdf) |
| 19 | [19_2023_BFN_Bayesian_Flow_Networks/](19_2023_BFN_Bayesian_Flow_Networks/) | *Bayesian Flow Networks* | **NeurIPS** (2023) | [19_2023_BFN_Bayesian_Flow_Networks.pdf](19_2023_BFN_Bayesian_Flow_Networks.pdf) |
| 20 | [20_2024_MACE_MP0_Universal_Potential/](20_2024_MACE_MP0_Universal_Potential/) | *MACE-MP-0: A General-Purpose Machine Learning Interatomic Potential* | **arXiv: 2401.00096** (2024) | [20_2024_MACE_MP0_Universal_Potential.pdf](20_2024_MACE_MP0_Universal_Potential.pdf) |
| 21 | [21_2024_Dirichlet_Flow_Matching/](21_2024_Dirichlet_Flow_Matching/) | *Dirichlet Flow Matching* | **ICML** (2024) | [21_2024_Dirichlet_Flow_Matching.pdf](21_2024_Dirichlet_Flow_Matching.pdf) |
| 22 | [22_2024_FlowMM_Riemannian_Flow_Matching/](22_2024_FlowMM_Riemannian_Flow_Matching/) | *FlowMM: Generating Materials with Riemannian Flow Matching* | **ICML** (2024) | [22_2024_FlowMM_Riemannian_Flow_Matching.pdf](22_2024_FlowMM_Riemannian_Flow_Matching.pdf) |
