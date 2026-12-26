# 从岗位要求到可检查的实验

以下是 2026-12-26 采样的岗位，招聘链接可能下线。右栏是课程设计，不能据此推断企业统一门槛。

| 岗位样本 | 技能 | 课程证据 |
|---|---|---|
| [XYZ Robotics · 具身智能算法](https://xyzrobotics.jobs.feishu.cn/2026/m/position/7670805653308328242/detail) | 联通感知、规划、控制与仿真验证 | 1.2 和 2.5 分别提交相机几何推算与闭环搬运记录 |
| [小米 · 运控仿真与系统](https://xiaomi.jobs.f.mioffice.cn/index/m/position/7506717044147585132/detail) | 建模、运动学与测试场景分析 | 1.3 至 2.3 比较模型和手算，量化频率、力矩和误差。机械臂练习不覆盖双足专长 |
| [Maven Robotics · Evaluation Engineer](https://job-boards.greenhouse.io/mavenrobotics/jobs/5456483008) | 策略评测、自动回归、可复现报告 | 1.5、3.1 和 4.4 交付 CSV、固定种子、失败案例及离线回放 |

## 开源资料怎么读

- [Google DeepMind Python tutorial](https://colab.research.google.com/github/google-deepmind/mujoco/blob/main/python/tutorial.ipynb) → 读 MjModel、MjData、mj_step 三处，把 lab.py 中的 scene、get、step 对应到 engine.py 的 PythonSim。
- [MuJoCo 建模](https://mujoco.readthedocs.io/en/stable/modeling.html) 与 [XML 参考](https://mujoco.readthedocs.io/en/stable/XMLreference.html) → 检索 freejoint、box、camera、position。用 S02 副本一次只改一个字段。
- [MECH 564 实验二](https://jianguozhaorobotics.github.io/RobotMechanicsControl/lab2-forwardkinematics/) → 先做 S03 的两杆解析验证，再读 SO-101 正运动学校验任务。
- [Menagerie SO101](https://github.com/google-deepmind/mujoco_menagerie/tree/main/robotstudio_so101) → 对照 [模型说明](models/so101/README.md) 与 so101.xml 中的 sts3215。此处使用标准模型，不带个人舵机参数。
- [Juxi SO101 仿真](https://github.com/Juxi-Technology/so101-mujoco) → 第三阶段参考其演示采集和回放流程。当前只用虚拟输入与固定相机，不接入主从臂。
- [Gymnasium](https://gymnasium.farama.org/tutorials/gymnasium_basics/environment_creation/) · [LeRobot](https://github.com/huggingface/lerobot) · [VLX-Decide](https://github.com/om-ai-lab/VLX-Decide) → 第三、四阶段阅读接口，区分仿真步进、策略输出与候选决策。

[AI-Generated] 岗位映射与练习安排由课程作者整理。
