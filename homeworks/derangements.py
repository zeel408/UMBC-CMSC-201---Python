"""
File:    derangements.py
Author:  zeel patel
Date:    11/10/23
Section: 44
E-mail:  zeelp1@umbc.edu
Description:Dn is the number of derangements of a set of elements is the number of ways to permute the elements (rearrange them) so that the elements are not fixed in their positions.  
"""
def derangement(n): # function code
    if n == 0:
        return 1
    elif n == 1:
        return 0
    else:
        return n * derangement(n - 1) + ((-1) ** n)

# Test Driver
if __name__ == '__main__':
    for i in range(20):
        print(i, derangement(i))


