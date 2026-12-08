import math
from dataclasses import dataclass

@dataclass
class Robot:
    #position
    x: float = 0.0
    y: float = 0.0
    theta: float = 0.0
    #dimensions
    wheel_radius: float = 0.05
    wheel_base: float = 0.30

    def step(
        self,
        left_wheel_speed: float,
        right_wheel_speed: float,
        dt: float,
):
        #angular to linear
        v_left = self.wheel_radius * left_wheel_speed
        v_right = self.wheel_radius * right_wheel_speed

        #velocities
        linear_velocity = (v_right + v_left)/2
        angular_velocity = (v_right - v_left)/self.wheel_base

        #change
        dx = linear_velocity * math.cos(self.theta) * dt
        dy = linear_velocity * math.sin(self.theta) * dt
        dtheta = angular_velocity * dt

        self.x += dx
        self.y += dy
        self.theta += dtheta

        self.theta = math.atan2(
        math.sin(self.theta),
        math.cos(self.theta)
        )



