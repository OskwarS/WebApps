import socket


def send_fixed_message_safe(host="212.182.24.27", port=2908):
    try:
        user_input = input("Wpisz wiadomość: ")

        if len(user_input) > 20:
            formatted_message = user_input[:20]
        else:
            formatted_message = user_input.ljust(20)

        message_bytes = formatted_message.encode('utf-8')

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.settimeout(10)
            client_socket.connect((host, port))

            client_socket.sendall(message_bytes)

            received_chunks = []
            total_received = 0
            while total_received < 20:
                chunk = client_socket.recv(20 - total_received)
                if not chunk:
                    break
                received_chunks.append(chunk)
                total_received += len(chunk)

            full_response = b"".join(received_chunks)

            if len(full_response) == 20:
                print("Otrzymana pełna odpowiedź (20 znaków):")
                print(f"'{full_response.decode('utf-8')}'")
            else:
                print("Błąd: Serwer przedwcześnie zamknął połączenie.")

    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    send_fixed_message_safe()