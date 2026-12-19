from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time
POSITION_RIGHT_PADDLE = (350, 0)
POSITION_LEFT_PADDLE = (-350, 0)

screen = Screen()
screen.setup(width=800, height=600)
screen.title("Pong Game")
screen.bgcolor('black')
screen.tracer(0)

r_paddle = Paddle(POSITION_RIGHT_PADDLE)
l_paddle = Paddle(POSITION_LEFT_PADDLE)
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkeypress(fun=r_paddle.up, key='Up')
screen.onkeypress(fun=r_paddle.down, key='Down')
screen.onkeypress(fun=l_paddle.up, key='w')
screen.onkeypress(fun=l_paddle.down, key='s')

game_is_on = True
while game_is_on:
    screen.update()
    ball.move()
    time.sleep(0.05)

    for paddle in [r_paddle, l_paddle]:
        if ball.check_collision_with_paddle(paddle):
            ball.increase_speed()

    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()
        time.sleep(1)


    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()
        time.sleep(1)

screen.exitonclick()
