"""
file:tactego.py
author: Zeel Patel 
date: 11/25/23
section:44
email: zeelp1@umbc.edu
description: Its a game with red team and blue team 
we will have loops and conditons / a grid for players to play and input a coordinate
"""

import random
PLAYERS = ["Red", "Blue"] # players of the game there is red team and blue team players 

def create_board(length, width, red_array, blue_array): # creating the board / the grid 
   board = []
   for row in range(length):
       row_line = []
       for col in range(width):
           row_line.append(' ')
       board.append(row_line)
   x = 0
   y = 0
   for i in red_array:
       board[y][x] = i
       x += 1
       if x == width:
           y += 1
           x = 0
   x = 0
   y = length - 1
   for i in blue_array:
       board[y][x] = i
       x += 1
       if x == width:
           y -= 1
           x = 0
   return board

# after making the board i will print it so it looks like what the poject board looks like 
def print_board(board):
    print("   ", end="")
    for i in range(len(board[0])):
        print(f" {i}   ", end="")
    print()

    for i in range(len(board)):
        print(f"{i} ", end="")
        for j in range(len(board[i])):
            print(f"{board[i][j]} ", end="")
        print()

# have to check after every full move to see if there is a winner 
def valid_check(pos, move, player, board):
   if not board[int(pos[0])][int(pos[1])][0] == player[0] or board[int(pos[0])][int(pos[1])][1] == "F":
       print("You must select a starting position with one of your pieces, not a flag.")
       move_pieces(board, player)
   elif abs(int(move[0]) - int(pos[0])) > 1 or abs(int(move[1]) - int(pos[1])) > 1 or board[int(move[0])][int(move[1])][0] == player[0]:
       print("You must select a starting position with one of your pieces, not a flag.")
       move_pieces(board, player)
   else:
       return True
   pass
def move_pieces(board,player):
   game_piece = ""
   pos = input("Select Piece to Move by Position >> ").split(" ")
   game_piece = board[int(pos[0])][int(pos[1])]
   move = input("Select Position to move Piece << ").split(" ")


   if valid_check(pos, move, player, board):
       if board[int(move[0])][int(move[1])] == " " or board[int(move[0])][int(move[1])][1] == "F":
           board[int(move[0])][int(move[1])] = game_piece
       else:
           if int(board[int(pos[0])][int(pos[1])][1]) >= int(board[int(move[0])][int(move[1])][1]):
               board[int(move[0])][int(move[1])] = game_piece
       board[int(pos[0])][int(pos[1])] = " "


       return (board)
   pass

# this is what a winner prints out as if there certain things are True / statments that make a winner winner 
def winner(board):
   red = True
   blue = True
   for row in board:
       if "BF" in row:
           blue = False
       if "RF" in row:
           red = False
   if red:
       print("Blue wins")
       return (True)
   elif blue:
       print("Red wins")
       return (True)
   else:
       return False
   pass


def tactego(pieces_file, length, width): # this was what file were working with 
   inside_file = open(pieces_file, "r") # opens file 
   line = inside_file.readlines() #reading the file 
   main_array = [] 
   red_array = []
   blue_array = []
   for subLine in line:
       subLine = subLine.split() # splitting the substring 

       power = subLine[0]
       num = subLine[1]
       for count in range(int(num)):
           red_array.append("R" + power)
           blue_array.append("B" + power)


   random.shuffle(red_array) # was told to add random shuffles in the directions for both teams 
   random.shuffle(blue_array)


   board = create_board(length, width, red_array, blue_array) # background of when the gaame is running on the board 
   turn = 0
   while not winner(board):
       print_board(board)
       move_pieces(board, PLAYERS[turn])
       turn = (turn + 1) % 2
   pass


if __name__ == '__main__': # main function / given code 


   random.seed(input('What is seed? '))
   file_name = input('What is the filename for the pieces? ')
   length = int(input('What is the length? '))
   width = int(input('What is the width? '))
   tactego(file_name, length, width)
