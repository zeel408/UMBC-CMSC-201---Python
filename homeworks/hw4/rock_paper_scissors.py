"""
file: rock_paper_scissors.py
auhtor: zeel Patel
date: 10/4/23
section :44
email : zeelp1@umbc.edu
descripton: Rock paper scissor game
"""
import sys
from random import choice, seed

if len(sys.argv) >=2 :
    seed(sys.argv[1])

if __name__ =="__main__":
    user_choice=input("enter rock, paper, scissors to play , STOP to end. " ).lower()

    while user_choice != "stop":
      if user_choice == "rock" or user_choice == "paper" or user_choice == "scissors":
        the_choice=choice(["rock", "paper", "scissors"])
        if user_choice==the_choice:
            print(f"both {user_choice}, there is a tie.")
        elif user_choice=="rock":
            if the_choice=="scissors":
                print("rock crushes scissors, you win.")
            elif the_choice == "paper":
                print("paper covers rock, you lose.")
        elif user_choice == "paper":
            if the_choice=="rock":
                print("paper covers rock, you win.")
            elif the_choice == "scissors":
                print("scissors cut paper, you lose.")
        elif user_choice == "scissors":
            if the_choice == "rock":
                print ("rock crushes scissors, you Lose.")
            elif the_choice == "paper":
                print("scissors cut paper, you win.")
      user_choice = input("Enter rock, paper,or scissors to play, stop to end.").lower()

