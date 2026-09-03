# TQPC 核心补充文献清单

更新日期：2026-09-01

## 获取与核验方法

- 使用 `agy --model gemini-3.7-flash-high --effort high` 解析公开题名、标识符和官方开放原文入口；没有发送未公开方案全文。
- arXiv 条目经 `verify_papers.py --no-cache` 复核标识符；PMLR 条目直接从官方 PMLR 资源仓库获取。
- 每个已下载文件均通过 PDF 文件类型、文件大小（均大于 10 KB）、可解析页数及首页题名匹配检查。
- 这里的“已核验”仅表示论文身份与本地文件匹配，不等于论文中每个技术主张都已完成全文 claim audit。

## 已下载

| 本地原文 | 公开版本 | 页数 | 对当前判断的作用 |
|---|---|---:|---|
| [On the Consistent Recovery of Joint Distributions from Conditionals](23_2025_Conditional_Compatibility/majid25a_origin.pdf) | [AISTATS 2025 / PMLR](https://proceedings.mlr.press/v258/majid25a.html) | 34 | generic conditional/path consistency 的直接理论边界 |
| [Generative Marginalization Models](24_2024_MaM/liu24az_origin.pdf) | [ICML 2024 / PMLR](https://proceedings.mlr.press/v235/liu24az.html) | 35 | marginalization self-consistency 先例 |
| [OneFlowSBI](25_2026_OneFlowSBI/2601.22951.pdf) | [arXiv:2601.22951](https://arxiv.org/abs/2601.22951) | 20 | 单 joint flow、多 mask 查询的强零假设 |
| [Multimodal Crystal Flow (MCFlow)](26_2026_MCFlow/2602.20210.pdf) | [arXiv:2602.20210](https://arxiv.org/abs/2602.20210) | 27 | 最直接的晶体 any-to-any 双模态强基线 |
| [Joint Flow Matching for Generator-Consistent Classification](27_2026_JFM/2607.23946.pdf) | [arXiv:2607.23946](https://arxiv.org/abs/2607.23946) | 16 | 由同一可逆 joint 保证双向条件一致的结构性替代 |
| [Consistent Diffusion Language Models](28_2026_CDLM_MPDC/2605.00161.pdf) | [arXiv:2605.00161](https://arxiv.org/abs/2605.00161) | 24 | Multi-Path Discrete Consistency 训练先例 |
| [Pointwise Distance Distributions](29_2026_PDD/2108.04798.pdf) | [arXiv:2108.04798](https://arxiv.org/abs/2108.04798) | 38 | 周期点集商空间不变量与距离的基线 |
| [Revisiting Classifier Two-Sample Tests](30_2017_C2ST/1610.06545.pdf) | [arXiv:1610.06545](https://arxiv.org/abs/1610.06545) | 15 | P1 分布差异诊断的统计学基础 |
| [Fine-tuning-Free Diffusion Model with Adaptive Constraint Guidance](32_2026_Adaptive_Constraint_Guidance/2604.13354.pdf) | [arXiv:2604.13354](https://arxiv.org/abs/2604.13354) | 56 | 更简单、免微调的晶体结构约束基线 |
| [LeMat-GenBench](33_2025_LeMat-GenBench/2512.04562.pdf) | [arXiv:2512.04562](https://arxiv.org/abs/2512.04562) | 46 | 检查“阴性结果转 benchmark”是否仍有明确空位 |
| [Symmetry-aware Conditional Generation of Crystal Structures](34_2026_Symmetry_Aware_Conditional_Crystal_Diffusion/2601.08115.pdf) | [arXiv:2601.08115](https://arxiv.org/abs/2601.08115) | 11 | 现有条件生成器可能丢失空间群条件的实证邻例 |
| [SCIGEN](35_2025_SCIGEN/2407.04557.pdf) | [arXiv:2407.04557](https://arxiv.org/abs/2407.04557) | 512 | 每步注入结构约束且声称保持基模型条件分布的强先例；arXiv 包含大体量附录 |

## 按用户要求暂不下载

- *Train Separately, Compose at Sampling: Multi-Property Crystal Generation with Orthogonal Flow Guidance*：
  [OpenReview 官方页面](https://openreview.net/forum?id=PjkeOpfo8c)。元数据已由 agy 核对，但本地没有 PDF，且不用于当前“已完成原文核验”的结论。
