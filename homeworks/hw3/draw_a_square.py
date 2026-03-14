"""
File: draw_a_square.py
Author: Zeel
Date:09/29/23
Section: 44
Email:zeelp1@umbc.edu
Desription:
  Ask for a size and then draw a "square grid" of stars and spaces.
"""

size= int(input ("Whta is the size of the square that we want to draw"))
stars =[]
length = size - 2
new_line = []
width = []
for i in range (size):
  stars.append("*")
  print(stars[i], end = "")
print("")
for i in range (length):
  new_line.append("*")
  print(new_line[i], end = "")
  for i in range(length):
   width.append(" ")
   print(width[i], end = "")
  print("*")
for i in range (size):
   stars.append("*")
   print(stars[i], end = "")
print("")

