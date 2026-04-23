import socket


def run_udp_client():
    server_address = '212.182.24.27'
    server_port = 2901

    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        client_socket.settimeout(10)

        message_to_send = input("Wpisz wiadomość do wysłania przez UDP: ")

        client_socket.sendto(message_to_send.encode('utf-8'), (server_address, server_port))

        received_data, server_info = client_socket.recvfrom(4096)

        print("Otrzymano odpowiedź:")
        print(received_data.decode('utf-8'))

    except socket.error as error_info:
        print(f"Wystąpił błąd: {error_info}")
    finally:
        client_socket.close()
        print("Zakończono działanie klienta.")


if __name__ == '__main__':
    run_udp_client()