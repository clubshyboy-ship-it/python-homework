# from turtle import *

# fd(100)
# rt(90)
# fd(100)
# rt(90)
# fd(100)
# rt(90)
# fd(100)


# import turtle
# t = turtle.Turtle(); t.speed(0); turtle.bgcolor('black')
# colors = ['red','orange','yellow','green','blue','purple']
# for i in range(360):
#     t.pencolor(colors[i % 6]); t.width(i/100 + 1)
#     t.forward(i); t.right(59)
# turtle.done()

# import turtle
# t = turtle.Turtle(); t.speed(0); t.left(90)
# def tree(l):
#     if l > 5:
#         t.forward(l); t.right(20); tree(l-15)
#         t.left(40); tree(l-15); t.right(20); t.backward(l)
# tree(75)
# turtle.done()

import turtle
t = turtle.Turtle(); t.speed(0)
def koch(l, n):
    if n == 0: t.forward(l); return
    for a in [0, 60, -120, 60]: t.left(a); koch(l/3, n-1)
for _ in range(3): koch(300, 4); t.right(120)
turtle.done()


# 点击窗口关闭程序
exitonclick()
