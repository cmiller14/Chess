import pygame

class InputHandler:

    def handle_input(self, running, board):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # get coordinates of selected peice
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Get the (x, y) coordinates of the click
                x, y = event.pos
                square_row, square_col = self.coor_to_square(x, y, board)
                if board.selected_piece == None:
                    if board.board[square_row][square_col].type != 'none':
                        board.selected_piece = (square_row, square_col)
                elif board.intended_move == None and board.selected_piece:
                    if board.selected_piece == (square_row, square_col):
                        board.selected_piece = None
                    else:
                        board.intended_move = (square_row, square_col)
                else:
                    board.selected_piece = None
                    board.intended_move = None
                print(f"selected: {board.selected_piece}, intended: {board.intended_move}")
                
        return running
    
    def coor_to_square(self, x, y, board):
        width_delta = board.width/8
        height_delta = board.height/8
        top = 0
        square_row = 0
        square_col = 0
        for row in range(8):
            left = 0
            for col in range(8):
                if  left <= x <left+ width_delta:
                    square_col = col
                if top <= y < top + height_delta:
                    square_row = row
                left += width_delta
            top += height_delta
        
        print(f"row: {square_row}, col: {square_col}")
        return square_row, square_col