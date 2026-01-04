from turtle import *

speed(0)
setup(800,500)

penup()
goto(-400,93)
pendown()

bgcolor("red")

#green rect
color("blue")
begin_fill()
forward(800)
right(90)
forward(167)
right(90)
forward(800)
end_fill()


left(90)

# red rectangle
color("orange")
begin_fill()
forward(167)
left(90)
forward(800)
left(90)

forward(167)
end_fill()





hideturtle()
