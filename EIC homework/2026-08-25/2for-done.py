from turtle import *

speed(0)  
for i in range(4):
    fd(100)
    lt(90)
# 画完一个正方形后，右转90度
rt(180)
for i in range(4):
    fd(100)
    lt(90)


exitonclick()