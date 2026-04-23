import socket


def validate_packet_data(message):
    parts = message.split(';')

    if len(parts) > 0 and parts[0] == "zad15odpA":
        if len(parts) != 9:
            return "BAD_SYNTAX"
        if parts[1] != "ver" or parts[3] != "srcip" or parts[5] != "dstip" or parts[7] != "type":
            return "BAD_SYNTAX"

        version = parts[2]
        src_ip = parts[4]
        dst_ip = parts[6]
        protocol_type = parts[8]

        if version == "4" and src_ip == "212.182.24.27" and dst_ip == "192.168.0.2" and protocol_type == "6":
            return "TAK"
        else:
            return "NIE"

    elif len(parts) > 0 and parts[0] == "zad15odpB":
        if len(parts) != 7:
            return "BAD_SYNTAX"
        if parts[1] != "srcport" or parts[3] != "dstport" or parts[5] != "data":
            return "BAD_SYNTAX"

        src_port = parts[2]
        dst_port = parts[4]
        payload_data = parts[6]

        if src_port == "2900" and dst_port == "47526" and payload_data == "network programming is fun":
            return "TAK"
        else:
            return "NIE"

    return "BAD_SYNTAX"


def run_server():
    host = '127.0.0.1'
    port = 65439

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))

    print(f"Serwer weryfikujący pakiet IP nasłuchuje na {host}:{port}...")

    while True:
        received_data, client_address = server_socket.recvfrom(1024)
        decoded_message = received_data.decode('utf-8')

        print(f"Odebrano wiadomość od {client_address}: {decoded_message}")

        validation_response = validate_packet_data(decoded_message)

        server_socket.sendto(validation_response.encode('utf-8'), client_address)


if __name__ == "__main__":
    run_server()