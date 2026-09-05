# TQPC 项目 CPU HPC 运行说明

这是一份面向 HPC（高性能计算集群）用户的运行说明。我们的目标是在**无外网**的 CPU 计算节点上，完成从数据预处理、模型训练到生成采样的完整流程。

请将本地的 `p1_cpu/` 和 `output/` 文件夹上传到 HPC 并在 `p1_cpu/` 目录下执行所有命令。

## 核心结论

1. **当前状态**：仅提供代码、无网环境包和小测试权重。本次提交用于在 HPC 上进行实测（Pilot）。
2. **模型能力**：目前实现的是一个**独立的共享小模型**，并非官方 MCFlow（官方未开源可用版本）。该模型支持常规联合生成，也支持精确给定原子类型（不再做丢弃或筛选）来生成坐标。
3. **数据预处理**：使用 MP-20 的子集，仅保留含 Li/Na/K 的小原胞（<=20个原子），数据来源明确，未混合，且未做物理近似外的修改。
4. **权重警告**：随附的测试权重仅来自本机12步的极小规模测试，**绝对不能**用于科研结论。需在 HPC 上重新训练。

---

## 第一步：环境安装与自检

计算节点没有外网，所有依赖（Python、PyTorch CPU版、Pymatgen 等）已打包。切勿直接复制已有的 `.venv`，需利用离线包在 HPC 上重新安装。

**1. 离线安装环境**
利用 `output/` 目录中的离线包，在当前目录新建 `.venv` 并完成安装：
```bash
bash scripts/bootstrap_offline.sh ../output
```

**2. 环境自检**
检查环境是否安装成功：
```bash
.venv/bin/python run.py doctor --threads 2
```

---

## 第二步：提交作业执行命令

集群使用 PBS 调度系统。提交作业时，队列名（`--queue`）请根据您的实际权限替换（可用如 `htc-21c` 或 `compute`）。若需要限制内存配额，请在脚本命令后追加相关 PBS 参数（如 `--mem`），当前脚本不会擅自指定。您也可以加上 `--dry-run` 仅打印命令而不实际提交。

**1. 快速冒烟测试 (Smoke Test)**
用最短时间验证软硬件是否在 HPC 上正常运转（将占用整台机器 192 核）。
```bash
bash scripts/submit_pbs.sh --mode smoke --queue htc-21c --threads 32 --cores 192 --walltime 00:20:00
```

**2. 准备正式数据**
对保留的数据集进行预处理。
```bash
bash scripts/submit_pbs.sh --mode prepare --queue htc-21c --walltime 02:00:00
```
> **提示**：处理好的数据目录名为 `../output/data/pbs-<作业ID>-prepare`（具体见作业日志）。若您已在交互式节点上，也可直接运行：
> `.venv/bin/python run.py prepare --name mp20-alkali-v1`

**3. 短期试运行训练 (Probe)**
使用上述生成的数据（下文假设为 `mp20-alkali-v1`），进行 100 步的短期训练以探查耗时。
```bash
bash scripts/submit_pbs.sh --mode train --data ../output/data/mp20-alkali-v1 --config configs/cpu_probe.json --queue htc-21c --threads 32 --walltime 01:00:00
```

**4. 短期试运行采样**
利用刚训练出的权重（请将下方 `.pt` 路径替换为您实际生成的权重文件），进行生成采样。
```bash
bash scripts/submit_pbs.sh --mode sample --data ../output/data/mp20-alkali-v1 --checkpoint ../output/runs/实际训练run目录/checkpoint-step-00000100.pt --config configs/cpu_probe.json --queue htc-21c --threads 32 --walltime 01:00:00
```

**5. 长期并行实测 (Pilot)**
当上述测试通过，并确认资源消耗正常后，即可提交一个 10000 步（多随机种子并行）的实测作业。
```bash
bash scripts/submit_pbs.sh --mode seeds --workers 6 --threads 32 --cores 192 --data ../output/data/mp20-alkali-v1 --config configs/cpu_pilot.json --queue htc-21c --walltime 24:00:00
```
> **注意**：这只是候选预算，24小时不一定足够，具体需根据探查（Probe）的实际耗时来做调整。

---

## 第三步：结果查看与指标说明

运行记录旧文件绝对不会被覆盖。每次运行都会在 `../output/runs/` 下生成一个独立的 `<run_id>` 文件夹。
*   **报错日志**：PBS 调度日志位于 `output/pbs/`。具体的程序执行日志请查看 `<run_id>/run.log`。
*   **模型产物**：模型权重、运行配置（`manifest.json`, `model.json`）保存在对应的 `<run_id>/` 下。
*   **评测结果**：采样和评测结果保存在 `<run_id>/nfe-*/metrics.json` 与 `summary.json` 中。

**如何看懂评测指标？**
- **MMD (最大均值差异)**：衡量生成数据与真实数据在特征上的分布差异。值越小，说明两者分布越接近。
- **C2ST (分类器双样本检验)**：系统会训练一个分类器（通过交叉验证）试图区分“真实样本”和“生成样本”。如果准确率越接近 0.5（即猜不出来），说明生成样本越逼真。
- **几何检查**：基本的键长、体积等几何规则是否通过。（*警告：几何规则通过不代表能量稳定*）。
- **命中率**：生成含 Li/Na/K 的合法晶体的成功率。
- **NFE**：网络模型评估次数，代表生成的采样步数。（*警告：采样步数多不代表结果已物理收敛*）。
