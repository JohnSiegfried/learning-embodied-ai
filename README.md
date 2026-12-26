# learning-embodied-ai · 具身智能学习笔记

> 基于 [curriculum-builder](https://github.com/doloveplayer/curriculum-builder) 构建的结构化具身智能课程与学习笔记。多设备同步使用，主学习环境为 Obsidian。

## 仿真实验课

[SO-ARM101 · MuJoCo 动手课](simulation/README.md) · [18 课路线](simulation/knowledge/curriculum.md) · [第一课](simulation/knowledge/01-foundations/S01.md)。仿真与理论分开记录进度。

### 把仿真课交给另一位 Agent

在 Orca 或其他编辑器中打开仓库根目录，把下面这段话发给新 Agent。完整规则见 [仿真课教师手册](simulation/README.md#teacher)。若对方只能读 GitHub，请同时提供最近一次未提交的实验记录。

> 你接手 SO-ARM101 的 MuJoCo 仿真课。先读 simulation/README.md 的“教师手册”、simulation/knowledge/curriculum.md 和 simulation/progress/journal.md，在 simulation 目录核对课程状态和课前检查。先告诉我上次做到哪里、今天要验证什么，然后只问一个预测问题，等我回答。每轮让我亲手做一个可观察的操作，等我发结果再讲原理和下一步。按需逐级提示，保留我的练习与原始记录。仅做仿真，不连接硬件。课末依据我的实验和解释验收，经我确认再更新仿真进度，并写下交接摘要。不要改动根目录的理论课进度。

**两套进度独立。** 根目录的 `knowledge/` 和下方同步指南中的 driver 命令服务理论课。教 MuJoCo 时进入 `simulation/`，使用 `sim.cmd course` 或 `python course.py`。学员可以从 [第一次操作](simulation/README.md#今天先做什么) 开始。

## 课程结构

| Phase | 主题 | 状态 |
|:-----:|------|:----:|
| 1 | 具身智能全景与基础打底 | 🔄 进行中 |
| 2 | 模仿学习与 Diffusion Policy | 📋 预览 |
| 3 | VLA 视觉-语言-动作模型 | 📋 预览 |
| 4 | Sim2Real 与部署落地 | 🔮 待细化 |

## 目录结构

```
├── knowledge/               # 知识库（Obsidian vault 根目录就打开本仓库）
│   ├── curriculum.md        # 滚动课程表（单一真相来源）
│   ├── learning-roadmap.canvas  # Canvas 可视化路线图
│   ├── _index.md            # 仪表盘
│   ├── templates/           # 笔记模板
│   └── 01-foundations/      # Phase 1 课程笔记
├── experiments/             # 动手实验
├── scripts/                 # 脚本
├── configs/                 # 配置
└── data/                    # 数据集
```

> `.claude/` 与 `.workbuddy/` 为本地工具与私有配置，不入库。

## 课程工具

本课程由 **curriculum-builder** 驱动：

- 仓库地址：<https://github.com/doloveplayer/curriculum-builder>
- 功能：自动生成课程大纲、维护滚动课程表、追踪学习进度、五层防偏机制

## 新设备同步指南

1. 克隆本仓库：

   ```bash
   git clone https://github.com/JohnSiegfried/learning-embodied-ai.git
   cd learning-embodied-ai
   ```

2. 安装 curriculum-builder skill（本地依赖，不入库）：

   ```bash
   mkdir -p .claude/skills
   git clone https://github.com/doloveplayer/curriculum-builder.git .claude/skills/curriculum-builder
   ```

3. 查看课程进度，继续学习：

   ```bash
   python .claude/skills/curriculum-builder/driver.py status
   python .claude/skills/curriculum-builder/driver.py schedule --next 3
   ```

前置要求：Python 3.10+（skill 零外部依赖）。

## 参考资料

- [Xbotics-Embodied-Guide](https://github.com/Xbotics-Embodied-AI-club/Xbotics-Embodied-Guide) — 本课程路线的蓝本
- [Modern Robotics](https://hpnicto.github.io/files/ModernRobotics.pdf) — 机器人学教材（免费）
- [LeRobot (Hugging Face)](https://github.com/huggingface/lerobot) — Phase 2/4 使用的开源框架
