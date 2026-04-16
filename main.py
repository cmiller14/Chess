from game_board import GameBoard
from game_input import InputHandler
from update import Updater
from render import Renderer

def main():
    """Main entry point of the application."""
    print("Starting chess game...")

    # Initialize game
    board = GameBoard(width=600, height=600)
    renderer = Renderer(board.width, board.height)
    input_handler = InputHandler()
    updater = Updater(board)
    running = True

    # Start game loop
    while running:
        # input processing
        running = input_handler.handle_input(running, board)

        # update state
        updater.update()

        # render
        renderer.render_frame(board)

def run():
    """Wrapper for main with error handling."""

    main()



if __name__ == "__main__":
    run()