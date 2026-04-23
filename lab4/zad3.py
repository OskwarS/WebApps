import socket


def run_udp_echo_server():
    host = '127.0.0.1'
    port = 65433

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))

    print(f"Serwer echa UDP nasłuchuje na {host}:{port}...")

    while True:
        received_data, client_address = server_socket.recvfrom(1024)

        decoded_message = received_data.decode('utf-8')
        print(f"Odebrano wiadomość od {client_address}: {decoded_message}")

        server_socket.sendto(received_data, client_address)
        print("Wiadomość została odesłana do klienta.\n")


if __name__ == "__main__":
    run_udp_echo_server()