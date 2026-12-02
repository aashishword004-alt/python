import tkinter as tk

def Red():
    lbl = tk.Label(text="Red Color button" , bg="red")
    lbl.pack()

root = tk.Tk()

btn = tk.Button(text="clicl",command=Red)
btn.pack()

tk.mainloop()