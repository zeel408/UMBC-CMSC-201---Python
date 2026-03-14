"""
file: exceed_gauss.py
author: zeel Patel
date: 10/02/23
section: 44
email: zeelp1@umbc.edu
descripton: this program is to exceed the number that you input by calculating the Gauss Sum until the total value exceeds the inputted number. 
"""
n =int(input("what number do you want to test? "))
total=0
i=0
while total <=n:
    total+=i
    i+=1
print(f"After {i-1} iteractions, the gauss sum is {total} which exceeds (or equals up to)the number {n}")
