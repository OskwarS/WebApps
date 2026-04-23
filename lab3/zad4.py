import socket


def run_udp_client(host="212.182.24.27", port=2901):
    user_input = input("Wpisz wiadomość do wysłania przez UDP: ")
    message_to_send = user_input.encode('utf-8')

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
            client_socket.settimeout(10)

            client_socket.sendto(message_to_send, (host, port))

            response_data, server_address = client_socket.recvfrom(4096)

            decoded_response = response_data.decode('utf-8')
            print(f"Otrzymano odpowiedź z {server_address}:")
            print(decoded_response)

    except socket.timeout:
        print("Błąd: Przekroczono czas oczekiwania (UDP nie gwarantuje dostarczenia pakietu).")
    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    run_udp_client()