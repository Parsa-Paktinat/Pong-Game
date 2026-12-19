from turtle import Turtle
MOVING_DISTANCE = 20


class Paddle(Turtle):
    def __init__(self, position):
        super().__init__('square')
        self.x_pos = position[0]
        self.y_pos = position[1]
        self.penup()
        self.color('white')
        self.goto(position)
        self.shapesize(stretch_len=1, stretch_wid=5)

    def up(self):
        if self.y_pos < 250:
            self.y_pos += MOVING_DISTANCE
            self.goto(self.x_pos, self.y_pos)

    def down(self):
        if -250 < self.y_pos:
            self.y_pos -= MOVING_DISTANCE
            self.goto(self.x_pos, self.y_pos)
