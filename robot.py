"""第三次培训作业：用机器人任务模拟练习类与对象。"""

import math


def check_number(value, label):
    """避免非法数值导致对象进入不合理的状态。"""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label}必须是数字")
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{label}必须是有限的非负数")


class Robot:
    """父类：保存名称和电量，提供机器人共有的方法。"""

    def __init__(self, name, battery=100):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("机器人名称不能为空")
        check_number(battery, "电量")
        if battery > 100:
            raise ValueError("电量不能超过100")
        self.name = name.strip()
        self._battery = battery

    @property
    def battery(self):
        """通过只读属性读取电量，由充电和任务方法改变电量。"""
        return self._battery

    def charge(self, amount):
        check_number(amount, "充电量")
        self._battery = min(100, self._battery + amount)

    def _consume(self, amount):
        check_number(amount, "耗电量")
        if amount > self._battery:
            raise ValueError(f"{self.name}电量不足，任务未执行")
        self._battery -= amount

    def perform_task(self):
        self._consume(1)
        return f"{self.name}：完成一次自检"

    def status(self):
        return f"{self.name} | 类型={type(self).__name__} | 电量={self.battery:g}%"

    def __lt__(self, other):
        """重载小于号：按剩余电量排序，便于安排充电。"""
        if not isinstance(other, Robot):
            return NotImplemented
        return self.battery < other.battery


class MobileRobot(Robot):
    """子类：移动机器人在父类基础上增加里程属性。"""

    def __init__(self, name, battery=100):
        super().__init__(name, battery)
        self.distance = 0

    def move(self, meters):
        check_number(meters, "移动距离")
        # 本作业的模拟规则：移动1米消耗2点电量。
        self._consume(meters * 2)
        self.distance += meters
        return f"{self.name}：移动{meters:g}米，累计{self.distance:g}米"

    def perform_task(self):
        """重写父类方法：同名方法执行移动任务。"""
        return self.move(5)


class ArmRobot(Robot):
    """子类：机械臂记录已经搬运的物品。"""

    def __init__(self, name, battery=100):
        super().__init__(name, battery)
        self.items = []

    def pick(self, item):
        if not isinstance(item, str) or not item.strip():
            raise ValueError("物品名称不能为空")
        # 本作业的模拟规则：搬运一次消耗5点电量。
        self._consume(5)
        self.items.append(item.strip())
        return f"{self.name}：完成搬运{item.strip()}，累计{len(self.items)}件"

    def perform_task(self):
        """重写父类方法：同名方法执行搬运任务。"""
        return self.pick("零件盒")


def run_tasks(robots):
    """多态：统一调用方法，各对象根据自己的类型执行不同任务。"""
    return [robot.perform_task() for robot in robots]
