# ttt.py

#
# Full Name: Chloe kim
#    SFU ID: 301651252
# SFU Email: ska505@sfu.ca
#

# ----------------------------------------------------------------------------------------------------------------------
# imports:
# ----------------------------------------------------------------------------------------------------------------------

import ttt_display
import random
import math

# ----------------------------------------------------------------------------------------------------------------------
# bugs:
# ----------------------------------------------------------------------------------------------------------------------

# when computer plays first, it does not make the last move (so player makes 2 moves consecutively)
# computer's 3 in a row isnt recognized
# when computer goes as X, 3 in a row isnt recognized

# ----------------------------------------------------------------------------------------------------------------------
# functions: 
# ----------------------------------------------------------------------------------------------------------------------

ttt_display.set_position(0,0) # sets the ttt window at given position x,y

ttt_display.set_title("tic tac toe!") # the title that will show above the board inside window

def choose_turn(): # this function will randomly choose who plays first
    rand = random.randint(0, 1)
    if rand == 1: # player goes if 1 is chosen
        return True
    else: # otherwise computer goes
        return False
    
player_turn = choose_turn()

def x_goes_first():
    if player_turn: # if player is chosen to go first
        player_symbol = "X"
        computer_symbol = "O"
    else: # if computer is chosen to go first
        player_symbol = "O"
        computer_symbol = "X"
    return player_symbol, computer_symbol

player_symbol, computer_symbol = x_goes_first() # both player's symbols 
print(f"human is {player_symbol}, computer is {computer_symbol}") # print for debug

board = ["", "", "", # the ttt board, updates as game goes on
         "", "", "",
         "", "", ""]

game_over = False

# 0 1 2
# 3 4 5
# 6 7 8

winning_lines = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8], # row wins
    [0, 3, 6], [1, 4, 7], [2, 5, 8], # column wins
    [0, 4, 8], [2, 4, 6]             # diagonal wins
]

def place_symbol(cell, symbol):
    if cell < 0 or cell > 8: # if its off grid
        return False
    if board[cell] != "": # if board cell is not empty
        return False
    board[cell] = symbol
    if symbol == "X": 
        ttt_display.set_X(cell) 
    else:
        ttt_display.set_O(cell)
    return True

def win_check(symbol):
    for line in winning_lines: #loops 3 times
        winAmount = 0
        for cell in line:
            if board[cell] == symbol:
                winAmount += 1
        if winAmount == 3:
            return True
    return False

block_wins = {(0,1):2, (1,2):0, (0,2):1, # dictionary of tuples with 2 in a rows 
              (3,4):5, (4,5):3, (3,5):4,
              (6,7):8, (7,8):6, (6,8):7,
              (0,3):6, (3,6):0, (0,6):3,
              (1,4):7, (4,7):1, (1,7):4,
              (2,5):8, (5,8):2, (2,8):5,    
              (0,4):8, (4,8):0, (0,8):4,
              (2,4):6, (4,6):2, (2,6):4}

def board_full():
    return "" not in board

def find_line_move(symbol):
    for (i, j), target_cell in block_wins.items():
        if board[i] == symbol and board[j] == symbol and board[target_cell] == "":
            return target_cell
    return None

def computer_strat():
    winning_move = find_line_move(computer_symbol)
    if winning_move is not None:
        place_symbol(winning_move, computer_symbol)
        return

    blocking_move = find_line_move(player_symbol)
    if blocking_move is not None:
        place_symbol(blocking_move, computer_symbol)
        return

    if board[4] == "": # if center cell is empty
        place_symbol(4, computer_symbol)
        return # prevent comp from making more than 1 move

    corners = [0, 2, 6, 8] # the 4 corners of board
    for corner in corners: # check every corner
        if board[corner] == "": # if corner cell empty
            place_symbol(corner, computer_symbol) 
            return

    for cell in range(9):
        if board[cell] == "":
            place_symbol(cell, computer_symbol)
            return

def on_cell_click(cell): # so player can make their move
    global game_over

    if game_over:
        return
    if cell == -1: # if clicks are off the grid
        return
    if not place_symbol(cell, player_symbol):  
        return # invalid clicks are ignored 

    if win_check(player_symbol):
        ttt_display.set_message(f"{player_symbol} wins!")
        game_over = True
        return

    if board_full(): # when all cells are filled but no win is detected
        ttt_display.set_message("Tie game!")
        game_over = True
        return

    computer_strat() # when computer is O

    if win_check(computer_symbol):
        ttt_display.set_message(f"{computer_symbol} wins!")
        game_over = True
        return

    if board_full():
        ttt_display.set_message("Tie game!")
        game_over = True

if computer_symbol == "X": # when computer is x
    computer_strat()

ttt_display.set_message(f"human is {player_symbol}, computer is {computer_symbol}")

print(board)

ttt_display.on_click(on_cell_click)

ttt_display.mainloop()

