from neptr_simulator.robot import Robot
from neptr_simulator.simulation import simulate
from neptr_simulator.visualization import draw_simulation


def main():
    
    robot = Robot(
        x=0.0,
        y=0.0,
        theta=0.0,
        wheel_radius=0.05,
        wheel_base=0.30,
    )

    left_speed = 2.0
    right_speed = 4.0

    trajectory = simulate(
        robot=robot,
        left_wheel_speed=left_speed,
        right_wheel_speed=right_speed,
        duration=10.0,
        dt=0.05,
    )

    draw_simulation(
        trajectory,
        wheel_base=robot.wheel_base,
    )

    print(f"Final X: {robot.x:.3f}")
    print(f"Final Y: {robot.y:.3f}")
    print(f"Final angle: {robot.theta:.3f}")


if __name__ == "__main__":
    main()

