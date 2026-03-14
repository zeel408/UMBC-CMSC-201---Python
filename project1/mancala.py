"""
file: mancala.py
author: zeel patel
date: 11/1/23
section: 44
email:zeelp1@umbc.edu
description : making a mancala game in a visual descripton
like printing the board and having the players move etc. basically
we will be moving the stones as the players ask us too there will be cups and pits = mancala

"""
# what the board consist of
BLOCK_WIDTH = 6
BLOCK_HEIGHT = 5
BLOCK_SEP = "*"
SPACE = ' '
NUM_CUPS = 6
# displaying the rules first before putting the dispaly functions 
# printing the names / asking the players what there names are
def get_player():
   player_1 = input("please say your name : ")
   player_2 =input("please say your name : ")
   return [player_1, player_2]

# rules for how taking turn works
def take_turn(player, cups, turns):
    first_turn=int(input(player[turns] + " what cup woudl you like to move? ")) # player choosing a cup
    while cups[first_turn]== 0 or not (first_turn in range (1,7) or first_turn in range (8,14)):
        first_turn =int(input(player[turns]+ " please enter a valid cup : "))
    stones = cups[first_turn]
    cups[first_turn]=0
    while stones > 0:
        first_turn = (first_turn +1) %14 # math for the stones being moved is below
        stones -= 1
        cups[first_turn] += 1
    if (first_turn == 0 or first_turn == 7 ) and not win(cups):
        print(" your last stone landed in mancala ")
        display(cups, player)
        take_turn(player, cups, turns) # this was the code to say if the player got it in the pit and if they go again

    pass
def display(cups, players): # how the board should be displayed like the layout
    top=[] # what the top part of the board looks like
    for i in range(1,7):
        x = ['cup', str(i), 'stones', str(cups[i]), ""]
        top.append(x)
    bottom = [] # what the bottom half of the board looks like
    for i in range(13, 7, -1):
        x = ["Cup", str(i), "Stones", str(cups[i]), ""]
        bottom.append(x)
    mancala_a = ["", "", "", str(players[1]), "", "", "", "Stones", str(cups[0]), "", ""]
    for i in range(len(mancala_a)):
        mancala_a[i] = (mancala_a[i][0:BLOCK_WIDTH]).rjust(BLOCK_WIDTH)

    mancala_b = ["", "", "", str(players[0]), "", "", "", "Stones", str(cups[7]), "", ""]
    for i in range(len(mancala_a)):
        mancala_b[i] = (mancala_b[i][0:BLOCK_WIDTH]).rjust(BLOCK_WIDTH)

    draw_board(top, bottom, mancala_a, mancala_b)

def run_game(): # giving variables to names , cups and turns when running the game
   """
   Function in charge of running the game
   """
   name = get_player()
   cups = [0, 4, 4, 4, 4, 4, 4, 0, 4, 4, 4, 4, 4, 4]
   turn = 0


   while not win(cups): # if the stone lands in the cup they go again if not end turn
       display(cups, name)
       take_turn(name, cups, turn)
       if turn == 0:
           turn = 1
       elif turn == 1:
           turn = 0


   if cups[7] > cups[0]: # how someone wins/ print statment
       print(name[0], "has won!")
   elif cups[0] > cups[7]:
       print(name[1], "has won!")
   else:
       print("It's a tie!")


def win(cups): # this is a function for the winner
    top_row = True
    bottom_row = True

    for i in range(1, 7):
        if cups[i] != 0:
            top_row = False
    for i in range(8, 14):
        if cups[i] != 0:
            bottom_row = False
    return bottom_row or top_row

def draw_board(top_cups, bottom_cups, mancala_a, mancala_b):
   """
   draw_board is the function that you should call in order to draw the board.
       top_cups and bottom_cups are lists of strings.  Each string should be length BLOCK_WIDTH and each list should be of length BLOCK_HEIGHT.
       mancala_a and mancala_b should be 2d lists of strings.  Each string should be BLOCK_WIDTH in length, and each list should be 2 * BLOCK_HEIGHT + 1


   :param top_cups: This should be a list of strings that represents cups 1 to 6 (Each list should be at least BLOCK_HEIGHT in length, since each string in the list is a line.)
   :param bottom_cups: This should be a list of strings that represents cups 8 to 13 (Each list should be at least BLOCK_HEIGHT in length, since each string in the list is a line.)
   :param mancala_a: This should be a list of 2 * BLOCK_HEIGHT + 1 in length which represents the mancala at position 7.
   :param mancala_b: This should be a list of 2 * BLOCK_HEIGHT + 1 in length which represents the mancala at position 0.
   """
   board = [[SPACE for _ in range((BLOCK_WIDTH + 1) * (len(top_cups) + 2) + 1)] for _ in range(BLOCK_HEIGHT * 2 + 3)]
   for p in range(len(board)):
       board[p][0] = BLOCK_SEP
       board[p][len(board[0]) - 1] = BLOCK_SEP


   for q in range(len(board[0])):
       board[0][q] = BLOCK_SEP
       board[len(board) - 1][q] = BLOCK_SEP


   # draw midline
   for p in range(BLOCK_WIDTH + 1, (BLOCK_WIDTH + 1) * (len(top_cups) + 1) + 1):
       board[BLOCK_HEIGHT + 1][p] = BLOCK_SEP


   for i in range(len(top_cups)):
       for p in range(len(board)):
           board[p][(1 + i) * (1 + BLOCK_WIDTH)] = BLOCK_SEP


   for p in range(len(board)):
       board[p][1 + BLOCK_WIDTH] = BLOCK_SEP
       board[p][len(board[0]) - BLOCK_WIDTH - 2] = BLOCK_SEP


   for i in range(len(top_cups)):
       draw_block(board, i, 0, top_cups[i])
       draw_block(board, i, 1, bottom_cups[i])


   draw_mancala(0, mancala_a, board)
   draw_mancala(1, mancala_b, board)


   print('\n'.join([''.join(board[i]) for i in range(len(board))]))

def draw_mancala(fore_or_aft, mancala_data, the_board): # another helper function with a 2D list 
   """
       Draw_mancala is a helper function for the draw_board function.
   :param fore_or_aft: front or back (0, or 1)
   :param mancala_data: a list of strings of length 2 * BLOCK_HEIGHT + 1 each string of length BLOCK_WIDTH
   :param the_board: a 2d-list of characters which we are creating to print the board.
   """
   if fore_or_aft == 0:
       for i in range(len(mancala_data)):
           data = mancala_data[i][0: BLOCK_WIDTH].rjust(BLOCK_WIDTH)
           for j in range(len(mancala_data[0])):
               the_board[1 + i][1 + j] = data[j]
   else:
       for i in range(len(mancala_data)):
           data = mancala_data[i][0: BLOCK_WIDTH].rjust(BLOCK_WIDTH)
           for j in range(len(mancala_data[0])):
               the_board[1 + i][len(the_board[0]) - BLOCK_WIDTH - 1 + j] = data[j]




def draw_block(the_board, pos_x, pos_y, block_data): # given code by the TA help doc / this code is a helper function for the frid as the description says 
   """
       Draw block is a helper function for the draw_board function.
   :param the_board: the board is the 2d grid of characters we're filling in
   :param pos_x: which cup it is
   :param pos_y: upper or lower
   :param block_data: the list of strings to put into the block.
   """
   for i in range(BLOCK_HEIGHT):
       data = block_data[i][0:BLOCK_WIDTH].rjust(BLOCK_WIDTH)
       for j in range(BLOCK_WIDTH):
           the_board[1 + pos_y * (BLOCK_HEIGHT + 1) + i][1 + (pos_x + 1) * (BLOCK_WIDTH + 1) + j] = data[j]






if __name__ == "__main__":
   """
   MAIN FUNCTION TO RUN GAME
   """
   run_game()








