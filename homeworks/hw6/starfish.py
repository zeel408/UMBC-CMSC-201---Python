"""
File:    starfish.py
Author:  zeel patel
Date:    11/10/23
Section: 44
E-mail:  zeelp1@umbc.edu
Description:
  DESCRIPTION OF WHAT THE PROGRAM DOES
"""
def starfish(leg_list, generations):
    if generations == 0:
        return leg_list

    other_leg_list = []

    for legs in leg_list:
        if legs < 5:
            other_leg_list.append(legs + 1)
        else:
            other_leg_list.extend([1] * 5)
    return starfish(other_leg_list, generations - 1)

# funtion to count the occurance of each leg
def count_starfish(leg_list):
    leg_counts = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    for x in leg_list:
        leg_counts[x] += 1
    return leg_counts


# Test cases
print(count_starfish(starfish([1, 2, 3, 4, 5], 3)))
print(count_starfish(starfish([2, 4, 5], 10)))
print(count_starfish(starfish([5, 5, 5], 1)))
print(count_starfish(starfish([1], 20)))
print(count_starfish(starfish([5, 5, 5, 5, 5], 5)))
