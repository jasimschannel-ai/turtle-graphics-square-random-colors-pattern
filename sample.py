import turtle
import random
turtle.speed(0)
colors = ['red', 'yellow', 'green', 'cyan', 'blue', 'magenta']
fill_colors = ['red', 'yellow', 'green', 'cyan', 'blue', 'magenta']
turtle.fillcolor(random.choice(fill_colors))
turtle.begin_fill()
for i in range(18):
    turtle.pencolor(random.choice(colors))
    for mj in range(4):
        turtle.forward(100)
        turtle.left(90)
    turtle.left(20)
turtle.end_fill()
turtle.done()