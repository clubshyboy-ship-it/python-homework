from turtle import *

speed(3)
unit = 50

length = 0

for i in range(5):
    left(90)
    forward(length)
    backward(length)
    right(90)
    
    penup()
    forward(unit)
    pendown()
    length = length +unit

done()



