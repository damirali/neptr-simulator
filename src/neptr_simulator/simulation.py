from neptr_simulator.robot import Robot


def simulate(
    robot: Robot,
    left_wheel_speed: float,
    right_wheel_speed: float,
    duration: float,
    dt: float = 0.05,
):

    trajectory = [
        (robot.x, robot.y, robot.theta)
    ]

    steps = round(duration/dt)

    for _ in range(steps):
        robot.step(
            left_wheel_speed,
            right_wheel_speed,
            dt,
        )

        trajectory.append(
            (robot.x, robot.y, robot.theta)
        )

    return trajectory

