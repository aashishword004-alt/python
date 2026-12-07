# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 21:29:23 2026

@author: Admin
"""

"""

marks = {"Amit": 78, "Bela": 92, "Chirag": 65, "Divya": 88}
# List out the students who have scored more than 80 marks in descending order

d = {}
for i , v in marks.items():
    if v > 80:
        d[i] = {v}        
print(d)


Find out he higested price of the vehicle available for rent
"""

v= {
    101: ["Swift", "Car", 1800, "Available"],
    102: ["Activa", "Scooter", 700, "Rented"],
    103: ["Creta", "Car", 2500, "Available"],
    104: ["Bullet", "Bike", 1200, "Available"]
}

d = {}
mx = 0
for i,v in v.items():
    if v[2] > mx:
        mx = v[2]
        d = { i :v}
        
print(d)


    



