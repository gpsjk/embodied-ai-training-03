"""验证任务结果、对象独立性和输入边界。"""

import unittest

from robot import ArmRobot, MobileRobot, Robot, run_tasks


class RobotTests(unittest.TestCase):
    def test_polymorphic_tasks(self):
        robots = [Robot("自检"), MobileRobot("移动"), ArmRobot("搬运")]
        results = run_tasks(robots)
        self.assertEqual(results, ["自检：完成一次自检", "移动：移动5米，累计5米", "搬运：完成搬运零件盒，累计1件"])
        self.assertEqual([r.battery for r in robots], [99, 90, 95])

    def test_instances_keep_independent_state(self):
        first, second = ArmRobot("甲"), ArmRobot("乙")
        first.pick("零件")
        self.assertEqual(first.items, ["零件"])
        self.assertEqual(second.items, [])
        self.assertEqual(second.battery, 100)

    def test_failed_move_does_not_change_state(self):
        rover = MobileRobot("小车", 10)
        with self.assertRaises(ValueError):
            rover.move(6)
        self.assertEqual((rover.battery, rover.distance), (10, 0))
        rover.move(5)
        self.assertEqual((rover.battery, rover.distance), (0, 5))

    def test_failed_pick_does_not_add_item(self):
        arm = ArmRobot("机械臂", 4)
        with self.assertRaises(ValueError):
            arm.pick("盒子")
        self.assertEqual((arm.battery, arm.items), (4, []))

    def test_charge_caps_at_full(self):
        robot = Robot("充电", 90)
        robot.charge(20)
        self.assertEqual(robot.battery, 100)
        with self.assertRaises(ValueError):
            robot.charge(-1)
        self.assertEqual(robot.battery, 100)

    def test_sort_by_battery(self):
        high, low = MobileRobot("高", 80), ArmRobot("低", 20)
        self.assertEqual([r.name for r in sorted([high, low])], ["低", "高"])
        with self.assertRaises(TypeError):
            _ = high < 42

    def test_reject_invalid_inputs(self):
        for battery in (-1, 101, float("nan"), float("inf")):
            with self.subTest(battery=battery), self.assertRaises(ValueError):
                Robot("测试", battery)
        with self.assertRaises(ValueError):
            Robot(" ")
        rover = MobileRobot("小车")
        for distance in (-1, float("nan"), float("inf")):
            with self.subTest(distance=distance), self.assertRaises(ValueError):
                rover.move(distance)
        with self.assertRaises(TypeError):
            rover.move("五米")
        self.assertEqual((rover.battery, rover.distance), (100, 0))


if __name__ == "__main__":
    unittest.main()
