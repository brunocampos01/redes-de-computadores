"""Shared settings and helpers for the SMTP socket simulator."""
import socket

HOST = '127.0.0.1'
SERVER_1_PORT = 8000         # client 1 (Alice) -> server 1
SERVER_2_PORT = 8001         # server 1 -> server 2
SERVER_2_CLIENT_PORT = 8003  # client 2 (Bob) <- server 2

BUFFER_SIZE = 1024


def recv_all(sock):
    """Read from the socket until the peer closes its sending side (EOF)."""
    chunks = []
    while True:
        chunk = sock.recv(BUFFER_SIZE)
        if not chunk:
            break
        chunks.append(chunk)
    return b''.join(chunks)


def create_server(host, port):
    """Create a TCP socket listening on (host, port)."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Allows restarting the server right away (avoids "Address already in use").
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((host, port))
    sock.listen(1)
    return sock
