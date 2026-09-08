from turtle import *

speed(3)
shape("turtle")
rainbow = ["red","orange","yellow","green","blue","indigo","violet"]
pencolor("red")


begin_fill()
for i in range(6):
    fillcolor(rainbow[i])
    begin_fill()
    fd(200)
    rt(30*i)
    fd(50)
    home()
    back(1)
    end_fill()
end_fill()
done()