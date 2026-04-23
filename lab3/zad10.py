import socket


def resolve_hostname_via_udp(host="212.182.24.27", port=2907):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
            client_socket.settimeout(10)

            hostname_to_send = input("Podaj nazwę hostname: ")

            client_socket.sendto(hostname_to_send.encode('utf-8'), (host, port))

            response_data, server_address = client_socket.recvfrom(4096)
            resolved_ip = response_data.decode('utf-8')

            print(f"Odpowiedź z serwera ({server_address}):")
            print(f"Adres IP: {resolved_ip}")

    except socket.timeout:
        print("Błąd: Przekroczono czas oczekiwania na odpowiedź z serwera.")
    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    resolve_hostname_via_udp()