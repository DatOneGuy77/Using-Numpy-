"""
Erick Gonzalez Cruz
08/08/2025
File: Tic tac toe game, this just to practice numpy arrays!!!
"""
import numpy as np
import random
class Board:
    def __init__(self):
        self.array1 = np.array([["-", "-", "-"],
                                ["-", "-", "-"],
                                ["-", "-", "-"]])

"""
Simply start with just continously updating the og board after choosing location of O or X!!!
1. 
"""
if __name__ == "__main__":
    game = Board()

    row = int(input("Enter row (0-2): "))
    column = int(input("Enter column (0-2): "))
    value = input("Enter 'X' or 'O': ")

    game.array1[row][column] = value 
    print(game.array1)
    







"""
TIc tac toe idea: 
first off just put in tic tac toe grid!!
"""
