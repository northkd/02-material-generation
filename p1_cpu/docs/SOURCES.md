# 来源与核验记录

核验日期：2026-09-05。外部模型的候选建议不是证据；下列判断来自论文、作者页面或官方源码。

| 材料 | 一手来源与结论 |
|---|---|
| MCFlow | [论文](https://arxiv.org/abs/2602.20210)、[正文 v3](https://arxiv.org/html/2602.20210v3)、[作者论文页](https://sungsoo-ahn.github.io/publications/)、[第一作者 GitHub](https://github.com/kiyoung98)。论文描述单检查点的多模态能力，但本次未在上述入口找到可用官方代码和权重；未宣称全网不存在。 |
| MatterGen | [官方生成器源码](https://raw.githubusercontent.com/microsoft/mattergen/main/mattergen/generator.py)。`target_compositions` 分支检查模型是否按 CSP 训练；常规生成检查点不能直接当成同权重的原生 CSP 条件路径。Gemini 的相反建议未采纳。 |
| Zatom-1 | [官方仓库](https://github.com/Zatom-AI/zatom)，检查 commit `0d4676571d9958e1bc072fe57144451474d2e3ac` 的 `zatom/models/architectures/tft.py`。训练路径把同一时间广播给各模态，现有 `_step` 同时推进各模态；本次未在原生接口中落实需要的独立条件边，因此没有用人为冻结来替代。未下载其权重。 |
| MP-20 | [DiffCSP](https://github.com/jiaor17/DiffCSP)，commit `7121d159826efa2ba9500bf299250d96da37f146`，`data/mp_20/{train,val,test}.csv`。README 说明数据来自 CDVAE。下载 URL 与各文件 SHA-256 在 `output/data/mp20_raw/source.json`。仓库许可证原文保存在 `DIFFCSP_LICENSE.txt`；这是来源仓库的许可证记录，不扩大解释为所有上游数据库材料的授权。 |
| PyTorch CPU | [官方历史版本安装页](https://pytorch.org/get-started/previous-versions/)，选择 2.5.1 的 CPU wheel；安装清单固定为 `2.5.1+cpu`。 |
| 可迁移 Python | [Astral 官方 20260825 release](https://github.com/astral-sh/python-build-standalone/releases/tag/20260825)、[运行要求](https://github.com/astral-sh/python-build-standalone/blob/main/docs/running.rst)。文件为 CPython 3.10.21、基础 x86_64 GNU Linux、install-only stripped 版；官方 SHA-256：`82e4954bee9ad856c3df06bd45048c7e615a209bb181977df53f5052cfdf021d`。 |
| PBS 目标环境 | 用户本次提供的 RHEL 8.6、PBS 23.06.06、192 物理核与 6 NUMA 节点信息。未连接或提交作业到 HPC，不声称已在目标机器运行。 |

## 本地代码复用

`tqpc_p1/p0metrics.py` 是本项目 `experiments/p0_representation/p0metrics.py` 的原样副本，SHA-256 为 `f3c9208acfabb36d40decc7b02796b84ab5507c546a21a63d8279d13305c5f89`。原有 P0 文件未修改。本包额外测试平滑特征对原点、位点顺序、正旋转、强换基与一般超胞的稳定性，不把少数回归例子扩大成完备性定理。

## Gemini 的用途与裁决

沿用用户 2026-09-04 对本项目的持续授权，通过 agy 调用了 `gemini-3.8-flash-high` 与 `gemini-3.1-pro-high`，分别处理候选来源发现和中文运行说明。最少材料包含研究范围、公开来源、接口与测试摘要；不含凭据或个人敏感信息。

请求、回复、模型名和时间保存在 `output/p1_setup/discovery/` 与 `documentation/`。Pro 的说明书另从其本地生成文件读回保存。草稿中“官方一定未开源”“C2ST 接近 50% 就说明样本逼真”“6 个并行 PBS 作业”等表述已纠正。两个模型的输出都不是正式科研评审，也不是本包的独立实验完整性审计。
