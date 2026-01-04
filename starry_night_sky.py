from turtle import *
from random import *

penup()
goto(0, 100)
pendown()

width = window_width()
height = window_height()
print(width)
print(height)

bgcolor("black")
hideturtle()
speed(0)


def draw_star (xpos, ypos):
    size = randrange(3, 10)
    penup()
    goto(xpos, ypos)
    pendown()
    dot(size, "white")
   

for i in range(100):
    xpos = randrange(-width/2,width/2)
    ypos = randrange(-height/2, height/2)    
    draw_star(xpos, ypos)
    


##draw_star(0,0)
##
##draw_star(200,-30)
##draw_star(10,-150)


done()
