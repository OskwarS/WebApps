import socket
import random


def run_guessing_server():
    host = '127.0.0.1'
    port = 2913

    secret_number = random.randint(1, 100)

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)

    print(f"Serwer nasłuchuje na {host}:{port}...")

    is_guessed = False

    while not is_guessed:
        client_connection, client_address = server_socket.accept()
        print(f"Podłączono klienta o adresie: {client_address}")

        try:
            while True:
                received_data = client_connection.recv(1024)
                if not received_data:
                    break

                decoded_message = received_data.decode('utf-8').strip()

                try:
                    guessed_number = int(decoded_message)

                    if guessed_number < secret_number:
                        client_connection.sendall("Wysłana liczba jest mniejsza od wylosowanej.".encode('utf-8'))
                    elif guessed_number > secret_number:
                        client_connection.sendall("Wysłana liczba jest większa od wylosowanej.".encode('utf-8'))
                    else:
                        client_connection.sendall("Zgadłeś! Serwer kończy działanie.".encode('utf-8'))
                        is_guessed = True
                        break
                except ValueError:
                    client_connection.sendall("Błąd: Przesłana wiadomość nie jest liczbą całkowitą.".encode('utf-8'))
        finally:
            client_connection.close()
            print("Zakończono połączenie z klientem.\n")

    server_socket.close()
    print("Serwer został wyłączony.")


if __name__ == "__main__":
    run_guessing_server()