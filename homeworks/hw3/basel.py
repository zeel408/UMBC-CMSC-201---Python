"""
file: basel.py
author: zeel patel
date: 9/25/23
section: 44
email: zeelp1@umbc.edu
description: it's an infinite sum so we cannot actually use a computer to sum it without stopping at some point.  Ask the user how far they want to go, and calculate the sum up to that point.  For instance, if they ask for 5 terms we want to add up 1/1 + 1/4 + 1/9 + 1/16 + 1/25.  
"""
start = 0 
basel=int(input("what is the number of terms you want to sum?"))
for one  in range(basel) :
    one += 1
    fraction= 1/(one**2)
    start += fraction
print("The approximation for 100 terms is" , start)


          

