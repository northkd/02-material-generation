# 可直接发给 Fable 5.1 的提示词

请接手研究这个 GitHub 仓库：https://github.com/northkd/material-generation ，读取 main 分支。

我的目标是弄清当前研究是否值得继续，以及下一步先做什么。请独立判断，既不替 TQPC 辩护，也不因为某个模型无法下载就直接判整条路线无效。请用人话写，少用黑话，必要术语第一次出现时解释。

先读 README.md 和 docs/TQPC_HANDOFF.md，掌握进展与证据边界。然后分层核对：

1. 最新路线：output/tqpc_route_review_20260905_1928/ROUTE_REVIEW.md。
2. 真实实验状态：results/p0-20260904-confirmatory02/P0_REPRESENTATION_REPORT.md、同目录 metrics.json、audits/p0-20260904-confirmatory02/EXPERIMENT_AUDIT.md；p1_cpu/README.md、p1_cpu/MODEL_CARD.md、p1_cpu/docs/RESEARCH_CONTRACT.md、output/p1_setup/VALIDATION_REPORT.md。
3. 原目标和选题理由：cdc_prompt.md、RESEARCH_REVIEW.md、TQPC_TOP_VENUE_ASSESSMENT.md、idea-stage/IDEA_REPORT.md、idea-stage/NOVELTY_DOSSIER.md。
4. 有疑问时再查相关代码、docs/ 中的规格和 paper/ 中的原文。不必从头阅读所有历史会话。若文档有冲突，请指出具体路径与依据，不要把旧计划当成已完成结果。

需要核对的当前基线是：TQPC = Typed Quotient Projective Consistency。P0 通过了有限晶体表示的合成测试；P1 只跑通独立小模型的 CPU 工程流程，尚未完成成熟模型验证。MCFlow 官方代码和权重不可获取；CrystalFormer multitask 与 Chemeleon composition 是尚待实际加载与成本检查的候选，其最简化学式条件不等同于原设计逐位原子类型条件。目前没有真实强模型的有害路径不相容证据、跨家族普遍性证据或 TQPC 方法收益。请核验这些描述，必要时用证据修正。

我最想知道：

- 为什么当初选 TQPC，现在还有什么理由把它当核心亮点？哪些是合理假说，哪些已经有事实支持？
- 它针对的问题是否普遍存在于材料生成模型？哪些模型才适用，代表模型需要怎样选和怎样测？
- 它是不是实际痛点？怎样区分“两个生成分布不同”与“真的漏掉好材料、违反条件或增加筛选成本”？
- 现在更值得继续验证 TQPC、缩小为诊断/评测，还是转向有直接问题证据的邻近方向？

首轮请交付：简短进展复述；对上述问题的明确判断及证据边界；最关键的缺失证据；可执行路线的比较；你最推荐的下一步最小验证，以及结果通过、失败或无法执行时分别如何决定。不强行凑路线数量，不给无依据的样本数、工期或发表承诺。先完成分析和验证设计。

每项关键判断请注明仓库文件路径、段落或代码行；需要外部查证时引用论文原文、官方仓库或官方页面。区分文献事实、代码能力、实际实验、待验假说和你的建议。不要把 AI 评审意见或小模型流程测试当作成熟模型证据。不要假设自己拥有某种工具或权限；不能访问或执行的内容请明确说明，不能假称读过或实测过。
