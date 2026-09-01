# 新颖性核验材料：任意字段掩码下的组成—结构联合补全

**日期**：2026-09-01
**状态**：第五次 `agy` 公开主题文献检索完成；跨模型裁决不可用，因此下述新颖性结论均为“基于文献的暂定判断”，不是正式审查结论。
**审查标记**：`REVIEW_UNAVAILABLE`。Gemini 仅用于文献发现，没有参与方案评价；本轮没有运行 pilot。

## 1. 拟议方法

完整材料状态记为

\[
Z=(E,k,P,O,L,R,X,D),
\]

分别表示完整元素集合、整数化学计量、母相/对称性、占位、晶格、坐标、显式构型和局域/统计结构描述。用户用观测掩码 \(M\) 在每次请求中提供任意一致的已知子集 \(Z_{\mathrm{obs}}\)，模型联合生成其余字段：

\[
p_\theta(Z_{\mathrm{miss}}\mid Z_{\mathrm{obs}},M,
E_{\mathrm{req}},E_{\mathrm{allow}},E_{\mathrm{forbid}}).
\]

除逐次请求约束外，每个最终候选还必须满足项目总体范围

\[
E\cap\{\mathrm{Li},\mathrm{Na},\mathrm{K}\}\ne\varnothing.
\]

`required_elements` 是逐次请求的必含集合；模型可从 `allowed_elements` 增加元素，必须排除 `forbidden_elements`，并为每个候选生成明确的整数计数。`{Na,O,F}` 只是一条示例请求，不是全局限制。若允许/禁止集合与总体 Li/Na/K 范围冲突，模型必须返回不可行，不能静默放宽。组成/占位区间可以作为可选条件，但不是默认输入。

主接口是 **masked joint material completion**，不是 `Range-conditioned` 生成。按需有序—无序细化和精确计数交换只保留为候选输出能力/可消融子模块，不预设为创新：有序结构已满足条件时直接停止；需要置换、空位或统计自由度时才扩胞、拆分轨道并生成显式构型。

模型输出的一批化学式、占位和结构只构成模型条件分布，不代表实验固溶范围、相图或合成概率。配方/工艺到最终相的预测属于未来独立的 synthesis-outcome 任务。

## 2. 需要核验的核心主张

### C1：任意字段掩码下的联合材料补全

同一个模型通过观测掩码同时支持“已知组成→结构”和“只给必含元素/局域条件→组成+结构”，而不是预先把组成固定为输入、结构固定为输出。

- **暂定新颖性**：低，3.5/10；作为接口可保留。
- **最近工作**：[CrystaLLM](https://arxiv.org/abs/2307.04340) 已统一无条件、完整组成和组成+空间群前缀生成；[CrystalTextLLM](https://arxiv.org/abs/2402.04379) 已支持文本条件和部分结构 infilling；[score-based crystal inpainting](https://arxiv.org/abs/2601.01959) 已锁定 host 补全氢位置；[CrystalFormer](https://arxiv.org/abs/2403.15734)、[Wyckoff Transformer](../paper/11_2025_Wyckoff_Transformer/full.md) 与 [WyckoffAUGen](https://iclr.cc/virtual/2025/33005) 覆盖多种顺序、MASK 或 composition-space 生成。
- **待证差异**：不能只是字段更多；需要一个相对上述方法可识别的新表示、训练目标或推断机制。
- **关键风险**：随机 mask、共享参数、任意前缀或扩大可缺失字段集合都不构成实质创新；“没有单篇论文覆盖全部字段”也不是证据。

### C2：逐次元素集合硬约束与可新增元素的整数组成生成

每个请求独立给出 `required/allowed/forbidden` 集合。模型保证每个候选包含全部必含元素、不含禁用元素，并可增加允许元素；完整化学计量以整数计数输出。

- **暂定新颖性**：低。
- **最近工作**：MatterGen 已在指定 chemical system 内生成未知化学计量和结构；CrystalFormer 可给定候选元素列表并屏蔽其他 logits，同时生成可变原子数；CrystaLLM 可从完整组成生成或无条件生成；WyckoffAUGen 直接把 composition space 表示为元素幂集上的变量；XRDiff 还支持“元素组成部分+晶胞总原子数”与 PXRD 联合恢复结构。
- **待证差异**：用户不必给完整元素集合或组成；额外元素与整数计数是待生成变量，而不是固定输入或生成后修补。
- **限制**：`required/allowed/forbidden` 若仅靠 logit mask、rejection 或 ILP 实现，只是接口工程；硬约束满足也不等于化学稳定或可合成。

### C3：结构条件对未观测组成的反向约束

配位、键长、RDF、SRO、原型或部分结构字段可以改变额外元素和整数化学计量的生成分布；结构检查失败时允许回到尚未锁定的组成变量重采样。

- **暂定新颖性**：低—中；宽泛版本已失效。
- **最近工作**：CrystalFormer 已在结构/Wyckoff 条件下用 MCMC 联合更新元素、坐标和晶格，是结构→元素回改的直接机制先例；XRDiff/PXRDGen/CbLDM 证明结构/衍射/PDF 观测到三维结构的逆生成已成方法族；JANUS 在参考晶格和能量函数下让组成、身份、位移和体积联合变化并支持 SRO steering。
- **待证差异**：最窄候选是不给完整组成、原子数、reference lattice/topology 或 target energy/potential，只给逐次元素子集和稀疏局域统计，由真正变维 sampler 联合推断额外元素、计数、母相和结构。
- **关键风险**：若 CrystalFormer MCMC、数据库近邻或联合生成器+冻结提取器的 rejection/SMC/guidance 在等有效候选与等 extractor 预算下同样有效，则“反向约束”只是 amortized search，应删除该主张。

### C4：按需有序—无序表示细化

候选从紧凑母相/Wyckoff/占位表示出发；有序表示足以满足条件时停止，否则扩展超胞、拆分轨道并生成显式置换/空位/反位构型。

- **暂定新颖性**：低—中，3.5/10。
- **最近工作**：DynaCrys 的动态空间群，DMFlow/Dis-GEN 的有序—无序或平均占有表示，JANUS 的显式无序平衡系综，以及 LLZO 部分占有工作流/SOD/SQS/ZDD 的平均表示到整数构型搜索。
- **待证差异**：只有新的、可学习且经 Pareto 实验证明有效的 stopping/refinement 机制可能成立；输出有序或无序两种格式本身不是贡献。

### C5：逐候选精确计数保持的显式构型生成

在联合模型已生成或锁定整数计数 \(k\) 后，通过 species–species 或 species–vacancy 交换在

\[
\Omega_k=\{x:\operatorname{count}(x)=k\}
\]

内生成显式构型，使整个路径保持计数；SRO、配位等作为软统计条件。

- **暂定新颖性**：低，3/10；可作为输出实现但不能预设为贡献。
- **最近工作**：JANUS 已使用 masked species/vacancy diffusion 输出显式系综并做 SRO 引导；SQS、ZDD-SQS、Kawasaki/MCMC、LLZO 部分占有工作流、ApolloX 和 DMFlow 已覆盖固定计数、相关约束、枚举/交换或离散化的关键部分。
- **待证差异**：必须先定义目标测度和构型权重，并在固定 parent/composition/SRO 的共同任务上改善质量—多样性—成本 Pareto。
- **关键风险**：若只有无权候选集合，不能称为学得分布或平衡系综；若不优于传统方法，应降为实现细节。

### C6：混合条件可行性、失败检测与分布语义

元素、计数、位点容量、Wyckoff 重数和可选范围编译为离散约束；局域统计保留为带容差软条件。不可行时返回冲突或建议放宽量。候选集合只报告模型分布及条件残差。

- **暂定新颖性**：低，4/10，主要是系统/评价贡献；ZDD-SQS、LLZO 工作流及通用 ILP/CP-SAT 已提供离散可行域和约束筛选先例。
- **待证差异**：同一补全接口内区分形式可行、训练分布支持和热力学/实验未知三层语义。
- **限制**：形式证书不能证明稳定、固溶范围、相比例或合成概率。

### C7：实验可寻址宏观态 + 潜在微观构型边缘化

对无序候选，实验通常可调节和复现的是由实际相内组成、相/母体骨架、平均占位、缺陷统计、SRO/PDF 以及可选工艺窗口定义的宏观统计态 \(A\)，而不是某一个逐原子显式超胞 \(X\)。若 \(Q\) 是具有已声明分辨率的实验观测，\(U\) 是工艺/历史上下文，则合理的生成与评分语义应当对不可识别的微观构型边缘化：

\[
p_\theta(A,Q\mid C,U)=\sum_{X\in\Omega(A)}
p(Q\mid X,A,U)\,p_\theta(X,A\mid C,U),
\]

而不是将任意一个展开的 \(X\) 当作唯一真值。在指定观测类型和容差后无法区分的构型，应当属于同一 observational-equivalence class；候选的概率、权重和统计量应对等价的超胞选择与扩展方式保持一致。

- **暂定新颖性**：作为科学语义是必要修正；作为系统/表示贡献约 4/10，不应单独宣称算法新颖。
- **文献边界**：[Learning Crystallographic Disorder](https://doi.org/10.1002/adma.202514226) 说明平均无序记录的普遍性，[Szymanski et al.](https://doi.org/10.1021/acs.chemmater.2c03827) 说明平均占位不足以取代 SRO—局域松弛耦合，[Fallon et al.](https://doi.org/10.1021/jacs.4c14466) 与 [Landgraf et al.](https://doi.org/10.1021/jacs.5c02784) 分别表明无序依赖组成/淬火历史和可由机械化学路径达到。这些是科学动机，不是新算法证据。
- **只有以下机制才可能产生算法新意**：新的 observational-equivalence/quotient 表示；对微观构型的一致边缘化；跨超胞尺寸和表示的概率/可观测量校准；或将缺失、噪声与历史依赖明确建模的 process-uncertainty inference。
- **限制**：没有可辩护的 target measure 时，只能输出无权代表性构型集；它不自动等于 Boltzmann/热力学系综。单相格点无序、多相混合和工艺诱导的亚稳态也必须分开。详细科学理由见[中文文档](./DISORDER_RATIONALE_LITERATURE_20260901.md)和 [English document](./DISORDER_RATIONALE_LITERATURE_20260901_en.md)。

## 3. 已核验的最近工作

| 工作 | 年份 | 已核验标识 | 与本方法的直接重叠 | 尚未覆盖的候选增量 |
|---|---:|---|---|---|
| MatterGen | 2023/2025 | [arXiv:2312.03687](https://arxiv.org/abs/2312.03687) | 晶体联合生成与条件适配 | 未直接展示本方案的逐次必含子集、额外元素生成和显式无序联合补全 |
| CrystaLLM | 2023/2024 | [arXiv:2307.04340](https://arxiv.org/abs/2307.04340) | CIF 自回归；无条件、完整 composition、composition+space group | 灵活前缀与未知/已知组成模式已有先例；训练数据排除分数占位无序 |
| CrystalFormer | 2024/2025 | [arXiv:2403.15734](https://arxiv.org/abs/2403.15734) | 空间群+候选元素列表下生成可变长度 Wyckoff/元素/坐标/晶格；结构条件元素替换/MCMC | 对 C1–C3 最直接；未覆盖任意异构字段 mask 或显式无序系综 |
| Matra-Genoa | 2025/2026 | [arXiv:2501.16051](https://arxiv.org/abs/2501.16051) | 可逆 Wyckoff token、自由坐标和性质条件的有序晶体自回归生成 | 混合离散—连续对称序列生成已有先例 |
| CrystalTextLLM | 2024 | [arXiv:2402.04379](https://arxiv.org/abs/2402.04379) | 无条件、文本条件和部分晶体结构 infilling | 直接压缩 C1；未专门覆盖平均无序到精确计数显式系综 |
| Wyckoff Transformer | 2025 | [本地全文](../paper/11_2025_Wyckoff_Transformer/full.md) | MASK/随机已知前缀下生成元素、位点对称性与枚举 | 已实现 Wyckoff 序列的部分已知→未知生成 |
| WyckoffAUGen | 2025 | [ICLR 官方页面](https://iclr.cc/virtual/2025/33005) `[HELPER-PENDING]` | composition space、空间群、Wyckoff/坐标的显式条件似然与 masked infilling | 对 C1/C2 最直接；required-subset-plus-extra-elements 与无序系综边界仍待逐段审查 |
| Dismai-Bench | 2024 | [arXiv:2404.06734](https://arxiv.org/abs/2404.06734) | 大尺度无序/界面/非晶评价 | 是基准，不是任意字段补全生成器 |
| Dis-GEN | 2025 | [arXiv:2507.18275](https://arxiv.org/abs/2507.18275) | 部分占有与无序晶体生成 | 未直接生成由任意字段控制的相关显式超胞集合 |
| DMFlow | 2026 | [arXiv:2602.04734](https://arxiv.org/abs/2602.04734) | 统一有序、置换和位置无序；单纯形流 | 主要为平均位点表示与离散化，未覆盖本方案完整接口和可回溯组成补全 |
| DynaCrys | 2026 | [arXiv:2608.07401](https://arxiv.org/abs/2608.07401) | 动态空间群/Wyckoff 生成 | 未从任意字段联合补全按需生成显式无序构型集合 |
| ApolloX | 2025 | [arXiv:2503.07043](https://arxiv.org/abs/2503.07043) | PDM/SRO 条件的 120 原子显式构型 | 已覆盖普通 SRO 条件生成；不提供本方案的一般元素—组成—结构补全接口 |
| Spectroscopy-guided generation | 2023 | [arXiv:2312.05472](https://arxiv.org/abs/2312.05472) | XANES 前向模型引导无序生成 | 依赖特定谱学前向模型 |
| CHGGen | 2025 | [arXiv:2504.16893](https://arxiv.org/abs/2504.16893) | host-guided inpainting、缺陷/部分占有 | 是 C1 的 host 条件先例；CrystalFormer/JANUS 对当前组合风险更直接 |
| Score-based crystal inpainting | 2026 | [arXiv:2601.01959](https://arxiv.org/abs/2601.01959) | 锁定重原子 host 补全氢位置 | 部分结构/缺失原子补全已有直接方法；场景专一 |
| XRDiff / PXRDGen / CbLDM | 2024–2026 | [2606.14003](https://arxiv.org/abs/2606.14003)、[2409.04727](https://arxiv.org/abs/2409.04727)、[2509.01370](https://arxiv.org/abs/2509.01370) | PXRD/PDF 条件结构逆生成；XRDiff 支持完整化学计量或元素组成部分+总原子数 | 压缩 C2/C3；实验 PDF/PXRD 与几何 RDF 语义不同 |
| JANUS | 2026 | [arXiv:2608.19116](https://arxiv.org/abs/2608.19116) | 参考晶格+能量下联合 masked identities/vacancies、位移和体积；变量组成、显式系综、SRO steering | C3–C5 最大直接风险；仍依赖 reference lattice 和 target energy/potential |
| ZDD-SQS | 2021 | [arXiv:2107.07683](https://arxiv.org/abs/2107.07683) | 固定组成和相关约束下压缩枚举不等价置换构型并筛选 SQS | 精确计数/相关约束/多构型搜索已有强基线 |
| LLZO partial-occupancy workflow | 2023 | [DOI:10.1021/acs.jpclett.3c02064](https://doi.org/10.1021/acs.jpclett.3c02064) | 从 c-LLZO 部分占有生成、去重、几何筛选并 ML 排序整数构型 | C4–C6 的直接体系专用先例 |
| Generative diffusion for amorphous materials | 2025 | [arXiv:2507.05024](https://arxiv.org/abs/2507.05024) | 非晶结构与冷却速率条件 | 不解决晶体母相、任意字段和按需有序—无序表示 |
| AMDEN | 2025 | [arXiv:2509.13916](https://arxiv.org/abs/2509.13916) | 非晶扩散、组成/性质条件、能量细化 | 聚焦非晶且含能量细化；不是统一材料字段补全 |

另有本地已核验文献：[SQS](../paper/04_2014_SQS/full.md)、[CDVAE](../paper/06_2021_CDVAE/full.md)、[DiffCSP](../paper/07_2023_DiffCSP/full.md)、[FlowMM](../paper/22_2024_FlowMM_Riemannian_Flow_Matching/full.md)、[Learning Crystallographic Disorder](../paper/14_2025_Learning_Crystallographic_Disorder/full.md)。`paper/18_2020_Ceder_Disordered_SRO/full.md` 内容与目录标签不符，继续排除，不用于任何结论。

## 4. 检索结论与禁用主张

以下表述不能作为论文创新点：

1. “首次做 masked/inpainting 晶体生成”；
2. “首次对无序材料做条件生成”；
3. “首次用 SRO/RDF 指导显式无序结构生成”；
4. “首次统一有序和无序材料的流模型”；
5. “首次生成部分占有晶体”；
6. “把 diffusion/flow/BFN 换到材料补全上”；
7. “首次给候选/允许元素列表并生成未知化学计量”；
8. “首次让结构条件反向改变元素或组成”；
9. “首次联合 masked 原子身份与连续结构/晶胞并输出变量组成无序系综”；
10. “首次由 PXRD/PDF/RDF 类条件反演生成结构”；
11. “首次把部分占有或固定组成变成精确计数显式构型”；
12. “模型候选组成分布就是固溶范围或合成概率”；
13. “模型输出的某个显式构型可以被实验逐原子精确合成或复制”；
14. “无序本身必然改善离子输运、稳定性或任何其他性能”；
15. “ICSD 中无序记录的比例可直接外推为所有材料、含 Li/Na/K 材料或快离子导体的真实比例”；
16. “代表性构型集天然等于 Boltzmann 系综、平衡热力学分布或实验后验”。

扩展检索后，C1–C7 的组件几乎都已有直接先例或明确的非算法性科学语义。“任意字段补全”受 CrystaLLM/CrystalTextLLM/CrystalFormer/Wyckoff 系方法和 inpainting 压缩；C2/C3 最危险的是 MatterGen chemical-system 条件与 CrystalFormer 的 possible-element mask、variable N、结构条件元素替换；C3–C5 最危险的是 JANUS；观测逆生成由 XRDiff/PXRDGen/CbLDM 覆盖；平均占有到显式构型由 LLZO workflow、SOD/SQS/ZDD 和枚举覆盖；C7 的宏观态/潜变量观点首先是科学对象的纠正，不是现成的新颖性。即使没有一篇工作完整覆盖 C1–C7，把已知模块全部拼入一个接口也不构成新颖性。仍待证的是无 reference lattice、无 target energy/potential、组成/原子数/拓扑未知条件下的真正变维联合推断机制，以及上述 quotient/边缘化/跨超胞校准/工艺不确定性中的实质新机制。

## 5. 决定性 MVE 与查新边界

MVE 必须同时包含：

- **A：已知组成 → 结构**：锁定完整元素与整数计数，生成其余结构字段；
- **B：必含元素/局域条件 → 组成 + 结构**：只锁定逐次 `required_elements` 和可选局域条件，生成额外元素、整数计数、占位和结构。

主要对照除独立训练、组成生成后不可回改的 two-stage composition-then-structure 外，还必须包括 MatterGen/CrystaLLM/CrystalFormer/Matra-Genoa 的有序或化学体系共同任务，CrystalTextLLM/Wyckoff/CHGGen/score-inpainting 的 completion 任务，数据库描述符近邻与 generator+冻结提取器的 rejection/SMC/guidance，以及固定参考晶格下的 JANUS 和 LLZO/ZDD-SQS/SQS/MCMC。若加入实验观测通道，再比较 XRDiff/PXRDGen/CbLDM。局域条件应公平提供给所有可接收阶段，并匹配有效候选、总采样、extractor/potential oracle 调用和 wall-clock；否则不能支持 C1/C3。

按需细化和精确计数交换分别做消融。它们若只改善无序子任务，可作为子模块贡献；不能反过来把主方法重新命名为区间条件生成。

本轮未运行 pilot，状态为 **SKIPPED: needs pilot validation**。因此目前不能声称任何基线优势或数值改进。

## 6. 暂定判断

- **任意字段掩码的组成—结构联合补全主干**：作为算法暂定 3.5/10；作为统一接口保留，但不能单独承担论文创新。
- **无 reference lattice/energy、未知组成/原子数/拓扑时的变维回溯 + 按需显式候选集合**：最窄假设暂定 5/10；必须有新 sampler/representation，不能是 CrystalFormer+JANUS+ILP 拼接。
- **按需有序—无序细化 + 精确计数交换**：暂定 3.5/10；JANUS、LLZO workflow、ZDD-SQS、SQS/Kawasaki 和 DMFlow/Dis-GEN 已覆盖关键部分，只能作为可消融能力保留。
- **条件可行性编译器**：暂定 4/10，主要是系统贡献。
- **实验可寻址宏观态 + 潜在微观构型边缘化**：科学语义正确；作为系统/表示贡献暂定约 4/10。除非实现可实证的 quotient/observational-equivalence 表示、一致边缘化、跨超胞校准或 process-uncertainty inference，否则只是正确的输出语义。
- **组成/占位区间**：只作为可选条件和整数可行性测试，不再作为核心新颖性。
- **配方/工艺→最终相**：未来独立扩展；当前缺训练靶、失败实验和热力学裁判。
- **建议**：NOVELTY NOT ESTABLISHED。先把 MVE 当作机制去留实验；若相对 CrystalFormer、JANUS、直接 infilling、朴素 descriptor search/guidance 和传统显式构型方法没有机制相关增量，则把联合补全降为工程接口。该结论是执行者基于文献的暂定定位，不是跨模型 jury verdict。

## 7. 待独立审查的问题

1. WyckoffAUGen 的 composition space 到底表示完整化学体系、允许集合还是必含子集；它是否已覆盖“只给必含元素并允许新增元素”？
2. 最近工作中是否已有同一模型双向完成组成→结构和结构条件→组成+结构，并有公平串联基线？
3. C1–C3 的组合是否只是通用掩码生成在材料字段上的直接应用？哪个机制或实验结果足以跨过这一风险？
4. 按需轨道拆分与 DynaCrys 的 group–subgroup 机制是否实质重复？
5. 精确计数交换是否只是 Kawasaki dynamics/SQS/MCMC 的显然神经化？
6. 哪个最小消融能证明增量来自可回溯联合推断，而不是更大模型、更宽条件或更高采样预算？
7. JANUS 在每个任务中固定哪些 reference lattice、元素 alphabet、能量函数和拓扑？其 SRO steering 是否同时改变组成，公平共同任务如何定义？
8. XRDiff 的 elemental constituents 与 total atom count 精确提供了多少化学信息；若本项目不支持实验观测 \(Q\)，它应作为邻近先例而非强行加入首版任务。
9. 在固定 parent/composition/occupancy/SRO 时，LLZO workflow、ZDD-SQS、SOD/SQS/MCMC 是否已经实质覆盖 exact-count refinement；新方法能改善哪个质量—多样性—成本 Pareto？
10. 所谓“系综”究竟逼近数据分布、Boltzmann 分布、SQS 目标还是无权候选集合？如果没有权重与校准，是否只能称 candidate set？
11. **Target measure** 是数据分布、最大熵分布、Boltzmann 分布、观测后验、给定工艺的条件分布，还是无权代表集？它如何定义、归一、采样和校准，又能支持哪些宏观可观测量？
12. **Process dependence** 如何处理？当退火温度、淬火/冷却速率、球磨、老化和装置历史 \(U\) 缺失或变化时，模型是显式条件化、边缘化还是报告 OOD/不可识别？不同工艺导致的不同亚稳态不能被合并成一个无历史标签。
13. **Phase/microstate identifiability** 如何证明？当 \(Q\) 无法区分单相格点无序、多相混合或多个局域构型时，应输出哪个等价类/不确定性？基准是评分宏观观测一致性，还是不合理地要求恢复某个任意的“真值超胞”？

## 8. 审查与诚信状态

当前执行模型与默认 Codex reviewer 同属 OpenAI 模型族，不能构成独立跨模型质量裁决；用户限定 Gemini 只用于文献调研，不用于方案审查。因此本轮保持 **REVIEW_UNAVAILABLE**，不伪造 jury 排名。

本轮按用户要求用 `agy` 的 `gemini-3.7-flash-high` 完成了**第五次**公开、通用主题扩展检索：在前四条算法相关检索之后，追加“无法精准复制单个无序微观构型，为何仍研究无序”的科学动机检索。没有把完整项目方案发送给外部 Gemini，Gemini 也没有参与方案或新颖性审查。所有进入本档案的新条目均回到 arXiv、DOI 或出版社来源核验。第五次检索的理由、反例、证据边界与完整纠错见[中文文档](./DISORDER_RATIONALE_LITERATURE_20260901.md)和 [English document](./DISORDER_RATIONALE_LITERATURE_20260901_en.md)；Gemini 的所有元数据错误继续统一记录于 [GEMINI_LITERATURE_EXPANSION_20260831.md](./GEMINI_LITERATURE_EXPANSION_20260831.md)。CrystalTextLLM 的 arXiv:2402.04379 已通过本地 helper 核验；Wyckoff Transformer 使用本地全文；WyckoffAUGen 已由 ICLR 官方页面和正文确认，但本地 `verify_papers.py` 的题名检索仍返回 pending，因此保留 `[HELPER-PENDING]`。损坏/错配的本地文献继续排除。没有运行 pilot，没有实验结果，也没有证据支持把生成候选解释为稳定相、固溶范围、相分数、合成概率或最终工艺产物。
