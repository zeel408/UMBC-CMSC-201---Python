"""
File:         FILENAME.py
Author:       Zeel Patel 
Date:         10/02/2023
Section:      44
E-mail:       zeelp1@umbc.edu
Description:  YOUR DESCRIPTION GOES HERE AND HERE
              YOUR DESCRIPTION CONTINUED SOME MORE
"""


def sum_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total     
    """
    Sums a list of integers
    :param numbers: a list of integers
    :return: the sum of the integers in numbers
    """


def get_string_lengths(strings):
    list_length=[]
    for string in strings:
        list_length.append(len(string))
    return list_length
    """
    Given a list of strings, return a list of integers representing
    the lengths of the input strings
    :param strings: a list of strings
    :return: a list of integers representing the lengths of the input strings
    """


def get_names():
    name = []
    names= input("enter a name , STOP to stop")
    while names != "STOP":
        name.append(names)
        names= input("enter a name,  stop to Stop ")
    return name
    """
    Asks the user for a list of names
    :return: a list of strings for the names the user entered
    """


if __name__ == '__main__':
    kitties = [
        "Jules",
        "Stubby",
        "Tybalt",
        "Scooter",
        "KC",
        "Garfield",
        "Bucky"
    ]
    print(sum_list(get_string_lengths(kitties)))

    # print the sum of the lengths of the strings in kitties


    puppers = [ 
        "Charlie",
        "Chuck",
        "Chuckadero",
        "Char",
        "Charmander",
        "Charles, Lord of Hearts, King of Snuggles"
    ]
    print(sum_list(get_string_lengths(puppers)))
    # prints the sum of the lengths of the strings in puppers

    # gets names from the user and reports how many letters are in all the names
    print(sum_list(get_string_lengths(get_names())))
    
