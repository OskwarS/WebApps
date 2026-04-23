import socket


def run_echo_server():
    host = '127.0.0.1'
    port = 65432

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)

    print(f"Serwer echa nasłuchuje na {host}:{port}...")

    while True:
        client_connection, client_address = server_socket.accept()
        print(f"Podłączono klienta o adresie: {client_address}")

        try:
            while True:
                received_data = client_connection.recv(1024)
                if not received_data:
                    break

                decoded_message = received_data.decode('utf-8')
                print(f"Odebrano wiadomość: {decoded_message}")

                client_connection.sendall(received_data)
                print("Wiadomość została odesłana do klienta.")
        finally:
            client_connection.close()
            print("Zakończono połączenie z klientem.\n")


if __name__ == "__main__":
    run_echo_server()