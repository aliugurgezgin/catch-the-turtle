import turtle
import random
from time import time

ekran =turtle.Screen()
ekran.bgcolor("light blue")
ekran.title("catch the turle")
FONT = ('arial', 20, 'normal')
SCORE = 0
game_over = False

#turtle list
turtle_list = []

#score turtle
score_turle =turtle.Turtle()

#coutdown_turtle
countdown_turtle = turtle.Turtle()

def setup_score():
    score_turle.hideturtle()
    score_turle.color("dark blue")
    score_turle.penup()

    top_height = ekran.window_height() / 2
    y = top_height * 0.8
    score_turle.goto(0,y)
    score_turle.write(arg="score: 0",move=False,align="center",font=FONT)

grid_size = 12

def make_turtle(x,y):
    t = turtle.Turtle()

    def handle_click(x,y):
        global SCORE
        print(x,y)
        SCORE += 1
        score_turle.clear()
        score_turle.write(arg=f"score:{SCORE} ",move=False,align="center",font=FONT)


    t.onclick(handle_click)
    t.penup()
    t.shape("turtle")
    t.shapesize(2,2)
    t.color("green")
    t.goto(x * grid_size,y * grid_size)
    turtle_list.append(t)

x_kordinat = [-20,-10,0,10,20]
y_kordinat = [-20,-10,0,10,]

def setup_turtle():
    for x in x_kordinat:
        for y in y_kordinat:
            make_turtle(x,y)

def hide_turtle():
    for t in turtle_list:
        t.hideturtle()


def show_turtle():
    if not game_over:
        hide_turtle()
        random.choice(turtle_list).showturtle()
        turtle.ontimer(show_turtle,500)

def count_down(time):
    global game_over
    countdown_turtle.hideturtle()
    countdown_turtle.color("dark blue")
    countdown_turtle.penup()

    top_height = ekran.window_height() / 2
    y = top_height * 0.9
    countdown_turtle.goto(0, y)
    countdown_turtle.clear()
    if time >0:
        countdown_turtle.clear()
        countdown_turtle.write(arg=f"time:{time}", move=False, align="center", font=FONT)
        ekran.ontimer(lambda: count_down(time -1),1000)
    else:
        game_over = True
        countdown_turtle.clear()
        hide_turtle()
        countdown_turtle.write(arg="GAME OVER", move=False, align="center", font=FONT)


turtle.tracer(0)

setup_score()
setup_turtle()
hide_turtle()
show_turtle()
count_down(10)


turtle.tracer(1)
turtle.mainloop()