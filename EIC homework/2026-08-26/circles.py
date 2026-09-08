from turtle import *
from math import *

# 让程序感知 DPI，避免 Windows 高分屏缩放把窗口放大（不改系统设置）
try:
    from ctypes import windll
    windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

speed(0)
shape("turtle")
bgcolor("black")

# 控制窗口大小（和别人的看起来一致）
setup(width=600, height=900, startx=None, starty=None)

pensize(1)

rainbow = ["red","orange","yellow","green","blue","indigo","violet"]
for i in range(23):
    pensize(1)  # 固定线宽，不再随 i 变粗
    fillcolor(rainbow[i % len(rainbow)])
    begin_fill()
    circle(200-i*10)
    end_fill()
    # rt(100)

done()
