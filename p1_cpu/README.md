# TQPC P1：CPU HPC 流程包

这个包把数据读取、训练、模型保存与加载、两种生成顺序、结果比较和 PBS 提交连起来。当前交付用于**检查流程和测量成本**。P0 已完成；P1 的正式研究验证还没有完成，P2 没有开放。

模型是本项目独立实现的共享小模型。它可以在 CPU 上训练，也能原样搬到 HPC 继续使用。随包的小测试权重只训练了 12 步，**不能当成经过训练的大模型，也不能支持论文结论**。[模型说明](MODEL_CARD.md)解释了它与候选 MCFlow 的关系。

## 先搬这一个包

工作区的 `output/p1_cpu_hpc_bundle.tar.gz` 包含代码、可迁移 Python、完整离线依赖、MP-20 原始数据、测试权重和结果。大安装文件与原始 CSV 收在压缩包内，工作区另外保留了便于查看的代码与测试报告。

将压缩包和旁边的 `.sha256` 文件上传到 HPC 的一个新目录，在那里执行：

```bash
sha256sum -c p1_cpu_hpc_bundle.tar.gz.sha256
tar -xzf p1_cpu_hpc_bundle.tar.gz
cd p1_cpu
bash scripts/bootstrap_offline.sh ../output
.venv/bin/python run.py doctor --threads 2
```

解压后的两个主目录是：

```text
p1_cpu/                 代码、配置、说明书；安装后还会有 .runtime/ 和 .venv/
output/
  software/             可迁移 Python、wheelhouse 离线依赖和文件校验表
  data/                 MP-20 原始数据、处理后数据、独立合成测试数据
  runs/<run_id>/        权重、生成结构、指标和每次运行的日志
  pbs/                  PBS 作业日志
  batches/              多随机种子并行运行的记录
  environment/          安装与环境诊断记录
  p1_setup/             本次测试报告、来源核验和 Gemini 文档草稿
```

安装过程使用 `--no-index`，不会访问外网。不依赖 HPC 的 anaconda 模块版本，也不需要 CUDA、MPI 或管理员安装。请在最终运行位置新建环境；已经建好的 `.venv` 含路径信息，移动目录后需要重新安装。

## 在 PBS 上先做一次小测试

以下命令都在 `p1_cpu/` 执行。`htc-21c` 是你提供的队列名之一，请按账号可用队列替换；脚本默认队列为 `compute`。

```bash
bash scripts/submit_pbs.sh --mode smoke --queue htc-21c --threads 32 --cores 192 --walltime 00:20:00
```

这会申请一个 192 核节点，以单进程、32 线程运行很小的合成测试。它检查离线环境和 PBS 链路，不能测出整节点的最高性能。加 `--dry-run` 只打印提交命令。

当前包已在 Ubuntu 的 2 核机器上验证离线安装与运行；二进制要求检查覆盖 RHEL 8 的 glibc 范围。**尚未在你的 RHEL/PBS 上实测**。若队列要求显式内存配额，可用 `--mem` 添加实际配额。

## 准备真实数据，再测成本

压缩包内已经包含官方 MP-20 的三个原始 CSV。处理程序保留原来的训练、验证和测试划分，只纳入有序、原胞不超过 20 个位点且含 Li、Na 或 K 的结构。

若已申请交互式计算节点，可直接处理全量数据：

```bash
.venv/bin/python run.py prepare --name mp20-alkali-v1
```

也可提交处理作业：

```bash
bash scripts/submit_pbs.sh --mode prepare --queue htc-21c --walltime 02:00:00
```

PBS 方式会生成 `output/data/pbs-<作业ID>-prepare/`，完整目录名会写在日志里。**下面的 `--data` 必须换成实际生成的数据目录**；示例使用交互式命令的 `mp20-alkali-v1`。

先训练 100 步，测一下机器能跑多快：

```bash
bash scripts/submit_pbs.sh --mode train --data ../output/data/mp20-alkali-v1 --config configs/cpu_probe.json --queue htc-21c --threads 32 --walltime 01:00:00
```

训练作业结束后，从对应的 `output/runs/` 目录找到 `checkpoint-step-00000100.pt`。将下一条命令中的“实际训练目录”换成该目录名：

```bash
bash scripts/submit_pbs.sh --mode sample --data ../output/data/mp20-alkali-v1 --checkpoint ../output/runs/实际训练目录/checkpoint-step-00000100.pt --config configs/cpu_probe.json --queue htc-21c --threads 32 --walltime 01:00:00
```

100 步用于测成本，不代表模型已经训练好。依据实测时间和内存，再决定是否运行 `cpu_pilot.json` 的 10000 步候选配置：

```bash
bash scripts/submit_pbs.sh --mode seeds --workers 6 --threads 32 --cores 192 --data ../output/data/mp20-alkali-v1 --config configs/cpu_pilot.json --queue htc-21c --walltime 24:00:00
```

这是一份 PBS 作业，内部跑 6 个独立训练和采样任务。每个任务 32 线程，优先安排在同一 NUMA 节点的 CPU 上，总计最多 192 核。它不是把一次训练分布到 6 个节点。24 小时只是提交示例，不承诺一定跑完；内存也要按 6 个进程合计测量。

## 结果怎么看

每次运行使用新 `run_id`，不会覆盖旧实验。默认输出位置根据代码目录定位，与启动命令时的当前目录无关；也可以用 `--output /绝对路径/output` 指定 HPC 存储位置。

| 文件 | 内容 |
|---|---|
| `manifest.json`、`run.log` | 成功或失败状态、完整命令、配置、代码校验值、硬件、耗时、内存与日志 |
| `model.json`、`checkpoint-step-*.pt` | 模型来源、参数量、权重及断点续训状态 |
| `training.jsonl` | 训练损失与验证集去噪损失；后者不是概率似然 |
| `heldout_reference.jsonl` | 本次实际使用的测试集结构及原始 ID |
| `nfe-*/direct.jsonl`、`staged.jsonl` | 两条路径的全部原始样本；分步样本还保留给定的原子类型 |
| `nfe-*/cif/` | 可用材料软件打开的 CIF；导出异常单列，原始 JSON 不会被丢弃 |
| `nfe-*/metrics.json` | 三组分布比较、几何检查、条件保持、覆盖与路径成本 |
| `nfe_comparisons.json` | 同一路径在不同采样步数下的比较 |
| `summary.json`、`metrics_summary.csv` | 汇总表，可用文本工具或表格软件查看 |

MMD 比较有限晶体特征里的分布差异；这里使用的无偏估计可能为负，不能把它改成零。C2ST 用交叉验证分类器区分两组样本，接近 50% 只说明这个分类器在这次测试中难以区分，不能证明物理分布相同或样本真实。

几何检查只看非常基本的原子间距和体积；通过不代表化学合理或能量稳定。Li/Na/K 命中率只说明是否含这些元素。更大的 NFE（模型前向计算次数）也不自动等于已经收敛。

## 重新下载、复测与恢复

只有在有外网的机器上，才需要重新下载：

```bash
python3 scripts/download_offline.py --output ../output
.venv/bin/python scripts/download_data.py --output ../output
```

第一次下载离线依赖需要联网主机已有可用的现代 pip。通常直接使用随包的安装文件即可。

在已分配的计算资源内直接做小测试：

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s tests -v
.venv/bin/python run.py smoke --threads 2
```

训练中断后，用原配置和相同数据，把 `--resume /路径/checkpoint-step-XXXXXXXX.pt` 加到 `run.py train` 命令上。恢复会创建新运行目录，旧检查点和失败记录保留。PBS 对中断作业的重新排队由用户管理。

[研究边界与下一门槛](docs/RESEARCH_CONTRACT.md) · [模型和数据的一手来源](docs/SOURCES.md) · [本次验证报告](../output/p1_setup/VALIDATION_REPORT.md)
