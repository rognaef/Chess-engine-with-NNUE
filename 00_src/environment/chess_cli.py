import chess
from chess import Square, Move
from chess_bot.stockfish_client import StockfishClient
from colorama import Fore, Style, init

UNICODE_PIECES = {
    "r": "♜", "n": "♞", "b": "♝", "q": "♛", "k": "♚", "p": '♟',
    "R": "♖", "N": "♘", "B": "♗", "Q": "♕", "K": "♔", "P": "♙"
}

class ChessCLI:
    bot:StockfishClient
    board:chess.Board

    def __init__(self) -> None:
        self.bot = StockfishClient(file_path_nnue="nnue/main.nnue")
        self.board = chess.Board()
        init(autoreset=True)

    def start(self) ->None:
        print("Welcome")
        print("Type a move (e.g., e2e4), or a command ('undo', 'reset', 'quit'):")
        self._display_board()

        while True:
            cmd = input("\n> ").strip().lower()

            if cmd == "quit":
                del self.bot
                print("Goodbye!")
                break
            elif cmd == "undo":
                if self.board.move_stack:
                    self.board.pop()
                    self.board.pop()
                    print("Undid last move.")
                else:
                    print("No moves to undo.")
                self._display_board()
            elif cmd == "reset":
                self.board.reset()
                print("Board reset.")
                self._display_board()
            elif self._is_move(cmd):
                try:
                    move = chess.Move.from_uci(cmd)
                    if move in self.board.legal_moves:
                        self.board.push(move)
                        print(f"Move {cmd} played.")
                        self._display_board()
                        # opponent
                        bot_move = self.bot.eval_best_move([move.uci() for move in self.board.move_stack])
                        move = chess.Move.from_uci(bot_move)
                        self.board.push(move)
                        print(f"Opponent played {bot_move}.")
                        self._display_board()
                    else:
                        print("Illegal move.")
                except ValueError:
                    print("Invalid move format.")
            else:
                print("Unknown command or invalid move.")

    def _is_move(self, cmd: str) -> bool:
        return len(cmd) in [4, 5] and all(c.isalnum() for c in cmd)
    
    def _display_board(self) -> None:
        board_str = ""
        last_move = self.board.peek() if self.board.move_stack else None

        for rank in range(7, -1, -1):
            board_str += f"{rank + 1}  "
            for file in range(8):
                square = chess.square(file, rank)
                piece = self.board.piece_at(square)
                symbol = UNICODE_PIECES.get(piece.symbol(), "·") if piece else "·"
                board_str += self._format_square(symbol, square, last_move)
            board_str += "\n"

        board_str += "\n   a b c d e f g h\n"
        print(board_str)

    def _format_square(self, symbol:str, square:Square, last_move:Move) -> str:
        if last_move and (square == last_move.from_square or square == last_move.to_square):
            return f"{Fore.GREEN}{symbol} {Style.RESET_ALL}"
        return f"{symbol} "