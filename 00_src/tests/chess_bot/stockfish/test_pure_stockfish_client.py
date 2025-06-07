import pytest
from unittest.mock import MagicMock, patch
from chess_bot.stockfish.stockfish_client import StockfishClient

@pytest.fixture
def mock_container():
    container = MagicMock()
    container.attach_socket.return_value.recv = MagicMock()
    container.attach_socket.return_value.sendall = MagicMock()
    return container


@patch("docker.from_env")
def test_is_ready_true(mock_docker):
    mock_socket = MagicMock()
    mock_socket.recv.side_effect = [b"readyok"]
    container = MagicMock()
    container.attach_socket.return_value = mock_socket
    mock_docker.return_value.containers.run.return_value = container

    testee = StockfishClient()
    assert testee.is_ready() is True


@patch("docker.from_env")
def test_eval_best_move(mock_docker):
    mock_socket = MagicMock()
    # simulate the position command returning the last move (b1c3), then bestmove
    mock_socket.recv.side_effect = [
        b"info depth 1 ... pv e2e4\n",  # response for position
        b"info depth 10 ... bestmove e2e4 ponder e7e5\n"  # response for go
    ]
    container = MagicMock()
    container.attach_socket.return_value = mock_socket
    mock_docker.return_value.containers.run.return_value = container

    testee = StockfishClient()
    move = testee.eval_best_move(["e2e4"])
    assert move == "e2e4"


@patch("docker.from_env")
def test_cleanup(mock_docker):
    socket_mock = MagicMock()
    container_mock = MagicMock()
    container_mock.attach_socket.return_value = socket_mock
    mock_docker.return_value.containers.run.return_value = container_mock

    testee = StockfishClient()
    del testee

    socket_mock.close.assert_called()
    container_mock.stop.assert_called()
    container_mock.remove.assert_called()