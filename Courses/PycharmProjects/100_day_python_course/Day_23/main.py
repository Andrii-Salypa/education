import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
score = Scoreboard()
cars = CarManager()

screen.listen()
screen.onkeypress(player.move, "Up")


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    cars.create_cars()
    cars.move_cars()
    #Player crossed a road
    if player.ycor() > 280:
        player.reset_pos()
        score.update_score()
        cars.reset_cars()

    #Collision detection
    for car in cars.all_cars:
        if car.distance(player) < 20:
            game_is_on = False
            score.game_over()




screen.exitonclick()