"""
file: distance.py
auhtor: zeel patel
date: 09/15/23
section: 44
email: zeelp1@umbc.edu
description : calculate out distance formula
"""
import math  
x1 = float(input("enter x1: "))
y1 = float(input("enter y1: "))
x2 = float(input("enter x2: "))
y2 = float(input("enter y2: "))

distance =math.sqrt((x2-x1)**2 + (y2-y1)**2)
print(f"the distance between ({x1},{y1}) and ({x2},{y2}) is {distance}")
