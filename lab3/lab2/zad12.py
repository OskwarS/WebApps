import socket


def send_all(sock, message):
    bytes_sent = 0
    message_bytes = message.encode('utf-8')
    while bytes_sent < len(message_bytes):
        sent = sock.send(message_bytes[bytes_sent:])
        if sent == 0:
            raise RuntimeError("Połączenie przerwane podczas wysyłania")
        bytes_sent += sent


def receive_all(sock, length):
    chunks = []
    bytes_received = 0
    while bytes_received < length:
        chunk = sock.recv(length - bytes_received)
        if chunk == b'':
            raise RuntimeError("Połączenie przerwane podczas odbierania")
        chunks.append(chunk)
        bytes_received += len(chunk)
    return b''.join(chunks)


def run_reliable_tcp_client():
    server_address = '212.182.24.27'
    server_port = 2908
    message_length = 20

    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.settimeout(10)

        print(f"Próba połączenia z {server_address}:{server_port}...")
        client_socket.connect((server_address, server_port))

        user_input = input("Wprowadź wiadomość (max 20 znaków): ")
        formatted_message = user_input[:message_length].ljust(message_length)

        print(f"Wysyłanie: '{formatted_message}'")
        send_all(client_socket, formatted_message)

        received_bytes = receive_all(client_socket, message_length)

        print("Odpowiedź z serwera:")
        print(f"'{received_bytes.decode('utf-8')}'")

    except socket.error as error_info:
        print(f"Błąd sieciowy: {error_info}")
    except RuntimeError as runtime_error:
        print(f"Błąd transmisji: {runtime_error}")
    finally:
        client_socket.close()
        print("Połączenie zamknięte.")


if __name__ == '__main__':
    run_reliable_tcp_client()