# Research Review：TQPC 与任意字段晶体生成方案

## 审查信息

- 日期：2026-09-01
- 审查对象：`review.md`、中英文 `cdc_prompt`、`IDEA_REPORT`、`NOVELTY_DOSSIER`、无序研究理由及相关论文原文
- Reviewer：`gpt-5.6-sol`
- Reasoning effort：`ultra`
- 执行方式：独立上下文 subagent；与主代理同属 OpenAI 模型家族，因此不是跨模型独立性证明
- 原始审稿 trace：`.aris/traces/research-review/2026-09-01_run01/004-independent-subagent-review.*`
- 最终裁决：**CONDITIONAL GO**

## 一、结论

新版 `review.md` 已把研究问题正确收缩为一个可证伪假说：共享参数的晶体任意字段条件器，是否会在合法的 direct/staged 补全路径间形成真实、有害且不能由数值求解误差解释的终端分布差异；如果存在，晶体商空间上的条件核一致性机制能否修复它。

这使工程治理、失败归因和实验停止规则明显成熟，但没有让完整 TQPC-W 算法自动变得可实施。当前只批准：

1. 表示与商空间压力测试；
2. 冻结强基线的路径病理/NFE 诊断；
3. 病理成立后才实现最小有序版 consistency estimator。

当前不批准直接建设完整的 `TQPC-W + 部分占位无序 + AK-LDH + SMC controller` 系统，也不支持共同联合分布保证或完整 Prompt 合规性主张。

## 二、评分

| 维度 | 分数 | 置信度 | 说明 |
|---|---:|---:|---|
| 创新性 | 5/10 | 0.82 | 晶体特定机制仍有空间；一般一致性与有限 witness 算子已有强先例 |
| 技术可靠性 | 3/10 | 0.91 | vacancy、可测性、RCD 量词和训练估计器尚未闭合 |
| 工程可行性 | 分层评价 | 0.86 | 单一 3/10 会混淆诊断计划与完整系统，见下 |
| 实证准备度 | 2/10 | 0.94 | 尚无固定 backbone、数据协议、病理证据或成本实测 |
| 顶会准备度 | 2/10 | 0.91 | 当前仍是研究规格与假说，不是已有方法和结果的论文 |

收敛轮将工程可行性拆成三层：

- 诊断研究程序：8/10；
- 缩减后的有序晶体训练 MVE：5/10；
- 当前完整系统：1–2/10。

因此，“新版工程可行性明显提升”是对的，但提升来自问题裁剪、诊断链和停止规则变得可执行，并不表示完整 TQPC 系统已经可实现。

## 三、创新性判断

### 3.1 已失去的宽泛主张

以下表述不能再作为创新：

- 首次提出 path consistency；
- 首次判断多个条件分布是否来自共同联合分布；
- 首次让一个模型支持多种 mask 查询；
- 首次对 direct 与 intermediate 预测施加期望一致性；
- 首次生成部分占位或无序晶体。

AISTATS 2025、MaM/MaMs、OneFlowSBI、JFM、MPDC、MCFlow 以及无序晶体生成工作分别覆盖了这些一般原则或子能力。

主要核验来源：[AISTATS conditional compatibility](https://proceedings.mlr.press/v258/majid25a.html)、[MaM/MaMs](https://arxiv.org/html/2310.12920)、[OneFlowSBI](https://arxiv.org/html/2601.22951v1)、[JFM](https://arxiv.org/abs/2607.23946)、[MPDC/CDLM](https://arxiv.org/html/2605.00161v2)、[MCFlow](https://arxiv.org/abs/2602.20210)。

### 3.2 `review.md` 对创新性的折扣略有过度

AISTATS 2025 的 path consistency 主要讨论由条件分布沿不同坐标替换路径重建 joint density ratio 时的路径无关性。它与 TQPC 的 direct endpoint kernel 和 integrated staged endpoint kernel 相关，但不是完全相同的数学对象。

现有工作尚未同时解决：

- heterogeneous crystal fields；
- primitive/derived/noisy-observation 的类型依赖；
- 周期、置换、晶胞/超胞和 proper rotation 等价；
- 元素标记、可变基数及混合离散—连续状态；
- derived-field inverse-image conditioning；
- quotient-aware cross-mask endpoint audit/regularization。

因此，相似先例只是否定宽泛原创性，不应自动删除相关组件。

### 3.3 最强可辩护贡献包

最合理的候选贡献不是“TQPC 概率原则”，而是：

> typed primitive/derived/event/latent 字段系统 + 可计算的晶体规范状态与合法 restriction + quotient-aware characteristic cross-mask endpoint discrepancy + data/physics anchor。

该贡献必须证明：普通 raw-vector consistency、一般不变特征、结构性 joint model、高精度求解器及 MPDC-style consistency 均未解决某个真实晶体路径病理，而新机制单独解决了它。

### 3.4 当前 TQPC-W 仍偏弱

有限手工 witness 的均值匹配本质上接近 feature moment matching。若没有 characteristic quotient kernel、learned invariant critic、低方差可微估计或相应识别/收敛边界，它只能称为有限统计一致性正则，不足以单独支撑强算法创新。

### 3.5 即使 TQPC 病理为阴性，仍可保留的贡献

如果强基线没有有害路径差异，仍可保留“晶体条件生成契约与审计框架”：

- typed condition compiler：区分 primitive、derived、event/noisy 与 latent 字段，构造合法 mask lattice、派生闭包和离散不可行证书；
- gauge-aware canonicalization/audit：审计晶胞、超胞、原点、置换、旋转和手性；
- 输出合同层：区分平均占位 macrostate、reporting cell 与整数显式 realization；
- benchmark：统一测试字段锁定、派生自洽、表示不变性、solver sensitivity、路径差异与 wrong agreement。

这些组件不应被包装成新的生成学习原理；如果它们揭示并修复现有 any-to-any 晶体模型的可复现接口失败，可以形成 benchmark/system/interface 贡献。

## 四、最高严重度技术问题

### 4.1 尚未证明研究前提存在

有限状态反例只能证明任意 mask 条件核可能不相容，不能证明 OneFlowSBI/MCFlow 类晶体基线实际上存在显著且有害的路径差异。

必须先确认：

\[
\text{高精度求解下路径差异仍存在}
\land
\text{差异损害数据拟合、条件命中或结构质量}.
\]

如果这一步不成立，TQPC 正则应停止，但 typed interface、benchmark 和失败诊断可以保留。

### 4.2 vacancy/site 状态定义不成立

`review.md` 先用

\[
\eta=\sum_i\delta_{f_i}\otimes\omega_i
\]

合并重合记录，随后又从某个索引分解构造 vacancy 测度。该分解不能由 \(\eta\) 唯一恢复。拆分一个位点为两个重合记录，或加入一个完全空位点，会改变 vacancy mass，却不改变任何实际元素测度。

必须二选一：

1. 从物理元素测度中删除 vacancy；或
2. 显式引入规范 parent-site scaffold
   \[
   S=\sum_{z,i}\delta_{L(f_i+z)},
   \qquad
   \Xi^\square=S-\sum_e\Xi^e,
   \]
   禁止重复/任意空位点，并承认状态包含母体位点语义。

### 4.3 standard-Borel 与正则条件分布未闭合

限制元素词表、位点数和晶胞范围，不会自动给出可测的规范代表或 standard-Borel 商空间。即使 \(T_M\) 可测，像集 \(T_M(\mathcal X)\) 也未必是 Borel。

建议在环境请求空间

\[
\bar{\mathcal O}_M=\prod_{j\in M}\mathcal O_j
\]

上定义接口，再把可实现性作为独立的可测关系。否则不可行用户请求会直接落在 kernel 定义域之外。

RCD、fiber support 与 projectivity 通常只能在相应边缘分布几乎处处成立，不能声称对所有 support/OOD 条件逐点成立。

### 4.4 式（26）不是可执行训练估计器

仍缺少：

- \(o_M\) 的采样分布；
- 每个条件的 direct/staged 样本数；
- nested sample 的配对；
- unbiased/U-statistic 或 MMD 估计；
- EMA、teacher、stop-gradient 与反向传播规则；
- 离散 species/site count/space group 的梯度方案；
- ODE rollout 的 checkpoint/adjoint 与显存设计。

单样本

\[
(\phi(X)-\phi(Y))^2
\]

即使 \(X,Y\) 同分布，期望也不为零，会鼓励方差塌缩。样本均值差平方也带有限样本方差偏差。

朴素端点训练可能需要相对普通单时刻 flow matching 约 \(10^2\)–\(10^3\) 数量级的网络评估开销；该数字是风险估算，不是实测结论。

### 4.5 与当前 Prompt 的输出合同冲突

当前 Prompt 要求：

- 每个具体候选具有整数元素计数；
- 无序 macrostate 输出整数计数的显式超胞构型集；
- 不能把平均部分占位晶胞当作完整无序候选。

新版 MVE 却把组成改为 primitive translation cell 的平均质量，并只输出 average occupancy、lattice 和 coordinates。

修复方法：

- 第一版严格限制为有序 one-hot occupancy；或
- 增加 explicit-realization 层并要求
  \[
  |\det H|c_e\in\mathbb N.
  \]

第一种更适合 pathology-first MVE。

### 4.6 其他公式和语义问题

- 若 \(L\in GL^+(3,\mathbb R)\)，应使用 \(U\in SL(3,\mathbb Z)\) 并要求 \(\det H>0\)，或重新定义 orientation gauge。
- “先限制再取商”当前基本是 invariant field factorization 的重述，尚不是非平凡 commuting theorem。
- exact rejection 若保持目标 kernel，并非天然不合法；应按归一化 transition law 定义 admissibility，而不是按算法名称排除。
- exact primitive lock 应由架构或硬采样保证，有限 soft lock loss 不能推出 fiber support。
- `composition → local histogram → structure` 若 histogram 从完整样本确定性计算，更接近 Gibbs-style 诊断重采样，不是普通渐进补全路径。

## 五、文献与引用修正

- `Generative Marginalization Models` 的常用缩写应为 MaM/MaMs，不宜写 GMM。
- 当前 `[1]` 只支持 AISTATS 论文，不能同时支撑 MaM。
- OneFlowSBI 的引用不能同时支撑 MCFlow 或 CrystalReasoner。
- 必须补入 JFM、MPDC 和 MCFlow。
- CrystalTextLLM 的 infilling 应限定为在给定结构中替换单个元素身份，不是任意结构字段补全。
- WyckoffAUGen 的 composition space 是 allowed-element set，不能自动解释为 required-element subset。

## 六、最小可行实施

### P0：表示与指标压力测试

不训练新模型：

1. 使用四状态精确反例验证指标是否能发现 joint-coupling 错误；
2. 测试 primitive/conventional/supercell、原点、置换、旋转、镜像；
3. 加入重复/拆分占位记录及完全空位点 adversary；
4. 比较 raw-vector、普通 invariant feature 与拟议 quotient metric。

如果 quotient 指标不能正确处理合法等价和 adversary，停止理论路线。

### P1：冻结强基线的真实晶体诊断

- 仅有序、one-hot occupancy、primitive canonical cell；
- 至少含 Li/Na/K 之一；
- primitive cell 原子数约不超过 20；
- 一个强 backbone，例如 MCFlow 双模态设置或明确的 OneFlow-style crystal flow；
- 先测试模型原生支持的最短路径：
  \[
  \varnothing\to(A,X)
  \quad\text{vs}\quad
  \varnothing\to A\to(A,X).
  \]
- 设置低、中、高 NFE 和高精度参考；同时报告实际 wall-clock；
- 指标包括 quotient discrepancy/C2ST、条件命中、有效性、held-out conditional score 和模式覆盖。

只有高精度下仍有超过预注册 MPID 的有害差异，才进入 P2。

### P2：最小训练版本

保留：

- 有序晶体与整数计数；
- 一个 canonical representation；
- 一个 shared mixed discrete–continuous backbone；
- 一条嵌套路径；
- characteristic quotient kernel，或明确降级为有限 TQPC-W；
- independent direct/staged samples 与 U-statistic；
- data-anchor 非劣效约束。

排除：

- fractional occupancy 和显式无序；
- variable parent-site scaffold；
- 手性主张；
- 多种 RDF/SRO/局域条件；
- SMC/controller；
- 合成、稳定性和电导率。

AK-LDH 只有在 P2 成功后才加入，首个任务限定为 `fixed composition + AK-LDH → structure`。

## 七、高信息量实验排序

1. quotient/representation adversarial test；
2. 冻结基线的 NFE/pathology sweep；
3. 同 backbone 消融：`none / raw generic PC / typed+invariant PC / quotient TQPC`；
4. structural-joint 否决基线；
5. MPDC-style categorical consistency；
6. wrong-agreement 三距离审计；
7. 固定 wall-clock 下与高 NFE、重启及 inference-time sampling 比较；
8. 前述全部通过后加入 AK-LDH。

## 八、结果—主张矩阵

| 结果 | 允许主张 | 决策 |
|---|---|---|
| 高 NFE 下无有害差异 | 该范围 arbitrary-mask 基线已足够稳定 | 放弃 TQPC，保留接口/benchmark |
| 差异随 NFE 消失 | solver/controller 发现 | 不得声称条件核不相容 |
| generic invariant PC 与 TQPC 同样修复 | 通用一致性的晶体应用 | 不得声称 quotient-specific 机制 |
| structural joint 更好或相同 | 共同 joint 是更简单方案 | 放弃 TQPC 主线 |
| direct/staged 更近但 data risk 变差 | wrong agreement | 方法失败 |
| 只有有限 witness 改善 | 特定统计正则 | 不得声称 distribution projectivity |
| quotient TQPC 超过 generic PC、joint、MPDC 和 NFE 基线，且 data risk 非劣 | 晶体特定经验训练机制 | 仍不得声称共同联合保证 |
| 再证明 standard-Borel、RCD、characteristic kernel | theory/estimator contribution | 仍需真实病理证明必要性 |
| typed graph 只改善锁定/派生自洽 | 工程/interface 贡献 | 保留模块，停止 TQPC 叙事 |

## 九、预算控制器审查

当前 controller 是较好的决策清单，但不是 operational algorithm。至少还缺：

- \(\tau_{\rm num}\)、MPID、\(p_{\min}\)；
- ESS target、重采样阈值、最小 \(\Delta\beta\)；
- mode-coverage 和去重指标；
- proposal family、切换条件和 invariant rejuvenation kernel；
- mixed discrete–continuous target density 与权重修正；
- 实际 wall-clock/forward-call 成本模型。

第一版只保留固定 NFE sweep、独立重启、硬 wall-clock/forward-call cap，以及 `success / budget-exhausted / numerical-unstable`。SMC、proposal switching 和 low-support 推断后移。

## 十、需要 Fable5 回答的问题

1. 第一版采用哪个 backbone、状态表示和 exact limiting process？
2. 第一版究竟输出有序结构、平均占位 macrostate，还是显式整数微观构型？
3. 是否接受把 MVE 限制为有序晶体以满足整数输出合同？
4. space group、prototype、Wyckoff 和 AK-LDH 分别属于 primitive、derived、observation 还是 latent？
5. vacancy 是物理测度，还是依赖规范 parent-site scaffold 的语义？
6. canonicalization 如何处理 primitive reduction、边界、原点、setting、超胞和手性？
7. 式（26）的 \(o_M\) 分布、样本数、U-statistic 和 gradient/EMA/stop-gradient 方案是什么？
8. witness 是否 characteristic；若不是，是否明确将 TQPC-W 降为 finite-statistic consistency？
9. 数据集、过滤、mask/path 分布、元素/原型 split 和泄漏控制是什么？
10. 可接受的 NFE、GPU 时间与每个有效候选成本是多少？
11. 哪个结果会无条件终止 TQPC，而不是继续叠加模块？
12. budget controller 的目标测度、阈值、proposal 和 rejuvenation kernel 何时冻结？

## 十一、最终决策

```text
GO:
  P0 representation stress test
  + P1 frozen-backbone pathology/NFE diagnostic

CONDITIONAL GO:
  only if harmful non-solver pathology is confirmed,
  implement the minimal ordered-crystal TQPC estimator

NO-GO:
  directly build full TQPC-W + average disorder + AK-LDH + SMC controller
  or claim a shared-joint guarantee / complete arbitrary-mask system
```

当前最准确的项目定位是：**有潜力的晶体特定机制假说与高质量诊断计划，而不是已闭合的论文算法。**
