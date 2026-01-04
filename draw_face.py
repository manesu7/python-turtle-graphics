from turtle import *

emotion = input("Are you happy? choose:"+ " " + "s=sad or h=happy" + " ")

speed(0)
bgcolor('white')

penup()
goto(0,0)
pendown()

#face
color("red", "yellow")
begin_fill()
circle(100)
end_fill()


#left eye
penup()
goto(-30,120)
pendown()

color('red')
begin_fill()
circle(10)
end_fill()

#right eye
penup()
goto(30,120)
pendown()

color('red')
begin_fill()
circle(10)
end_fill()


#mouth
if emotion == 'h':
    penup()
    goto(-60,60)
    pendown()
    setheading(-60)
    color('red')
    circle(70,120)
elif emotion == 's':
    penup()
    goto(50,50)
    pendown()
    setheading(120)
    circle(50,120)
    


    
#--------nose holes--------
##penup()
##goto(-10,80)
##pendown()
##
##color('black')
##begin_fill()
##circle(1)
##end_fill()
##
##penup()
##goto(10,80)
##pendown()
##
##color('black')
##begin_fill()
##circle(1)
##end_fill()

hideturtle()
exitonclick()
