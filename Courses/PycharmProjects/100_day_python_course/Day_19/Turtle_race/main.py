from turtle import Turtle, Screen
import random

screen = Screen()

is_race_on = False

screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make a bet", prompt="Which turtle will win the race? Enter the color: ")
print(user_bet)

all_turtles = []

if user_bet:
    is_race_on = True

colors = ["red", "orange", "yellow", "green", "blue", "purple"]

x = -230
y = -100
for i in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[i])
    new_turtle.penup()
    new_turtle.goto(x, y)
    y += 33.3
    all_turtles.append(new_turtle)

while is_race_on:

    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winner = turtle.pencolor()

            if winner == user_bet:
                print(f"You`ve won! The {winner} turtle is the winner!")
            else:
                print(f"You`ve lost! The {winner} turtle is the winner!")

        random_step = random.randint(0, 10)
        turtle.forward(random_step)

screen.exitonclick()