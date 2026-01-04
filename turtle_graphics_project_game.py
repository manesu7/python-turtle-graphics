from turtle import *

speed(0)
move_distance = 50
##orange color #D2691E
bgcolor("orange")

penup()
goto(-300,260)
write("Help the turtle reach the ocean!", font=("Courier", 18, "bold"))
pendown()


width = window_width()
height = window_height()
print(width)
print(height)

##draw the ocean
penup()
goto(200,450)
pendown()

color("blue")

begin_fill()
goto(500, 450)
goto(500, -450)
goto(200, -450)
goto(200, 450)
end_fill()

##setup the turtle character
penup()
goto(-200,0)
shape("turtle")
color("green")

def move_up ():
    setheading(90)
    forward(move_distance)
    check_goal()


def move_down ():
    setheading(270)
    forward(move_distance)
    check_goal()

def move_left ():
    setheading(180)
    forward(move_distance)
    check_goal()

def move_right ():
    setheading(0)
    forward(move_distance)
    check_goal()
   

def check_goal ():
    if xcor() > 200:
        hideturtle()
        color("white")
        write("YOU WIN!", font=("Courier", 20, "bold"))
        onkey(None, "UP")
        onkey(None, "Down")
        onkey(None, "Left")
        onkey(None, "Right")

##connect the move fuctions to keyboard
onkey(move_up, "Up")
onkey(move_down, "Down")
onkey(move_left, "Left")
onkey(move_right, "Right")

listen()

done()
