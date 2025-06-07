import pytest
from chess_bot.stockfish.stockfish_client import StockfishClient

@pytest.fixture
def client():
    # Before each
    client = StockfishClient()
    yield client
    # After each
    del client

def test_is_ready(client):
    assert client.is_ready()

def test_eval_best_move(client):
    moves = ['e2e4', 'e7e5', 'g1f3', 'b8c6', 'f1b5', 'a7a6']
    assert client.eval_best_move(moves=moves) == "b5a4"

def test_load_nnue():
    testee = StockfishClient(file_path_nnue="model/test.nnue")
    del testee