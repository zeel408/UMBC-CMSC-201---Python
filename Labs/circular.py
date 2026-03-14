"""
file:circular.py
author: zeel Patel
date: 10/6/23
email:zeelp1@umbc.edu
description: count of roations:
"""
user_string=input("enter a string? ").lower()
no_whitespace= user_string.strip().split()
new_string=''.join(no_whitespace)
print(new_string)
count= 0
rotate =False  
for i in range(1, len(new_string)):
    second_string= new_string [int(len(new_string))-i:] + new_string[:int(len(new_string))-i]
    count+= 1
    if second_string == new_string:
        print(f'{second_string} is a rotaion with offset {count}')
        rotation =True
if rotate ==False:
    print('there are no rotations of the string')

    
