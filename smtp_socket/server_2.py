"""Server 2 (Bob's mail server): receives from server 1 and delivers to client 2."""
import json

from common import HOST, SERVER_2_CLIENT_PORT, SERVER_2_PORT, create_server, recv_all


def main():
    # Port where server 1 (acting as a client) delivers messages
    relay_sock = create_server(HOST, SERVER_2_PORT)
    # Same server, another port: where client 2 (Bob) picks up messages
    mailbox_sock = create_server(HOST, SERVER_2_CLIENT_PORT)
    print('(**) Server 2 started on (' + HOST + ':' + str(SERVER_2_PORT) + ')', flush=True)

    while True:
        conn, addr = relay_sock.accept()
        with conn:
            print('(@) Client connected ' + str(addr))
            client_msg = recv_all(conn)
        if not client_msg:
            continue

        d = json.loads(client_msg)
        print('(OK) Message received!')
        print('Message content: ', d)

        client_conn, _ = mailbox_sock.accept()
        with client_conn:
            client_conn.sendall(client_msg)


if __name__ == '__main__':
    main()
