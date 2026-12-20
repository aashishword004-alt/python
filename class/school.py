# Create a registr from for student feild name , age , class and city age in 15 to 25 with expression

from  database.db import getconnection
import tkinter as tk
from tkinter import messagebox
root = tk.Tk()

db = getconnection()
cur = db.cursor()



def Submit():
    save_info = {}
    nam = name.get()
    get_class = sel_class.get()
    get_city = select_option.get()

    try:
        age_value = int(age_entry.get())
        if 10 <= age_value <= 25:
           
         if nam and age_value and get_class and get_city:
            if get_class == 'Select Class' or get_city == 'Select City':
                messagebox.showinfo("info" , 'Select right city or class')
            else:
                #save_info[nam] = {'age': age_value,'class': get_class, 'city': get_city}
                query = ''
                cur.execute()
                db.close()
                cur.close()
                lbl = tk.Label(root, text=save_info)
                lbl.grid(row=7, column=7)
         else:
                messagebox.showinfo("info", "Input Is Missing")
        
        else:
                    messagebox.showinfo("info", "Age Must Be in 10 To 25")
               
    except ValueError:
        messagebox.showerror("Error", "Please Enter the Right Age")

   

lbl = tk.Label(root, text="Student Register Form")
lbl.grid(row=0, column=8)

nm = tk.Label(root, text="Enter The Name : ")
nm.grid(row=2, column=0)
name = tk.Entry()
name.grid(row=2, column=1)

ag = tk.Label(root, text="Enter The Age :")
ag.grid(row=3, column=0)
age_entry = tk.Entry(root)
age_entry.grid(row=3, column=1)


opt = ["A", "B", "C", "D"]
sel_class = tk.StringVar(root, value=opt[0])
sel_class.set("Select Class")

drop_class = tk.OptionMenu(root, sel_class, *opt)
drop_class.grid(row=4, column=0)


option = ["Ahmedabad", "Surat", "Vadodara", "Amreli", "Rajkot"]
select_option = tk.StringVar(root, value=option[0])
select_option.set("Select City")

drop = tk.OptionMenu(root, select_option, *option)
drop.grid(row=5, column=0)

btn = tk.Button(root, text="Submit", command=Submit)
btn.grid(row=6, column=4)

tk.mainloop()
