# Create a registr from for student feild name , age , class and city age in 15 to 25 with expression 

import tkinter as tk
from tkinter import messagebox
root = tk.Tk()


def Submit():
   nam = name.get()
   print(nam)
   if nam:
          lbl = tk.Label(root,text=nam)
          lbl.grid(row=7,column=7)
   else:

      messagebox.showerror("Error","Input Is Missing")




lbl = tk.Label(root,text="Student Register Form")
lbl.grid(row=0,column=8)

nm = tk.Label(root,text="Enter The Name : ")
nm.grid(row=2,column=0)
name = tk.Entry()
name.grid(row=2,column=1)

ag = tk.Label(root,text="Enter The Age :")
ag.grid(row=3,column=0)
age = tk.Spinbox(root,from_=15,to_=25)
age.grid(row=3,column=1)


opt = ["A","B","C","D"]
sel_class = tk.StringVar(root)
sel_class.set("Select Class")

drop_class = tk.OptionMenu(root,sel_class,*opt)
drop_class.grid(row=4,column=0)


option = ["Ahmedabad","Surat","Vadodara","Amreli","Rajkot"]
select_option = tk.StringVar(root)
select_option.set("Select City")

drop = tk.OptionMenu(root,select_option,*option)
drop.grid(row=5,column=0)

btn = tk.Button(root,text="Submit",command=Submit)
btn.grid(row=6,column=4)

tk.mainloop()