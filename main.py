import pygame

class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((640, 640))
        pygame.display.set_caption("Chess")
        self.square_size = 80

        self.board = [
            ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],
            ["bP", "bP", "bP", "bP", "bP", "bP", "bP", "bP"],
            [" ", " ", " ", " ", " ", " ", " ", " "],
            [" ", " ", " ", " ", " ", " ", " ", " "],
            [" ", " ", " ", " ", " ", " ", " ", " "],
            [" ", " ", " ", " ", " ", " ", " ", " "],
            ["wP", "wP", "wP", "wP", "wP", "wP", "wP", "wP"],
            ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"],
        ]
    def draw_board(self):
        for row in range(8):
            for column in range(8):
                x = column * self.square_size
                y = row * self.square_size

                if (column + row) % 2 == 0:
                    color = (238, 238, 210)
                else:
                    color = (92, 176, 109)

                pygame.draw.rect(self.window, color, (x, y, self.square_size, self.square_size))

    def draw_pieces(self):
        test_piece = pygame.surface.Surface(60, 60)
        for row in range(8):
            for column in range(8):
                piece = self.board[row][column]
    def event_handling(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                break

            if event.type == pygame.MOUSEBUTTONDOWN:
                mousepos = pygame.mouse.get_pos()
    def run(self):
        while True:
            self.event_handling()
            self.draw_board()
            pygame.display.update()

Game().run()