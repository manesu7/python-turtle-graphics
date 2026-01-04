from turtle import *
##Sum of Interior Angles = (n−2) × 180°
##
##Each Angle (of a Regular Polygon) = (n−2) × 180° / n
##Shape	       Sides	    Sum of
##                     Interior Angles	Each Angle
##Triangle	3	180°	        60°
##Quadrilateral	4	360°		90°
##Pentagon	5	540°		108°
##Hexagon 	6	720°	        120°
##Heptagon
##(or Septagon)	7	900°		128.57
##Octagon  	8	1080°		135°
##Nonagon       9	1260°		140°
##

def move_and_turn (distance, angle):
    forward(distance)
    right(angle)

####draw a square
##move_and_turn(100,90)
##move_and_turn(100,90)
##move_and_turn(100,90)
##move_and_turn(100,90)
####or using loop
##for i in range(1,5):
##    move_and_turn(100,90)
##
##    
####draw octagon, n = 8
##move_and_turn(100,45)
##move_and_turn(100,45)
##move_and_turn(100,45)
##move_and_turn(100,45)
##move_and_turn(100,45)
##move_and_turn(100,45)
##move_and_turn(100,45)
##move_and_turn(100,45)
    
##
####or draw octagon using loop
##n=8
##for i in range(1,n+1):
##    move_and_turn(100,45)


##draw pentagon, n = 5
move_and_turn(100,72)
move_and_turn(100,72)
move_and_turn(100,72)
move_and_turn(100,72)
move_and_turn(100,72) 


##or draw pentagon using loop
n=5
for i in range(1,n+1):
    move_and_turn(100,72)


##draw hexagon using loop
n=6
for i in range(1,n+1):
    move_and_turn(100,60)

##draw triangle using loop
n=3
for i in range(1,n+1):
    move_and_turn(100,120)
    

exitonclick()



