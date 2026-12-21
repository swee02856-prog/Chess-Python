import chess
import random

def ai_move(board):
    move = random.choice(list(board.legal_moves))
    print(f"Ai plays: {board.san(move)}")
    return move