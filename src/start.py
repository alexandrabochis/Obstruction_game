from src.board import ObstructionBoard
from src.gameplay import ObstructionGame
from src.ui import UI

def main():
    og = ObstructionGame(ObstructionBoard(6, 7))
    ui = UI(og)

    ui.run()

if __name__ == '__main__':
    main()
