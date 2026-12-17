import pygame
import sys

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

        self.current_index = 56
    def draw_board(self):
        green = (92, 176, 109)
        biege = (238, 238, 210)

        self.rects =[]

        for row in range(8):
            for col in range(8):

                x = col * self.square_size
                y = row * self.square_size

                if (row + col) % 2 == 0:
                    color = biege
                else:
                    color = green

                tileRect = pygame.Rect(x, y, 80, 80)

                pygame.draw.rect(self.window, color, tileRect)

                self.rects.append(tileRect)

    def draw_pieces(self):
        test_piece = pygame.surface.Surface((60, 60))

        currentRect = self.rects[self.current_index]
        self.window.blit(test_piece, test_piece.get_rect(center=currentRect.center))

    def select_tile(self):
        mouse_pos = pygame.mouse.get_pos()
        for index, rect in enumerate(self.rects):
            if rect.collidepoint(mouse_pos):
                self.current_index = index
       
    def event_handling(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                self.select_tile()
    def run(self):
        while True:
            self.event_handling()
            self.draw_board()
            self.draw_pieces()  
            pygame.display.update()

Game().run()