import socket


def get_hostname_from_server(host="212.182.24.27", port=2906):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
            client_socket.settimeout(10)

            ip_address = input("Podaj adres IP do sprawdzenia: ")

            client_socket.sendto(ip_address.encode('utf-8'), (host, port))

            received_data, server_address = client_socket.recvfrom(4096)
            hostname = received_data.decode('utf-8')

            print(f"Odpowiedź z serwera ({server_address}):")
            print(f"Hostname: {hostname}")

    except socket.timeout:
        print("Błąd: Przekroczono czas oczekiwania na odpowiedź z serwera.")
    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    get_hostname_from_server()