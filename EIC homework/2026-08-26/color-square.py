from turtle import *
colors = ['lime','teal','aqua', 'navy']
# Set the width to 5
pensize(5)
for i in range(4):
    pencolor(colors[i])
    forward(100)
    left(90)

#那个点击窗口关闭的函数
exitonclick()
done()
