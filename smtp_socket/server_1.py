"""Server 1 (Alice's mail server): receives from client 1 and relays to server 2."""
import socket

from common import HOST, SERVER_1_PORT, SERVER_2_PORT, create_server, recv_all


def main():
    # Server 1 must serve client 1
    server_sock = create_server(HOST, SERVER_1_PORT)
    print('(*) Server 1 started on (' + HOST + ':' + str(SERVER_1_PORT) + ')', flush=True)

    while True:
        conn, addr = server_sock.accept()
        with conn:
            print('(@) Client connected ' + str(addr))
            client_message = recv_all(conn)
            if not client_message:
                continue
            print('(#) Message received from client --> ' + client_message.decode('utf-8'))
            conn.sendall(client_message)  # acknowledges by echoing the message

        # Server 1 now behaves like a "client" and connects to server 2
        print('\n(**) Sending msg to server 2...')
        with socket.create_connection((HOST, SERVER_2_PORT)) as relay:
            relay.sendall(client_message)
        print('(OK) Message sent!')


if __name__ == '__main__':
    main()
