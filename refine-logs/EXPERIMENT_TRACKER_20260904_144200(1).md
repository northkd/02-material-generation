# P0 Experiment Tracker

| Run ID | Milestone | Purpose | System / Variant | Split | Metrics | Priority | Status | Notes |
|---|---|---|---|---|---|---|---|---|
| P0-D001 | M0 | 建立红灯测试 | missing implementation | fixed | import/test failure | MUST | PASS | 先观察 `ModuleNotFoundError`，再写实现 |
| P0-D002 | M0 | 修复旋转误判 | quotient finite witness | 30° rotation | quotient TV | MUST | PASS | 根因是向量过早舍入；未放宽容差 |
| P0-D003 | M0 | 保证严格 JSON | raw baseline | different cell size | finite distance | MUST | PASS | 把 `Infinity` 改为显式有限长度惩罚 |
| p0-20260904-exploratory | M1–M3 | 固定与随机表示压力测试 | raw / generic / quotient-aware | synthetic | TV、JS、validity、failure upper bound、runtime、RSS | MUST | PASS-EXPLORATORY | candidate=`EXPLORATORY GO`；project gate=`BLOCKED` |
| P0-R001 | M4 | 正式 held-out P0 | 待冻结 | unseen seed/generator | 同正式规格 | MUST | BLOCKED | 先签输出合同、补强 generic baseline、完成独立预注册审查 |
| P0-X001 | external review | 三模型规格审查 | agy requested models | P0 spec | scientific review | MUST | BLOCKED | Gemini/Claude 外发授权范围被审批拒绝；没有替换模型 |
