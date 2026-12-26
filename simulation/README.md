# SO-ARM101 · MuJoCo 仿真课

18 节课按四阶段展开。第一阶段已有讲义、可运行场景、练习、答案和验收。其余阶段按 [滚动课表](knowledge/curriculum.md) 预览，等 exp01 复盘后细化。原仓库的理论课与 PyBullet 进度保持独立。

## 今天先做什么

1. 用 Obsidian 打开整个仓库 `E:\sim-lesson`，从 `simulation/knowledge/_index.md` 进入。也可以直接在 GitHub 阅读下表讲义。双击 `simulation/index.html` 打开离线实验台，拖动高度预测落地时间。
2. 在 PowerShell 执行下面三行。看到球已经落下时先按空格暂停，点 Reset，再按空格播放。关闭窗口后回终端。
3. 对照第 1 课，先写下预测值再跑数值脚本。程序只加载仿真文件，主臂、从臂和 USB 相机均不需要连接。

```powershell
Set-Location E:\sim-lesson\simulation
.\sim.cmd course status
.\sim.cmd 1 --gui
```

```powershell
.\sim.cmd 1
.\sim.cmd 1 --height 0.8
```

| 课次 | 亲手完成 | 验收证据 |
|---|---|---|
| [1.1 落球](knowledge/01-foundations/S01.md) | 单步、重置、换高度 | 预测与首次越界时间 |
| [1.2 桌面](knowledge/01-foundations/S02.md) | 修改 MJCF 与固定相机 | 物体高度及投影 |
| [1.3 双连杆](knowledge/01-foundations/S03.md) | 嵌套刚体并转动关节 | 两组末端坐标 |
| [1.4 SO-101](knowledge/01-foundations/S04.md) | 加载 [完整场景](models/so101/scene.xml) | 六路映射表 |
| [1.5 闭环](knowledge/01-foundations/S05.md) | 改频率、画误差曲线 | [阶段项目](exp01.md) |

想先看到机械臂可以运行 `.\sim.cmd 4 --gui`。模型和 18 个 STL 已随仓库提供。所有带 --gui 的命令启动独立查看器，读的是 XML 原始值，请在 Control 手动改变目标。**不带 --gui** 时，脚本自动执行实验并在 runs 下写 CSV，第四课只打印映射。同参数重复运行会覆盖同名数据，请先保留重要结果。

## Python 与 Notebook

启动器优先使用 `D:\robotarm\lerobot\python.exe`。本机无需联网，engine.py 通过 ctypes 调用 `D:\mujoco\bin\mujoco.dll` 4.2.0。程序优先探测官方 Python 包，若需要强制使用本机动态库，在 PowerShell 设置 `$env:SIM_NATIVE='1'`。DLL 路径变动时把 MUJOCO_HOME 指向包含 bin 的目录。

在 VS Code 或 Jupyter 中用上述解释器打开 [第一阶段 Notebook](notebooks/phase1.ipynb)。未配置内核时可直接跑相同的 lab.py。以下是换机或需要实时回放时的可选安装命令，使用 Windows Python 3.12，有网时执行。

```powershell
$py='D:\robotarm\lerobot\python.exe'
& $py -m pip install -r requirements.txt ipykernel
& $py lab.py 5 --watch
```

Linux 安装 requirements.txt 后用 `python lab.py 5` 做无窗口回归。--watch 要求图形桌面及官方 Python 包，--gui 仅供 Windows 独立程序。终端提示 XML 加载失败时检查文件树，图像全黑时先用 simulate.exe 和无窗口数值对照，物理通过不代表离屏渲染正确。

## 每课工作流

```powershell
.\sim.cmd course schedule --next 3
.\sim.cmd course checklist --lesson 1.1
# 修改 exercises/tasks.py 的 task1
.\sim.cmd test 1
# 写完实验记录且能独立解释后再执行下一行
.\sim.cmd course advance --lesson 1.1
.\sim.cmd course validate --strict
```

课号 1.1 至 1.5 对应脚本编号 1 至 5。advance 会检查顺序与练习，更新 simulation/knowledge。完成记录由你提交，网页预览不会改进度。换机后在仓库根目录执行以下命令，恢复忽略的本地 [curriculum-builder](https://github.com/doloveplayer/curriculum-builder) 工具。course.py 自动定位仿真目录，直接在根目录运行 driver 会读到理论课。

```powershell
git clone https://github.com/doloveplayer/curriculum-builder.git .claude/skills/curriculum-builder
git -C .claude/skills/curriculum-builder checkout c0d0013fc3610101bf7591e0f18e94f4c3b455f1
```

可选用 [Orca](https://github.com/stablyai/orca) 打开仓库根目录，在同一工作树中开终端与讲义。后续算法对照可以分工作树开发，进度只在 main 维护。更新前先检查 `git status`，有未提交改动时先保存。提交只选择自己的练习与笔记，勿上传私有配置、真机校准或原始画面。

[岗位与教程索引](references.md) · [学习记录](progress/journal.md) · [参考实现](solutions/tasks.py) · [自动回归](verify.py)

[AI-Generated] 2026-12-26。请用实验验证数值。第三方模型及说明沿用其 [Apache 2.0 许可](models/so101/LICENSE)。
