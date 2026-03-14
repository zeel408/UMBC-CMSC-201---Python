"""
File:    binary.py
Author:  zeel patel
Date:    11/10/23
Section: 44
E-mail:  zeelp1@umbc.edu
Description:
  DESCRIPTION OF WHAT THE PROGRAM DOES
"""
#
def binary(number):
    if number == 0:
        return '0'
    else:
        return binary(number // 2) + str(number % 2) # recurive cae

# Test Driver
if __name__ == '__main__':
    x = int(input('Tell me number: '))
    while x != -1:
        print(f'0b{binary(x)} {bin(x)}')
        x = int(input('Tell me number: '))
