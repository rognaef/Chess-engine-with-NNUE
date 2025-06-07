import chess
from chess_bot.keras.halfkp import get_halfkp_indeces

def test_get_halfkp_indeces():
    board = chess.Board()
    result = get_halfkp_indeces(board)
    assert len(result) == 2