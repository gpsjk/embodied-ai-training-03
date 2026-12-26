# 第三次培训作业：机器人任务模拟

集大培训第三次 Python 作业。用一个可直接运行的小程序，练习类与对象、继承、多态和运算符重载。

## 作业要求

培训视频约 56:56–57:24 布置：自己编写类与对象相关代码，上传 GitHub 或 Gitee。收集通知要求在元旦截止前提供仓库网址。

本项目是软件模拟：电量消耗规则用于学习，未连接真实机器人。

## 运行方法

需要 Python 3.10 或更高版本。无第三方依赖，下载后即可运行。

```text
git clone https://github.com/gpsjk/embodied-ai-training-03.git
cd embodied-ai-training-03
python main.py
```

运行检查：

```text
python -m unittest discover -s tests -v
```

## 文件说明

| 文件 | 内容 |
| --- | --- |
| robot.py | 父类 Robot、子类 MobileRobot 和 ArmRobot，以及统一任务函数 |
| main.py | 对象创建、方法调用、多态、排序和异常处理演示 |
| tests/test_robot.py | 验证任务结果、电量边界和对象状态独立性 |
| requirements.txt | 依赖说明，本项目只用标准库 |
| docs/运行结果.txt | 实际执行程序得到的输出 |
| docs/验证结果.txt | 实际测试结果和 Python 版本 |

## 代码中的知识点

| 知识点 | 对应实现 | 含义 |
| --- | --- | --- |
| 类与对象 | Robot 类与 main.py 中三个对象 | 类描述共有结构，对象保存各自状态 |
| 构造方法 | `__init__` | 创建对象时设置名称、电量等属性 |
| 实例属性 | name、_battery、distance、items | 各对象拥有独立的电量、里程和搬运记录 |
| 实例方法 | charge、move、pick | 通过方法修改对象状态 |
| 封装 | battery 只读属性、_consume 方法 | 集中检查电量边界；下划线表示内部使用约定 |
| 继承 | MobileRobot(Robot)、ArmRobot(Robot) | 子类复用父类的名称、电量和充电方法 |
| super | 子类构造方法调用父类构造方法 | 先初始化共有属性，再增加子类属性 |
| 方法重写与多态 | perform_task、run_tasks | 统一调用同名方法，不同对象执行不同任务 |
| 运算符重载 | `__lt__` | 用小于号比较电量，支持 sorted 排序 |
| 模块导入 | main.py 导入 robot.py | 拆分类定义与运行入口 |
| 主程序入口 | `if __name__ == "__main__"` | 直接运行时执行演示，被导入时不自动执行 |

## 程序流程与结果

1. 创建巡检员、小车、机械臂，初始电量分别为 80、60、40。
2. 用统一的 run_tasks 函数执行任务：自检、移动5米、搬运零件盒，电量分别变为 79、50、35。
3. 小车再移动2米，机械臂再搬运传感器：小车累计7米、电量46；机械臂累计2件、电量30。
4. 按电量排序，顺序为机械臂、小车、巡检员。
5. 小车尝试移动100米，因电量不足而失败，电量和里程均保持不变；充电20后移动5米，最后电量56、累计12米。

完整输出见 [运行结果](docs/运行结果.txt)。

## 环境隔离与依赖管理练习

可以按视频讲解使用 Conda 创建独立环境：

```text
conda create -n training03 python=3.10
conda activate training03
python -m pip install -r requirements.txt
python main.py
```

没有 Conda 时也可以使用 Python 自带的 venv。Windows 下可以直接调用环境内的 Python：

```text
python -m venv .venv
.venv\Scripts\python.exe main.py
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

视频还演示了 `python -m pip freeze > requirements.txt` 和 `python -m pip install -r requirements.txt`。应在项目的独立环境里导出依赖。本作业没有用到 NumPy、视觉或强化学习库，因此依赖文件只记录“无第三方依赖”。

## Git 操作练习

修改代码后可以查看差异，再提交并推送到仓库：

```text
git status
git diff
git add robot.py main.py README.md
git commit -m "完善类与对象练习"
git push
```

## 学习理解

Robot 把共有属性和行为放在一起，减少子类中的重复代码。MobileRobot 和 ArmRobot 都是 Robot，但分别增加里程和物品列表，并重写 perform_task。调用者只需要知道对象有 perform_task 方法，无须根据类型编写多个判断分支。

电量不足时应先拒绝任务，再修改里程或搬运记录，避免出现“任务失败但状态已经变化”的问题。排序依据是剩余电量，因此电量相同的对象保留原有先后顺序。
