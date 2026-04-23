import socket


def send_tcp_request(host="212.182.24.27", port=2900):
    message_to_send = input("Wpisz wiadomość, którą chcesz wysłać do serwera: ")

    message_to_send = message_to_send[:20]

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.settimeout(15)
            client_socket.connect((host, port))

            client_socket.sendall(message_to_send.encode('utf-8'))

            received_data = client_socket.recv(20)
            server_response = received_data.decode('utf-8')

            print("Otrzymana odpowiedź:")
            print(server_response)

    except ConnectionRefusedError:
        print("Błąd: Serwer odrzucił połączenie.")
    except socket.timeout:
        print("Błąd: Przekroczono czas oczekiwania na odpowiedź.")
    except Exception as error:
        print(f"Wystąpił nieoczekiwany błąd: {error}")


if __name__ == "__main__":
    send_tcp_request()