import random

from src.board import ObstructionBoard, ObSymbol, GameOver
import random


class ComputerStrategy:

    def play(self, board):
        '''
        randomly chooses 1 empty cell if there are more than 9
        if there are less than 10 it checks whether the cells are next to each other
        (placed no more than 3 rows/columns away) and chooses the best cell(if possible, a random one otherwise)
        :param board: the game board
        :return: computer's move(row, column)
        '''
        move = (-1, -1)
        if len(board.empty_cells) <= 9:
            free_cells = sorted(board.empty_cells, key=lambda x: (x[0], x[1]))
            #print(free_cells)
            if free_cells[-1][0] - free_cells[0][0] <= 2 and free_cells[-1][1] - free_cells[0][1] <= 2:


                for pos in free_cells:
                    ok = True
                    for pos_2 in free_cells:
                        ok=True
                        if pos != pos_2:
                            if not(abs(pos[0]-pos_2[0]) < 2 and abs(pos[1]-pos_2[1]) < 2):
                                ok=False
                    if ok:
                        move = pos
                        return move


                if move == (-1, -1): move = random.choice(board.empty_cells)
            else:
                move = random.choice(board.empty_cells)
        else:
            move = random.choice(board.empty_cells)
        return move
    #return (row, column)

class ObstructionGame:
    def __init__(self, board):
        self.__board = board

    def human(self, row, column):
        '''
        checks if the player can still place a symbol and if so calls the method from the board class
        :param row
        :param column
        '''
        if not self.__board.empty_cells:
            raise GameOver
        self.__board.place_symbol(ObSymbol.X, row, column)

    def check_empty(self):
        if not self.__board.empty_cells:
            raise GameOver

    def computer(self):
        '''
        checks if the computer can still place a symbol
        calls the play method to determine the next move
        calls the method from the board class
        :return: the move
        '''
        if not self.__board.empty_cells:
            raise GameOver
        cs = ComputerStrategy().play(self.current_board)
        self.__board.place_symbol(ObSymbol.O, cs[0], cs[1])
        return cs

    @property
    def current_board(self):
        return self.__board

