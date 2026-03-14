"""
file: creature_combat.py
Author: zeel patel
date: 9/18/23
section: 44
email: zeelp1@umbc.edu
description: Creatures in the  game will have two stats, power and toughness.  Power is the amount of damage that they deal and toughness is the amount of damage that they can sustain.
"""
name_first_creature=input("what is the name of the first creature? ")
power_first_creature=int(input("what is the power of the first creature? "))
toughness_first_creature=int(input("what is the toughness of the first creature?"))
name_second_creature=input("what is the name of the second creature?")
power_second_creature=int(input("what is the power of the second creature? "))
toughness_second_creature=int(input("what is the toughness of the second creature?"))
combat_one= toughness_first_creature - power_first_creature
combat_two= toughness_second_creature - power_second_creature
first_creature=print(f"The first creature ({combat_one})")
second_creature=print("The second creature ({combat_two})")
if combat_one <= 0 and combat_two <= 0 :
    results = "both the creatures die in mutual combat"
elif combat_one > 0 and combat_two <= 0 :
    results = f"{name_first_creature} has died, {name_second_creature} wins"
elif combat_two > 0 and combat_one <= 0:
    results = f"{name_second_creature} has died, {name_first_creature} wins"

else:
    result= "Both creature live to fight another day."
print(result)    
