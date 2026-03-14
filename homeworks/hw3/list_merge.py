"""
File: list_merge.py
Author: Zeel
Date:9/29/23
Section: 44
E-mail: zeelp1@umbc.edu
Description:
 Our goal is to merge two lists
"""


list1= []
list2= []
merged= []
elements =int (input("How many elements do you want in each list?"))
for i in range (elements):
  value1= input ("What do you want to put in the first list?")
  list1.append(value1)
for i in range (elements):
  value2 = input ("What do you want to put in the second list?")
  list2.append(value2)
i=0
for i in range (elements):
  merged.append(list1[i])
  merged.append(list2[i])
print(f"The first list is: {list1}")
print(f"The second list is: {list2}")
print(f"The merged list is: {merged}")
