"""
File:    how_deep.py
Author:  zeel patel
Date:    11/10/23
Section: 44
E-mail:  zeelp1@umbc.edu
Description:
  DESCRIPTION OF WHAT THE PROGRAM DOES
"""
def how_deep(list_struct): # calculation of structre
    if not list_struct:
        return 1  # Depth of an empty list is 1

    max_depth = 0
    for sublist in list_struct:
        depth = how_deep(sublist) # recurive
        max_depth = max(max_depth, depth)

    return max_depth + 1  # Adding 1 for the current level


import random

def make_list_structure(max_depth, p=0.8):
    if max_depth and random.random() < p:
        new_list = []
        for _ in range(5):
            sub_list = make_list_structure(max_depth - 1, p * 0.9)
            if sub_list is not None:
                new_list.append(sub_list)
        return new_list
    return None

if __name__ == '__main__':
    print(how_deep([[[], [], [], [[[]]]], []]))
    print(how_deep([]))
    print(how_deep([[], []]))
    print(how_deep([[[]], [], [[]], [[[]]]]))
    print(how_deep([[[[], [[]], [[[]]], [[[[]]]]]]]))
    print(how_deep([[[], []], [], [[], []]]))
