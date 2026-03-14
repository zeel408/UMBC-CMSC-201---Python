"""
file: quasi_palindrome.py
author: zeel patel
date: 10/19/23
section: 44
email: zeelp1@umbc.edu
description: A palindrome is a word spelled the same forwards and backwards, for instance "racecar" or "tacocat" which of course is a real word.
"""
def quasi_palindrome(word, errors):# function to call this whole code 
    counter=0# errors counted 
    words= words.lower()
    i, n = 0, len(words) - 1
    while i < n:
        if words[i] != words[n]: #n is number of errors with the index 
            counter += 1
        i += 1
        n -= 1
    return counter<= errors # counts asscosiated with errors 
def main():# another function for the output 
    while True:
        words=input("what word do you want to check? ")
        if words.lower() == "quit":
            break
            errors=int(input("how many errors do you want to allow?"))
        if quasi_palindrome(words, errors):
            print(f"its was a {errors}-quasi_palindrome!")
        else:
            print(f"it was not a {errors}-quasi_palindrome!")
            # errors being checked throughout
if __name__=="__main__":
    main()
# run the code 
