import math

from neptr_simulator.robot import Robot


def test_straight_movement():
    robot = Robot()

    robot.step(
        left_wheel_speed=2.0,
        right_wheel_speed=2.0,
        dt=1.0,
    )

    assert math.isclose(robot.x, 0.1)
    assert math.isclose(robot.y, 0.0)
    assert math.isclose(robot.theta, 0.0)


def test_rotation_in_place():
    robot = Robot()

    robot.step(
        left_wheel_speed=-2.0,
        right_wheel_speed=2.0,
        dt=1.0,
    )

    assert math.isclose(robot.x, 0.0)
    assert math.isclose(robot.y, 0.0)
    assert robot.theta > 0


def test_initial_position():
    robot = Robot(x=2.0, y=3.0)

    assert robot.x == 2.0
    assert robot.y == 3.0
    assert robot.theta == 0.0

