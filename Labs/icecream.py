"""
file: icecream.py
author: zeel patel
date: 9/25/23
section: 44
description:
"""
ice_cream_flavors=["vanilla" , "strawberry" , "chocolate"]
toppings=["caramel" , "marshmallow" , "gummi bears"]

for ice in ice_cream_flavors :
    if ice == "strawberry":
        print(" strawberry is fine on its own " )
    else:
        for ic in toppings:
            print( ice + " is tasty with " + ic ) 

       
