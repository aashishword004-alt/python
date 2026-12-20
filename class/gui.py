# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 17:21:05 2026

@author: Admin
"""


""" 
create a student register form with name , age , class , city age must be in 
range and apply exception and city choosen  by the list 
"""

import tkinter as tk


root = tk.Tk()


def Sub():
   l =[]
   d = {}
   cl = li.curselection()
   nm = name.get()
   ct = select.get()
   ag = age.get()
   try:
       age_righ = int(ag)
   except ValueError:
       print("Invalid age")
        
   if cl and nm and ct: 
      ll = li.get(cl[0])
      d[nm] = {ct,ll,age_righ}
      l.append(d)
      print(l)
   else:
       lb = tk.Label(root,text="Please Feel the Value of Above")
       lb.grid(row=6,column=6)
       
   
lb = tk.Label(text = "Enter The Name :")
lb.grid(row=0,column=0)
name = tk.Entry()
name.grid(row=0,column=1)



lb = tk.Label(text = "Enter The Age :")
lb.grid(row=1,column=0)
age_var = tk.IntVar()
age = tk.Spinbox(from_= 7 , to_=25 , textvariable=age_var)
age.grid(row=1,column=1)

class_con = {1 :"A" , 2: "B" , 3 : "C"}
lb = tk.Label(text="Choose Class")
li = tk.Listbox()
li.grid(row=2,column=0)
for k,v in class_con.items():
 li.insert(k,v)


option = ['surat','ahmedabad','vadodara','gadhinager']
select = tk.StringVar(value=option[0])
menu = tk.OptionMenu(root,select,*option)
select.set("Select City")
menu.grid(row=3,column=1)

btn = tk.Button(root,text="Submit",command=Sub)
btn.grid(row=4,column=5)


tk.mainloop()