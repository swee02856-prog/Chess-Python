import pygame
import chess
from engine import ai_move
import sys

class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((640, 640))
        pygame.display.set_caption("Chess")
        self.square_size = 80

        self.chess_board = chess.Board()

        self.board = {
            "bR1": chess.A8, 
            "bN1": chess.B8, 
            "bB1": chess.C8, 
            "bQ": chess.D8, 
            "bK": chess.E8, 
            "bB2": chess.F8, 
            "bN2": chess.G8, 
            "bR2": chess.H8,
            "bP1": chess.A7, 
            "bP2": chess.B7, 
            "bP3": chess.C7, 
            "bP4": chess.D7, 
            "bP5": chess.E7, 
            "bP6": chess.F7, 
            "bP7": chess.G7, 
            "bP8": chess.H7,

            "wP1": chess.A2, 
            "wP2": chess.B2, 
            "wP3": chess.C2, 
            "wP4": chess.D2, 
            "wP5": chess.E2, 
            "wP6": chess.F2, 
            "wP7": chess.G2, 
            "wP8": chess.H2,
            "wR1": chess.A1, 
            "wN1": chess.B1, 
            "wB1": chess.C1, 
            "wQ": chess.D1, 
            "wK": chess.E1, 
            "wB2": chess.F1, 
            "wN2": chess.G1, 
            "wR2": chess.H1,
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

        self.selected_square = None

    def draw_board(self):
        green = (92, 176, 109)
        biege = (238, 238, 210)

        self.rects =[]

        for row in range(7, -1, -1):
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

        if "wP1" in self.board:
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


        # WHITE
        if "wP1" in self.board:
            self.window.blit(wP1, self.rects[self.current_wp1_index])

        if "wP2" in self.board:
            self.window.blit(wP2, self.rects[self.current_wp2_index])

        if "wP3" in self.board:
            self.window.blit(wP3, self.rects[self.current_wp3_index])

        if "wP4" in self.board:
            self.window.blit(wP4, self.rects[self.current_wp4_index])

        if "wP5" in self.board:
            self.window.blit(wP5, self.rects[self.current_wp5_index])

        if "wP6" in self.board:
            self.window.blit(wP6, self.rects[self.current_wp6_index])

        if "wP7" in self.board:
            self.window.blit(wP7, self.rects[self.current_wp7_index])

        if "wP8" in self.board:
            self.window.blit(wP8, self.rects[self.current_wp8_index])

        if "wR1" in self.board:
            self.window.blit(wR1, self.rects[self.current_wr1_index])

        if "wR2" in self.board:
            self.window.blit(wR2, self.rects[self.current_wr2_index])

        if "wN1" in self.board:
            self.window.blit(wN1, self.rects[self.current_wn1_index])

        if "wN2" in self.board:
            self.window.blit(wN2, self.rects[self.current_wn2_index])

        if "wB1" in self.board:
            self.window.blit(wB1, self.rects[self.current_wb1_index])

        if "wB2" in self.board:
            self.window.blit(wB2, self.rects[self.current_wb2_index])

        if "wQ" in self.board:
            self.window.blit(wQ, self.rects[self.current_wq_index])

        if "wK" in self.board:
            self.window.blit(wK, self.rects[self.current_wk_index])

        # BLACK

        if "bP1" in self.board:
            self.window.blit(bP1, self.rects[self.current_bp1_index])

        if "bP2" in self.board:
            self.window.blit(bP2, self.rects[self.current_bp2_index])

        if "bP3" in self.board:
            self.window.blit(bP3, self.rects[self.current_bp3_index])

        if "bP4" in self.board:
            self.window.blit(bP4, self.rects[self.current_bp4_index])

        if "bP5" in self.board:
            self.window.blit(bP5, self.rects[self.current_bp5_index])

        if "bP6" in self.board:
            self.window.blit(bP6, self.rects[self.current_bp6_index])

        if "bP7" in self.board:
            self.window.blit(bP7, self.rects[self.current_bp7_index])

        if "bP8" in self.board:
            self.window.blit(bP8, self.rects[self.current_bp8_index])

        if "bR1" in self.board:
            self.window.blit(bR1, self.rects[self.current_br1_index])

        if "bR2" in self.board:
            self.window.blit(bR2, self.rects[self.current_br2_index])

        if "bN1" in self.board:
            self.window.blit(bN1, self.rects[self.current_bn1_index])

        if "bN2" in self.board:
            self.window.blit(bN2, self.rects[self.current_bn2_index])

        if "bB1" in self.board:
            self.window.blit(bB1, self.rects[self.current_bb1_index])

        if "bB2" in self.board:
            self.window.blit(bB2, self.rects[self.current_bb2_index])

        if "bQ" in self.board:
            self.window.blit(bQ, self.rects[self.current_bq_index])

        if "bK" in self.board:
            self.window.blit(bK, self.rects[self.current_bK_index])
       
    def event_handling(self):
        for event in pygame.event.get():
            mousepos = pygame.mouse.get_pos()
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                for square, rect in enumerate(self.rects):
                    if rect.collidepoint(event.pos):
                        if self.selected_square == None:
                            piece = self.chess_board.piece_at(square)
                            if piece != None and piece.color == chess.WHITE:
                                self.selected_square = square
                                print(f"Selected: {chess.square_name(square)}")
                        else:
                            move = chess.Move(self.selected_square, square)

                            if move in self.chess_board.legal_moves:
                                self.chess_board.push(move)
                                self.update_pos(move)

                                if self.chess_board.is_game_over() != True:
                                    ai = ai_move(self.chess_board)

                                    self.chess_board.push(ai)
                                    self.update_pos(ai)
                                print(self.chess_board)

                            else:
                                print("Illegal move")

                            self.selected_square = None
    def update_pos(self, move):
        for piece_name, position in list(self.board.items()):
            if position == move.to_square:
                del self.board[piece_name]
                break
        for piece_name, position in self.board.items():
            if position == move.from_square:
                self.board[piece_name] = move.to_square

                if piece_name == "wP1":
                    self.current_wp1_index = move.to_square

                elif piece_name == "wP2":
                    self.current_wp2_index = move.to_square

                elif piece_name == "wP3":
                    self.current_wp3_index = move.to_square

                elif piece_name == "wP4":
                    self.current_wp4_index = move.to_square

                elif piece_name == "wP5":
                    self.current_wp5_index = move.to_square

                elif piece_name == "wP6":
                    self.current_wp6_index = move.to_square

                elif piece_name == "wP7":
                    self.current_wp7_index = move.to_square

                elif piece_name == "wP8":
                    self.current_wp8_index = move.to_square

                elif piece_name == "wR1":
                    self.current_wr1_index = move.to_square

                elif piece_name == "wR2":
                    self.current_wr2_index = move.to_square

                elif piece_name == "wN1":
                    self.current_wn1_index = move.to_square

                elif piece_name == "wB1":
                    self.current_wb1_index = move.to_square

                elif piece_name == "wB2":
                    self.current_wb2_index = move.to_square

                elif piece_name == "wQ":
                    self.current_wq_index = move.to_square

                elif piece_name == "wK":
                    self.current_wk_index = move.to_square

                if piece_name == "bP1":
                    self.current_bp1_index = move.to_square
                
                elif piece_name == "bP2":
                    self.current_bp2_index = move.to_square
                
                elif piece_name == "bP3":
                    self.current_bp3_index = move.to_square
                
                elif piece_name == "bP4":
                    self.current_bp4_index = move.to_square
                
                elif piece_name == "bP5":
                    self.current_bp5_index = move.to_square
                
                elif piece_name == "bP6":
                    self.current_bp6_index = move.to_square
                
                elif piece_name == "bP7":
                    self.current_bp7_index = move.to_square
                
                elif piece_name == "bP8":
                    self.current_bp8_index = move.to_square

                elif piece_name == "bR1":
                    self.current_br1_index = move.to_square

                elif piece_name == "bR2":
                    self.current_br2_index = move.to_square

                elif piece_name == "bN1":
                    self.current_bn1_index = move.to_square

                elif piece_name == "bN2":
                    self.current_bn2_index = move.to_square

                elif piece_name == "bB1":
                    self.current_bb1_index = move.to_square

                elif piece_name == "bB2":
                    self.current_bb2_index = move.to_square

                elif piece_name == "bQ":
                    self.current_bq_index = move.to_square

                elif piece_name == "bK":
                    self.current_bK_index = move.to_square

                break

    def run(self):
        print(self.chess_board)
        while True:
            # if not self.chess_board.is_game_over():
            #     if self.chess_board.turn == chess.WHITE:
            #         move = input("Your move: ")
            #         move = self.chess_board.parse_san(move)
            #         self.chess_board.push(move)
            #         self.update_pos(move)
            #     else:
            #         move = ai_move(self.chess_board)
            #         self.chess_board.push(move)
            #         self.update_pos(move)
            #     print(self.chess_board)       
            self.event_handling()
            self.draw_board()
            self.draw_pieces()  
            pygame.display.update()

Game().run()