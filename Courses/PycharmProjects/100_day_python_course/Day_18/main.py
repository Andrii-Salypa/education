from turtle import Turtle, Screen
import random

import colorgram

timmy = Turtle()
screen = Screen()
screen.colormode(255)

# rgb_colors = []
# colors = colorgram.extract("image.jpg", 13)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r, g, b)
#     rgb_colors.append(new_color)
#
# print(rgb_colors)

color_list = [(199, 175, 117), (124, 36, 24), (168, 106, 57), (186, 158, 53), (6, 57, 83), (109, 67, 85), (113, 161, 175), (22, 122, 174), (64, 153, 138)]


timmy.speed(0)
dots_in_row = 10
def start_pos():
    timmy.penup()
    timmy.setheading(225)
    timmy.forward(250)
    timmy.pendown()
    timmy.setheading(0)

def new_row():
    timmy.setheading(90)
    timmy.forward(50)
    timmy.setheading(180)
    timmy.forward(500)
    timmy.setheading(0)

def draw_painting():
    start_pos()
    for circle in range(dots_in_row):
        for row in range(dots_in_row):
            timmy.pendown()
            timmy.dot(20, random.choice(color_list))
            timmy.penup()
            timmy.forward(50)
        new_row()

timmy.hideturtle()
draw_painting()

screen.exitonclick()