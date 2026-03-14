"""
file: leap_year.py
author:zeel
date: 09/22/23
section:44
emial: zeelp1@umbc.edu
"""
year= int(input("enter a year to check if its a leap year"))
if year % 4==0:
    if year % 100==0:
        if year % 400==0:
            print(f"{year} is a leap year")
        else:
            print(f"{year} is not a leap year")
    else:
        print(f"{year} is a leap year.")
else:
    print (f"{year} is not a leap year.")

    
