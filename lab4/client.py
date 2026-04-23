import socket


def run_client():
    host = '127.0.0.1'
    port = 65432

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((host, port))

        message_to_send = "Witaj serwerze, proszę o czas."
        client_socket.sendall(message_to_send.encode('utf-8'))

        received_response = client_socket.recv(1024)
        print(f"Odpowiedź z serwera: {received_response.decode('utf-8')}")

    finally:
        client_socket.close()


if __name__ == "__main__":
    run_client()