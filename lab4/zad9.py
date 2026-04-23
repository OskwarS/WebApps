import socket


def validate_message(message):
    parts = message.split(';')

    if len(parts) != 7:
        return "BAD_SYNTAX"

    if parts[0] != "zad14odp" or parts[1] != "src" or parts[3] != "dst" or parts[5] != "data":
        return "BAD_SYNTAX"

    src_port = parts[2]
    dst_port = parts[4]
    data_payload = parts[6]

    expected_src = "60788"
    expected_dst = "2901"
    expected_data = "programming in python is fun"

    if src_port == expected_src and dst_port == expected_dst and data_payload == expected_data:
        return "TAK"
    else:
        return "NIE"


def run_server():
    host = '127.0.0.1'
    port = 65437

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))

    print(f"Serwer sprawdzający datagram UDP nasłuchuje na {host}:{port}...")

    while True:
        received_data, client_address = server_socket.recvfrom(1024)
        decoded_message = received_data.decode('utf-8')

        print(f"Odebrano wiadomość od {client_address}: {decoded_message}")

        response = validate_message(decoded_message)

        server_socket.sendto(response.encode('utf-8'), client_address)


if __name__ == "__main__":
    run_server()