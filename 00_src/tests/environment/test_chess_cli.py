from unittest.mock import patch
from io import StringIO
from environment.chess_cli import ChessCLI  # adjust import as needed

# Helper to run a session with mocked input/output
def run_cli_with_inputs(inputs):
    with patch("builtins.input", side_effect=inputs), \
         patch("sys.stdout", new_callable=StringIO) as mock_stdout:
        game = ChessCLI()
        game.start()
        return mock_stdout.getvalue()


def test_valid_move():
    output = run_cli_with_inputs(["e2e4", "quit"])
    assert "Move e2e4 played." in output
    assert "♙" in output  # Unicode pawn

def test_illegal_move():
    output = run_cli_with_inputs(["e1e5", "quit"])  # Illegal move
    assert "Illegal move." in output

def test_invalid_input():
    output = run_cli_with_inputs(["abc123", "quit"])
    assert "Unknown command or invalid move." in output

def test_undo_move():
    output = run_cli_with_inputs(["e2e4", "undo", "quit"])
    assert "Move e2e4 played." in output
    assert "Undid last move." in output

def test_reset_board():
    output = run_cli_with_inputs(["e2e4", "reset", "quit"])
    assert "Board reset." in output

def test_toggle_eninge():
    output = run_cli_with_inputs(["toggle_engine", "toggle_engine", "toggle_engine", "e2e4", "quit"])
    assert "Switched to keras" in output
    assert "Switched to stockfish" in output

def test_display_board():
    output = run_cli_with_inputs(["board", "quit"])
    assert "♖ ♘ ♗ ♕ ♔ ♗ ♘ ♖" in output  # Should contain initial board layout

def test_quit_command():
    output = run_cli_with_inputs(["quit"])
    assert "Goodbye!" in output