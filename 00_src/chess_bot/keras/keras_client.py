import os
import warnings
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
warnings.filterwarnings('ignore')

import tensorflow as tf
import chess
import math
import tensorflow as tf
from chess_bot.keras.halfkp import get_halfkp_indeces

class KerasClient():
    model : tf.keras.Model

    def __init__(self):
        tf.get_logger().setLevel('ERROR')
        self.model = tf.keras.models.load_model('model/main.keras')

    def _evaluate_board(self, board:chess.Board) -> float:
        inputs = get_halfkp_indeces(board)
        inputs = (tf.sparse.reshape(inputs[0], [1, -1]), tf.sparse.reshape(inputs[1], [1, -1]))
        return self.model.predict(inputs, verbose=None)[0][0]

    def _minimax(self, board:chess.Board, depth:int, alpha:float, beta:float, is_maximizing:bool) -> float:
        if board.is_game_over():
            if board.is_checkmate():
                return -math.inf if is_maximizing else math.inf
            else:
                return 0  # draw/stalemate

        if depth == 0:
            return self._evaluate_board(board)

        if is_maximizing:
            max_eval = -math.inf
            for move in board.legal_moves:
                board.push(move)
                eval = self._minimax(board, depth - 1, alpha, beta, False)
                board.pop()
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break  # Beta cut-off
            return max_eval
        else:
            min_eval = math.inf
            for move in board.legal_moves:
                board.push(move)
                eval = self._minimax(board, depth - 1, alpha, beta, True)
                board.pop()
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    break  # Alpha cut-off
            return min_eval

    def find_best_move(self, board:chess.Board, depth=1) -> str:
        best_move = None
        best_value = -math.inf if board.turn == chess.WHITE else math.inf

        for move in board.legal_moves:
            board.push(move)
            board_value = self._minimax(board, depth - 1, -math.inf, math.inf, not board.turn)
            board.pop()

            if board.turn == chess.WHITE and board_value > best_value:
                best_value = board_value
                best_move = move
            elif board.turn == chess.BLACK and board_value < best_value:
                best_value = board_value
                best_move = move

        return best_move.uci()