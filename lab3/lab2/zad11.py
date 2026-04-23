import socket


def run_fixed_length_tcp_client():
    server_address = '212.182.24.27'
    server_port = 2908

    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.settimeout(10)

        print(f"Próba połączenia z {server_address}:{server_port}...")
        client_socket.connect((server_address, server_port))

        user_input = input("Wprowadź wiadomość (max 20 znaków): ")

        # Formatowanie wiadomości:
        # [:20] przycina tekst do 20 znaków jeśli jest za długi
        # ljust(20) dopełnia spacjami do 20 znaków jeśli jest za krótki
        formatted_message = user_input[:20].ljust(20)

        print(f"Wysyłanie: '{formatted_message}' (Długość: {len(formatted_message)})")
        client_socket.send(formatted_message.encode('utf-8'))

        # Odbieranie dokładnie 20 bajtów
        received_data = client_socket.recv(20)

        print("Odpowiedź z serwera:")
        print(f"'{received_data.decode('utf-8')}'")

    except socket.error as error_info:
        print(f"Błąd sieciowy: {error_info}")
    finally:
        client_socket.close()
        print("Połączenie zamknięte.")


if __name__ == '__main__':
    run_fixed_length_tcp_client()