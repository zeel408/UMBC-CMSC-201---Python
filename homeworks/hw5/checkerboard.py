"""
file: checkerboard.py
author:zeel patel
date: 10/20/13
section:44
email: zeelp1@umbc.edu
description:Your goal will be to draw a checkerboard pattern where you alternate symbols that are passed as arguments.  For instance if the size is 5 and the symbols are 'a' and 'b':
"""
# this is the function 
def checkerboard(size, symbol_1, symbol_2):
    for i in range(size):
        i += 1
        if i % 2:
            for I in range(size):#the grid of how big / how many lines 
                I += 1
                if I % 2:
                    print(symbol_1, end="")
                else:
                    print(symbol_2, end="")
            print()
        else:
             for I in range(size):
                if I % 2:
                    print(symbol_1, end="")
                else:
                    print(symbol_2, end="")
             print()        
    
if __name__ == '__main__': # the output i made two questions for two symobols
    size = int(input("what size do you want? "))
    symbol_1 = input("what is the first symbol you want? ")
    symbol_2 = input("what is the second symbol you want? ")
    print(checkerboard(size,symbol_1, symbol_2))
    
# the output will be in checked form of what ever the user input is 
