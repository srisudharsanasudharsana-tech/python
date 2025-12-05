import tkinter as tk
root=tk.Tk()
def add():
    try:
        num1=int(entry1.get())
        num2=int(entry2.get())
        num3=num1+num2
        result.set(f"{num3}")
    except ValueError:
        result.set("invalid character")
def sub():
    try:
        num1=int(entry1.get())
        num2=int(entry2.get())
        num3=num1-num2
        result1.set(f"{num3}")
    except ValueError:
        result1.set("invalid character")
def mul():
    try:
        num1=int(entry1.get())
        num2=int(entry2.get())
        num3=num1*num2
        result2.set(f"{num3}")
    except ValueError:
        result2.set("invalid character")
def div():
    try:
        num1=int(entry1.get())
        num2=int(entry2.get())
        num3=num1/num2
        result3.set(f"{num3}")
    except ZeroDivisionError:
        result3.set("invalid character")
def mod():
    try:
        num1=int(entry1.get())
        num2=int(entry2.get())
        num3=num1%num2
        result4.set(f"{num3}")
    except ValueError:
        result4.set("invalid character")
def fdiv():
    try:
        num1=int(entry1.get())
        num2=int(entry2.get())
        num3=num1//num2
        result5.set(f"{num3}")
    except ValueError:
        result5.set("invalid character")


root.title("ATM")
root.geometry("800x800")
tk.Label(root,text="enter the 1st value").grid(row=0,column=0)
entry1=tk.Entry(root)
entry1.grid(row=0,column=1)
tk.Label(root,text="enter the 2nd value").grid(row=1,column=0)
entry2=tk.Entry(root)
entry2.grid(row=1,column=1)
result=tk.StringVar()
tk.Button(root,text="add",command=add).grid(row=2,column=0)
tk.Label(root,textvariable=result).grid(row=3,column=0)
result1=tk.StringVar()
tk.Button(root,text="sub",command=sub).grid(row=2,column=1)
tk.Label(root,textvariable=result1).grid(row=3,column=1)
result2=tk.StringVar()
tk.Button(root,text="mul",command=mul).grid(row=2,column=3)
tk.Label(root,textvariable=result2).grid(row=3,column=3)
result3=tk.StringVar()
tk.Button(root,text="div",command=div).grid(row=2,column=5)
tk.Label(root,textvariable=result3).grid(row=3,column=5)
result4=tk.StringVar()
tk.Button(root,text="mod",command=mod).grid(row=2,column=6)
tk.Label(root,textvariable=result4).grid(row=3,column=6)
result5=tk.StringVar()
tk.Button(root,text="fdiv",command=fdiv).grid(row=2,column=7)
tk.Label(root,textvariable=result5).grid(row=3,column=7)
root.mainloop()\
