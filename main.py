import pygame
import chess
from engine import chess_engine
import sys

class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((640, 640))
        pygame.display.set_caption("Chess")
        self.square_size = 80

        self.chess_board = chess.Board()

        self.board = {
            "bR1": chess.square(0, 0), 
            "bN1": chess.square(1, 0), 
            "bB1": chess.square(2, 0), 
            "bQ": chess.square(3, 0), 
            "bK": chess.square(4, 0), 
            "bB2": chess.square(5, 0), 
            "bN2": chess.square(6, 0), 
            "bR2": chess.square(7, 0),
            "bP1": 8, "bP2": 9, "bP3": 10, "bP4": 11, "bP5": 12, "bP6": 13, "bP7": 14, "bP8": 15,
            " ": 16, " ": 17, " ": 18, " ": 19, " ": 20, " ": 21, " ": 22, " ": 23,
            " ": 24, " ": 25, " ": 26, " ": 27, " ": 28, " ": 29, " ": 30, " ": 31,
            " ": 32, " ": 33, " ": 34, " ": 35, " ": 36, " ": 37, " ": 38, " ": 39,
            " ": 40, " ": 41, " ": 42, " ": 43, " ": 44, " ": 45, " ": 46, " ": 47,
            "wP1": 48, "wP2": 49, "wP3": 50, "wP4": 51, "wP5": 52, "wP6": 53, "wP7": 54, "wP8": 55,
            "wR1": 56, "wN1": 57, "wB1": 58, "wQ": 59, "wK": 60, "wB2": 61, "wN2": 62, "wR2": 63,
        }

        # White pieces

        # Pawns
        self.current_wp1_index = self.board["wP1"]
        self.current_wp2_index = self.board["wP2"]
        self.current_wp3_index = self.board["wP3"]
        self.current_wp4_index = self.board["wP4"]
        self.current_wp5_index = self.board["wP5"]
        self.current_wp6_index = self.board["wP6"]
        self.current_wp7_index = self.board["wP7"]
        self.current_wp8_index = self.board["wP8"]

        # Rooks
        self.current_wr1_index = self.board["wR1"]
        self.current_wr2_index = self.board["wR2"]

        # Knights
        self.current_wn1_index = self.board["wN1"]
        self.current_wn2_index = self.board["wN2"]

        # Bishops
        self.current_wb1_index = self.board["wB1"]
        self.current_wb2_index = self.board["wB2"]

        # Queen
        self.current_wq_index = self.board["wQ"]

        # king
        self.current_wk_index = self.board["wK"]

        # Black pieces

        # Pawns
        self.current_bp1_index = self.board["bP1"]
        self.current_bp2_index = self.board["bP2"]
        self.current_bp3_index = self.board["bP3"]
        self.current_bp4_index = self.board["bP4"]
        self.current_bp5_index = self.board["bP5"]
        self.current_bp6_index = self.board["bP6"]
        self.current_bp7_index = self.board["bP7"]
        self.current_bp8_index = self.board["bP8"]

        # Rooks
        self.current_br1_index = self.board["bR1"]
        self.current_br2_index = self.board["bR2"]

        # Knights
        self.current_bn1_index = self.board["bN1"]
        self.current_bn2_index = self.board["bN2"]

        # Bishops
        self.current_bb1_index = self.board["bB1"]
        self.current_bb2_index = self.board["bB2"]

        # Queen
        self.current_bq_index = self.board["bQ"]

        # King
        self.current_bK_index = self.board["bK"]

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

        wP1 = pygame.image.load("chess_pieces/wP.png").convert_alpha()
        wP1 = pygame.transform.scale(wP1, (80, 80))

        wP2 = pygame.image.load("chess_pieces/wP.png").convert_alpha()
        wP2 = pygame.transform.scale(wP2, (80, 80))

        wP3 = pygame.image.load("chess_pieces/wP.png").convert_alpha()
        wP3 = pygame.transform.scale(wP3, (80, 80))

        wP4 = pygame.image.load("chess_pieces/wP.png").convert_alpha()
        wP4 = pygame.transform.scale(wP4, (80, 80))

        wP5 = pygame.image.load("chess_pieces/wP.png").convert_alpha()
        wP5 = pygame.transform.scale(wP5, (80, 80))

        wP6 = pygame.image.load("chess_pieces/wP.png").convert_alpha()
        wP6 = pygame.transform.scale(wP6, (80, 80))

        wP7 = pygame.image.load("chess_pieces/wP.png").convert_alpha()
        wP7 = pygame.transform.scale(wP7, (80, 80))

        wP8 = pygame.image.load("chess_pieces/wP.png").convert_alpha()
        wP8 = pygame.transform.scale(wP8, (80, 80))

        wR1 = pygame.image.load("chess_pieces/wR.png").convert_alpha()
        wR1 = pygame.transform.scale(wR1, (80, 80))
        
        wR2 = pygame.image.load("chess_pieces/wR.png").convert_alpha()
        wR2 = pygame.transform.scale(wR2, (80, 80))

        wN1 = pygame.image.load("chess_pieces/wN.png").convert_alpha()
        wN1 = pygame.transform.scale(wN1, (80, 80))

        wN2 = pygame.image.load("chess_pieces/wN.png").convert_alpha()
        wN2 = pygame.transform.scale(wN2, (80, 80))

        wB1 = pygame.image.load("chess_pieces/wB.png").convert_alpha()
        wB1 = pygame.transform.scale(wB1, (80, 80))

        wB2 = pygame.image.load("chess_pieces/wB.png").convert_alpha()
        wB2 = pygame.transform.scale(wB2, (80, 80))

        wQ = pygame.image.load("chess_pieces/wQ.png").convert_alpha()
        wQ = pygame.transform.scale(wQ, (80, 80))

        wK = pygame.image.load("chess_pieces/wK.png").convert_alpha()
        wK = pygame.transform.scale(wK, (80, 80))

        # pawn
        wP1currentRect = self.rects[self.current_wp1_index]
        wP2currentRect = self.rects[self.current_wp2_index]
        wP3currentRect = self.rects[self.current_wp3_index]
        wP4currentRect = self.rects[self.current_wp4_index]
        wP5currentRect = self.rects[self.current_wp5_index]
        wP6currentRect = self.rects[self.current_wp6_index]
        wP7currentRect = self.rects[self.current_wp7_index]
        wP8currentRect = self.rects[self.current_wp8_index]

        # rook
        wR1currentRect = self.rects[self.current_wr1_index]
        wR2currentRect = self.rects[self.current_wr2_index]

        # knight
        wN1currentRect = self.rects[self.current_wn1_index]
        wN2currentRect = self.rects[self.current_wn2_index]

        wB1currentRect = self.rects[self.current_wb1_index]
        wB2currentRect = self.rects[self.current_wb2_index]

        wQcurrentRect = self.rects[self.current_wq_index]
        wKcurrentRect = self.rects[self.current_wk_index]

        self.window.blit(wP1, wP1.get_rect(center=wP1currentRect.center))
        self.window.blit(wP2, wP2.get_rect(center=wP2currentRect.center))
        self.window.blit(wP3, wP3.get_rect(center=wP3currentRect.center))
        self.window.blit(wP4, wP4.get_rect(center=wP4currentRect.center))
        self.window.blit(wP5, wP5.get_rect(center=wP5currentRect.center))
        self.window.blit(wP6, wP6.get_rect(center=wP6currentRect.center))
        self.window.blit(wP7, wP7.get_rect(center=wP7currentRect.center))
        self.window.blit(wP8, wP8.get_rect(center=wP8currentRect.center))

        self.window.blit(wR1, wR1.get_rect(center=wR1currentRect.center))
        self.window.blit(wR2, wR2.get_rect(center=wR2currentRect.center))

        self.window.blit(wN1, wN1.get_rect(center=wN1currentRect.center))
        self.window.blit(wN2, wN2.get_rect(center=wN2currentRect.center))

        self.window.blit(wB1, wB1.get_rect(center=wB1currentRect.center))
        self.window.blit(wB2, wB2.get_rect(center=wB2currentRect.center))

        self.window.blit(wQ, wQ.get_rect(center=wQcurrentRect.center))
        self.window.blit(wK, wK.get_rect(center=wKcurrentRect.center))

        bP1 = pygame.image.load("chess_pieces/bP.png").convert_alpha()
        bP1 = pygame.transform.scale(bP1, (80, 80))

        bP2 = pygame.image.load("chess_pieces/bP.png").convert_alpha()
        bP2 = pygame.transform.scale(bP2, (80, 80))

        bP3 = pygame.image.load("chess_pieces/bP.png").convert_alpha()
        bP3 = pygame.transform.scale(bP3, (80, 80))

        bP4 = pygame.image.load("chess_pieces/bP.png").convert_alpha()
        bP4 = pygame.transform.scale(bP4, (80, 80))

        bP5 = pygame.image.load("chess_pieces/bP.png").convert_alpha()
        bP5 = pygame.transform.scale(bP5, (80, 80))

        bP6 = pygame.image.load("chess_pieces/bP.png").convert_alpha()
        bP6 = pygame.transform.scale(bP6, (80, 80))

        bP7 = pygame.image.load("chess_pieces/bP.png").convert_alpha()
        bP7 = pygame.transform.scale(bP7, (80, 80))

        bP8 = pygame.image.load("chess_pieces/bP.png").convert_alpha()
        bP8 = pygame.transform.scale(bP8, (80, 80))

        bR1 = pygame.image.load("chess_pieces/bR.png").convert_alpha()
        bR1 = pygame.transform.scale(bR1, (80, 80))

        bR2 = pygame.image.load("chess_pieces/bR.png").convert_alpha()
        bR2 = pygame.transform.scale(bR2, (80, 80))

        bN1 = pygame.image.load("chess_pieces/bN.png").convert_alpha()
        bN1 = pygame.transform.scale(bN1, (80, 80))

        bN2 = pygame.image.load("chess_pieces/bN.png").convert_alpha()
        bN2 = pygame.transform.scale(bN2, (80, 80))

        bB1 = pygame.image.load("chess_pieces/bB.png").convert_alpha()
        bB1 = pygame.transform.scale(bB1, (80, 80))

        bB2 = pygame.image.load("chess_pieces/bB.png").convert_alpha()
        bB2 = pygame.transform.scale(bB2, (80, 80))

        bQ = pygame.image.load("chess_pieces/bQ.png").convert_alpha()
        bQ = pygame.transform.scale(bQ, (80, 80))

        bK = pygame.image.load("chess_pieces/bK.png").convert_alpha()
        bK = pygame.transform.scale(bK, (80, 80))

        bP1currentRect = self.rects[self.current_bp1_index]
        bP2currentRect = self.rects[self.current_bp2_index]
        bP3currentRect = self.rects[self.current_bp3_index]
        bP4currentRect = self.rects[self.current_bp4_index]
        bP5currentRect = self.rects[self.current_bp5_index]
        bP6currentRect = self.rects[self.current_bp6_index]
        bP7currentRect = self.rects[self.current_bp7_index]
        bP8currentRect = self.rects[self.current_bp8_index]

        bR1currentRect = self.rects[self.current_br1_index]
        bR2currentRect = self.rects[self.current_br2_index]

        bN1currentRect = self.rects[self.current_bn1_index]
        bN2currentRect = self.rects[self.current_bn2_index]

        bB1currentRect = self.rects[self.current_bb1_index]
        bB2currentRect = self.rects[self.current_bb2_index]

        bQcurrentRect = self.rects[self.current_bq_index]
        bKcurrentRect = self.rects[self.current_bK_index]

        self.window.blit(bP1, bP1.get_rect(center=bP1currentRect.center))
        self.window.blit(bP2, bP2.get_rect(center=bP2currentRect.center))
        self.window.blit(bP3, bP3.get_rect(center=bP3currentRect.center))
        self.window.blit(bP4, bP4.get_rect(center=bP4currentRect.center))
        self.window.blit(bP5, bP5.get_rect(center=bP5currentRect.center))
        self.window.blit(bP6, bP6.get_rect(center=bP6currentRect.center))
        self.window.blit(bP7, bP7.get_rect(center=bP7currentRect.center))
        self.window.blit(bP8, bP8.get_rect(center=bP8currentRect.center))

        self.window.blit(bR1, bR1.get_rect(center=bR1currentRect.center))
        self.window.blit(bR2, bR2.get_rect(center=bR2currentRect.center))

        self.window.blit(bN1, bN1.get_rect(center=bN1currentRect.center))
        self.window.blit(bN2, bN2.get_rect(center=bN2currentRect.center))

        self.window.blit(bB1, bB1.get_rect(center=bB1currentRect.center))
        self.window.blit(bB2, bB2.get_rect(center=bB2currentRect.center))

        self.window.blit(bQ, bQ.get_rect(center=bQcurrentRect.center))
        self.window.blit(bK, bK.get_rect(center=bKcurrentRect.center))
       
    def event_handling(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

    def run(self):
        move = chess_engine(self.chess_board)
        while True:
            self.event_handling()
            self.draw_board()
            self.draw_pieces()  
            pygame.display.update()

Game().run()