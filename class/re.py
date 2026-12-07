# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 22:10:17 2026
# 1. Write a Python program to find the first digit in a given string using re.search().

import re

st = " 1 3434 433jcncuvuv nvolivn"

d = re.findall(r"\d",st)

print(d)

@author: Admin
"""
""" 3. Write a Python program to check whether a string starts with the word "Python" using re.match().
 """

import re 

t = "thon is start"

n = re.findall(r'^Python',t)

if n:
    print("yes")
else:
    print("no")


