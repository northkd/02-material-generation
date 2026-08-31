# 无序材料条件生成算法研究 Prompt 设计 / Prompt Design for Conditional Generative Algorithms for Disordered Materials

日期 / Date: 2026-08-30  
状态 / Status: 经用户确认的设计规格 / User-approved design specification

## 1. 文档目的 / Purpose

### 中文

本设计用于将 `cdc_prompt.md` 从“组织多代理证明数学猜想”的 prompt，改造为“组织多代理设计论文级无序材料条件生成算法”的 prompt。改造保留原 prompt 的动态多路线搜索、方法族登记、阻塞路线管理、对抗审查和持续迭代机制，但不照搬数学证明任务中不适用于科研设计的停止条件。

最终产物应是中英文对照的 `cdc_prompt.md`。中英文版本语义一致，任何一个版本均可独立使用。默认按主题逐段排列中文与英文，便于逐项核对，而不是把两种语言完全分成两个相距很远的文档。

### English

This design specifies how to transform `cdc_prompt.md` from a prompt that orchestrates a multi-agent proof of a mathematical conjecture into one that orchestrates the design of a paper-level conditional generative algorithm for disordered materials. The redesign preserves dynamic exploration of diverse approach families, an explicit approach registry, blocked-route management, adversarial review, and persistent iteration, while replacing stopping rules that are specific to mathematical proof.

The final artifact will be a bilingual Chinese-English `cdc_prompt.md`. Both versions will carry equivalent meaning and will be independently usable. Chinese and English will be paired by topic so that each requirement can be checked directly across languages.

## 2. 研究目标 / Research Objective

### 中文

Prompt 应要求模型设计一种新的条件生成算法，用于含 Li、Na 或 K 的无序无机材料。含 Li、Na 或 K 是研究数据和应用范围，不代表材料必须是固态电解质，也不代表离子电导率是生成条件或优化目标。

算法应考虑由用户指定的化学与结构条件，包括但不限于：

- 必含或禁用元素、元素集合、精确组成或组成范围；
- 键长目标、区间或分布；
- 键角目标、区间或分布；
- 配位数、配位数分布、配位多面体或局域结构 motif；
- 晶格、密度、空间群和 Wyckoff 信息；
- 部分占有率、空位率、元素混占和位置分裂；
- RDF、多体相关函数、短程有序或其他统计结构条件。

Prompt 不预先规定模型类型、无序表示、晶胞形式、必须覆盖的全部无序类型，或必须采用两级 pipeline。“平均无序描述与显式局域构型之间的关系”是必须研究的问题，而不是预设答案。平均无序结构到显式构型集合的两级生成是重点候选路线，但必须与其他路线公平比较。

### English

The prompt will ask the model to design a novel conditional generative algorithm for disordered inorganic materials containing Li, Na, or K. The presence of Li, Na, or K defines the research and application domain; it does not require every material to be a solid electrolyte, nor does it make ionic conductivity a generation condition or optimization target.

The algorithm should consider user-specified chemical and structural conditions, including but not limited to:

- required or forbidden elements, element sets, exact compositions, or composition ranges;
- target bond lengths, intervals, or distributions;
- target bond angles, intervals, or distributions;
- coordination numbers, coordination-number distributions, coordination polyhedra, or local structural motifs;
- lattice, density, space group, and Wyckoff information;
- partial occupancies, vacancy fractions, substitutional mixing, and split positions;
- radial distribution functions, many-body correlations, short-range order, or other statistical structural conditions.

The prompt will not prescribe a model family, disorder representation, cell representation, exhaustive disorder scope, or mandatory two-stage pipeline. The relationship between an average disorder description and explicit local configurations is a research problem to be solved rather than an assumed answer. A two-stage average-structure-to-explicit-configuration approach is an important candidate, but it must compete fairly with alternatives.

## 3. 完整方案的判定标准 / What Counts as a Complete Solution

### 中文

最终方案必须达到论文方法章节和实验设计可以直接展开的详细程度，至少包含：

1. 精确的任务定义、输入、输出和条件语义；
2. 材料与无序的数学表示；
3. 周期性、旋转、平移和原子置换等对称性处理；
4. 条件编码及任意条件子集的处理方式；
5. 完整生成过程、训练目标和推理算法；
6. 数据来源、清洗、条件自动提取和数据划分；
7. 条件冲突、不可行条件和生成失败的处理；
8. 与现有工作的实质差异及新颖性论证；
9. 基线、指标、消融、泛化测试和统计分析；
10. 计算复杂度、扩展性、已知限制和可证伪假设。

只提出“使用扩散模型”“在 DMFlow 上加入条件”“生成后筛选”“用大模型学习材料”等概念不构成完整方案。最终方案不得依赖未定义的数据、无法获得的标签、未经说明的 oracle，或把关键兼容性步骤称为“常规操作”。

### English

The final proposal must be detailed enough to support a paper's methods and experimental-design sections directly. It must include at least:

1. a precise task definition and explicit input, output, and condition semantics;
2. mathematical representations of materials and disorder;
3. treatment of periodic, rotational, translational, and atomic-permutation symmetries;
4. condition encoding and support for arbitrary subsets of conditions;
5. a complete generative process, training objective, and inference algorithm;
6. data sources, curation, automatic condition extraction, and dataset splits;
7. handling of conflicting conditions, infeasible requests, and generation failures;
8. substantive differences from prior work and a novelty argument;
9. baselines, metrics, ablations, generalization tests, and statistical analysis;
10. computational complexity, scalability, known limitations, and falsifiable hypotheses.

Statements such as “use a diffusion model,” “add conditioning to DMFlow,” “filter after generation,” or “use a foundation model for materials” do not constitute a complete solution. The final proposal must not depend on undefined data, unavailable labels, unexplained oracles, or claims that a core compatibility problem is routine.

## 4. 条件语义与自监督数据构建 / Condition Semantics and Self-Supervised Dataset Construction

### 中文

元素、组成、键长、键角和配位等条件应尽可能由已有材料结构确定性提取，使每个结构自动形成训练对 `(structure, extracted conditions)`，而不是依赖额外性质标签。

每个候选算法必须明确：

- 邻居、化学键和配位的定义；
- 条件使用标量、区间、直方图、概率分布还是结构化 motif；
- 部分占有结构上的局域条件是占有率加权期望、显式构型统计还是其他量；
- 缺失条件如何通过掩码、条件 dropout 或等价机制处理；
- 相互冲突的条件是拒绝、报告不可行，还是按显式规则软化；
- 条件满足率如何由独立、确定性的外部计算器验证。

### English

Conditions such as elements, composition, bond lengths, bond angles, and coordination should be extracted deterministically from known structures whenever possible. Each structure should therefore yield a training pair `(structure, extracted conditions)` without requiring additional property labels.

Every candidate algorithm must define:

- how neighbors, chemical bonds, and coordination are determined;
- whether each condition is represented as a scalar, interval, histogram, probability distribution, or structured motif;
- whether local conditions for partially occupied structures are occupancy-weighted expectations, statistics over explicit configurations, or another well-defined quantity;
- how missing conditions are handled through masks, condition dropout, or an equivalent mechanism;
- whether mutually inconsistent conditions are rejected, reported as infeasible, or relaxed under explicit rules;
- how condition satisfaction is verified with independent deterministic evaluators.

## 5. 方法族开放搜索 / Open Search Over Approach Families

### 中文

Prompt 应要求多代理在早期独立探索实质不同的方法族，包括但不限于：

- 平均无序结构与显式构型的层级生成；
- 直接生成大尺度显式无序结构；
- 配位多面体、局域 motif 或局域环境优先的组装；
- 空间群、Wyckoff 和占有率语法；
- 多体相关函数、SRO 或统计场生成；
- 扩散、流匹配、贝叶斯流、自回归和图生成；
- 可微约束、投影、修正或受约束采样；
- 对晶态无序、位置无序、界面和非晶采用统一或分治表示。

早期不向多数代理透露当前偏好的两级路线。方法应按物理和算法机制分族，而不是按不同命名分族。代理提出的方法可以缩小其支持范围，但必须明确缩小范围的理由和论文贡献边界，不得把局部能力表述为通用能力。

### English

The prompt will require agents to explore genuinely different approach families independently during early rounds, including but not limited to:

- hierarchical generation of average disorder descriptions and explicit configurations;
- direct generation of large explicit disordered structures;
- assembly driven by coordination polyhedra, local motifs, or local environments;
- grammars over space groups, Wyckoff positions, and occupancies;
- generation of many-body correlations, short-range order, or statistical fields;
- diffusion, flow matching, Bayesian flows, autoregressive models, and graph generation;
- differentiable constraints, projection, correction, or constrained sampling;
- unified or separate representations for crystalline disorder, positional disorder, interfaces, and amorphous systems.

Most agents should not be told that the two-stage route is currently favored during early exploration. Families should be grouped by physical and algorithmic mechanism rather than by superficial naming. An approach may narrow its supported scope, but it must justify that choice and state the resulting boundary of its paper claim; a local capability must not be presented as universal.

## 6. 方法族登记与阻塞规则 / Approach Registry and Blocking Rules

### 中文

Root agent 应维护显式登记表。每条路线至少记录：

`representation`、`supported disorder`、`conditions`、`invariances`、`generation process`、`training objective`、`data`、`novelty`、`unresolved gap`、`evidence` 和 `status`。

若一条路线依赖定理级、oracle 级或数据级缺口，应标记为阻塞。例如：

- 假设平均占有率能唯一决定局域构型；
- 在没有邻居定义时声称精确控制键角或配位；
- 生成后投影破坏了目标分布但没有修正机制；
- 只支持固定小原子数却声称可扩展；
- 需要不存在或不可获得的监督标签；
- 将生成器自身的预测作为唯一条件验证器；
- 把已有模块拼接误判为新算法。

阻塞路线只有在出现新的表示、约束机制、训练目标、数据构建方式或理论论证时才能重新开启。

### English

The root agent will maintain an explicit registry. Each route must record at least its `representation`, `supported disorder`, `conditions`, `invariances`, `generation process`, `training objective`, `data`, `novelty`, `unresolved gap`, `evidence`, and `status`.

A route must be marked blocked when it depends on a theorem-strength, oracle-level, or data-level gap. Examples include:

- assuming that average occupancies uniquely determine local configurations;
- claiming exact bond-angle or coordination control without defining neighbors;
- projecting generated samples in a way that destroys the target distribution without a correction mechanism;
- supporting only a fixed small atom count while claiming scalability;
- requiring nonexistent or unavailable supervision labels;
- using the generator's own prediction as the sole verifier of condition satisfaction;
- mistaking a combination of existing modules for a new algorithm.

A blocked route may be reopened only when a new representation, constraint mechanism, training objective, data-construction method, or theoretical argument addresses the gap.

## 7. 对抗审查 / Adversarial Audit

### 中文

每个进入候选名单的方案必须接受独立审查，至少检查：

- 多个条件是否互相兼容，模型如何识别不可行输入；
- 键长、键角和配位对邻居规则与截断参数是否过度敏感；
- 周期性、旋转、平移和置换对称性是否被严格满足；
- 显式构型是否与平均组成、占有率和统计条件一致；
- 条件满足是否来源于训练集记忆或数据泄漏；
- 相同宏观条件下是否能生成多个合理微观构型；
- 条件引导是否导致模式坍缩或非物理捷径；
- 是否真正超越 Dis-GEN、DMFlow 和有序晶体生成模型；
- 计算和内存开销是否允许处理更大结构；
- 评价指标是否会奖励平凡、坍缩或化学不合理的输出。

审查者应返回具体反例、失败构造、方程、复杂度分析或可运行的评价定义，而不是模糊意见。

### English

Every shortlisted proposal must undergo independent review that checks at least:

- whether multiple conditions are mutually compatible and how infeasible inputs are detected;
- whether bond-length, bond-angle, and coordination control is excessively sensitive to neighbor rules and cutoffs;
- whether periodic, rotational, translational, and permutation symmetries are satisfied rigorously;
- whether explicit configurations agree with average composition, occupancies, and statistical conditions;
- whether condition satisfaction results from memorization or data leakage;
- whether multiple plausible microscopic configurations can be generated under the same macroscopic condition;
- whether guidance causes mode collapse or nonphysical shortcuts;
- whether the method genuinely advances beyond Dis-GEN, DMFlow, and ordered-crystal generators;
- whether computation and memory costs permit larger structures;
- whether metrics reward trivial, collapsed, or chemically implausible outputs.

Reviewers should return concrete counterexamples, failure constructions, equations, complexity analyses, or executable metric definitions rather than vague opinions.

## 8. 文献与新颖性边界 / Literature and Novelty Boundary

### 中文

Prompt 应要求准确核验并比较与任务直接相关的工作，至少覆盖 CDVAE、DiffCSP、MatterGen、FlowMM、Dis-GEN、DMFlow、Dismai-Bench、SQS 及搜索时发现的更新工作。公共搜索可用于检索和核验相关文献，不应像原数学猜想 prompt 那样限制对目标问题的搜索。

事实性文献结论、作者提出的主张和当前方案的推断必须分开记录。不得仅根据标题、摘要二手转述或已有调研笔记判断新颖性。最终方案必须给出逐项差异表，说明新的表示、条件语义、生成机制、约束方式或学习目标在哪里，而不能只强调应用数据集不同。

服务器上的 Antigravity CLI (`agy`) 和 Gemini 3.7 Flash 应作为独立文献审查器使用。已验证的模型标识为 `gemini-3.7-flash-high`、`gemini-3.7-flash-medium` 和 `gemini-3.7-flash-low`；文献审查默认使用 High。推荐的只读调用形式为：

```bash
agy --model gemini-3.7-flash-high --effort high --sandbox \
  --print-timeout 10m --print='<literature-review prompt>'
```

不得使用 `--dangerously-skip-permissions`。每次审查应开启新会话，不使用 `--continue` 或已有 `--conversation`，以减少受 root agent 当前偏好影响的风险。

Gemini 文献审查分两个阶段：

1. 在确定偏好路线前进行盲检索扩展，寻找遗漏的相关工作、同义任务、相邻领域方法和潜在直接竞争者；
2. 在形成主方案后进行新颖性对抗审查，要求它构造“该方案其实已有先例或只是模块拼接”的最强论证，并列出需要核验的论文、DOI、arXiv ID 和具体重叠点。

Gemini 的输出只作为候选发现、查询扩展和独立质疑，不作为文献事实或接收/淘汰方案的最终依据。所有进入最终差异矩阵的论文和主张都必须由 root agent 回到论文正文、arXiv 官方记录、Crossref/DOI 或出版社页面核验。无法核验的条目必须明确标为未核验，不能支撑新颖性结论。若 `agy` 或指定模型不可用，流程应记录该审查未运行并使用其他文献来源继续，而不是阻塞整个任务。

### English

The prompt will require accurate verification and comparison of directly relevant work, including at least CDVAE, DiffCSP, MatterGen, FlowMM, Dis-GEN, DMFlow, Dismai-Bench, SQS, and newer work found during the search. Public search may be used to discover and verify relevant literature; unlike the original conjecture prompt, it should not prohibit searching for work on the target research problem.

Factual literature findings, claims made by prior authors, and inferences made by the current design must be recorded separately. Novelty must not be judged from titles, secondary summaries, or existing survey notes alone. The final proposal must include a point-by-point comparison identifying the new representation, condition semantics, generative mechanism, constraint treatment, or learning objective rather than relying only on a different application dataset.

The server's Antigravity CLI (`agy`) with Gemini 3.7 Flash will be used as an independent literature reviewer. Verified model identifiers are `gemini-3.7-flash-high`, `gemini-3.7-flash-medium`, and `gemini-3.7-flash-low`; High is the default for literature review. The recommended read-only invocation is:

```bash
agy --model gemini-3.7-flash-high --effort high --sandbox \
  --print-timeout 10m --print='<literature-review prompt>'
```

The workflow must not use `--dangerously-skip-permissions`. Each review must start a fresh session without `--continue` or an existing `--conversation`, reducing anchoring on the root agent's current preference.

Gemini review will run at two stages:

1. blind search expansion before a preferred route is selected, looking for missed related work, synonymous tasks, methods from neighboring fields, and direct competitors;
2. an adversarial novelty review after the primary proposal is formed, asking for the strongest case that the proposal already has precedent or is merely a combination of existing modules, together with papers, DOIs, arXiv IDs, and exact overlap claims that require verification.

Gemini output is evidence for candidate discovery, query expansion, and independent criticism only. It is not itself a literature fact or a final accept/reject verdict. Every paper and claim included in the final difference matrix must be checked by the root agent against the paper text, official arXiv metadata, Crossref/DOI records, or publisher pages. Unverified items must be labeled explicitly and cannot support a novelty conclusion. If `agy` or the requested model is unavailable, the workflow will record that the review did not run and continue with other literature sources rather than blocking the task.

## 9. 评价、泛化与消融 / Evaluation, Generalization, and Ablation

### 中文

条件满足应由确定性外部工具评价。候选指标包括：

- 元素集合准确率和组成误差；
- 键长、键角、RDF 和多体分布的 Wasserstein 或其他合适距离；
- 配位数或 motif 匹配率；
- 部分占有率、空位和计量守恒误差；
- SRO、结构因子和其他统计条件误差；
- 平均无序描述与显式构型集合的一致性。

还应评价结构有效性、化学合理性、多样性、条件内模式坍缩、新颖性、训练集泄漏、分布校准、计算复杂度和随原子数增加的退化。

数据划分至少考虑随机结构划分、组成或化学体系留出、结构原型留出、条件组合留出，以及 Li/Na/K 体系间的迁移或外推。基线应覆盖有序生成模型、平均无序生成模型、传统构型方法和与最终算法最接近的条件生成方法。消融应针对条件通道、平均—局域耦合、占有率或相关性约束、对称性、条件引导或投影，以及分布条件的表达方式。

### English

Condition satisfaction must be evaluated by deterministic external tools. Candidate metrics include:

- element-set accuracy and composition error;
- Wasserstein or other suitable distances between bond-length, bond-angle, RDF, and many-body distributions;
- coordination-number or motif matching rates;
- partial-occupancy, vacancy, and stoichiometric conservation errors;
- errors in short-range order, structure factors, and other statistical conditions;
- consistency between average disorder descriptions and explicit configuration ensembles.

Evaluation must also cover structural validity, chemical plausibility, diversity, within-condition mode collapse, novelty, training-data leakage, distributional calibration, computational complexity, and degradation with increasing atom count.

Dataset splits should include random structure splits, held-out compositions or chemical systems, held-out structural prototypes, held-out condition combinations, and transfer or extrapolation across Li, Na, and K systems. Baselines should cover ordered generators, average-disorder generators, traditional configuration methods, and the conditional generation method most similar to the final proposal. Ablations should examine condition channels, average-local coupling, occupancy or correlation constraints, symmetry, conditional guidance or projection, and representations of distributional conditions.

## 10. 最终输出格式 / Required Final Output

### 中文

Root agent 最终应提交一个经过审计的主方案，并在主方案仍存在高风险时提交一个机制上不同的备选方案。最终输出至少包括：

1. 一页式核心贡献摘要；
2. 问题定义与适用范围；
3. 文献差异矩阵；
4. 数学表示；
5. 模型组件与数据流；
6. 训练损失和推理算法；
7. 数据集与自动条件提取；
8. 实验、基线、指标和消融；
9. 复杂度与资源估计；
10. 风险登记表与失败模式；
11. 可以写入论文的贡献陈述；
12. 仍需通过实验验证的假设。

最终输出不是未经筛选的想法列表，也不是已完成实验的虚假报告。

### English

The root agent will submit one audited primary proposal and, when the primary proposal retains substantial risk, one mechanistically distinct fallback. The final output must contain at least:

1. a one-page contribution summary;
2. the problem definition and scope;
3. a literature-difference matrix;
4. the mathematical representation;
5. model components and data flow;
6. training losses and inference algorithms;
7. datasets and automatic condition extraction;
8. experiments, baselines, metrics, and ablations;
9. complexity and resource estimates;
10. a risk registry and failure modes;
11. contribution statements suitable for a paper;
12. hypotheses that still require experimental validation.

The final output must not be an unfiltered list of ideas or a fabricated report of completed experiments.

## 11. 停止规则与科研诚信 / Stopping Rule and Scientific Integrity

### 中文

Prompt 不应保留“假设完整证明存在”或“至少运行八小时”的原句。替代规则为：

- 不得因为第一轮方案失败就返回；
- 必须形成多个实质不同的方法族并进行登记；
- 主方案必须通过独立的新颖性、物理一致性和可实施性审查；
- 优雅的降维或模块拼接不能替代关键机制；
- 不得虚构实验结果、数据规模、代码状态或性能提升；
- 所有未验证结论必须标注为假设、预期或待测试；
- 如果没有无风险方案，应返回当前最强的完整方案、精确风险和可判定的下一步实验，而不是伪造确定性。

### English

The prompt will not retain the original instructions to assume that a complete proof exists or to work for at least eight hours. They will be replaced by the following rules:

- do not return merely because the first round of approaches fails;
- construct and register several genuinely different approach families;
- require the primary proposal to pass independent novelty, physical-consistency, and feasibility audits;
- do not treat an elegant reduction or combination of modules as a substitute for the missing core mechanism;
- do not fabricate experimental results, dataset sizes, code status, or performance gains;
- label every unverified conclusion as a hypothesis, expectation, or item to be tested;
- if no risk-free proposal exists, return the strongest complete proposal, its exact risks, and decisive next experiments rather than fabricated certainty.

## 12. 最终文件布局 / Final File Layout

### 中文

重写后的 `cdc_prompt.md` 将采用以下顺序：

1. 中英文标题、摘要和使用说明；
2. 当前任务陈述；
3. 完整方案判定标准；
4. 科学范围和条件接口；
5. 文献与新颖性要求；
6. 动态多代理搜索规则；
7. 方法族登记、阻塞和重开规则；
8. 对抗审查清单；
9. 评价、基线和消融要求；
10. 最终输出格式；
11. 停止规则和科研诚信。

每个主题先给出中文，再给出等义英文。两种语言均使用明确的规范性措辞；若未来单独复制其中一种语言，任务约束仍然完整。

### English

The rewritten `cdc_prompt.md` will use the following order:

1. bilingual title, abstract, and usage note;
2. current task statement;
3. criteria for a complete solution;
4. scientific scope and condition interface;
5. literature and novelty requirements;
6. dynamic multi-agent search rules;
7. approach registry, blocking, and reopening rules;
8. adversarial audit checklist;
9. evaluation, baseline, and ablation requirements;
10. required final output;
11. stopping rules and scientific integrity.

Each topic will present Chinese first and an equivalent English version second. Both languages will use explicit normative wording; either language will remain complete if copied and used independently in the future.

## 13. 非目标 / Non-Goals

### 中文

本次 prompt 改造不要求：

- 直接实现或运行算法；
- 声称生成高离子电导率材料；
- 使用离子电导率监督标签；
- 使用或微调通用势函数；
- 预先锁定扩散或流匹配；
- 在第一版同时解决所有晶态、非晶、界面和动态问题；
- 将含 Li/Na/K 材料限定为固态电解质。

### English

This prompt redesign does not require:

- direct implementation or execution of the algorithm;
- claims of generating high-ionic-conductivity materials;
- ionic-conductivity supervision labels;
- use or fine-tuning of a universal interatomic potential;
- committing in advance to diffusion or flow matching;
- solving every crystalline, amorphous, interfacial, and dynamic problem in the first version;
- restricting all Li-, Na-, or K-containing materials to solid electrolytes.
