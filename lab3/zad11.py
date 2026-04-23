import socket


def send_fixed_length_message(host="212.182.24.27", port=2908):
    try:
        user_input = input("Wpisz wiadomość: ")

        if len(user_input) > 20:
            formatted_message = user_input[:20]
        else:
            formatted_message = user_input.ljust(20)

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.settimeout(10)
            client_socket.connect((host, port))

            print(f"Wysyłanie wiadomości: '{formatted_message}'")
            client_socket.sendall(formatted_message.encode('utf-8'))

            response_data = client_socket.recv(20)
            decoded_response = response_data.decode('utf-8')

            print("Odpowiedź z serwera:")
            print(f"'{decoded_response}'")

    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    send_fixed_length_message()