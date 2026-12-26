"""运行入口：python main.py。导入本模块时不会执行演示。"""

from robot import ArmRobot, MobileRobot, Robot, run_tasks


def main():
    inspector = Robot("巡检员", 80)
    rover = MobileRobot("小车", 60)
    arm = ArmRobot("机械臂", 40)
    robots = [inspector, rover, arm]

    print("1. 创建对象，查看属性")
    for robot in robots:
        print(robot.status())

    print("\n2. 同一个方法，不同的任务（继承与多态）")
    for result in run_tasks(robots):
        print(result)

    print("\n3. 调用子类方法，查看对象独立状态")
    print(rover.move(2))
    print(arm.pick("传感器"))
    print(f"小车累计里程：{rover.distance:g}米")
    print(f"机械臂已搬运：{'、'.join(arm.items)}")

    print("\n4. 按电量排序（重载小于号）")
    for robot in sorted(robots):
        print(robot.status())

    print("\n5. 电量不足时保留原状态，充电后继续执行")
    before = (rover.battery, rover.distance)
    try:
        rover.move(100)
    except ValueError as error:
        print(error)
    print(f"失败后状态未改变：{before == (rover.battery, rover.distance)}")
    rover.charge(20)
    print(rover.move(5))
    print(rover.status())


if __name__ == "__main__":
    main()
