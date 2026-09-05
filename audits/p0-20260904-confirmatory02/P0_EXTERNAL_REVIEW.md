# P0 最终外部复核记录

**日期：** 2026-09-04  
**最终运行：** `p0-20260904-confirmatory02`  
**最终结论：** `ACCEPT_P0_GO / P1 MAY START`

## 审查设置

同一份只读请求分别发送给：

- `gemini-3.8-flash-high`，解析标签 `Gemini 3.8 Flash (High)`，conversation `48320034-c5be-4edd-99fb-c20035e85570`；
- `gemini-3.1-pro-high`，解析标签 `Gemini 3.1 Pro (High)`，conversation `5c76ff3f-9a8d-4066-a811-96c6b9f5e978`。

两者读取相同的实现、测试、合同、配置、原始结果、报告和进度文件。请求要求逐行核查、复算 hash、检查完整性 A–F、审查周期枚举证明、超胞陪集、三重积、公平基线和 `decide()`，并给出带模型身份的独立 verdict。

用户的持续授权只覆盖这两个 Gemini 模型。科研评审通常还会追加 `claude-opus-4-6-thinking`，但该模型不在授权范围内，因此本次明确记为 **未执行**，没有换模型冒充。

## 第一轮

两位审稿者都给出：

- `Integrity verdict: PASS`；
- `P0 verdict: ACCEPT_P0_GO`；
- `P1 gate: MAY_START`。

Flash 认为枚举边界、bootstrap、超胞、三重积、随机矩阵、裁决与资源记录均通过。Pro 同意总体放行，但给出一个 `WARN`：当三邻居存在相同的 `(species, rounded distance)` 排序键时，signed 模式跳过该三元组，而 unsigned 模式仍保留绝对体积。因此文档中“强基线和 signed witness 只差一个符号”的说法当时并不完全准确。

## 对第一轮意见的处理

这个 WARN 虽然不改变第一轮数值结果，但会削弱强基线比较的公平性，因此按实质问题处理：

1. `p0metrics.py` 改为 unsigned 与 signed 一起跳过无法规范排序的三元组；
2. 新增测试，将 signed 签名的所有体积取绝对值后与 unsigned 签名逐项比较；
3. 测试总数从 25 增至 26，全部通过；
4. 因确认性代码已改变，`confirmatory01` 和 seed `73190427` 不再作为最终证据；
5. 修改后先冻结 seed `49817263`，再只执行一次 `confirmatory02`。

## 第二轮

两位审稿者沿原 conversation 定向检查实际修改、新测试、新配置、新结果和重新计算的 hash。

### Gemini 3.8 Flash (High)

- `Fix verification: PASS`
- `Integrity verdict: PASS`
- `P0 verdict: ACCEPT_P0_GO`
- `P1 gate: MAY_START`

它独立重跑 26 项测试，并确认：筛选条件已放在 unsigned/signed 分支之前；新测试确实锁定“除体积正负号外没有其他信息差异”；config、metric、runner 三个 hash 与最终 JSON 一致；150+150 零失败和资源数字一致。

### Gemini 3.1 Pro (High)

- `Fix verification: PASS`
- `Integrity verdict: PASS`
- `P0 verdict: ACCEPT_P0_GO`
- `P1 gate: MAY_START`

它确认新测试直接比较了去符号后的 signed 签名和 unsigned 签名，seed `49817263` 在配置、规格、JSON 和报告中一致，三项 provenance hash、150+150 结果、耗时和峰值内存都吻合。

两者最终都明确回答：**没有仍会阻止 P0 放行的问题。**

## 允许主张

在冻结的方案 A、固定 fixture、合成生成器和百万周期像预算内：

- 联合分布指标能检出四状态构造中边缘指标漏掉的耦合错误；
- 有限局部诊断对已测合法表示变换保持稳定；
- signed witness 在已测非退化手性镜像上产生方向信号，而匹配的 unsigned 强基线保持反射不变；
- 可以开始 P1 的真实模型实证诊断。

## 不能主张

- 有限签名完整或 characteristic；
- 对任意晶体、任意病态晶胞或任意手性情况成立；
- 150 例的 1.9773% 上界适用于真实材料总体；
- P0 已经验证 P1/P2 的模型效果或算力。

## 追溯位置

- 请求：`.aris/traces/agy-p0-review/2026-09-04_run03/P0_FINAL_REVIEW_REQUEST.md`
- 第二轮请求：`.aris/traces/agy-p0-review/2026-09-04_run03/P0_FINAL_REVIEW_ROUND2.md`
- 调用元数据与最终响应：同目录
- 完整性报告：`audits/p0-20260904-confirmatory02/EXPERIMENT_AUDIT.md`
