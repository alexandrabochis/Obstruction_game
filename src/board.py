import string
from enum import Enum

from pyparsing import empty
from texttable import Texttable

class InvalidMoveException(Exception):
    pass

class GameOver(Exception):
    pass

class ObSymbol(Enum):
    X = 1
    O = 0

class ObstructionBoard:
    def __init__(self, rows = 6, columns = 6):
        self.__rows = rows
        self.__columns = columns
        self.__data = [[' ' for _ in range(columns)] for _ in range(rows)]
        self.__empty_cells = []

        for i in range(rows):
            for j in range(columns):
                if self.__data[i][j] == ' ':
                    self.__empty_cells.append((i, j))

    def place_symbol(self, symbol: ObSymbol, row, column):
        '''
        verifies if the move is valid treating all possible cases
        places the symbol and marks the cells surrounding the chosen cell
        :param symbol: X/O
        :param row
        :param column
        '''

        if not(0 <= row <= self.__rows and 0 <= column <= self.__columns):
            raise InvalidMoveException("Invalid Move")
        if not self.empty_cells:
            raise GameOver
        if self.__data[row][column] != ' ':

            raise InvalidMoveException("Not a free cell")

        if symbol == ObSymbol.X:
            self.__data[row][column] = 'X'
            self.__empty_cells.remove((row, column))

        if symbol == ObSymbol.O:
            self.__data[row][column] = 'O'
            self.__empty_cells.remove((row, column))

        direction_array_i = [-1, -1, -1, 0, 1, 1, 1, 0]
        direction_array_j = [-1, 0, 1, 1, 1, 0, -1, -1]

        for i in range(8):
            new_row = row + direction_array_i[i]
            new_column = column + direction_array_j[i]
            if 0 <= new_row < self.__rows and 0 <= new_column < self.__columns:
                if self.__data[new_row][new_column] == ' ':
                    self.__data[new_row][new_column] = '#'
                    try:
                        self.__empty_cells.remove((new_row, new_column))
                    except: pass


    @property
    def empty_cells(self):
        return self.__empty_cells

    @property
    def get_data(self):
        return self.__data

    def __str__(self):
        t = Texttable()
        t.header('/' + string.ascii_uppercase[:self.__columns])

        for i in range(self.__rows):
            t.add_row([i+1] + self.__data[i])

        return t.draw()


