import socket


def parse_packet_and_verify(server_ip="212.182.24.27", server_port=2911):
    hex_packet = (
        "4500004ef7fa400038069d33d4b6181bc0a800020b54b9a6fbf93c57"
        "c10a06c1801800e3ce9c00000101080a03a6eb01000bf8e56e657477"
        "6f726b2070726f6772616d6d696e6720696e20707974686f6e206973"
        "2066756e"
    )

    try:
        packet_bytes = bytes.fromhex(hex_packet)

        # --- PARSOWANIE IP ---
        version = packet_bytes[0] >> 4
        ihl = (packet_bytes[0] & 0x0F) * 4
        protocol_type = packet_bytes[9]

        src_ip = socket.inet_ntoa(packet_bytes[12:16])
        dst_ip = socket.inet_ntoa(packet_bytes[16:20])

        # Wiadomość A
        msg_a = f"zad15odpA;ver;{version};srcip;{src_ip};dstip;{dst_ip};type;{protocol_type}"

        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp_socket:
            udp_socket.settimeout(5)

            # Wysłanie Części A
            print(f"Wysyłanie części A: {msg_a}")
            udp_socket.sendto(msg_a.encode('utf-8'), (server_ip, server_port))

            resp_a, _ = udp_socket.recvfrom(4096)
            status_a = resp_a.decode('utf-8').strip()
            print(f"Odpowiedź serwera (A): {status_a}")

            if status_a == "TAK":
                # --- PARSOWANIE WARSTWY TRANSPORTOWEJ ---
                transport_start = ihl

                src_port = int.from_bytes(packet_bytes[transport_start: transport_start + 2], "big")
                dst_port = int.from_bytes(packet_bytes[transport_start + 2: transport_start + 4], "big")

                if protocol_type == 6:  # TCP
                    tcp_offset = (packet_bytes[transport_start + 12] >> 4) * 4
                    data_start = transport_start + tcp_offset
                elif protocol_type == 17:  # UDP
                    data_start = transport_start + 8
                else:
                    print("Nieobsługiwany protokół warstwy transportowej.")
                    return

                extracted_data = packet_bytes[data_start:].decode('utf-8')

                # Wiadomość B
                msg_b = f"zad15odpB;srcport;{src_port};dstport;{dst_port};data;{extracted_data}"

                print(f"Wysyłanie części B: {msg_b}")
                udp_socket.sendto(msg_b.encode('utf-8'), (server_ip, server_port))

                resp_b, _ = udp_socket.recvfrom(4096)
                print(f"Odpowiedź serwera (B): {resp_b.decode('utf-8')}")

    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    parse_packet_and_verify()