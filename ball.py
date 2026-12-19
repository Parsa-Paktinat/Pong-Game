import turtle
from turtle import Turtle
import random

turtle.colormode(255)


class Ball(Turtle):
    def __init__(self):
        super().__init__('circle')
        self.movement = 5
        self.x_direction = 1
        self.y_direction = 1
        self.color("white")
        self.penup()

    def move(self):
        new_x = self.xcor() + self.x_direction*self.movement
        new_y = self.ycor() + self.y_direction*self.movement
        self.goto(new_x, new_y)
        if new_y > 280 or new_y < -280:
            self.wall_bounce()

    def change_color(self):
        new_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.color(new_color)

    def wall_bounce(self):
        self.y_direction *= -1
        self.change_color()

    def check_collision_with_paddle(self, paddle):
        if self.distance(paddle) < 54 and (self.xcor() > 320 or self.xcor() < -325):
            self.x_direction *= -1
            self.change_color()
            return True
        return False

    def reset_position(self):
        self.home()
        self.x_direction *= -1
        self.movement = 5

    def increase_speed(self):
        self.movement += 1
