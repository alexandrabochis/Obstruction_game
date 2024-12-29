from operator import truediv

from src import board
from src.board import GameOver, InvalidMoveException
from src.gameplay import ObstructionGame


class UI:

    def __init__(self, game):
        self.__game = game

    def run(self):
        print(self.__game.current_board)
        human_turn = True

        while True:
            try:
                if human_turn:
                    self.__game.check_empty()
                    move = input("Type your move (e.g. C4) >> ")
                    row = int(move[1]) - 1
                    column = ord(move[0].upper()) - ord('A')
                    self.__game.human(row, column)
                else:
                    move = self.__game.computer()
                    column = chr(move[1] + ord('A'))
                    print(f"Computer moved at {column}{move[0]+1}")
                    print(self.__game.current_board)
                human_turn = not human_turn
            except ValueError:
                print('Invalid input')
                human_turn = True
            except IndexError:
                print("Invalid input")
                human_turn = True
            except InvalidMoveException as ime:
                print(ime)
                human_turn = True
            except GameOver as go:

                if human_turn:

                    print("You lost!")
                else:
                    print(self.__game.current_board)
                    print("You won!")
                break
