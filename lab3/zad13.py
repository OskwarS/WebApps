import socket


def parse_udp_datagram_and_send(server_ip="212.182.24.27", server_port=2910):
    hex_datagram = "ed740b550024effd70726f6772616d6d696e6720696e20707974686f6e2069732066756e"

    try:
        datagram_bytes = bytes.fromhex(hex_datagram)

        src_port = int.from_bytes(datagram_bytes[0:2], byteorder='big')
        dst_port = int.from_bytes(datagram_bytes[2:4], byteorder='big')
        data_content = datagram_bytes[8:].decode('utf-8')

        output_message = f"zad14odp;src;{src_port};dst;{dst_port};data;{data_content}"

        print(f"Wygenerowana wiadomość: {output_message}")

        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
            client_socket.settimeout(10)
            client_socket.sendto(output_message.encode('utf-8'), (server_ip, server_port))

            response, address = client_socket.recvfrom(4096)
            print(f"Odpowiedź z serwera: {response.decode('utf-8')}")

    except socket.timeout:
        print("Błąd: Przekroczono czas oczekiwania na odpowiedź z serwera.")
    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    parse_udp_datagram_and_send()