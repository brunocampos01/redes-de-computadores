"""Client 2 (Bob): picks up the message from his mail server (server 2)."""
import json
import socket

from common import HOST, SERVER_2_CLIENT_PORT, recv_all


def main():
    print('\t\t(@) Client 2')
    print('(WAIT) Waiting for message from client 1 ...')

    with socket.create_connection((HOST, SERVER_2_CLIENT_PORT)) as sock:
        server_message = recv_all(sock)

    d = json.loads(server_message)
    print('(OK) Message received')
    print('Message content: ', d)


if __name__ == '__main__':
    main()
