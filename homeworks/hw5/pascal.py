"""
file: pascal.py
author: zeel patel
date: 10/20/23
section:44
email: zeelp1@umbc.edu
description: For this problem you're going to take a list, and compute the next level of Pascal's triangle based on the previous level
"""
#level is a list of int contating in a level of the triangle , creating a function.
def next_level(level):
    #new list to seperate 
    new_list=[]
    new_list.append(level[0])#append first number 
    for i in range(len(level)-1):
        total = level[i + 1] + level[i]
        new_list.append(total)#append last umber 
    new_list.append(level[0])
    return new_list
if __name__== '__main__':#this will be the question output of the function
    string_new = input('what values do you want to run next_level on ? ')
    while string_new != '':
        values=[]
        for I in string_new.split():
            values.append(int(I))
        print(next_level(values))
        string_new = input('what values do you want to run next_level on? ')
