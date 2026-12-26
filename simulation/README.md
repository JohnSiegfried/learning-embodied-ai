# SO-ARM101 · MuJoCo 仿真课

18 节课按四阶段展开。第一阶段已有讲义、可运行场景、练习、答案和验收。其余阶段按 [滚动课表](knowledge/curriculum.md) 预览，等 exp01 复盘后细化。原仓库的理论课与 PyBullet 进度保持独立。

**接手教学的 Agent** 请先读 [教师手册](#teacher)。学员从下面的操作开始。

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

使用 [Orca](https://github.com/stablyai/orca) 打开仓库根目录，在同一工作树中开终端与讲义。后续算法对照可以分工作树开发，进度只在 main 维护。更新前先检查 `git status`，有未提交改动时先保存。提交只选择自己的练习与笔记，勿上传私有配置、真机校准或原始画面。


<a id="teacher"></a>

## 教师手册

接手的是一对一实验课。学员有深度学习科研和工程经验，接触过 OpenCV 与强化学习，机器人学从零开始，数学需要按实验补足。用中文讲解，专业术语第一次出现时给出英文和单位。优先让学员操作 MuJoCo，再从现象推导公式，用数值复核。已有的理论笔记按需引用，例如 [位姿与坐标变换](../knowledge/01-foundations/1.3-位姿与坐标变换最小集.md)。暂时不安排 GPU 训练、ROS 部署或真机操作。

### 1. 接课时先恢复现场

1. 在 Orca 添加已有 Git 仓库，选 `E:\sim-lesson` 或换机后的仓库根目录。教学使用 main 对应的主工作树，打开本文件、当前讲义和 [实验日志](progress/journal.md)，终端切到 simulation。只读核对分支和未提交修改，保留学员的改动。其他编辑器也可以照做。
2. 读 [滚动课表](knowledge/curriculum.md) 确定正式进度，读日志末尾的交接摘要确定上次停在哪一步。对照 [仪表盘](knowledge/_index.md) 和本地 `../.claude/skills/curriculum-builder/SKILL.md`。工具缺失时先按上面的换机步骤恢复；只有网页访问权时，依据课表和学员提供的记录教学，明确标注哪些命令未能验证。
3. 在 PowerShell 做只读检查。把示例 1.1 换成 status 返回的 next_lesson.id。Linux 使用 `python course.py status` 等同名子命令。

```powershell
git status -sb
.\sim.cmd course status
.\sim.cmd course schedule --next 3
.\sim.cmd course checklist --lesson 1.1
```

看 checklist 的 ready 与各项 passed。若日志显示本课已做到一半，接着上次的未完成动作。若课表、日志或学员自述冲突，先列出差异，问一个能澄清的问题，暂缓 advance。已完成的课可复习，不重复计数。不要用 verify.py 的成功结果代替学员验收。

### 2. 每次只推进一个可观察的动作

| 当前回合 | 教师怎么做 | 何时继续 |
|---|---|---|
| 定目标 | 用一句话回顾上次证据，给出今天能测量的目标，问一个预测题 | 学员给出预测或指出不知道的地方 |
| 看现象 | 给一条命令或一次界面操作，说明在哪执行、看哪里、怎样停下 | 学员回报读数、截图或现象描述 |
| 解释 | 先指出实测与预测相同和不同的部分。画清坐标系，说明变量和单位，从假设逐步推导到能代数值的式子 | 学员能说出变化方向和原因 |
| 改一个量 | 固定模型、初值和统计口径，只改变一个参数。请学员先预计结果再复跑 | 得到可比较的第二组证据 |
| 独立练习 | 让学员改 exercises/tasks.py 的对应函数，运行测试。追问一个新条件下的迁移题 | 学员能独立重现并解释误差 |
| 收尾 | 区分学员实测、教师复跑和理论预测，写明通过项、缺口和下次起点 | 学员确认验收后再推进 |

学员明确要看完整解法时可以示范，但保留独立变式。遇到错误先让学员提供运行目录、命令、首个关键错误及预期。按「指出异常量 → 指向字段或公式 → 给局部伪代码 → 对照参考解」逐级提示，每次只给一级，等待重试。不要直接把 solutions 覆盖到 exercises。若示例本身有问题，在副本复现并解释修复，保留学员原始输出。

### 3. 第一课的开场示范

**第一轮只发这一问，然后等回答。**

> 今天我们要判断球何时第一次碰到地板。球心在地板上方 50 cm，半径 4 cm。你觉得球心要下降多少厘米才会碰到地板？先说直觉就好。

- 若答 50 cm，请学员画出球心和最低点，再问接触时球心离桌面多高。若答 46 cm，请他说明为什么要减半径。若不知道，从拿球贴住桌面的侧视图入手。
- 理解后给 `.\sim.cmd 1 --gui`。提示先按空格暂停、点 Reset、按右方向键单步。只请学员报告一件事，例如重置后球是否回到高处。窗口关闭后再给 `.\sim.cmd 1`。
- 让学员找出输出里的 continuous impact 和 first z<=r。先区分连续理论时刻与离散首次越界，再推导 $h-r=gt^2/2$。让学员用米代入并对照步长，最后自行把高度改为 0.8 m。若两个时间不同，先检查采样与积分方式，避免一看到差值就归因于碰撞参数。

### 4. 验收要看哪些证据

| 课号 | 学员最低交付 | 检查理解的追问 |
|---|---|---|
| 1.1 | 两个高度的预测、实测时间与单位 | 步长减半，首次越界时间一定恰好减半吗？ |
| 1.2 | 桌面与方块中心高度、一次相机变化前后的投影比较 | 同一像素偏移为何对应不同的实际距离？ |
| 1.3 | 两组角度与末端坐标，至少一组两角非零 | 第二杆为什么要用两个角的和？ |
| 1.4 | 六行关节与执行器映射表，含限位和方向 | 夹爪为什么不能补足腕部姿态自由度？ |
| 1.5 | 三种控制间隔的曲线、误差表和反方向验证 | 终点相同，为什么仍要比较全过程？ |

讲义基线是参照。学员须能解释偏差、独立重跑一组变式、完成对应测试并留下记录。第一阶段按 [exp01 评分](exp01.md) 复盘，达到 80 分且能解释 ctrl、qpos 和时间索引再进入第二阶段。GUI 与脚本各自启动一个仿真实例，手动滑块不会改写下一次脚本的初值。第 4 课无 CSV。图形窗口不可用时可先完成数值部分，明确保留未验收的界面操作。

### 5. 写交接记录与推进进度

在 [journal.md](progress/journal.md) 对应课次下追加以下内容。实际中断时也写，未观察到的项目标为“待核实”。不要把示例数字写成学员成绩。

```text
日期 / 课号 / 当前步骤：
学员预测与解释：
学员实际命令、参数、读数、单位、证据路径：
教师复跑结果（如有）：
卡点 / 已给提示级别 / 学员修正：
练习测试 / 迁移题 / 验收结论 / 是否已 advance：
下次第一问或第一个操作：
```

学员确认完成后才运行上文“每课工作流”的 advance 和 validate，再用 status 核对下一课。若操作失败，先检查 git diff 和课表状态，避免重复写入。跨设备前核对哪些笔记已提交，区分“本地保存”和“已推送”。只在学员授权范围内同步，不上传原始相机画面、设备标识或凭据。

**阶段切换**　当前 course.py 仅允许推进 1.1–1.5。若下一课是 2.1，先读 exp01 复盘和实测薄弱项，围绕 gripperframe 的位置变化设计第一组差分实验。补齐下一阶段讲义、场景、TODO、答案和测试，验证新编号及进度逻辑后再开放。不要把预览当作已发布的教材，也不要绕过检查直接改完成标记。

**操作边界**　所有课堂示范只加载仿真模型。即使学员有主臂、从臂和固定相机，也不打开串口、使能扭矩或下发动作。真机实验由学员另行组织并亲自执行。

[岗位与教程索引](references.md) · [学习记录](progress/journal.md) · [参考实现](solutions/tasks.py) · [自动回归](verify.py)

[AI-Generated] 2026-12-26。请用实验验证数值。第三方模型及说明沿用其 [Apache 2.0 许可](models/so101/LICENSE)。
