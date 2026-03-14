"""
file: red_rover.py
author: zeel patel
date: 10/07/23
section: 44
email: zeelp1@student.hcps.org
description:In the game Red Rover, you have two teams of people.  You can add people to either team, and then you say "send Rachel on over" which means that you will transfer Rachel from the current team to the other team.  Let's say that the two teams are called "Red" and "Blue".
"""
red_team=[]
blue_team=[]
red_choice= ""
blue_choice= ""

while red_choice != "begin the game" and blue_choice != "begin the game":
    red_choice = input("Who should we add to the red team?").lower()
    if red_choice != "begin the game":
        red_team.append(red_choice)
    blue_choice = input("Who should we add to the blue team?").lower()
    if blue_choice != "begin the game":
        blue_team.append(blue_choice)

bool=True
while len(red_team) > 1 and len(blue_team) > 1:
    team="Red" if bool else "Blue"
    person= "display"
    while(person== "display"):
        person = input("Who should the "+team+" team send over?").lower()
        if person == "display":
            if(bool):
                print(", ".join(red_team))
            else:
                print(", ".join(blue_team))
        else:
            over=input("Did they make it through the line?").lower()
            if(over=="yes"):
                print(person+" stays on the "+team+" team")
            else:
                print(person+" changes to the "+("Blue" if bool else "Red")+" team")
                if(bool):
                    red_team.remove(person)
                    blue_team.append(person)
                else:
                    blue_team.remove(person)
                    red_team.append(person)
    bool = not bool

    
