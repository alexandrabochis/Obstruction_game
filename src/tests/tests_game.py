import unittest

from src.board import ObstructionBoard
from src.gameplay import ObstructionGame, ComputerStrategy


class GameTest(unittest.TestCase):
    def test_human(self):
        og = ObstructionGame(ObstructionBoard(3, 3))
        og.human(1, 1)
        try:
            og.human(2, 1)
            assert False
        except: pass

    def test_computer(self):
        ob = ObstructionBoard(3, 3)
        og = ObstructionGame(ob)
        og.computer()
        assert ob.get_data[1][1] == 'O'


    def test_stratedy(self):
        ob = ObstructionBoard(3, 3)
        cs = ComputerStrategy()
        cs_V1 = cs.play(ob)
        cs_V2 = cs.play(ob)
        assert cs_V1 == cs_V2

    def test_strat_excdeeption_computer(self):
        ob = ObstructionBoard(3, 4)
        og = ObstructionGame(ob)
        og.human(1, 1)
        og.computer()
        assert(ob.get_data[1][3] == 'O')
        #print(ob)