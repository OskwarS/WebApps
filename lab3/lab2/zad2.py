import socket


def run_tcp_client():
    server_address = '212.182.24.27'
    server_port = 2900

    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.settimeout(10)

        print(f"Próba połączenia z {server_address}:{server_port}...")
        client_socket.connect((server_address, server_port))

        message_to_send = input("Wprowadź wiadomość do wysłania: ")
        client_socket.send(message_to_send.encode('utf-8'))

        received_data = client_socket.recv(1024)
        print("Odpowiedź z serwera:")
        print(received_data.decode('utf-8'))

    except socket.error as error_info:
        print(f"Błąd sieciowy: {error_info}")
    finally:
        client_socket.close()
        print("Połączenie zamknięte.")


if __name__ == '__main__':
    run_tcp_client()