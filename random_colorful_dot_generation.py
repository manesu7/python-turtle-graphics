##random colorful dot
from turtle import *
from random import *


colormode(255)

r = randrange(0,255)
g = randrange(0,255)
b = randrange(0,255)

hideturtle()
dot(20, (r,g,b))
