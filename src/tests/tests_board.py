import unittest

from src.board import ObstructionBoard, ObSymbol


class TestBoard(unittest.TestCase):
    def test_place_symbol(self):
        ob = ObstructionBoard(3, 6)

        # computer's turn
        ob.place_symbol(ObSymbol.O, 1, 1)
        assert(len( ob.empty_cells) == 9)
        assert(ob.get_data[1][1] == 'O')

        #human's turn
        ob.place_symbol(ObSymbol.X, 1, 4)
        assert (len(ob.empty_cells) == 0)
        assert (ob.get_data[1][4] == 'X')

        #exception handling
        try:
            ob.place_symbol(ObSymbol.O, 1, 2)
            assert False
        except: assert True

        try:
            ob.place_symbol(ObSymbol.O, 7, 2)
            assert False
        except: assert True




