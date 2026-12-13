import tkinter as tk

root = tk.Tk()

def sb():
   if nm.get():
     lb = tk.Label(text="Thank You ")
     lb.grid(row= 3 , column = 3)
   else :
       lb = tk.Label(text="Please Agree with Condition ")
       
       
lbl = tk.Label(root,text="Male",bg="red")
lbl.pack()

var = tk.StringVar()
nm = tk.Checkbutton(root,text="hello",variable=var)
nm.pack()

btn = tk.Button(root,text="submit" ,command=sb)
btn.pack()

tk.mainloop()