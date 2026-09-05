# 材料条件生成与 TQPC 研究

这个仓库记录 Li/Na/K 材料多条件生成的文献调研、研究假说、实验规格、代码和阶段结果。TQPC（Typed Quotient Projective Consistency）目前是待验证的候选方向；尚未证明成熟材料生成模型存在它所针对的有害问题，也没有 TQPC 方法优于基线的结果。

首次接手请先读 [当前进展与困惑](docs/TQPC_HANDOFF.md)。准备让 Fable 5.1 接手时，可以直接使用 [研究接手提示词](docs/FABLE_5_1_PROMPT.md)。两份文档整理于 2026-09-05。

| 当前阶段 | 已有证据 | 还不能说明什么 |
|---|---|---|
| P0：晶体表示测试 | 最终确认运行通过，26 项测试通过，150 个等价与 150 个镜像合成测试零失败 | 不证明表示完备，也不证明真实生成模型有害 |
| P1：CPU 工程准备 | 独立小模型流程跑通，14 项测试通过 | 不是 MCFlow 官方复现，正式模型假说未验证 |
| TQPC 方法与材料收益 | 尚无正式结果 | 不能主张问题普遍存在、修复有效或能改善材料发现 |

关键入口：

- [原始研究目标](cdc_prompt.md)
- [最新路线复核：MCFlow 不可获取后的候选与边界](output/tqpc_route_review_20260905_1928/ROUTE_REVIEW.md)
- [P0 最终结果](results/p0-20260904-confirmatory02/P0_REPRESENTATION_REPORT.md)与[完整性审计](audits/p0-20260904-confirmatory02/EXPERIMENT_AUDIT.md)
- [P1 CPU 工程说明](p1_cpu/README.md)与[工程验证记录](output/p1_setup/VALIDATION_REPORT.md)
- [为什么选择这个方向](RESEARCH_REVIEW.md)及[早期调研](idea-stage/IDEA_REPORT.md)
- [本地文献](paper/README.md)与[核心文献索引](paper/TQPC_CORE_LITERATURE_MANIFEST.md)

历史草稿、早期失败运行和会话导出保留用于追溯。它们不自动代表当前状态；应结合上述具体结果、原始指标和后续修订判断。文献目录名称与年份不是权威元数据，转换文本也可能有 OCR 错误。

359 MB 的离线环境包 `output/p1_cpu_hpc_bundle.tar.gz` 保留在原工作区，不进入 Git；仓库保留其[校验文件](output/p1_cpu_hpc_bundle.tar.gz.sha256)、[构建脚本](p1_cpu/scripts/build_bundle.py)与[交付验证记录](output/p1_setup/DELIVERY_VERIFICATION.json)。本机代理设置、原始调用缓存和挂载删除标记也不属于本次同步内容。
