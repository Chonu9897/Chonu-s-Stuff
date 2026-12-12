import os
import sys

board = ["1","2","3","4","5","6","7","8","9"]
player = "X"
gurn = 0
def print_board():
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])



for turn in range(len(board)):
    print_board()
    move = int(input("Enter your move: ")) - 1
    while board[move] == "X" or board[move] == "O":
        move = int(input("That spot is taken Enter a New Number: ")) - 1
    board[move] = player
    print_board()



    if (board[0] == board[1] == board[2] == player or board[0] == board[1] == board[2] == player or board[3] == board[4] == board[5] == player or board[6] == board[7] == board[8] == player or board[0] == board[4] == board[8] == player or board[6] == board[4] == board[2] == player or board[0] == board[3] == board[6] == player or board[1] == board[4] == board[7] == player  or board[2] == board[5] == board[8] == player):
        print_board()
        print(f"{player} Wins!")
        sys.exit(0)
        break
    if player == "X":
        player = "0"
    else:
        player = "X"





