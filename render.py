import pygame

class Renderer:
    def __init__(self, width, height):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Chess Game")
        self.clock = pygame.time.Clock()  # Limits your FPS
        self.pieces = self.load_images()

    def load_images(self):
        pieces = {
        'pawn': pygame.image.load('images/pawn.png').convert_alpha(),
        'king': pygame.image.load('images/king.png').convert_alpha(),
        'queen': pygame.image.load('images/queen.png').convert_alpha(),
        'bishop': pygame.image.load('images/bishop.png').convert_alpha(),
        'rook': pygame.image.load('images/rook.png').convert_alpha(),
        'knight': pygame.image.load('images/knight.png').convert_alpha(),
        'pawn_w': pygame.image.load('images/pawn_w.png').convert_alpha(),
        'king_w': pygame.image.load('images/king_w.png').convert_alpha(),
        'queen_w': pygame.image.load('images/queen_w.png').convert_alpha(),
        'bishop_w': pygame.image.load('images/bishop_w.png').convert_alpha(),
        'rook_w': pygame.image.load('images/rook_w.png').convert_alpha(),
        'knight_w': pygame.image.load('images/knight_w.png').convert_alpha(),
        }

        for piece in pieces:
            pieces[piece] = pygame.transform.smoothscale(pieces[piece], (self.screen.get_width()/8, self.screen.get_height()/8))

        return pieces
    
    def render_frame(self, board):
        # 1. Fill the background (Clear the screen)
        self.screen.fill((255, 255, 255)) # White

        # 2. Draw your game objects
        self.draw_squares()
        self.draw_pieces(board)

        # 3. Flip the display (Update the physical screen)
        pygame.display.flip()

        # 4. Maintain Frame Rate (60 FPS)
        self.clock.tick(60)

    def draw_pieces(self, board):
        width_delta = self.screen.get_width()/8
        height_delta = self.screen.get_height()/8
        top = 0
        for row in range(8):
            left = 0
            for col in range(8):
                peice = board.board[row][col]
                type = peice.type
                if peice.color == "white":
                    self.screen.blit(self.pieces[f"{type}_w"], (left, top))
                elif type != "none":
                    self.screen.blit(self.pieces[type], (left, top))
                left += width_delta
            top += height_delta

    def draw_squares(self):
        width_delta = self.screen.get_width()/8
        height_delta = self.screen.get_height()/8
        top = 0
        for row in range(8):
            left = 0
            for col in range(8):
                if row % 2 == 0 and col % 2 == 0:
                    pygame.draw.rect(self.screen, (211, 211, 211), (left, top, width_delta, height_delta))
                elif row % 2 != 0 and col % 2 != 0:
                    pygame.draw.rect(self.screen, (211, 211, 211), (left, top, width_delta, height_delta))
                else:
                    pygame.draw.rect(self.screen, (137, 207, 240), (left, top, width_delta, height_delta))
                left += width_delta

            top += height_delta
