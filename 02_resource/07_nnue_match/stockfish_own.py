import docker
import tarfile
import io
import os
import time
from docker.client import DockerClient
from docker.models.containers import Container
from docker.transport.npipesocket import NpipeSocket
import chess

class StockfishClient():
    client: DockerClient
    container: Container
    socket: NpipeSocket

    def __init__(self, image:str="stockfish", container_name:str=None, file_path_nnue:str=None):
        self.client = docker.from_env()
        self.container: Container = self.client.containers.run(
            image,
            stdin_open=True,
            tty=True,
            detach=True,
            name=container_name or None,  # Avoid name conflicts if not set
        )

        self.socket = self.container.attach_socket(params={"stdin": 1, "stdout": 1, "stream": 1})
        self.socket.setblocking(0)  # Use non-blocking mode for better responsiveness
        if file_path_nnue is not None:
            file_path_docker = "/tmp/main.nnue"
            self._copy_file_to_container(file_path_nnue, file_path_docker)
            self._send(f"setoption name EvalFile value {file_path_docker}", end_marker=file_path_docker)

    def is_ready(self) -> bool:
        return "readyok" in self._send("isready", end_marker="readyok")
    
    def eval_best_move(self, fen:str, depth: int = 15) -> str:
        position_command = f"position fen {fen}"
        self._send(content=position_command, end_marker=fen)
        tokens = self._send(content = "go depth {depth}".format(depth=depth), end_marker="bestmove").split()
        try:
            bestmove_index = tokens.index("bestmove")
            return tokens[bestmove_index + 1]
        except (ValueError, IndexError):
            return None
    
    def _send(self, content: str, bufsize: int = 4096, timeout: float = 5.0, end_marker:str = None) -> str:
        self.socket.sendall((content.strip() + "\n").encode("utf-8"))

        output = b""
        decoded = ""
        end_time = time.time() + timeout

        while time.time() < end_time:
            try:
                chunk = self.socket.recv(bufsize)
                if not chunk:
                    break
                output += chunk
                decoded = output.decode("utf-8", errors="replace")

                if end_marker and end_marker in decoded:
                    break
            except BlockingIOError:
                continue  # Wait for more data

        return decoded    
    
    def _copy_file_to_container(self, src_path, dest_path):
        # Create a tar archive in memory
        tar_stream = io.BytesIO()
        with tarfile.open(fileobj=tar_stream, mode="w") as tar:
            arcname = os.path.basename(dest_path)
            tar.add(src_path, arcname=arcname)
        tar_stream.seek(0)

        # Upload to container
        self.container.put_archive(path=os.path.dirname(dest_path), data=tar_stream)

    def __del__(self):
        if hasattr(self, 'socket'):
            try:
                self.socket.close()
            except Exception:
                pass

        if hasattr(self, 'container'):
            try:
                self.container.stop()
                self.container.remove()
            except Exception:
                pass

stockfish = StockfishClient(file_path_nnue="checkpoints/main.nnue")

def chess_bot(obs):
    """Chess bot"""
    board = chess.Board(fen=obs.board)
    return stockfish.eval_best_move(obs.board)