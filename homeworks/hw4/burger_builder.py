"""
file: burger_builder.py
author: zeel patel
date: 10/02/23
section: 44
email: zeelp1@umbc.edu
description:You are tasked with building a hamburger or cheeseburger.
"""
if __name__ == "__main__":

    ingredients = []
    unique_condiments = []

    condiments_list = ["ketchup", "mustard", "mayonnaise", "relish", "onion", "tomato", "jalapenos", "mushrooms", "lettuce", "pickles"]
    meats_and_cheese = ["burger", "cheese"]

    burger_count = 0
    cheese_count = 0
    has_started = False
    is_complete = False

    print("Let's build a burger!")
    
    while is_complete == False:

        item = input("What do you want to add? ").lower()

        if not has_started:
            if item == " bottom bun ":
                has_started = True
                ingredients.append(item)
            else:
                print("You must start with the bottom bun!")
        else:

            if item in condiments_list:
                if item not in unique_condiments:
                    unique_condiments.append(item)
                ingredients.append(item)

            elif item in meats_and_cheese:
                if item == "burger":
                    burger_count += 1
                elif item == "cheese":
                    cheese_count += 1
                ingredients.append(item)

            elif item == "top bun":
                ingredients.append(item)
                is_complete = True

            else:
                print("Invalid item!")

    
    burger_type = "hamburger" if cheese_count == 0 else (f"{cheese_count}-cheeseburger")
    
    if unique_condiments:
        condiments_output = ", ".join(unique_condiments)
    else:
        condiments_output = "No Condiments"

    print(f"You have created a {burger_type} with the condiments: {condiments_output}")

    



              

    
