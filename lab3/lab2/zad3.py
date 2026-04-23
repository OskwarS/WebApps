import socket
import sys


def start_interactive_client():
    target_host = "212.182.24.27"
    target_port = 2900

    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((target_host, target_port))
        print(f"Połączono z serwerem {target_host}:{target_port}")
        print("Wpisz 'exit', aby zakończyć.")

        while True:
            user_message = input("Wiadomość do wysłania: ")

            if user_message.lower() == 'exit':
                break

            client_socket.send(user_message.encode('utf-8'))

            server_data = client_socket.recv(4096)
            if not server_data:
                print("Serwer zakończył połączenie.")
                break

            print(f"Odpowiedź: {server_data.decode('utf-8')}")

    except socket.error as error_info:
        print(f"Błąd połączenia: {error_info}")
    finally:
        client_socket.close()
        print("Połączenie zostało zamknięte.")


if __name__ == "__main__":
    start_interactive_client()