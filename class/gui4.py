import tkinter as tk
from tkinter import messagebox


def onsubmit():
    n = name.get()
    ag = age.get()
    g = r1.get()
    selected = li.curselection()
    if selected:
        l = li.get(selected[0])
        messagebox.showinfo("info", "User data")
        lb = tk.Label(root, text="User Data", bg='blue').grid(row=6, column=1)
        lb = tk.Label(root, text=n).grid(row=7, column=0)
        lb = tk.Label(root, text=ag).grid(row=7, column=1)
        lb = tk.Label(root, text=g).grid(row=7, column=2)
        lb = tk.Label(root, text=l).grid(row=7, column=3)
    else:
        messagebox.showerror("info", "Please select Division")


root = tk.Tk()

nl = tk.Label(root, text="Enter the Name", width=25).grid(row=0, column=0)
ag = tk.Label(root, text="Enter the Age", width=25).grid(row=1, column=0)

name = tk.Entry(root)
age = tk.Entry(root)

name.grid(row=0, column=1)
age.grid(row=1, column=1)

c1 = tk.IntVar()
tk.Checkbutton(root, text="I Agree with the condition",
               variable=c1).grid(row=4, column=0)

r1 = tk.StringVar(value="M")
tk.Radiobutton(root, text="Male", variable=r1, value="M").grid(row=3, column=0)
tk.Radiobutton(root, text="Female", variable=r1,
               value="F").grid(row=3, column=1)

li = tk.Listbox(root)
li.grid(row=3, column=2)
li.insert(1, "Div A")
li.insert(2, "Div B")
li.insert(3, "Div C")

btn = tk.Button(root, text="Submit", command=onsubmit)
btn.grid(row=5, column=3)


tk.mainloop()
