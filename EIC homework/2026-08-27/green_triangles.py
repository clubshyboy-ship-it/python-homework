from turtle import *

speed(0)

start = 10
end = 100
times = 10
delta = (end-start)/(times-1)
length = 100
print(delta)

for i in range(times):

    fillcolor("green")
    begin_fill()

    for j in range(3):
        forward(length)
        left(120)

    end_fill()
    forward(length)
    
    length = length - delta

done()