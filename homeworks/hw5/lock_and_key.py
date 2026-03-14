"""
file: lock_and_key.py
author: zeel Patel
date: 10/20/23
section:44
email: zeelp1@umbc.edu
description: Inside this file create a function with the following definition (there are no spaces in the variable/function names– those are underscores):
"""
def lock_and_key(key_cuts, lock_pinning, minimum):
    lower = 6 - minimum
    upper = 6 + minimum
    if len(lock_pinning) == len(key_cuts):
        flag= True
        for i in range(len(key_cuts)):
            c= key_cuts[i]# c is  cuts 
            p = lock_pinning[i]#p is pinning
            m= minimum
            if lower<= key_cuts[i] + lock_pinning[i] <= upper:# this is the equation 
                flag= True
                return True
            else:
                return False
    return False        
if __name__=="__main__":
    if lock_and_key ([2.1, 3.5, 2.7], [4.1, 2.5, 3.2], .25):
        print('unlocked')
    else:
        print('still locked')

    if lock_and_key ([2.1, 3.5, 2.7, 1.7], [4.1, 2.5, 3.2], 0.25):
        print ('unlocked')
    else:
        print('still locked')
    if lock_and_key ([2.1, 3.5, 2.7, 1.7], [4.1, 2.5, 3.2, 3.2], 0.25):
        print('unlocked')
    else:
        print('still locked') 
                 
