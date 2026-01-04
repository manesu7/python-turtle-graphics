from turtle import *
from random import *

penup()
goto(50,250)
pendown()
##white full Moon
dot(50, "white")

width = window_width()
height = window_height()

bgcolor("black")
hideturtle()
speed(0)


def draw_star (xpos, ypos):
    size = randrange(3, 10)
    penup()
    goto(xpos, ypos)
    pendown()   
    colormode(255)
    r = randrange(0,255)
    g = randrange(0,255)
    b = randrange(0,255)
    hideturtle()
    dot(size, (r,g,b))
    rgb = (r,g,b)
    dot(size, rgb)

for i in range(500):
    xpos = randrange(-width/2,width/2)
    ypos = randrange(-height/2, height/2)    
    draw_star(xpos, ypos)
    


done()
