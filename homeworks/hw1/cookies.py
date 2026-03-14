"""
file: cookies.py
author: Zeel Patel
date: 09/15/23
section: 44
email: zeelp1@umbc.edu
description: input amount of batches of cookies and calculate the ingredient that is needed.

"""


batch_amount = int(input("how many batches of cookies do you want to make ?"))

flour = 2.25 * batch_amount
butter = 2 * batch_amount
granulated_sugar = .75 * batch_amount 
brown_sugar = .75 * batch_amount 
vanilla_extract = 1 * batch_amount
baking_soda = 1 * batch_amount
salt = 1 * batch_amount
chocolate_chip = 2 * batch_amount

print("you need:")
print(flour, "cups of flour")
print(butter, "sticks of butter")
print(granulated_sugar, "cups of granulated sugar")
print(brown_sugar, "cups of brown sugar")
print(vanilla_extract, "teaspoons of vanilla extract")
print(baking_soda, "teaspoons of baking soda")
print(salt, "teaspoons of salt:")
print(chocolate_chip, "cups of chocolate chips")

      
