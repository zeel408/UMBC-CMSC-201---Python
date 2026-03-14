"""
file: gandalf.py
author: zeel patel
date: 9/18/23
section: 44
description :Let's make a guessing game to determine which character 'you are' in Lord of the Rings. 
"""
race=input("Which race are you?")
if race=="human" :
     king=input("are you the king of Gondor").lower()
     if king=="yes":
         print("your the son of Aragorn")
     else:
        frodo=input("have you tried to take the ring from frodo?")
        if frodo=="yes":
            print("you are Boromir")
        elif frodo== "no":
            print("you are Theoden, probably")
elif race == "elf":
    matrix=input("were you in the matrix?")
    if matrix== "yes":
        print("your'e Elrond.")
    elif matrix== "no":
         print("your legolas")
elif race== "maiar":
    good_evil=input("are you good or evil")
    if good_evil== "good" :
        print("your gandalf")
    elif good_evil== "evil" :
        one_ring=input("did they forged the one ring")
        if one_ring== "yes" :
            print("your'e sauron")
        elif one_ring=="no" :
            print("your'e saruman")
elif race== "hobbit" :
    ring =input("do you carry the one ring")
    if ring== "yes" :
        print("your'e frodo baggins")
    elif ring== "no" :
        print(" your either merry or pippin")
elif  race == "dwarf" :
    print("they are Gimli son of Gloin")
else :
    print("your'e an orc")
    
