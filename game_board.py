from game_piece import GamePiece

class GameBoard:
    def __init__(self, width, height):
        self.board = [[GamePiece("none", "blank") for _ in range(8)] for _ in range(8)]
        self.height = height
        self.width = width
        self.selected_piece = None
        self.intended_move = None
        self.fillBoard(self.board)

    def fillBoard(self, board):
        # add pawns
        board[1] = [GamePiece("pawn", "black") for _ in range(8)]
        board[6] = [GamePiece("pawn", "white") for _ in range(8)]

        # add kings
        board[0][3] = GamePiece("king", "black")
        board[7][3] = GamePiece("king", "white")

        # add Queens
        board[0][4] = GamePiece("queen", "black")
        board[7][4] = GamePiece("queen", "white")

        # add knights
        board[0][1] = GamePiece("knight", "black")
        board[0][6] = GamePiece("knight", "black")
        board[7][1] = GamePiece("knight", "white")
        board[7][6] = GamePiece("knight", "white")

        # add rooks
        board[0][0] = GamePiece("rook", "black")
        board[0][7] = GamePiece("rook", "black")
        board[7][0] = GamePiece("rook", "white")
        board[7][7] = GamePiece("rook", "white")

        # add bishops
        board[0][2] = GamePiece("bishop", "black")
        board[0][5] = GamePiece("bishop", "black")
        board[7][2] = GamePiece("bishop", "white")
        board[7][5] = GamePiece("bishop", "white")


