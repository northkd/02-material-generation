# TQPC 顶级发表潜力评审

## 评审结论

**TQPC 目前是“好问题 + 高上限、可证伪的机制假说”，不是已经成立的顶会/顶刊 idea。**

当前最可信的评分为：

| 维度 | 当前状态 | 若关键证据全部成立后的上限 |
|---|---:|---:|
| 问题洞察 | 6/10 | 8.5/10 |
| 方法新颖性 | 4–5/10 | 7.5–8/10 |
| 技术闭合度 | 3/10 | 8/10 |
| 实证成熟度 | 1–2/10 | 8/10 |
| 顶级 ML venue 竞争力 | 2–3/10 | 7.5–8/10 |

这里的“上限”是条件判断，不是录用概率。它要求病理、机制必要性、正确性与实用收益同时成立。

## 真正可能有亮点的核心

亮点不是首次提出 path consistency，而是下面这个更窄的主张：

> 对 mixed discrete–continuous、variable-cardinality 的 any-to-any 晶体生成器，同一合法概率查询沿不同字段补全路径得到的终端条件核可能不一致；这种缺陷必须在周期、置换、晶胞/超胞及元素标记等物理商空间上审计，并由 typed、quotient-aware、characteristic、data-anchored 的一致性机制修复。

它可以被压缩为一句有辨识度的论文 hook：

> **Any-to-any is not enough; query composition should commute on the physical quotient space.**

一般条件族相容性与 path consistency 已有直接先例；MaM、MPDC/CDLM 等也已覆盖边缘化或多路径一致性的相邻思想。因此，TQPC 的通用概率原则新颖性很弱。当前检索未发现同时覆盖“typed field semantics + legal cross-mask endpoint projectivity + crystal physical quotient + data-anchored repair”的工作，这支持组合层面的候选新颖性，但不是穷尽式查新的证明。

## 顶级 ML venue 的必要证据

只有同时满足以下条件，TQPC 才能从候选假说升级为有力的 ICML/NeurIPS/ICLR idea：

1. 在至少两个强 backbone、两个数据集、多条路径和多 seed 上，高 NFE/高精度求解后仍存在可复现且有实际危害的 path defect；
2. 证明 raw 或 generic invariant path consistency 会误判或漏判，而 quotient-aware 机制有不可替代的作用；
3. 给出 characteristic quotient discrepancy，或诚实地把主张限制为有限统计一致性；
4. 同预算击败 generic PC、typed+invariant PC、structural joint、MPDC-style consistency、高 NFE 与推断时修复；
5. path gap 下降时，direct/staged 两条路径对数据和物理风险均非劣，不能出现 wrong agreement；
6. 在 held-out masks、组成/原型 split、条件命中、校准、模式覆盖或每个有效候选成本上产生实用改善。

如果只能在一个 checkpoint、一个数据集或低 NFE 下看到差异，或者只降低手工 witness 而不改善数据风险，都不足以支撑顶级方法论文。

## Venue 分层

- **ICML/NeurIPS/ICLR**：上述病理、理论、算法和跨模型证据完整后有现实竞争力。
- **计算材料期刊**：若结果主要局限于晶体，需要进一步给出真实晶体任务收益、强基线、公平成本，以及 MLIP/DFT 松弛或能量保持等材料证据。
- **Nature Machine Intelligence / Nature Computational Science**：通常还需跨模型、跨科学领域影响，或显著改变科学工作流。
- **Nature Materials / Energy & Environmental Science**：TQPC 算法本身通常不够。需要重要的新材料发现、物理机制、DFT/AIMD，往往还需要实验或明确的能源性能闭环。当前项目范围不支持这一层主张。

## 决策

继续投入仅批准 P0/P1：先完成商空间表示压力测试，再对冻结强基线做 NFE/pathology sweep。若高 NFE 下无有害差异，停止 TQPC 主算法路线；若 generic PC、structural joint 或更准确求解已能同样解决，也停止 quotient-specific 主张。只有 P1 阳性后，才值得实现最小 TQPC estimator。

## 评审独立性与证据状态

- 用户明确授权未公开项目材料外发后，已完成 `gemini-3.7-flash-high` 与 `claude-opus-4-6-thinking` 两份互不共享结果的外部评审，并完成一份无历史上下文的 `gpt-5.6-sol` ultra subagent 评审。
- Gemini 的标签为 `TOP-VENUE-CALIBER IF THE PREREGISTERED PATHOLOGY IS CONFIRMED`；Claude 与 fresh subagent 均为 `PROMISING BUT UNPROVEN`。标签措辞不同，但三者都否定“当前已经是顶刊级成品”，并把上限建立在 P0/P1/P2 证据链上。
- 三份当前评分的中位数约为：创新性 5/10、重要性 5/10、技术深度 6/10、证据成熟度 1/10、顶级 ML venue 潜力 3/10；完整证据链成立后的共同上限约为 7–8/10。
- 原始回复保存在 `.aris/traces/research-review/2026-09-02_run02/`。
- 2026-09-02 的关键词查新覆盖了通用条件相容性、跨 mask 路径、晶体表示不变性、typed/derived fields 与 quotient-aware discrepancy。自动标识核验因暂时性网络失败为 `VERIFY_PENDING`；关键论文已通过本地全文和公开的一手页面交叉核对。

## 主要依据

- `RESEARCH_REVIEW.md`：当前创新性 5/10、实证与顶会准备度 2/10；最终裁决 `CONDITIONAL GO`。
- `review.md`：一般 direct/staged consistency 已非新原则；唯一候选机制收缩为晶体商空间上的 typed conditional-kernel projectivity。
- AISTATS 2025：条件分布族的共同 joint 与 path consistency。
- MCFlow 2026：晶体 atom type/structure 双时间轴及多条推断轨迹。
- MPDC/CDLM 2026：通过随机 bridge 实现多路径期望一致性。
