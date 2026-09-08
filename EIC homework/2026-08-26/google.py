from turtle import *
color = ["green","blue","red","orange"]
pensize(10)
d = 25

# 把起点移到左上方，让整个图形居中可见
penup()
goto(-250, 250)
pendown()

for i in range(3):
    r = 200 - 2*i*d          

    for j in range(4):       
        fd(r)
        rt(90)

   
    penup()
    fd(d)                  
    rt(90)
    fd(d)                  
    lt(90)                  # 转回来重新朝右！
    pendown()

done()
