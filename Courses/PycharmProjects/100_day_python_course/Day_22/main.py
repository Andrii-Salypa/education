from tkinter import Place
from turtle import Screen, Turtle
from players import Player
from ball import Ball
import time
from score import ScoreBoard

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong Game")
screen.tracer(0)

r_player = Player((350, 0))
l_player = Player((-350, 0))
ball = Ball()
score = ScoreBoard()


screen.listen()

screen.onkeypress(r_player.up, "Up")
screen.onkeypress(r_player.down, "Down")

screen.onkeypress(l_player.up, "w")
screen.onkeypress(l_player.down, "s")



is_gaming = True
while is_gaming:
    time.sleep(ball.move_speed)
    ball.move()
    screen.update()
    #Up/down wall collision
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    #Collision detection with player
    if ball.distance(r_player) < 50 and ball.xcor() > 320 or ball.distance(l_player) < 50 and ball.xcor() > -320:
        ball.bounce_x()

    #Left and right wall collision
    if ball.xcor() > 380:
        score.l_points()
        ball.reset_pos()

    if ball.xcor() < -380:
        score.r_points()
        ball.reset_pos()




screen.exitonclick()