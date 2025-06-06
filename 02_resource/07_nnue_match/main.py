import tensorflow as tf
import chess
import math
import tensorflow as tf
from tensorflow.keras.models import load_model
from halfkp import get_halfkp_indeces

model = load_model('checkpoints/01.keras')

def evaluate_board(board):
    inputs = get_halfkp_indeces(board)
    inputs = (tf.sparse.reshape(inputs[0], [1, -1]), tf.sparse.reshape(inputs[1], [1, -1]))
    return model.predict(inputs, verbose=None)[0][0]

def minimax(board, depth, alpha, beta, is_maximizing):
    if board.is_game_over():
        if board.is_checkmate():
            return -math.inf if is_maximizing else math.inf
        else:
            return 0  # draw/stalemate

    if depth == 0:
        return evaluate_board(board)

    if is_maximizing:
        max_eval = -math.inf
        for move in board.legal_moves:
            board.push(move)
            eval = minimax(board, depth - 1, alpha, beta, False)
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
            eval = minimax(board, depth - 1, alpha, beta, True)
            board.pop()
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break  # Alpha cut-off
        return min_eval

def find_best_move(board, depth):
    best_move = None
    best_value = -math.inf if board.turn == chess.WHITE else math.inf

    for move in board.legal_moves:
        board.push(move)
        board_value = minimax(board, depth - 1, -math.inf, math.inf, not board.turn)
        board.pop()

        if board.turn == chess.WHITE and board_value > best_value:
            best_value = board_value
            best_move = move
        elif board.turn == chess.BLACK and board_value < best_value:
            best_value = board_value
            best_move = move

    return best_move

def chess_bot(obs):
    """Chess bot"""
    board = chess.Board(fen=obs.board)
    return find_best_move(board, 1).uci()