import pygame

pygame.init()

window = pygame.display.set_mode((640, 640))
window.fill((255, 255, 255))
pygame.display.set_caption("Chess")

Green = pygame.rect.Rect(0, 0, 80, 80)

Biege = pygame.rect.Rect(0, 0, 80, 80)

PositionRect = pygame.rect.Rect(0, 0, 80, 80)

Positions = [(x, y) for x in range(8) for y in range(8)]

Rects = []

test_piece = pygame.surface.Surface((50, 50))
test_piece.fill((255, 0, 0))

Piece_Positions = {
"a8": (15, 15), "a7": (15, 95), "a6": (15, 175), "a5": (15, 255), 
"a4": (15, 335), "a3": (15, 415), "a2": (15, 495), "a1": (15, 575),

"b8": (95, 15), "b7": (95, 95), "b6": (95, 175), "b5": (95, 255),
"b4": (95, 335), "b3": (95, 415), "b2": (95, 495), "b1": (95, 575),

"c8": (175, 15), "c7": (175, 95), "c6": (175, 175), "c5": (175, 255),
"c4": (175, 335), "c3": (175, 415), "c2": (175, 495), "c1": (175, 575),

"d8": (255, 15), "d7": (255, 95), "d6": (255, 175), "d5": (255, 255),
"d4": (255, 335), "d3": (255, 415), "d2": (255, 495), "d1": (255, 575),

"e8": (335, 15), "e7": (335, 95), "e6": (335, 175), "e5": (335, 255),
"e4": (335, 335), "e3": (335, 415), "e2": (335, 495), "e1": (335, 575),

"f8": (415, 15), "f7": (415, 95), "f6": (415, 175), "f5": (415, 255),
"f4": (415, 335), "f3": (415, 415), "f2": (415, 495), "f1": (415, 575),

"g8": (495, 15), "g7": (495, 95), "g6": (495, 175), "g5": (495, 255),
"g4": (495, 335), "g3": (495, 415), "g2": (495, 495), "g1": (495, 575),

"h8": (575, 15), "h7": (575, 95), "h6": (575, 175), "h5": (575, 255),
"h4": (575, 335), "h3": (575, 415), "h2": (575, 495), "h1": (575, 575)
}

for name, (x, y) in Piece_Positions.items():
    Rects.append(pygame.Rect(x - 15, y - 15, 80, 80))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
                
    for name, (x, y) in Piece_Positions.items():
        square_x = x - 15
        square_y = y - 15

        column = square_x // 80
        row = square_y // 80

        if (column + row) % 2 == 0:
            pygame.draw.rect(window, (238, 238, 210), (square_x, square_y, 80, 80))
        else:
            pygame.draw.rect(window, (92, 176, 109), (square_x, square_y, 80, 80))
    window.blit(test_piece, Piece_Positions["a1"])

    pygame.display.update()