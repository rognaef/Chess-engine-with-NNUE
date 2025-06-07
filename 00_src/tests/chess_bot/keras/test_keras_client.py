import pytest
import chess
from chess_bot.keras.keras_client import KerasClient

@pytest.fixture
def client():
    # Before each
    client = KerasClient()
    yield client
    # After each
    del client

def test_find_best_move_white(client):
    board = chess.Board()
    assert client.find_best_move(board, depth=2) is not None

def test_find_best_move_black(client):
    board = chess.Board()
    board.push(chess.Move.from_uci("e2e4"))
    assert client.find_best_move(board, depth=2) is not None

def test_find_best_move_fools_mate(client):
    board = chess.Board()
    board.push(chess.Move.from_uci("f2f3"))
    board.push(chess.Move.from_uci("e7e5"))
    board.push(chess.Move.from_uci("g2g4"))
    # board.push(chess.Move.from_uci("d8h4")) checkmate
    assert client.find_best_move(board, depth=2) is not None