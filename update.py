from game_piece import GamePiece

class Updater:
    def __init__(self, board):
        self.board = board

    def update(self):
        # check if selected and intended moves are chosen
        if self.board.selected_piece and self.board.intended_move:
            if self.valid_move():
                self.make_move()
            else:
                self.board.selected_piece = None
                self.board.intended_move = None

    def make_move(self):
        selected_piece = self.board.board[self.board.selected_piece[0]][self.board.selected_piece[1]]
        selected_piece.moved = True
        self.board.board[self.board.intended_move[0]][self.board.intended_move[1]] = selected_piece
        self.board.board[self.board.selected_piece[0]][self.board.selected_piece[1]] = GamePiece("none", "blank")
        self.board.intended_move = None
        self.board.selected_piece = None

    def valid_move(self):
        row = self.board.selected_piece[0]
        col = self.board.selected_piece[1]
        piece_type = self.board.board[row][col].type
        
        valid_move = False
        match piece_type:
            case "pawn":
                valid_move = self.valid_pawn(start=self.board.selected_piece, end=self.board.intended_move)
            case "king":
                valid_move = self.valid_king()
            case "queen":
                valid_move = self.valid_queen()
            case "knight":
                valid_move = self.valid_knight(start=self.board.selected_piece, end=self.board.intended_move)
            case "rook":
                valid_move = self.valid_rook()
            case "bishop":
                valid_move = self.valid_bishop()
            case _:
                valid_move = False

        return valid_move

    def check_check(self):
        pass

    def check_mate(self):
        pass

    def valid_pawn(self, start, end):
        start_piece = self.board.board[start[0]][start[1]]
        end_piece = self.board.board[end[0]][end[1]]

        # 1. Early exit: Cannot take your own piece
        if start_piece.color == end_piece.color:
            return False

        # 2. Set direction based on color
        # White moves "up" (-1), Black moves "down" (+1)
        direction = -1 if start_piece.color == "white" else 1
        
        dy = end[0] - start[0]
        dx = abs(end[1] - start[1])

        # 3. Logic for moving forward (No capture)
        if end_piece.type == 'none':
            if dx == 0:
                # Basic 1-space move
                if dy == direction:
                    return True
                # Initial 2-space move (check if path is clear if necessary)
                if not start_piece.moved and dy == 2 * direction:
                    return True
            return False

        # 4. Logic for diagonal captures
        # Must be 1 step forward and 1 step sideways
        return dy == direction and dx == 1

    def valid_rook(self):
        pass

    def valid_knight(self, start, end):
        valid_move = False
        start_piece = self.board.board[start[0]][start[1]]
        end_piece = self.board.board[end[0]][end[1]]

        if start_piece.color == end_piece.color:
            return valid_move
        
        if start_piece.color == 'white':
            pass
        else:
            pass


        return valid_move

    def valid_queen(self):
        pass

    def valid_king(self):
        pass

    def valid_bishop(self):
        pass

    def kill_piece(self):
        pass
