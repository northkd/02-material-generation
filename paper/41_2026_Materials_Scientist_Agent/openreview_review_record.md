# The Materials Scientist Agent — OpenReview 评审记录存档

来源：OpenReview 论坛 Vjmz8sCDFf（ICLR 2027 投稿，Submission50096），用户 2026-12-09 从论坛页面复制。
覆盖范围：3 份正式评审 + 全部作者答复 + LARu 追评。**不含 meta-review 和最终决定**（记录截至 2026-11-19）。
所有条目均标记为 Everyone 可见。

---

## Official Review by Reviewer 5vdj（2026-10-22，2026-11-06 修改）

Rating: 3 (Weak acceptance) / Confidence: 3

Summary：LLM agent 做晶体发现；Qwen3.5-4B 先用 Gemini 3.1 Pro 轨迹做 SFT，再 RL（多组分奖励）；在 composition-conditioned、unconditional、property-conditioned 任务上评估，外加无铅钙钛矿应用；用留出 MLIP 和 DFT 验证部分发现。

Strengths：写作清晰、实验设置和奖励设计描述完整；多次 episode + bootstrap 标准误；工具使用和搜索行为分析有助于解释 RL 的作用；双留出 MLIP + DFT 提供了改进并非源于利用 reward 模型的证据。

Weaknesses：
1. 图 5 显示同评估预算下 SFT best-of-k 与 RL 打平甚至更好——不清楚 RL 提升的是候选质量，还是学会了使用更多评估和更好的提交决策。
2. Unconditional 任务 SUN 仅 3.0%（低唯一性）；奖励里显式含多样性和重复惩罚，说明这些机制在无约束探索下不够。

Questions：是否考虑 RL-only 基线（无 SFT）？同预算下能否区分候选质量与工具使用/提交行为？§3 标准 GRPO 与 §4.4 mean-centered advantage 哪个用于训练？token 丢弃阈值如何定义？是否考虑消融多样性相关奖励项（组内多样性 bonus、历史重复惩罚）？

---

## Author Response（2026-11-17，答 5vdj）

- **RL-only 基线**：拒绝——SFT 后 RL 是小模型常规做法，base 模型结果过低，直接 RL 会 cold-start。
- **固定预算对比**（rebuttal 新实验，重训于 Gemini 4 Argon 的模型）：OOD 任务上把 RL 的稳定性评估次数 cap 在 3/4/6，SFT 重复采样到相同评估数。每 prompt 的 distinct stable-and-novel（E_hull < 0.1，双留出 MLIP）：

  | RL cap | 评估次数/prompt | SFT | RL |
  |---|---|---|---|
  | 3 | 19 | 2.19 | 2.55 |
  | 4 | 26 | 2.75 | 2.89 |
  | 6 | 38 | 3.64 | 3.62 |

  cap=3 时 RL +0.37±0.17，cap=4/6 在噪声内。候选质量（13.9% 评估候选稳定且新）和提交准确率（约 72%）两者相同。作者承认："The gain comes from a larger search that the agent has learned to direct." 不设 cap 时 RL 每 discovery 少花约 12% token（259k vs 293k）。
- **GRPO 澄清**：用 mean-centered advantage，无标准差归一化（Dr. GRPO, arXiv 2503.20783）；loss 用 prime-rl 默认（DPPO, arXiv 2602.04879）：概率沿优势方向变化超过 0.2 的 token 直接丢弃，外加小 KL 惩罚。
- **奖励消融**（800 episodes/任务，双留出共识，一次去掉全部多样性项、共享 credit、历史、重复提示，保留已知组成惩罚）：

  | 任务 | 指标 (%) | Plain RL | Ours |
  |---|---|---|---|
  | In-domain | Submission | 78.8 | 94.1 |
  | | S.U.N. (E_hull ≤ 0) | 4.1 | 4.4 |
  | | S.U.N. (< 0.1) | 22.9 | 25.9 |
  | Out-of-domain | Submission | 78.5 | 95.6 |
  | | S.U.N. (≤ 0) | 7.4 | 7.1 |
  | | S.U.N. (< 0.1) | 19.4 | 25.0 |
  | Unconditional | Submission | 78.3 | 94.8 |
  | | S.U.N. (≤ 0) | 8.0 | 20.0 |
  | | S.U.N. (< 0.1) | 11.1 | 52.5 |

  结论：组成自由时奖励项最重要——没有它 agent 反复提交同一稳定结构。此处 800 样本的比率与正文 Table 1（10,000 样本）不可比，10k 口径的对比"正在跑、会加进论文"。
- 版面修改照做（§6.1/6.2 改题、图更新）。

## Reviewer 5vdj 后续：无追评（截至 11-19 记录）。

---

## Official Review by Reviewer LARu（2026-10-22，2026-11-06 修改）

Rating: 2 (Weak rejection) / Confidence: 4（"substantial direct research experience on this topic"）

Strengths：问题重要；方法延续 prior works 把 LLM 与工具结合；奖励设计考虑全面（validity、stability、novelty、diversity、目标性质）；teacher→student 范式有趣；任务覆盖广。

Weaknesses：
1. **相关工作与基线缺失**：要求更严格讨论 LLEMA、MatExpert、MatLLMSearch、SparksMatter——这些方法直接挑战本文动机（进化框架给搜索提供信号）。应说明 RL 相对"进化记忆 + 选择"多提供了什么。
2. **多目标**：LLEMA/SparksMatter 强调实际发现是多目标的，本文只有单性质（带隙）条件任务。
3. **可复现性**：Gemini 数据策展缺细节；无公开代码和数据。

Questions：对噪声工具输出/MLIP 更换的鲁棒性？给 LLM 基线同样的工具会怎样（工具调用效率 vs 工具可得性）？检索有多重要（tool-removal ablation）？观察到 reward hacking 了吗？Gemini 轨迹如何筛选、科学 agent 数据集应如何构建？

## Author Response（2026-11-17，答 LARu）

- **相关工作**：已加入。但"它们没有一个训练 LLM 来执行搜索"：MatLLMSearch（现成 LLM + 进化环 + MLIP 反馈，无微调）、LLEMA（现成 LLM + 进化环 + 代理性质模型 + 记忆进 prompt）、MatExpert（微调 LLM 做 retrieve–modify–generate，单遍、无评估反馈、无 RL）、SparksMatter（GPT-4 系 agent 编排预训练工具，无训练，RL 列为 future work）。对照："we use RL to teach a 4B model the search itself … so that the strategy lives in the model's weights rather than in prompts or an external loop."
- **多目标**：当前任务 = 单性质 + 稳定性 + 新颖性 + 组成约束；钙钛矿任务五条件同时满足最接近多目标；多竞争目标评估是 future work。
- **可复现性**：SFT 数据 = 同环境同工具跑 Gemini 3.1 Pro 2000 条训练 prompt，只保留以显式提交结尾、过有效性/新颖性过滤、成功算出稳定性的正轨迹，约 1100 条；管线在补充材料，去匿名后开源代码/数据/模型/结构。
- **MLIP/工具鲁棒性**：主结果本来就由两个训练中不可见的 MLIP（Orb-v3、eSEN）共识判定；reward MLIP（EquFlashV2）判稳的提交被双留出都拒绝的约 3%（in-domain）/ 2%（OOD），且不随 SFT→RL 增长；DFT 确认 24 个双留出判稳结构中的 23 个。
- **LLM 基线带工具**：Gemini 3.1 Pro 和 GLM-5.3 Flash 在同环境同工具同预算同 prompt 下运行；base→SFT→RL 的 in-domain SUN(<0.1) 1.6%→11.4%→20.5%（Table 6），差异来自"怎么用工具"而非"有没有工具"。
- **检索**：检索回已知材料不虚增结果（过新颖性检查不算 S.U.N.）；base/SFT/RL 都有同样的检索工具，差异仍在。
- **Reward hacking**：开发期见过几例并已改奖励（偏离指定组成零奖励、重复提交惩罚、非物理弛豫能量检查）；最终模型 reward-MLIP 判稳但双留出拒绝的比例约 3%/2%，不随 RL 增长。

## LARu Follow-up（2026-11-19）

部分问题已解决，但保留意见：加入相关工作≠直接实验对比；检索消融没有回应；多目标仅 future work；MLIP 噪声鲁棒性仍无实证。**维持 2 分**，需与其他评审讨论后定。

## Author Response 二答（2026-11-19）

- **与 LLEMA 等的对比**：发表结果用不同任务/协议/预算，直接对比需要超出"用其代码"的适配；且贡献互补："These methods search with an outer loop around a fixed model, while we train the model itself to search."
- **检索依赖**：OOD（WBM）800 episodes 统计——检索未命中同元素已知材料的 episodes 占 81%，其 SUN(<0.1) 18.6±2.1%；命中的 19% 为 26.5±4.8%；全体 20.1±2.0%。无检索命中也高于带全量检索的 GLM-5.3 Flash（10.2±1.2%）。
- 多目标需重抽 SFT 数据重训，预期流程相同。

---

## Official Review by Reviewer a9qr（2026-10-16，2026-11-19 修改）

Rating: 2 → 3（答复后升分）/ Confidence: 2

Strengths：把晶体生成形式化为序贯决策；工具接口覆盖关键操作；Wyckoff 表示适合语言模型处理对称性；训 4B 模型跑这个流程有实用价值。Table 4：SUN(<0.1) ID 11.4%→20.5%、OOD 11.5%→20.1%。

Weaknesses：
1. RL 把每 episode 稳定性评估从 2.8 提到 6.8；图 5 同预算下 SFT 重复采样+过滤可追平 RL 的 metastable SUN（在 E_hull≤0 更严阈值下 SFT 更好）。"nearly twofold"不能直接解读为搜索效率提升。集成进单 episode 有工程价值，但没报端到端延迟、token 数、每 unique discovery 成本，也缺固定预算下与简单搜索控制器的对比。图 6 停止行为分析只是相关性证据。
2. 组内 credit sharing、结构唯一性奖励、历史重复惩罚、已知稳定组成惩罚都没单独测必要性。Unconditional 任务 3,237 个稳定样本只对应 318 个不同结构，SUN 3.0%，低于 PLaID++ 的 7.7%。另外用 "formula + space group" 做判重标识会把同组成同空间群的不同多形体误判为重复；组内多样性、episode 间多样性、真实结构多样性应区分。

## Author Response（2026-11-17，答 a9qr）

- **预算 vs 更好搜索**：同 5vdj 答复的固定预算表（cap 3/4/6）；候选质量与提交准确率与 SFT 相同；"The gain comes from a larger search that the agent has learned to direct: it keeps evaluating while its candidates are unstable and submits once it holds a stable one."
- **奖励消融**（8×A100 上一次 RL 跑 4–5 天，故一次去掉全部多样性相关项而非逐项；保留已知组成惩罚；800 episodes，双留出共识，distinct S.U.N. 计数）：

  | 任务 | 阈值 | Plain RL | Ours |
  |---|---|---|---|
  | In-domain | ≤ 0 | 33 (4.1%) | 35 (4.4%) |
  | | < 0.1 | 183 (22.9%) | 207 (25.9%) |
  | Out-of-domain | ≤ 0 | 59 (7.4%) | 57 (7.1%) |
  | | < 0.1 | 155 (19.4%) | 200 (25.0%) |
  | Unconditional | ≤ 0 | 64 (8.0%) | 160 (20.0%) |
  | | < 0.1 | 89 (11.1%) | 420 (52.5%) |

  组成固定时只多找一点，unconditional 下是 2.5–4.7 倍（plain agent 反复提交同一结构）。10k 口径对比在跑。
- **多形体误判**：报告的 uniqueness/novelty 用 StructureMatcher 全结构比较；formula+spacegroup 只在训练中用于惩罚重复。复检：训练中组内被 flag 的对 38%、对历史提交 flag 的对最多 21% 其实是不同结构（主要在固定组成 prompt 上；unconditional 仅 1.2%）；StructureMatcher 更准但训练环内太慢。正文 10k unconditional 样本里，同 formula+spacegroup 的稳定结构 150 组（eSEN）/120 组（Orb-v3）全部确为同一结构——低唯一性反映真实重复，不是多形体被合并。
- 澄清：附录 A.1 每个奖励项的值/范围/权重；附录 C DFT 验证及范围；§6.3 带隙协议跟随 PLaID++。

a9qr 最终答复（2026-11-19）："The responses addressed my main concerns and I have raised the scores accordingly."（2→3）

---

## 对本研究的要点（写入 01 §1.4.1 的依据）

1. 评估为**终点式**：DFT 一次性验 24 个结构，无逐轮代理-DFT 监测 → H-E 不降级。
2. 两位评审（5vdj、a9qr）独立指出 RL 增益主要是**预算调度**而非候选质量，作者以固定预算实验证实 cap=4/6 时无显著差异 → 印证第 3 层（预算分配）与第 3′ 层（同信息非 LLM 搜索）对照的必要性。
3. 作者自己把贡献定位为"strategy lives in the model's weights" → 与本研究的可读程序策略构成互补两极。
4. 评审暴露的同款弱点（无直接方法学对比实验、无检索消融、无 MLIP 噪声鲁棒性实证、奖励项未逐项消融、10k 口径对比未完成即投稿）是本研究写作时要避免的清单。
