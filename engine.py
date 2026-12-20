import chess
import random

def chess_engine(board):
        if board.is_game_over():
              return None
        if board.turn == chess.BLACK:
            move = random.choice(list(board.legal_moves))
            return move

        return None
