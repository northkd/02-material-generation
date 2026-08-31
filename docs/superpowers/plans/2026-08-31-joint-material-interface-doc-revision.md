# 任意字段补全式材料生成文档修订计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 让中英文研究 Prompt、研究思路报告和新颖性档案统一采用“用户提供任意已知字段、模型联合生成未知组成与结构”的接口语义。

**Architecture:** 文档统一围绕逐次请求的 `required_elements`、`allowed_elements`、`forbidden_elements` 和字段掩码组织。组成、占位、对称性、晶格、坐标及无序状态均可作为已知条件或待生成变量；每个候选保持明确整数计数，候选集合形成模型分布。合成结果预测保持为未来独立扩展。

**Tech Stack:** Markdown、LaTeX 数学表达、`rg`/`diff` 一致性检查。

## Global Constraints

- 项目总体范围仍为至少含 Li、Na、K 中一种元素的无机材料。
- `{Na, O, F}` 只允许作为一次请求的示例，不能成为项目级固定条件。
- 组成/占位区间是可选约束，不是默认输入。
- 模型输出的候选组成分布不等同于实验固溶范围、相图或合成概率。
- 离子电导率标签和通用势函数不作为首版算法前提。
- 中文和英文 Prompt 分别保存在独立文件中，科学语义逐项对应。

---

### Task 1: 修订中文研究 Prompt

**Files:**
- Modify: `cdc_prompt.md`

**Interfaces:**
- Consumes: `docs/superpowers/specs/2026-08-31-joint-material-completion-design.md`
- Produces: 中文版任意字段补全式研究任务定义。

- [ ] **Step 1: 修订标题和任务陈述**

把“生成无序材料”改成“生成有序—无序连续体中的材料候选”；明确无序是按条件需要选择的表示，而不是所有输出的硬约束。

- [ ] **Step 2: 增加变量角色定义**

加入 `required_elements`、`allowed_elements`、`forbidden_elements`、已知字段掩码和未知字段联合生成语义；明确必含元素集合按每次请求变化。

- [ ] **Step 3: 修订组成和占位语义**

明确组成、占位、化学式可以被用户锁定，也可以完全缺失并由模型生成；每个具体样本必须具有整数计数，样本集合形成候选分布。

- [ ] **Step 4: 调整最终输出要求**

要求输出有序 CIF/POSCAR 或无序显式超胞系综、平均统计摘要、条件满足报告和 OOD/失败提示；禁止把候选分布称为固溶范围。

### Task 2: 同步英文研究 Prompt

**Files:**
- Modify: `cdc_prompt_en.md`

**Interfaces:**
- Consumes: Task 1 的中文章节语义和已批准设计文档。
- Produces: 与中文版本逐项对应、独立成文的英文 Prompt。

- [ ] **Step 1: 对齐标题、范围和任意字段补全接口**

使用 `required/allowed/forbidden elements`、`observed-field mask` 和 `missing-field generation` 等明确术语。

- [ ] **Step 2: 对齐组成、占位和输出表示**

保留 integer-count candidates、ordered structure、average disordered structure 和 explicit configuration ensemble 的语义区别。

- [ ] **Step 3: 对齐非目标和科研诚信边界**

明确不预测 synthesis outcome、solid-solution range、conductivity 或 thermodynamic stability。

### Task 3: 重写研究报告和新颖性主张

**Files:**
- Create: `idea-stage/IDEA_REPORT_<timestamp>.md`
- Modify latest copy: `idea-stage/IDEA_REPORT.md`
- Create: `idea-stage/NOVELTY_DOSSIER_<timestamp>.md`
- Modify latest copy: `idea-stage/NOVELTY_DOSSIER.md`

**Interfaces:**
- Consumes: 已批准设计和 Tasks 1–2 的最终接口。
- Produces: 新的主方法定位、MVE、文献差异和暂定新颖性边界。

- [ ] **Step 1: 更换主算法定位**

从 `Range-conditioned` 改为 masked joint completion：用户条件中的元素集合和结构字段可任意缺失，模型联合生成额外元素、整数化学计量、结构和无序状态。

- [ ] **Step 2: 保留但降级区间和精确计数机制**

区间变为可选条件；精确计数保留为每个候选的硬约束和显式无序构型生成机制。

- [ ] **Step 3: 更新最小实验**

MVE 同时包含“已知组成→结构”和“只给必含元素/局域条件→组成+结构”两种掩码任务，并比较联合补全与先组成后结构的差异。

- [ ] **Step 4: 更新新颖性风险**

把核心主张改成任意字段联合补全、逐次元素集合硬约束、结构条件反向影响组成，以及按需有序—无序细化；保留 MatterGen、DMFlow、DynaCrys、Dis-GEN、ApolloX 等最近先例。

### Task 4: 一致性验证

**Files:**
- Verify: `cdc_prompt.md`
- Verify: `cdc_prompt_en.md`
- Verify: `idea-stage/IDEA_REPORT.md`
- Verify: `idea-stage/NOVELTY_DOSSIER.md`

**Interfaces:**
- Consumes: Tasks 1–3 的文档。
- Produces: 可复核的关键词、版本和双语结构检查结果。

- [ ] **Step 1: 搜索过期主张**

运行 `rg`，确认文档不再把 composition/occupancy range、Na/O/F 或 disorder-only 写成全局固定入口。

- [ ] **Step 2: 检查必要语义**

确认四份文档均表达 arbitrary observed subset、missing-field generation、per-request element constraints、integer-count candidate 和 synthesis-boundary。

- [ ] **Step 3: 检查版本文件**

用 `cmp` 和 `sha256sum` 确认报告及档案的时间戳版本与 latest 副本完全一致。

- [ ] **Step 4: 检查双语章节结构**

比较中英文 Prompt 的一级/二级标题数量和关键术语映射；任何不一致都在交付前修正。
