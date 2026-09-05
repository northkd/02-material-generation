# TQPC：从文献调研到论文投稿的总执行清单

> 更新时间：2026-09-05  
> 当前结论：**P0 GO，P1 MAY START**。P0 的表示与尺子技术闸门已经闭环；现在可以进入 P1a 做字段/路径冻结、真实 backbone 复现和成本 pilot。只有 P1 证明问题真实存在、具有实际危害且不能由数值误差解释，才进入 P2。  
> P0 最新状态：最终运行 `p0-20260904-confirmatory02` 的 26 项测试和 150+150 个确认性样本均通过；双 Gemini 两轮复核为 `Integrity PASS / ACCEPT_P0_GO`。结论只覆盖冻结的方案 A 与合成压力测试，不是商空间完备性证明。  
> P1 当前进度：已进入 CPU 工程准备，独立运行包见 `p1_cpu/`，交付结果集中在 `output/`。MCFlow 官方源码与权重尚未落实；随包独立小模型只检查流程，不替代正式基础模型。P1b 未完成，P2 未开放。  
> 一句话解释：TQPC 想解决的是——同一个晶体生成问题，如果按不同顺序补全已知/未知字段，最后不应该得到彼此矛盾的分布；而且比较必须在“表示不同、物理上却是同一个晶体”的商空间里进行。

这是一份可以直接打勾的执行清单。它不把“已经写在文档里”当成“已经被实验验证”。P0 的样本数和实测资源已经归档；P1/P2 的 NFE、样本量和 CPU 核时仍必须由 pilot 与预注册决定，不能现在编数字。

## 先看这一页：当前进度、依赖和算力

### 状态记号

- `[x]`：已有可检查的产物。
- `[~]`：已有材料，但仍要核验、补齐或纠错。
- `[ ]`：尚未开始。
- `[!]`：被前置门槛挡住，暂时不能做。
- `[—]`：前置假说失败后主动取消。

被挡住阶段里的单项 `[ ]` 只表示“尚未完成”，不表示现在已获准执行；是否能开工，以阶段出口为准。

### 全流程总览

| 阶段 | 当前状态 | 要回答的问题 | 通过后才能做什么 |
|---|---|---|---|
| 0. 研究治理 | `[~]` | 已有权威文档，但治理文件和账本模板还没建 | 防止口径和结果漂移 |
| 1. 文献与查新 | `[~]` | 问题是否真实新颖，引用是否准确？ | 冻结最窄主张 |
| 2. 首版范围与预注册骨架 | `[~]` | P0 输出合同和测试规格已冻结；P1 的 typed fields、数据/backbone、MPID 仍待完成 | 完成 P1b 正式预注册 |
| 3. P0 表示与指标压力测试 | `[x]` | 自适应枚举、强基线、held-out 运行和双 Gemini 复核均通过 | 启动 P1a |
| 4. P1 冻结基线诊断 | `[~]` | CPU 工程流程已开始验证；正式模型未落实。强基线在高精度下是否真有有害路径差异？ | 决定是否做 P2 |
| 5. P2 最小训练版 | `[!]` | TQPC 是否比简单修复更有效且不伤数据拟合？ | 扩大实验 |
| 6. 完整实验与消融 | `[!]` | 结果是否稳、是否实用、是否配得上目标 venue？ | 固化主张 |
| 7. 结果到主张 | `[!]` | 每句话能否由原始结果直接支持？ | 写结果和摘要 |
| 8. 论文与图表 | `8a [ ] / 8b [!]` | 8a 现在可预写；8b 等结果解锁 | 投稿前审计 |
| 9. 投稿前审计 | `[!]` | 实验、数字、引用、匿名和 PDF 是否都过关？ | 正式投稿 |
| 10. 投稿后流程 | `[!]` | 审稿回复、录用终稿、改投和发布如何闭环？ | 项目归档/发布 |

### 三个研究阶段的算力判断

当前服务器是 **2 核 CPU、4 GB 内存**。它适合写文档、整理文献、做小规模确定性测试和轻量统计，不适合把深度生成模型的正式推断或训练当成主实验。

用户后续计算环境已明确为 **RHEL 8.6、192 物理核、6 NUMA 节点、PBS 23.06.06 的纯 CPU HPC**，计算节点不能联网。当前工作只准备可离线搬运的代码、数据、测试模型与环境；HPC 上的吞吐、内存和可承受训练量由用户执行短测试后再确定。

| 阶段 | 主要工作 | 2 核 4 GB 能做什么 | 额外算力判断 |
|---|---|---|---|
| P0 | 四状态反例、规范化、群作用/等价变换、指标性质测试 | **已完成**。最终运行 155.468 秒、peak RSS 19.875 MiB，26 项测试和 150+150 确认样本通过 | 不需要 GPU；百万周期像是显式资源上限，超过就报 `UNSUPPORTED` |
| P1 | 冻结强基础生成模型的两种路径采样、NFE 步数扫描、高精度参考、C2ST 和风险评估 | **只能做准备和冒烟测试**：数据过滤、配置检查、小样本 CPU 跑通、统计脚本 | 按纯 CPU HPC 准备；能否承担正式模型由实际权重、算子与成本测试决定，不把 GPU 写成既定必需条件 |
| P2 | 训练最小 TQPC、反向传播、消融、多 seed | **不能承担正式训练** | 仍被 P1b 研究门槛阻塞；先核实纯 CPU 训练成本，再决定可行范围，不提前承诺全量训练 |

P1/P2 的预算用下面的实测账本计算：

```text
总推断成本 ≈ 路径数 × 条件数 × 每条件样本数 × seed 数 × 每样本 NFE × 单次前向实测时间
总训练成本 ≈ 配置数 × seed 数 × 每个配置实测训练时间
峰值显存/内存 = 实测，不用参数量或经验值代替
```

术语先说清：

- **商空间**：把物理上相同、只是晶胞/原点/原子顺序等写法不同的结构视为同一个对象。
- **backbone**：被诊断或改造的基础生成模型。
- **direct / staged**：direct 一次生成 `A` 和 `X`；staged 先生成 `A`，再以 `A` 为条件生成 `X`。
- **sweep / smoke test / kill test**：分别是参数逐档扫描、只检查流程能跑通的冒烟测试、尽早淘汰弱假说的小实验。
- **MPID**：最小实际重要差异。差多少才会真的改变筛选、验证或计算成本，必须在看正式结果前定义。
- **estimand / 非劣效**：estimand 是真正要估计的量；非劣效是证明新方法没有比基准差到超过预先允许的界，而不是“没测出显著差异”。
- **NFE**：模型前向/函数评估次数；对扩散或流模型，可近似理解为求解器走了多少步。
- **seed**：随机种子，用来检查结果是否只是一回运气。
- **C2ST**：双样本分类检验；让独立分类器区分两组样本，再用置换检验和置信区间判断它们是否可区分，不能套一个通用 AUC 门槛。
- **LCB / UCB**：置信区间的下界/上界；用它们判断“改善至少有多大”和“最坏可能伤害多大”。
- **MAP**：最大后验解，只拿“最可能”的解；它和按完整分布采样不是一回事。
- **EMA**：指数移动平均，训练时常用来平滑教师模型（teacher）或模型参数，但必须写清梯度是否经过它。
- **SMC**：序贯蒙特卡洛，用一批带权粒子逐步逼近条件分布。
- **DFT / AIMD**：密度泛函理论 / 第一性原理分子动力学，属于更昂贵的材料物理验证。
- **AK-LDH**：以碱金属为中心、按物种分开的平滑近邻距离直方图；它是后期的真实任务压力源，不是默认创新点。
- **OOD**：超出训练分布；这类请求不能自动继承训练分布内的保证。

### 三条最高优先级停止规则

1. **P0 失败就停理论主线**：指标连同一个物理晶体的不同写法都认不出来，或抓不住人工错误，不进入 P1。
2. **P1 得到等价阴性就不训练 TQPC**：只有置信区间落入预注册的“可忽略/无害”区间才叫阴性；若区间跨过门槛，只能说证据不足。差异若由 NFE、锁定、表示或预处理修复，也转做接口、诊断、benchmark 或 solver 论文。
3. **P2 只让两条错路更像也算失败**：路径差距变小，但数据拟合、物理有效性或实际效用变差，停止方法主张。

---

## 阶段 0：研究治理和证据口径

目标：先把“什么是完成、什么能写进论文”定死，避免做到一半换指标或只保留好看的结果。

### 0.1 权威来源与冲突顺序

- [x] 研究技术门槛以 [`RESEARCH_REVIEW.md`](./RESEARCH_REVIEW.md) 为准。
- [x] 投稿证据门槛以 [`TQPC_TOP_VENUE_ASSESSMENT.md`](./TQPC_TOP_VENUE_ASSESSMENT.md) 为准。
- [x] [`review.md`](./review.md) 作为详细候选方案；与后续评审冲突时，后续评审优先。
- [x] [`cdc_prompt.md`](./cdc_prompt.md) 和 `idea-stage/` 保留为长期目标与历史依据，不等于首版已批准范围。
- [ ] 用户列出的 `cdc_prompt_en.md` 当前在工作树不可见；先检查 Git 历史或可信备份，恢复后校验 hash，再把它作为英文历史镜像核对。
- [ ] 建立 `PROJECT_STATUS.md`，每次只写：当前阶段、最近证据、下一门槛、明确停止项。
- [ ] 建立 `docs/ARTIFACT_MANIFEST.md`，列出每个产物的路径、版本、负责人、状态和上游来源。
- [ ] 定义不可变 ID：`audit_id=<stage>-<date>-<input-hash-prefix>`，`submission_id=<venue>-<date>-<round>`，`decision_id=<stage>-<date>-<hash-prefix>`。同名流程重跑时创建新目录，不覆盖旧证据；如需 `latest`，它只能是指向不可变版本的索引。

### 0.2 先建立实验账本模板，不要求现在产生实验结果

- [ ] 建立全量账本 `results/RUN_LEDGER.jsonl`；模板要求每次运行都有唯一 `run_id`。
- [ ] 模板包含数据版本、原始/处理后 checksum、冻结样本 ID 和 split。
- [ ] 模板包含代码 commit、未提交 diff、精确命令、依赖锁或容器 digest。
- [ ] 模板包含 backbone 仓库 commit、权重 hash、预处理器版本。
- [ ] 模板包含 seed、硬件、wall-clock、NFE、峰值 RAM/显存、输出路径和退出状态。
- [ ] 定义重试的 parent run 和失败原因字段；成功重试不能覆盖失败记录。
- [ ] 建立 `runs/<run_id>/{config,logs,artifacts}/` 约定，并指定工作区之外的只读备份/对象存储；本地目录不是唯一副本。
- [ ] 定义 accepted-run 的准入规则和生成脚本；真正的 `audits/<audit_id>/ACCEPTED_RUNS_MANIFEST.json` 在每次实验审计时生成。

### 0.3 本阶段出口

- [ ] 权威来源、目录结构、状态记号、账本模板和 accepted-run 准入规则都已冻结，并用一条虚拟记录验证格式可读。
- [ ] 未公开外部评审材料单独留痕，不能冒充实验结果或独立文献证据。

---

## 阶段 1：文献调研、查新和引用清理

目标：把“别人已经做了什么”“我们最多还能主张什么”写成可以逐条追溯的证据表。

### 1.1 现有基础

- [x] [`idea-stage/IDEA_REPORT.md`](./idea-stage/IDEA_REPORT.md)：问题、接口和候选机制的历史整理。
- [x] [`idea-stage/NOVELTY_DOSSIER.md`](./idea-stage/NOVELTY_DOSSIER.md)：逐主张的新颖性核验。
- [x] [`RESEARCH_REVIEW.md`](./RESEARCH_REVIEW.md)：技术审查与 P0/P1/P2 裁决。
- [x] [`TQPC_TOP_VENUE_ASSESSMENT.md`](./TQPC_TOP_VENUE_ASSESSMENT.md)：顶级 venue 所需证据。
- [~] [`paper/README.md`](./paper/README.md)：旧的 1–22 文献索引，链接和覆盖范围需要复核。
- [~] [`paper/TQPC_CORE_LITERATURE_MANIFEST.md`](./paper/TQPC_CORE_LITERATURE_MANIFEST.md)：后补的 TQPC 核心文献清单，不能单独当作全量索引。

### 1.2 必做清理

- [ ] 合并为一份 34 个本地论文目录的统一 ledger；字段至少含题名、作者、年份、venue、DOI/arXiv、官方链接、本地全文、代码、许可证、支持/反驳的主张。
- [ ] 修复 `paper/README.md` 中失效或指错位置的 PDF/全文链接。
- [ ] 重新获取并核验 `paper/18_2020_Ceder_Disordered_SRO/full.md`；当前内容与目录标签不符，在修好前继续排除出证据集。
- [ ] 清掉 `VERIFY_PENDING` 和 `[HELPER-PENDING]`：每条用论文正文、官方 venue 页、DOI/Crossref 或作者仓库核验。
- [ ] 逐条纠正已知引用问题：MaM/MaMs 缩写、AISTATS 与 MaM 分开引用、OneFlowSBI 不替 MCFlow/CrystalReasoner 背书，并补齐 JFM、MPDC/CDLM、MCFlow。
- [ ] 对 CrystalTextLLM 和 WyckoffAUGen 只写它们真正覆盖的条件能力，不把单元素替换或 allowed set 扩大成任意字段补全。
- [ ] 建立 `docs/CLAIM_TO_PAPER_LEDGER.md`：每个候选主张后面必须有支持证据、最接近工作和剩余差异。
- [ ] 做“反向查新”：专门搜索会杀死 TQPC 新颖性的论文，而不只是支持自己的论文。
- [ ] 记录检索式、数据库、日期、纳入/排除理由和未能访问的材料。

### 1.3 后续里程碑触发的文献刷新

这些是后续门槛，不阻塞现在的 P0；每条只阻塞它标明的里程碑。

- [ ] P1b 正式实验冻结前做一次增量检索；未完成则不启动 P1b。
- [ ] 冻结 Related Work 前做一次增量检索；未完成则不冻结该章节。
- [ ] 投稿前再做一次增量检索；未完成则不投稿。2025–2026 的条件生成/晶体流模型更新很快，不能沿用旧结论。

### 1.4 本阶段出口

- [ ] 完成当前 34 个目录的初始统一 ledger、关键身份核验和最窄主张冻结；未来三个增量节点不计入这个初始出口。
- [ ] 用一句话冻结最窄主张：不再把一般 path consistency、任意 mask、SRO 条件、SMC 或精确计数本身说成新颖点。
- [ ] 每条关键主张都能从 ledger 点到原文位置。
- [ ] 若发现同等设定下已有完整方法，先改问题和贡献，再写代码。

---

## 阶段 2：在看结果前定好首版范围和统计规则

目标：把表示、输出、路径、指标和 GO/NO-GO 写成可执行规格。P0 所需的输出合同与测试规格已经冻结；本阶段剩余项现在是 P1a 的首要工作，不能带进 P1b 临场决定。

### 2.1 输出合同：必须明确二选一

- [x] 选择首版输出：
  - **方案 A（已冻结的 pathology-first 方案）**：只做有序、one-hot occupancy 和整数位点；metric 必须合并原胞基变换与一般超胞等合法写法，但不声称产生全局 canonical crystal。
  - **方案 B**：加入 explicit-realization 层，用显式整数微观构型兑现平均占位；需要额外证明计数可实现并重新评估算力。
- [x] 选择结果已写入并冻结在 `docs/OUTPUT_CONTRACT.md`，版本为 `P0-scheme-A-v1`。
- [x] P0/P1 首版按方案 A 编排；若以后切换方案 B，必须新建合同版本并重跑 P0。
- [x] vacancy 语义已冻结：vacancy 不是 species；偏占位、零占位和显式 vacancy 在进入 metric 前拒绝。
- [x] 手性和方向约定已冻结：晶格为 `GL^+(3,R)`，原胞基变换为 `SL(3,Z)`，一般超胞要求正整数行列式，非退化手性镜像默认不同。

说人话：**canonical representation** 是给同一个物理晶体选一种固定写法；**scaffold** 是一套明确的母体位点清单；**macrostate** 是实验上能描述的平均状态，不是某一个唯一原子排布。

### 2.2 Typed field 和合法路径

- [ ] 在 `docs/TYPED_FIELD_SPEC.md` 中定义首版字段角色：primitive observation、derived field、noisy observation/event、latent field 和 output field。
- [ ] 定义具体的 `A` 和 `X`，并确认所选 backbone 原生支持 `∅→(A,X)` 与 `∅→A→(A,X)` 两条路径。
- [ ] 定义确定性派生闭包 `cl(M)`：由已知父字段唯一算出的量不是新随机阶段；同时冻结派生计算器版本、数值容差和从派生观测反推父字段时的 inverse-image conditioning 规则。
- [ ] 列出每条 admissible path 的相同初始信息、允许新增字段和最终查询。
- [ ] 禁止 MAP、top-k 或会改变归一化目标 kernel 的选择步骤混入 staged path。
- [ ] exact rejection 不是按名字一律禁止：若能证明它保持同一归一化目标 kernel、两条路径规则相同且成本完整计入，可保留；否则视为新增选择信息。
- [ ] primitive 字段必须由架构或硬采样 **精确锁定**；soft lock 失败是接口/采样失败，不能拿来证明条件核病理。

说人话：primitive field 是直接给定或观察的基础量；derived field 是能由基础量唯一算出的量；latent field 是没有直接观察到的隐藏量；admissible path 是允许使用的补全顺序；target kernel 就是给定条件后真正想采样的归一化分布。

### 2.3 理论边界

- [ ] 在 `docs/THEORY_SCOPE.md` 中先于可行子集定义完整请求空间，再把“这条请求能否由真实晶体实现”单独写成可测关系。
- [ ] 证明所选代表空间是 standard-Borel、canonicalizer 可测、restriction map 可测，并证明 feasible relation/image 的 Borel 性；不能只凭元素数或原子数有限就宣称成立。
- [ ] 正则条件分布（RCD）、fiber support 和 projectivity 默认只在相应边缘分布“几乎处处”成立；未额外证明时，不写成对所有 OOD 请求逐点保证。
- [ ] 如果上述理论闭合不了，把论文主张降为“经验审计/有限统计正则”，不声称共同 joint 或 distribution-level projectivity。
- [ ] 由独立复核者在 `audits/<audit_id>/THEORY_SCOPE_REVIEW.md` 记录假设、证明义务、反例和 verdict。

这里的 fiber support 是“生成结果必须留在给定条件允许的集合里”；projectivity 是“沿不同合法路径边缘化后要彼此相容”；distribution-level 是对完整概率分布的主张，而不只是几个统计量看起来接近。

### 2.4 数据、backbone 和统计预注册骨架

- [ ] 在 `docs/DATA_BACKBONE_SPEC.md` 冻结候选数据集、过滤条件、训练/验证/测试 split、元素/原型去泄漏规则。
- [ ] 在同一文件冻结候选 backbone、checkpoint、预处理和许可；正式 pathology 诊断不得边看结果边换模型。
- [x] 已在 `docs/P0_TEST_SPEC.md` 冻结固定反例、随机生成器、各变换检查、容差和 P0 判定，并用新 seed 完成确认运行。
- [ ] 先根据真实决策成本定义 estimand 和 MPID：例如错误候选带来的验证成本、条件失败率或每个有效候选成本。MPID 不能从 pilot 结果倒推。
- [ ] 每个统计量都写明计算式、谁减谁、正负方向、分析单位、聚合层次和置信区间方法。至少分开定义 `Δ_path`、`Δ_harm`、`Δ_repair`、`Δ_data,direct/staged`、`Δ_phys,direct/staged` 和 `Δ_utility`。
- [ ] 预先定义 `MPID_path`、`MPID_harm`、`MPID_repair`、`MPID_utility`、数值分离余量 `m_num`、各路径非劣界 `ε_NI`、置信度和多重检验处理。
- [ ] 只写 P1 pilot 的目的和隔离规则；样本数、NFE 网格、正式 seed 数等由 pilot 的成本/方差/功效估计后再时间戳冻结。
- [ ] 写明所有失败分支和允许主张，生成 `docs/PREREGISTRATION.md` 草案。

### 2.5 本阶段出口

- [x] P0 所需的 `OUTPUT_CONTRACT.md` 和 `P0_TEST_SPEC.md` 已冻结、执行并通过独立复核，记录见 `audits/p0-20260904-confirmatory02/`。
- [x] P0 范围内的输出、vacancy、orientation、合法表示变换和理论反主张已经闭合。
- [ ] P1 的 `TYPED_FIELD_SPEC.md`、`THEORY_SCOPE.md`、`DATA_BACKBONE_SPEC.md`、MPID/非劣界和预注册骨架仍未完成；它们不再倒过来否定已经完成的 P0，但会阻止 P1b 正式确认性采样。
- [ ] 阶段 0 治理与阶段 1 文献清理应和 P1a 并行补齐，并在冻结 P1b 前完成。

---

## 阶段 3：P0 表示与指标压力测试

目标：不训练新模型，先证明尺子本身靠谱。

### 3.1 实现与测试

- [x] 四状态精确反例通过：两个 marginal TV=0、joint TV=1、joint JS=`log(2)`、validity=100% 对 0%。
- [x] 固定合法等价覆盖 origin、permutation、proper rotation、普通/强/多轴 `SL(3,Z)`、对角超胞和 det=2/3 非对角一般超胞；三种不变量距离全部为 0。
- [x] 26 项单元/回归测试通过，覆盖周期边界、最近邻并列、重复/单一元素、非法 occupancy/vacancy、det=1 非正交剪切、一般超胞、强基变换和资源超限显式失败。
- [x] 固定周期像已替换为有完整有限边界的自适应枚举；旧强剪切反例及扩展组状态为 `RESOLVED`。
- [x] 已比较 raw、generic radial、generic multibody 和 quotient-aware；unsigned/signed 使用同一批可规范排序三元组，只差体积是否取绝对值。
- [x] 最终 held-out seed `49817263` 在代码修订后冻结；150 个合法等价和 150 个镜像均零失败，95% 单侧上界 1.9773%。
- [x] 已报告数值容差、资源上限、运行时间、峰值内存、配置/metric/runner hash、Python、命令和退出状态。
- [x] 最终运行在 2 核 4 GB 上耗时约 155.468 秒、峰值约 19.875 MiB、无 GPU。

### 3.2 P0 判定

**GO：** quotient-aware finite witness 对合法等价变换保持稳定，同时能抓住精确反例和 adversary；数值误差低于预注册容差，而且匹配信息量的 reflection-invariant generic multibody 不能做到同样的镜像区分。

**NO-GO：** 合法等价被系统性误判，或人工错误无法区分。先修表示/指标；修不动就停止 TQPC 理论路线。

**降级：** 若普通 invariant feature 在预注册容差和成本下与 quotient metric 同等有效，P0 可以作为表示审计通过，但不批准 quotient-specific 主张；转入更简单表示/benchmark 路线。

### 3.3 交付物

- [x] `experiments/p0_representation/`：正式代码、冻结配置、26 项测试和可复现命令齐全。
- [x] `results/p0-20260904-confirmatory02/`：保存原始 `metrics.json` 与确认性报告；`confirmatory01` 因审查后代码改变而保留为被替代证据。
- [x] `audits/p0-20260904-confirmatory02/`：保存实验完整性审计和双 Gemini 两轮复核；Claude 未获外发授权，明确记为未执行。
- [x] P0 独立复核没有触发 quotient-necessity 降级，裁决为 `P0 GO / P1 MAY START`。

---

## 阶段 4：P1 冻结强基线的真实晶体诊断

目标：先证明病理真的存在，而且不是低 NFE、软锁定、错误预处理或坏 checkpoint 造成的。

### 4.1 P1a：基线复现与隔离 pilot

2026-09-05 工程进度：`p1_cpu/` 已实现独立共享小模型、离线环境、数据入口、两条路径、条件保持、有限特征指标与 PBS 脚本；本机只做 `SMOKE_ONLY` 测试。正式 MCFlow 源码与权重尚未落实，不能把这些工程测试勾成下面的基线复现。运行说明见 `p1_cpu/README.md`，研究边界见 `p1_cpu/docs/RESEARCH_CONTRACT.md`，验证证据见 `output/p1_setup/VALIDATION_REPORT.md`。

- [ ] 复现论文/仓库原指标，输出 `results/BASELINE_REPRO_REPORT.md`；复现不过，不做病理解释。
- [ ] 冻结 backbone、checkpoint、数据、canonicalizer 和两条最短合法路径。
- [ ] 做 exact primitive-lock 单元测试；若被锁定字段的变化超过预设数值容差，先修接口，不进入病理诊断。
- [ ] 用与正式检验不重叠的条件/样本做小样本 pilot；评估脚本隐藏 direct/staged 方法标签，只测单次前向时间、峰值显存、不同 NFE 的成本、指标方差、C2ST 功效和失败率。
- [ ] pilot 只用于定预算和功效，不用于确认主假说，也不能与正式样本混用。
- [ ] 根据 pilot 时间戳冻结：NFE 网格、条件数、每条件样本数、seed 数、统计模型、正式计算预算和可机械检查的高精度收敛协议。

这里的“高精度参考”不能写成“步数足够多”。预注册必须给出可机械检查的收敛规则，例如继续加密求解后指标变化落入预设容差，或 solver residual 达到预设界；达不到就标记 `numerical-inconclusive`。

### 4.2 P1b：正式确认性实验

- [ ] 限定为冻结规格中的有序、one-hot、primitive canonical cell；至少含 Li/Na/K 之一，规模边界按预注册执行。
- [ ] 比较 `∅→(A,X)` 与 `∅→A→(A,X)`，使用独立 direct/staged 样本。
- [ ] 从低到高做 NFE sweep，同时记录 wall-clock、前向次数和失败状态。
- [ ] 测 quotient discrepancy、C2ST、条件命中、有效性、held-out conditional score、校准、模式覆盖和每个有效候选成本。
- [ ] 做“三距离审计”：direct–staged、direct–data、staged–data。只看前者会把“两条错路变得一样”误当成功。
- [ ] 分别估计 direct、staged 及 staged 各步的残余数值误差；按预注册方法合成 `ε_num,combined(K)`，不能只报一个混合数。
- [ ] 以 condition/sample/seed 为层次报告效应量与置信区间，执行预注册的多重检验控制。

### 4.3 进入 P2 的联合门槛

下面条件必须同时满足：

- [ ] 高精度下仍有可复现的路径差异，且其置信下界超过预注册 `MPID_path`。
- [ ] `LCB(Δ_path) - UCB(ε_num,combined) > m_num`；用这个预注册式子替代“明显大于数值误差”。
- [ ] `LCB(Δ_harm) > MPID_harm`，且危害落实在预先选定的数据拟合、结构/物理有效性、条件命中、校准、覆盖或实际筛选成本上，而不是只让某个手工 witness 变化。
- [ ] exact-lock、表示和 baseline reproduction 均已过关。
- [ ] canonicalization、预处理、exact-lock、增加 NFE 或更准确 solver 等无需训练的修复均不能消除问题。

### 4.4 必须做三分判定

- [ ] **阳性 GO**：4.3 的全部联合门槛通过，才可进入 P2。
- [ ] **等价阴性**：只有 `UCB(Δ_path) < MPID_path` 且 `Δ_harm` 的整个置信区间落入预注册无害/等价区间，才可写“在已测范围内稳定”，并停止 TQPC 训练。
- [ ] **证据不足（inconclusive）**：任何关键置信区间跨过门槛时，只能按预注册预算补样，或停止并写“证据不足”；不能把未显著当作没有差异。
- [ ] 差异随 NFE 消失：改写为 solver/数值诊断，不声称条件核不相容。
- [ ] exact lock 或 typed interface 解决问题：改写为接口正确性贡献。
- [ ] 把阴性、证据不足或转向的证据与理由写入 `docs/decisions/<decision_id>/ALTERNATIVE_ROUTE_DECISION.md`；先经过跨阶段实验完整性总闸门，再进入阶段 7，或明确归档停止。

### 4.5 算力出口

- [ ] `results/P1_COST_PROFILE.md` 给出实测显存、吞吐和总预算。
- [ ] `results/P1_PATHOLOGY_REPORT.md` 给出三分 verdict、全部置信区间、数值误差和失败条件。
- [ ] `audits/<audit_id>/P1_REVIEW.md` 记录独立复核者、日期、输入 hash、逐门槛 verdict 和 blocker。
- [ ] 只有预算可承受、独立复核通过且阳性联合门槛成立，才申请/租用 P2 训练资源。

---

## 阶段 5：P2 最小 TQPC 训练版

目标：只实现足以否证或支持核心机制的最小版本，不一次堆上无序、局域条件和采样控制器。

### 5.1 最小范围

- [ ] 一个 canonical representation。
- [ ] 一个 shared mixed discrete–continuous backbone。
- [ ] 一条嵌套合法路径。
- [ ] 有序晶体、整数计数；不含 fractional occupancy、variable parent-site scaffold 和手性主张。
- [ ] 不加入 AK-LDH、SMC/controller、合成、稳定性、电导率或 DFT/AIMD 闭环。

### 5.2 可执行 estimator 合同

- [ ] 写清 `o_M` 的采样分布、每条件 direct/staged 样本数及是否配对。
- [ ] 使用独立样本与无偏/U-statistic（用样本对构造、用于减小有限样本偏差的统计估计）估计；不能用单样本差平方冒充分布一致性。
- [ ] 明确 witness：若 kernel/metric 可证明 characteristic，才主张 distribution-level discrepancy；否则明确命名为有限 witness `TQPC-W`。
- [ ] 写清离散字段的梯度方案、EMA/teacher/stop-gradient、反向传播路径和 ODE rollout 的显存策略。
- [ ] 加 data anchor 非劣约束，防止 direct/staged 一起偏离数据。
- [ ] 训练失败、NaN、OOM 和重试都进入实验账本。

说人话：characteristic kernel 能在理论上区分不同分布；有限 witness 只能检查选定的几个特征；stop-gradient 是明确切断某条反向传播路径；ODE rollout 是把连续流求解到终点；data anchor 是要求两条路径不仅彼此接近，还不能一起远离真实数据。

### 5.3 最小消融与 kill gate

- [ ] 同 backbone 比较 `none / raw generic PC / typed+invariant PC / quotient TQPC`。
- [ ] 加 structural-joint、MPDC-style categorical consistency、高 NFE 和重启基线。
- [ ] 每个配置使用相同调参预算、checkpoint 选择规则和计算账本。
- [ ] `Δ_repair` 相对效果最好的简单基线定义，而不是只相对 `none`；若 generic PC、typed+invariant PC、structural joint 或 MPDC-style 同等有效，quotient-specific 路线 NO-GO。
- [ ] 对 direct 和 staged **分别**计算 data-risk 与 physical-risk 非劣效：`UCB(Δ_data,direct/staged) < ε_NI,data` 且 `UCB(Δ_phys,direct/staged) < ε_NI,phys`。
- [ ] 训练后重新做 direct–staged、direct–data、staged–data 三距离审计；P1 的训练前结果不能代替它。
- [ ] 只有 `LCB(Δ_repair) > MPID_repair` 且四个路径级非劣门全部通过，才算机制成功。
- [ ] 若只降低有限 witness，就只主张有限统计正则；任一路径的数据或物理风险退化，判定 wrong agreement，停止方法路线。

### 5.4 本阶段出口

- [ ] `results/P2_MINIMAL_TQPC_REPORT.md` 包含主结果、消融、成本、失败 run 和置信区间。
- [ ] 代码、配置、checkpoint 和 accepted-run manifest 可复现。
- [ ] `audits/<audit_id>/P2_REVIEW.md` 记录复核者、日期、输入 hash、逐门槛 verdict 和 blocker。
- [ ] 成功则独立复核后决定是否扩大到完整实验；失败或降级则先过跨阶段实验完整性总闸门，再写 `docs/decisions/<decision_id>/ALTERNATIVE_ROUTE_DECISION.md` 并进入阶段 7 或归档。

---

## 阶段 6：完整实验、实用性和材料验证

目标：把“最小机制有效”提升为“足以支持目标 venue 的稳健证据”。目标 venue 不同，做到的深度也不同。

### 6.1 顶级 ML venue 所需扩展

- [ ] 至少两个强 backbone、两个数据集、多条合法路径和多 seed；若做不到，主动缩小论文外推范围。
- [ ] held-out mask、组成/原型 split 和泄漏检查。
- [ ] 对 raw generic PC、typed+invariant PC、quotient TQPC、structural joint、MPDC-style、高 NFE、独立重启，以及适用的 rejection/guidance/SMC 等推断时修复做公平比较。
- [ ] 所有方法给相同超参数搜索预算、checkpoint 选择规则，并同时报告 wall-clock、NFE、外部 validator 调用和每个有效候选成本。
- [ ] 预注册至少一个实际效用终点；若 `LCB(Δ_utility) ≤ MPID_utility`，顶级 ML 方法路线降级/NO-GO，而不只是从文字里删掉“有用”。
- [ ] 若同预算推断时修复或其他简单强基线同等有效，停止更强的 TQPC 必要性主张。
- [ ] 做稳健性、失败案例、OOD 边界、模式覆盖和校准分析。
- [ ] 输出 `results/FULL_EXPERIMENTS_REPORT.md`，注明目标 venue 对应的证据覆盖和未覆盖项。

### 6.2 P2 成功后才允许的扩展

- [ ] 加 AK-LDH；首个任务只做 `fixed composition + AK-LDH → structure`。
- [ ] AK-LDH 与无局域条件、硬配位数、生成后 rejection 比较；它是压力源，不单独冒充新颖贡献。
- [ ] SMC 只作为同预算推断时基线。只有把目标分布、粒子如何提出、权重如何修正、何时用 ESS 判断粒子退化，以及如何恢复粒子多样性全部写清，才把它当作新算法；否则不作该贡献主张。
- [ ] 若目标是计算材料期刊，增加 MLIP 弛豫和能量保持；MLIP 是机器学习原子间势。
- [ ] 只有论文主张涉及第一性原理稳定性或扩散机制时，才规划 DFT 或 AIMD；当前 2 核 4 GB 服务器不承担这部分。

### 6.3 任何路线进入阶段 7 前的实验完整性总闸门

无论证据终止在 P1、P2 还是完整实验，都必须过这一关；阴性、失败和证据不足路线也不能绕过。

- [ ] 核对 run 是否真实完成、日志与结果表是否对应、失败 run 是否被保留。
- [ ] 核对数据 split、seed、超参数预算、checkpoint 选择和重试是否公平。
- [ ] 从原始结果重新生成主表和图，检查哈希。
- [ ] 输出 `audits/<audit_id>/EXPERIMENT_AUDIT_REPORT.md` 和只读 `audits/<audit_id>/ACCEPTED_RUNS_MANIFEST.json`；后者只收正式分析 run，全量失败/重试仍保留在 `RUN_LEDGER.jsonl`。
- [ ] 审计未通过，不进入结果—主张阶段。

---

## 阶段 7：从结果反推能写什么

目标：让结论服从证据，而不是让实验服从最初故事。

### 7.1 结果—主张表

- [ ] 每个数字记录原始文件、run_id、统计脚本、表/图位置和允许措辞。
- [ ] 分开写：观测事实、统计结论、机制解释、外推范围。
- [ ] 建立 `results/FINAL_CLAIM_EVIDENCE_LEDGER.md`。
- [ ] 逐条执行以下降级规则：

| 结果 | 最多允许写什么 |
|---|---|
| 路径差异与危害的置信区间都落入预注册等价区 | 仅能说该测试范围的强基线在给定分辨率下稳定；可保留诊断/接口 |
| 关键置信区间跨过 MPID | 证据不足；补样或停止，不能写“无差异” |
| 差异随 NFE 消失 | solver error 或计算—精度发现 |
| generic PC 与 TQPC 同样修复 | 通用一致性的晶体应用，不是 quotient-specific 机制 |
| structural joint 更好或相同 | 更简单共同 joint 足够，放弃 TQPC 主线 |
| 两路径更近但 data risk 变差 | wrong agreement，方法失败 |
| 只有有限 witness 改善 | 有限统计正则，不是 distribution projectivity |
| quotient TQPC 赢强基线且 data risk 非劣 | 晶体特定经验机制；仍不自动推出共同 joint 保证 |

### 7.2 阴性论文也要完整走流程

- [ ] 根据 `docs/decisions/<decision_id>/ALTERNATIVE_ROUTE_DECISION.md` 选择 solver、interface、benchmark 或 representation-audit 主线。
- [ ] 只补做改变该主张所必需的实验，重新预注册，不无限叠模块“救”原假说。
- [ ] 让独立审稿者按新主张复核，再进入写作、审计和投稿。

---

## 阶段 8：论文、图表和可复现材料

### 8a. 现在就能做的预写作 `[ ]`

- [ ] 选择目标 venue 与备选 venue，记录页数、匿名、补充材料和代码政策。
- [ ] 建立论文骨架：问题、最接近工作、定义、可证伪假说、P0/P1/P2、限制。
- [ ] 先写不会因结果改变的 Background、Related Work 草稿和 notation table。
- [ ] 画一张真实工作流图：请求/字段 → 两条路径 → quotient audit → GO/NO-GO；不画尚未实现的模块。
- [ ] 建立图表数据接口，确保每张图可从结果文件一键再生。

### 8b. 有结果后才能写的部分 `[!]`

- [ ] 标题、摘要和贡献列表最后定；不得提前把候选机制写成已证实结论。
- [ ] Methods 与实际代码、默认参数和 estimator 完全一致。
- [ ] Results 按预注册主指标组织，同时呈现阴性和失败案例。
- [ ] Limitations 明写：数据范围、表示边界、只在相应分布下“几乎处处”成立的理论量词、有限 witness、算力和材料验证边界。
- [ ] 所有图注明 seed/条件层次、误差条含义、样本数和成本口径。
- [ ] supplement 放数据过滤、完整超参数、额外消融、失败 run、证明和复现步骤。
- [ ] README 从干净环境复现至少一条最小结果；依赖锁、模型/数据许可证和下载地址齐全。

---

## 阶段 9：投稿前审计

### 9.1 实验与主张

- [ ] 再跑一次实验完整性审计；主表、摘要数字和 raw results 一致。
- [ ] 对论文每个数字、比较级、最优/首次/保证等词做 claim audit。
- [ ] 把无法由证据直接支持的句子删除、降级或移入 future work。
- [ ] 对每个 theorem/lemma 检查假设、量词、符号、证明、正文转述和代码/实验使用范围；结果写入 `submissions/<submission_id>/audits/THEORY_AUDIT.md`。

### 9.2 引用与查新

- [ ] 每条参考文献真实存在，题名、作者、年份、venue、DOI/arXiv 正确。
- [ ] 每处引用确实支持前一句，而不是“这篇相关所以先放这里”。
- [ ] 完成投稿前增量检索并更新 novelty boundary。

### 9.3 复现与匿名

- [ ] 在干净环境执行安装、最小推断、指标和至少一张主图再生成。
- [ ] 删除作者、机构、用户名、绝对路径、仓库 remote、PDF metadata 和致谢中的身份线索。
- [ ] 匿名投稿目录与 camera-ready 目录物理隔离，避免后续互相污染。

### 9.4 编译与形式要求

- [ ] 使用官方模板，检查页数、字体、图分辨率、色盲可读性、表格溢出和参考文献。
- [ ] 编译不得报错；逐页目检 PDF，不只看 LaTeX 返回码。
- [ ] supplementary、代码声明、伦理/影响/limitations checklist 按 venue 要求完成。
- [ ] 保存最终 source/PDF hash 和只读投稿快照。

### 9.5 投稿解锁条件

- [ ] 用 `submissions/<submission_id>/audits/PRESUBMISSION_AUDIT.md` 汇总实验、主张、理论、引用、复现、匿名和版式各项 verdict、输入 hash 与 blocker。
- [ ] 所有 MUST-FIX 清零、各项 verdict 为通过，并由作者确认后，才解锁阶段 10.1。

---

## 阶段 10：投稿、审稿回复（rebuttal）、录用终稿（camera-ready）、改投和发布

### 10.1 正式投稿

- [ ] 提交当天从官方页面重新核对 deadline、时区、页限、匿名、补充材料、代码和生成式 AI 披露规则；不要只用早期记录。
- [ ] 冻结作者顺序、贡献、COI、资助、许可与通讯作者信息，取得全体作者明确批准。
- [ ] 核对 portal 表单、主文、supplement 和匿名代码链接中的题名、摘要、数字和身份信息一致。
- [ ] 在 `submissions/<submission_id>/` 保存最终 source、PDF、supplement、表单答案、hash 和提交回执。
- [ ] 上传后逐页检查系统生成的 PDF，再确认提交；本地 PDF 正常不代表 portal 合成结果正常。
- [ ] 投稿后不覆盖该快照；后续修改另开目录。

### 10.2 审稿回复（rebuttal）

- [ ] 把每份 review 和 meta-review 原样保存到 `submissions/<submission_id>/rebuttal/reviews_raw/`，为问题分配带 submission 前缀的稳定 ID。
- [ ] 建 `submissions/<submission_id>/rebuttal/ISSUES.md`：审稿原句锚点、问题类型、证据、拟回复、责任人、字数和状态。
- [ ] 先覆盖正确性/主张错误，再处理实验请求和表达问题。
- [ ] 每句话链接已有论文页、补充材料、代码或隔离实验；没有证据就明确承认限制。
- [ ] 在 `submissions/<submission_id>/rebuttal/EVIDENCE_LEDGER.md` 和 `.../GATES.md` 检查 coverage、provenance 与新增承诺；任何问题不得无证据标已解决。
- [ ] 严守 venue 的字数/字符和允许实验规则，输出 `submissions/<submission_id>/rebuttal/PASTE_READY.md` 与精确计数报告。
- [ ] 新实验单独配置、记录截止时间和算力；失败时缩小主张，不隐藏失败。
- [ ] 保存 `submissions/<submission_id>/rebuttal/REVISION_PLAN.md`、follow-up 状态、提交快照和回执；不能承诺录用终稿无法完成的工作。
- [ ] 只有 `GATES.md` 全部 PASS、每个 issue 都是 `answered/deferred/needs-input` 之一、没有未批准承诺、字数校验通过且全体作者批准，才提交回复。

### 10.3 Camera-ready 或期刊修回

- [ ] 从录用投稿快照开新目录，逐条兑现 rebuttal 承诺。
- [ ] 保存 source/PDF diff 和变更日志；从冻结 raw results 重跑主张审计和表图生成。只有证据发生变化时才重新做 GPU 实验，并另建 run 记录。
- [ ] 重新跑引用、理论、复现和编译审计。
- [ ] 完成作者信息、许可证、数据/代码声明、版权和 production proof。
- [ ] 保存最终回执、PDF/hash 和公开链接。
- [ ] 期刊大修另备 response letter、逐条回复和 tracked changes。

### 10.4 未录用后的改投

- [ ] 先把新 review 合并进 issue board，区分必须修、可选修和误解。
- [ ] 更新文献增量与 claim ledger，再决定是否改主张、补实验或停止。
- [ ] 在 `resubmissions/<submission_id>/` 迁移模板/页数，不直接覆盖旧投稿；保存相对上次投稿的 source/PDF diff 和 change log。
- [ ] 改投前重新走阶段 7–9，把新审计报告、快照和回执存入该目录。

### 10.5 发布与归档

- [ ] 只发布有许可的数据、模型和第三方代码；记录版本、许可证、DOI/URL 和 checksum。
- [ ] 标出不能公开的材料、获取方式和可运行替代物。
- [ ] 扫描 secret、个人身份信息和绝对路径；确认论文里的 DOI/URL 指向真实发布物。
- [ ] 从 fresh clone 做最小复现，输出 `release/REPRO_REPORT.md`。
- [ ] 打 release tag，归档环境、配置、accepted-run manifest、论文和生成图表所需数据，并在 `release/RELEASE_MANIFEST.md` 保存发布包 hash。

---

## 决策树

```text
P0：quotient 尺子既正确又有必要吗？
  └─ 已通过（P0 GO）→ P1a：补治理/文献/字段/数据规格，复现基线、精确锁定、盲化 pilot
                         └─ 在 P1b 前完成治理出口 + 文献冻结 + 正式预注册
                            └─ P1b：高精度下有实际危害的路径差异吗？
                       ├─ 等价阴性 → 停 TQPC，转 solver/interface/benchmark
                       ├─ 证据不足 → 预算内补样，或不作稳定/病理主张而停止
                       └─ 阳性 → P2：TQPC 是否胜过简单机制且每条路径风险非劣？
                                  ├─ 否 → 报告失败或缩小为有限诊断
                                  └─ 是 → 扩展实验与实际效用终点
                                           ├─ 证据不足 → 缩小 venue/主张
                                           └─ 证据完整 → 进入写作

任何分支形成论文证据前 → 实验完整性总闸门 → 结果—主张审计
  └─ 投稿前所有 MUST-FIX 清零 → 投稿
       └─ 收到评审
            ├─ 可回复 → rebuttal
            │    ├─ 录用 → camera-ready → 发布/归档
            │    └─ 未录用 → 更新文献与主张 → 独立目录改投，或停止归档
            └─ 不可回复/直接拒稿 → 更新文献与主张 → 改投，或停止归档
```

## 目标产物索引

| 产物 | 建议路径 | 解锁条件 |
|---|---|---|
| 项目状态 | `PROJECT_STATUS.md` | 现在 |
| 产物清单 | `docs/ARTIFACT_MANIFEST.md` | 现在 |
| 全量运行账本 | `results/RUN_LEDGER.jsonl` | 现在建模板；有 run 后逐条追加 |
| 运行原始产物 | `runs/<run_id>/{config,logs,artifacts}/` | 每次运行 |
| 统一文献 ledger | `docs/LITERATURE_LEDGER.md` | 现在 |
| 主张—文献表 | `docs/CLAIM_TO_PAPER_LEDGER.md` | 文献清理后 |
| 输出合同 | `docs/OUTPUT_CONTRACT.md` | P0 前 |
| typed field / path 规格 | `docs/TYPED_FIELD_SPEC.md` | P1a 首要任务；P1b 前冻结 |
| 理论边界 | `docs/THEORY_SCOPE.md` | P1a；P1b/理论主张前复核 |
| 数据/backbone 规格 | `docs/DATA_BACKBONE_SPEC.md` | P1a；基线复现前冻结 |
| P0 测试规格 | `docs/P0_TEST_SPEC.md` | P0 前 |
| 预注册 | `docs/PREREGISTRATION.md` | P1a 写骨架与 pilot 隔离；P1b 前冻结数字 |
| 理论范围复核 | `audits/<audit_id>/THEORY_SCOPE_REVIEW.md` | P1b/理论主张前 |
| P0 前联合复核 | `audits/p0-20260904-confirmatory02/` | 已完成 |
| P0 报告 | `results/p0-20260904-confirmatory02/P0_REPRESENTATION_REPORT.md` | 已完成 |
| P0 独立复核 | `audits/p0-20260904-confirmatory02/P0_EXTERNAL_REVIEW.md` | 已完成 |
| 基线复现 | `results/BASELINE_REPRO_REPORT.md` | P1a |
| P1 成本画像 | `results/P1_COST_PROFILE.md` | P1a |
| P1 正式报告 | `results/P1_PATHOLOGY_REPORT.md` | P1b |
| P1 独立复核 | `audits/<audit_id>/P1_REVIEW.md` | P1b |
| 替代路线决定 | `docs/decisions/<decision_id>/ALTERNATIVE_ROUTE_DECISION.md` | P0/P1/P2 失败、阴性、证据不足或转向时 |
| P2 报告 | `results/P2_MINIMAL_TQPC_REPORT.md` | P2 后 |
| P2 独立复核 | `audits/<audit_id>/P2_REVIEW.md` | P2 后 |
| 完整实验报告 | `results/FULL_EXPERIMENTS_REPORT.md` | 完整实验后 |
| 实验完整性审计 | `audits/<audit_id>/EXPERIMENT_AUDIT_REPORT.md` | 解释完整结果前 |
| 正式 run 清单 | `audits/<audit_id>/ACCEPTED_RUNS_MANIFEST.json` | 每次实验审计时 |
| 主张—证据表 | `results/FINAL_CLAIM_EVIDENCE_LEDGER.md` | 写结果前 |
| 论文源文件 | `manuscript/` | 8a 可建骨架，8b 等结果 |
| 理论审计 | `submissions/<submission_id>/audits/THEORY_AUDIT.md` | 投稿前 |
| 投稿前审计 | `submissions/<submission_id>/audits/PRESUBMISSION_AUDIT.md` | 投稿前 |
| 投稿快照 | `submissions/<submission_id>/` | 正式投稿 |
| 审稿原文与 issue board | `submissions/<submission_id>/rebuttal/reviews_raw/`、`.../ISSUES.md` | 收到评审后 |
| 审稿证据与闸门 | `submissions/<submission_id>/rebuttal/EVIDENCE_LEDGER.md`、`.../GATES.md` | 回复提交前 |
| 可粘贴回复与修订计划 | `submissions/<submission_id>/rebuttal/PASTE_READY.md`、`.../REVISION_PLAN.md` | 回复提交前 |
| 录用终稿 | `camera_ready/<submission_id>/` | 录用后 |
| 改投 | `resubmissions/<submission_id>/` | 改投决定后 |
| 发布清单 | `release/RELEASE_MANIFEST.md` | 发布前 |
| 发布复现报告 | `release/REPRO_REPORT.md` | 发布前 |

## 从现在开始的优先顺序

下面写的是实验主线的硬依赖顺序；8a 预写作和各里程碑文献刷新按各自门槛并行，不另设第二套 checkbox：

1. P0 已完成并通过独立审查，不再重复；最终证据固定在 `confirmatory02`。
2. 立即开始 P1a：先写 typed fields/合法路径、数据与 backbone 规格、exact-lock 测试和 pilot 隔离规则。
3. 与 P1a 并行补项目状态、产物清单、运行账本模板、34 篇文献 ledger、paper 18 和 pending 引用核验；这些必须在 P1b 冻结前完成。
4. 取得或选择满足同权重原生条件能力的 backbone，复现后在用户 CPU HPC 上做短测试，实测内存、吞吐和 NFE 成本，再冻结正式预算。
5. 执行盲化成本/方差 pilot，但不把 pilot 样本用于正式结论；随后冻结 MPID、非劣界、样本数、seed、NFE 网格和多重检验。
6. 完成 P1b 前的文献增量检索和独立预注册复核，再执行 P1b 正式确认性实验。
7. P1b 给出阳性、等价阴性或证据不足三分判定并独立审查。
8. 只有 P1b 阳性联合门槛全部通过，才实现 P2；其他结果先过实验完整性总闸门，再转向、写作或归档。

在 P1b 的全部阳性联合门槛通过以前，不训练 TQPC，不加平均无序、AK-LDH 或 SMC，不写结果型摘要，也不为追求“阳性”临时换指标。

---

## 编制说明

本清单以现有研究评审为硬约束。经用户明确授权，文本组织初稿借助 Gemini 生成，并要求使用普通人能读懂的中文。随后依据 `RESEARCH_REVIEW.md` 和 `TQPC_TOP_VENUE_ASSESSMENT.md` 逐项校正；外部初稿中未经项目证据支持的固定样本数、seed 数、NFE、GPU 时间、数据集/backbone 选择和过强保证均未采纳。
