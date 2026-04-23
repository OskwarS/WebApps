import socket


def run_udp_hostname_lookup_client():
    server_host = '212.182.24.27'
    server_port = 2906

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client_socket.settimeout(10)

    try:
        ip_address = input("Podaj adres IP, który chcesz sprawdzić: ")

        client_socket.sendto(ip_address.encode('utf-8'), (server_host, server_port))

        response_data, server_info = client_socket.recvfrom(4096)

        print(f"Odebrano dane z {server_info[0]}:")
        print(f"Nazwa hostname: {response_data.decode('utf-8')}")

    except socket.timeout:
        print("Błąd: Przekroczono czas oczekiwania na odpowiedź serwera.")
    except socket.error as error_info:
        print(f"Wystąpił błąd podczas komunikacji: {error_info}")
    finally:
        client_socket.close()


if __name__ == "__main__":
    run_udp_hostname_lookup_client()