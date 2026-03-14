"""
file: robot_test.py
author: zeel patel
section: 44
date: 9/18/23
description:In the near future, when our robot overlords come to power, we must prepare to pass various tests to ensure that we can pass as robots instead of humans.  

"""
robot_human=input("are you a robot, or a human? ")
if robot_human=="human":
    print("Humans must be destroyed!")
elif robot_human=="robot":
    print("administer the test!")
    print(" which of the following do you perfer?")
    print(" A cute (puppy)")
    print("a (flower) from the sweetie")
    print(" a large properly formatted ( data file). ")
    choose_input=input("choose")
    if choose_input=="puppy" :
        print("get the intruder! get the humanoid!")
    elif choose_input=="flower":
        print("That is acceptable, pass on mechanical friend. " )
    elif choose_input=="data file":
        print("very good, you are a robot of some esteem")
        
