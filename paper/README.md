# 当前方向的文献入口

本库围绕实验宏观约束下的无序构型集合生成组织。先读集合约束、采样提议与概率校正，再按需要看无序材料和生成模型背景。

旧目录中的编号、年份和简称仅用于定位文件，不作为权威书目信息。MinerU 转换文本可能有 OCR 错误；引用、数字、方法能力和发表状态需回到原文或官方页面核验。本页不沿用旧索引中的“首次”“全面超过”“保证合成”等表述。

**当前优先阅读的五条方法线。** 下列新增卡片提供已核验的来源与后续应核对的问题，不冒称完整查新或已完成方法复现。

| 方法线 | 本地卡片 | 与当前问题的关系 |
|---|---|---|
| 集合平均约束与主动采样 | [Bayesian ensemble refinement / BioEn](36_2015_Bayesian_Ensemble_Refinement/SOURCE.md) | 不只对固定池调权重；要核对副本方法、自适应采样与目标对象 |
| 观测误差与异质构型集合 | [Metainference](37_2016_Metainference/SOURCE.md) | 区分观测误差、构型多态与先验信息 |
| 学习高效更新规则 | [Self-Learning Monte Carlo](38_2017_Self_Learning_Monte_Carlo/SOURCE.md) | 学习型提议怎样与正确采样及有限成本结合 |
| 在线适应的正确性 | [Adaptive MCMC](39_2007_Adaptive_MCMC/SOURCE.md) | 每步接受率并不自动给出整条适应过程的保证 |
| 无序材料神经采样 | [JANUS](40_2026_JANUS/SOURCE.md) | 材料中离散占位、结构变量与条件引导的近邻工作 |

**材料与方法背景。** 原全文和图表继续保留，按研究需要查阅：

- 统计构型与无序建模：[SQS](04_2014_SQS/full.md)、[Dismai-Bench](09_2024_Dismai-Bench/full.md)、[Dis-CSP](10_2025_Dis-CSP/full.md)、[Dis-GEN](13_2025_Dis-GEN/full.md)、[晶体学无序资料](14_2025_Learning_Crystallographic_Disorder/full.md)、[DMFlow](15_2026_DMFlow/full.md)、[SRO资料](18_2020_Ceder_Disordered_SRO/full.md)。
- 物理先验、几何与条件约束：[PyXtal](05_2019_PyXtal/full.md)、[自由能背景](17_2019_Bartel_Gibbs_Energy/full.md)、[MACE背景](20_2024_MACE_MP0_Universal_Potential/full.md)、[Adaptive Constraint Guidance](32_2026_Adaptive_Constraint_Guidance/full.md)、[对称条件生成](34_2026_Symmetry_Aware_Conditional_Crystal_Diffusion/full.md)、[SCIGEN](35_2025_SCIGEN/full.md)。
- 生成模型与提议构造背景：[CDVAE](06_2021_CDVAE/full.md)、[DiffCSP](07_2023_DiffCSP/full.md)、[MatterGen](08_2023_MatterGen/full.md)、[Wyckoff Transformer](11_2025_Wyckoff_Transformer/full.md)、[SymmCD](12_2025_SymmCD/full.md)、[DynaCrys](16_2026_DynaCrys/full.md)、[BFN](19_2023_BFN_Bayesian_Flow_Networks/full.md)、[Dirichlet Flow Matching](21_2024_Dirichlet_Flow_Matching/full.md)、[FlowMM](22_2024_FlowMM_Riemannian_Flow_Matching/full.md)。这些是背景，不等同于已确认适用的当前实验骨干。
- 评价背景：[周期结构描述资料](29_2026_PDD/full.md)、[C2ST](30_2017_C2ST/full.md)、[LeMat-GenBench](33_2025_LeMat-GenBench/full.md)。评价方法不能代替目标分布和物理后果定义。
- 传统结构搜索背景：[USPEX](01_2006_USPEX/full.md)、[AIRSS](02_2011_AIRSS/full.md)、[CALYPSO](03_2012_CALYPSO/full.md)。仅在需要能量搜索或结构先验时参考，不作为当前主任务。

**下一轮调研应产出什么。** 针对两个具体候选机制，列出最近工作、数学对象、提议与权重公式、适应条件、实际瓶颈和区别。方法不在同一领域不自动意味着当前应用新颖；反过来，通用原则已有先例也不自动排除材料特定贡献。

有公开审稿时，记录论文/版本、评审原文链接、具体意见、作者回应以及对本方案的影响。论文被录用不等于所有评审都认可其每一主张。未取得原文就标记未核验，不从摘要或 AI 概括推测录用原因。本次尝试访问 CDVAE 的 OpenReview 候选入口遇到浏览器验证，因此没有据此提取任何审稿结论。
