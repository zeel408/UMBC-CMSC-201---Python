"""
File:    ab_equality.py
Author:  zeel patel
Date:    11/10/23
Section: 44
E-mail:  zeelp1@umbc.edu
Description:
  DESCRIPTION OF WHAT THE PROGRAM DOES
"""

def a_and_b(n, k, current):
    if n == 0:
        print(current)
        return
    a_and_b(n - 1, k, current + 'a')   # recursive case
    a_and_b(n - 1, k, current + 'b')


def ab_equal(n, k, current): # base case
    if n == 0 and k == 0:
        print(current)
        return
    elif n == 0:
        return

    ab_equal(n - 1, k + 1, current + 'a')
    ab_equal(n - 1, k - 1, current + 'b')


# main 
if __name__ == '__main__':
    length = int(input('what length do you want to run? : '))
    ab_equal(length, 0 , '')
