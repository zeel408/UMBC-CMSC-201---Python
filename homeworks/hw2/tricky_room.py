"""
file: tricky_room.py
author : zeel patel
date: 9/22/23
section : 44
email: zeelp1@umbc.edu
"""
one=int(input("what is first number  in the combination lock? "))
two=int(input("what is the second number in the combination lock? "))

s1=input("what is position of first switch (up/down)? ")
s2=input("what is position of second switch (up/down)? ")
s3=input ("what is position of third switch (up/dowm)? ")

count=0
if s1=='up':
    count += 1
if s2=='up':
    count += 1
if s3=='up':
    count += 1

if (one+two==36) and (count==2):
    print("locked opened , access granted")
elif(one+two==36) and (count==2):
    print("not opened")
else:
    print("try again")
    
 
        
    
    
