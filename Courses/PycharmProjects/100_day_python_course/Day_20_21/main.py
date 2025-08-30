#snake game
from snake import Snake
from turtle import Screen
from food import Food
from scoreboard import ScoreBoard
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
score = ScoreBoard()


screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

is_playing = True

while is_playing:
    screen.update()
    time.sleep(0.1)
    snake.move()

    #Food collision detection
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.increase()
        score.increase_score()

    #Wall collision detection
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        score.reset_score()
        snake.reset_snake()

    #Tail collision detection
    for segment in snake.snake[1:]:
        if snake.head.distance(segment) < 10:
            pass
        elif snake.head.distance(segment) < 10:
            score.reset_score()






screen.exitonclick()