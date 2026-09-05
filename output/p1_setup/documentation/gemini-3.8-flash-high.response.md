# TQPC 项目 P1 阶段 CPU HPC 运行操作说明

本说明面向在超算（HPC）上提交作业的材料科研人员。当前项目处于 **P1 阶段**（仅做流程打通与小规模试验，未开放正式研究阶段 P2）。

---

### 一、 关键结论与前提

1. **纯 CPU 与无外网运行**：目标集群（RHEL 8.6，192 物理核，无 GPU、无外网）依赖离线安装包。安装包已按 RHEL 8 环境准备，但**尚未在目标集群上实测**。**严禁直接拷贝本机的 Python 虚拟环境（venv）**，必须在集群目标路径重新安装。
2. **模型性质与权重用途**：代码实现的是一套独立的晶体生成小模型（包含原子类型 $A$ 与分数坐标/晶胞 $X$ 的联合生成及条件分步生成）。**这并非官方 MCFlow 复现，也没有官方预训练大模型权重**。交付的测试权重仅来自 12 步小测试，用于确认计算链路是否畅通，**严禁用于论文结论**。
3. **目录规范**：代码存放在 `p1_cpu/`，同级目录 `output/` 存放所有数据、离线安装包、权重、日志与产物。**下述所有命令均需在 `p1_cpu/` 目录下执行。**

---

### 二、 部署与运行步骤

#### 1. 离线安装与环境诊断
初次登录集群后，先利用已解压至 `output/` 的离线包构建 Python 虚拟环境，并执行体检：

```bash
# 1. 解包离线依赖并创建 .venv 环境
bash scripts/bootstrap_offline.sh ../output

# 2. 检查 Python 基础库与多线程运行（Doctor 体检）
.venv/bin/python run.py doctor --threads 2
```

#### 2. 通过 PBS 提交计算作业
*注：PBS（便携式批处理系统）是集群的作业排队调度器；`htc-21c` 为示例队列名，若无权限请替换为您的实际可用队列（如 `compute`）。集群共有 6 个 NUMA 节点（每个节点对应 32 颗独立物理 CPU 核心）。*

* **步骤 A：冒烟测试（验证排队与 192 核调度）**
  ```bash
  bash scripts/submit_pbs.sh --mode smoke --queue htc-21c --threads 32 --cores 192 --walltime 00:20:00
  ```
* **步骤 B：数据预处理（处理 MP-20 碱金属有序晶体数据）**
  数据已锁定有序、原胞 $\le 20$ 位点且含锂/钠/钾的结构，物理去重审核留待正式实验：
  ```bash
  bash scripts/submit_pbs.sh --mode prepare --queue htc-21c --walltime 02:00:00
  ```
  *(注：数据将保存在 `output/data/pbs-<jobid>-prepare`，确切目录见作业日志；也可在申请到的计算节点交互终端直接执行 `.venv/bin/python run.py prepare --name mp20-alkali-v1`)*
* **步骤 C：探针训练（Probe，100 步试跑）**
  用于实测集群单步训练耗时：
  ```bash
  bash scripts/submit_pbs.sh --mode train --data ../output/data/mp20-alkali-v1 --config configs/cpu_probe.json --queue htc-21c --threads 32 --walltime 01:00:00
  ```
* **步骤 D：采样生成与评测**
  ```bash
  bash scripts/submit_pbs.sh --mode sample --data ../output/data/mp20-alkali-v1 --checkpoint ../output/runs/<实际训练run目录>/checkpoint-step-00000100.pt --config configs/cpu_probe.json --queue htc-21c --threads 32 --walltime 01:00:00
  ```
* **步骤 E：多随机种子试验（Pilot 候选预算）**
  在确认单步耗时可接受后，提交 6 个并行作业进行多 seed 测试（10000 步为候选预算，不承诺 24 小时内必能完成）：
  ```bash
  bash scripts/submit_pbs.sh --mode seeds --workers 6 --threads 32 --cores 192 --data ../output/data/mp20-alkali-v1 --config configs/cpu_pilot.json --queue htc-21c --walltime 24:00:00
  ```

---

### 三、 结果查看与评测指标通俗说明

#### 1. 结果文件位置
作业运行不会覆盖旧记录。每次运行详情存放在 `output/runs/<run_id>/`：
* `manifest.json` 与 `run.log`：作业元数据与全量输出日志。
* `checkpoint-step-*.pt` 与 `model.json`：模型权重与结构配置。
* `nfe-*/metrics.json` 与 `summary.json`：评测指标汇总。
* PBS 系统排队与标准错误日志保存在 `output/pbs/`。

#### 2. 指标含义解释
* **MMD（最大均值差异）**：对比生成晶体和真实晶体在有限统计特征上的分布距离，数值越小代表整体统计特性越接近。
* **C2ST（分类器双样本检验）**：通过交叉验证训练分类模型，尝试把“生成结构”和“真实结构”区分开。分类器准确率越接近 50%（即无法分辨），说明生成样本越逼真。
* **物理有效性界限**：评测包含直接生成、分步生成与真实样本的三方对比。**“几何合理与键长合理”不等于“热力学能量稳定”；采样步数（NFE）增加也不代表模型已经收敛。**

---

### 四、 常用技巧与注意事项

1. **预演命令**：在任何 `submit_pbs.sh` 命令后添加 `--dry-run`，可仅打印即将提交的 PBS 脚本内容，而不真正排队。
2. **内存设置**：脚本默认不指定内存配额；若集群队列强制要求内存声明，请显式追加 `--mem <大小>`（例如 `--mem 128gb`）。
3. **环境约束**：节点无公网，切勿使用 `pip install` 联网下载任何 Python 包或模型权重。
