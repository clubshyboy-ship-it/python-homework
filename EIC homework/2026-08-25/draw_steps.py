from turtle import *
speed(0)
shape("turtle")
pencolor("red")

unit = 50

forward(unit*4)
left(90)
forward(unit*4)
left(90)

for i in range(4):
    forward(unit)
    left(90)
    forward(unit)
    right(90)

done()