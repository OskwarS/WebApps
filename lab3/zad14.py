import socket


def parse_tcp_and_verify(server_ip="212.182.24.27", server_port=2909):
    hex_data = "0b54898b1f9a18ecbbb164f2801800e3677100000101080a02c1a4ee001a4cee68656c6c6f203a29"

    try:
        raw_bytes = bytes.fromhex(hex_data)

        source_port = int.from_bytes(raw_bytes[0:2], byteorder='big')
        dest_port = int.from_bytes(raw_bytes[2:4], byteorder='big')

        header_length = (raw_bytes[12] >> 4) * 4

        extracted_data = raw_bytes[header_length:].decode('utf-8')

        formatted_string = f"zad13odp;src;{source_port};dst;{dest_port};data;{extracted_data}"

        print("Przygotowana wiadomość do wysłania:")
        print(formatted_string)

        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp_socket:
            udp_socket.settimeout(10)
            udp_socket.sendto(formatted_string.encode('utf-8'), (server_ip, server_port))

            response_bytes, _ = udp_socket.recvfrom(4096)
            server_response = response_bytes.decode('utf-8')

            print("Odpowiedź serwera weryfikującego:")
            print(server_response)

    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    parse_tcp_and_verify()