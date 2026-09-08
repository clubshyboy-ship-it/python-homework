import tkinter as tk
from tkinter import messagebox
import base64

def _b(s):
    return base64.b64decode(s).decode('utf-8')

_x1 = _b("Y2hvdWNoZW4=")
_x2 = _b("Y2hlbg==")
_x3 = _b("Z3VpY2hlbg==")
_x4 = _b("aHVhc2h1bg==")
_y1 = _b("56aB5q2i6L6T5YWl5LmQ5a2Q77yM572a5qy+5LiA5Y2D")
_y2 = _b("6L+Z5piv5piK5b+X5ZKM5rak57q255qE5aSn5Z2d")
hidden = _b("5oiR54ix5L2g")
# -----------------------------

def calculate():
    text = entry.get()
    if any(w in text.lower() for w in [_x1, _x2, _x3]):
        messagebox.showerror("!", _y1)
        return
    if _x4 in text.lower():
        messagebox.showinfo("?", _y2)
        return
    try:
        result = eval(text)
        label_result.config(text="结果：" + str(result))
        root.after(500, lambda: messagebox.showinfo("计算结果", hidden))
    except:
        messagebox.showerror("错误", "输入无效")

root = tk.Tk()
root.title("简易计算器")
root.geometry("300x200")

entry = tk.Entry(root, width=20)
entry.pack(pady=10)

btn = tk.Button(root, text="=", command=calculate)
btn.pack()

label_result = tk.Label(root, text="结果：")
label_result.pack()

root.mainloop()