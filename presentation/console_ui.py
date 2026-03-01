from ai.human_strategy import HumanStrategy
from ai.minimax import Minimax
from application.game_controller import GameController



def print_board(board):
    cells = board.get_cells()

    print("\nCurrent Board:\n")
    print(f"{cells[0]} | {cells[1]} | {cells[2]}")
    print("--+---+--")
    print(f"{cells[3]} | {cells[4]} | {cells[5]}")
    print("--+---+--")
    print(f"{cells[6]} | {cells[7]} | {cells[8]}")
    print()


def print_numpad_guide():
    print("""
Numpad Layout:

 7 | 8 | 9
---+---+---
 4 | 5 | 6
---+---+---
 1 | 2 | 3
""")


def main():

    print_numpad_guide()


    # Choose roles
    choice = input("Do you want to play as X or O? ").upper()

    if choice == "X":
        strategy_x = HumanStrategy()
        strategy_o = Minimax(ai_symbol='O')
    else:
        strategy_x = Minimax(ai_symbol='X')
        strategy_o = HumanStrategy()

    controller = GameController(strategy_x, strategy_o)

    # Main game loop
    while not controller.current_state.is_terminal():

        print_board(controller.current_state.board)

        current_player = controller.current_state.current_player

        if current_player.symbol == 'X':
            strategy = strategy_x
        else:
            strategy = strategy_o

        move = strategy.choose_move(controller.current_state)
        controller._current_state = controller.current_state.apply_move(move)

    # Final board
    print_board(controller.current_state.board)

    winner = controller.current_state.get_winner()

    if winner:
        print(f"\nWinner: {winner}")
    else:
        print("\nGame ended in a draw.")

    print("\nGenerating search tree visualization...")


if __name__ == "__main__":
    main()
