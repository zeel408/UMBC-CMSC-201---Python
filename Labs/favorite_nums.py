def print_favorite_numbers(who, favorites):
    if who in favorites:
        print(favorites[who])
    else:
        print(f"{who} not in dictionary")
    
    """
    :param who: this is a string, representing a person in our dictionary
    :param favorites: the favorite numbers dictionary
    :return: None
    """
    
    pass


def add_favorite_number(who, number, favorites):
    number_in = False
    for key in favorites:
        if number in favorites[key]:
            number_in=True 
            print(f'{number} was found in {key}')
    if not(number_in):
        if who in favorites:
            favorites[who].append(number)
            print(f'{number} was added to {who}')
        else:
            favorites[who] =[]
            favorites[who].append(number)
            print(f'{number} was added to {who}')
    
    
    """
    :param who: add "who" to the dictionary if they're not already there and give them a blank list
            otherwise, add the number to their favorites list if the number isn't already in someone's list.
    :param number: the number to add
    :param favorites: the favorites dictionary
    :return: None (dictionaries are mutable, so you don't need to return it to modify it)
    """
    pass


if __name__ == '__main__':
    favorites = {}
    in_string = input('What do you want to do (add favorite number), print favorite numbers for <person>, or quit? ')
    while in_string.strip().lower() != 'quit':
        if in_string.strip().lower().startswith('print favorite numbers for'):
            print_favorite_numbers(in_string.strip().split()[-1], favorites)
        if len(in_string.split()) == 2:
            who, num = in_string.split()
            num = int(num)
            add_favorite_number(who, num, favorites)

        in_string = input('What do you want to do (add favorite number), or quit? ')
