"""Client 1 (Alice): sends a message to her mail server (server 1)."""
import datetime
import json
import socket

from common import HOST, SERVER_1_PORT, recv_all


def main():
    print('\t\t\t(@) Client 1')
    msg = input('(#) Type a message: ')

    data = {
        "verb": "sendto",
        "timestamp": str(datetime.datetime.now()),
        "payload": msg,
    }

    with socket.create_connection((HOST, SERVER_1_PORT)) as sock:
        sock.sendall(json.dumps(data).encode('utf-8'))
        sock.shutdown(socket.SHUT_WR)  # tells server 1 the message is complete
        server_message = recv_all(sock)

    print('(OK) Message sent!')
    print('\tMessage content --> ' + server_message.decode('utf-8'))


if __name__ == '__main__':
    main()
