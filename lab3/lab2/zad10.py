import socket


def run_udp_ip_lookup_client():
    server_host = '212.182.24.27'
    server_port = 2907

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client_socket.settimeout(10)

    try:
        hostname = input("Podaj nazwę hostname, którą chcesz sprawdzić: ")

        client_socket.sendto(hostname.encode('utf-8'), (server_host, server_port))

        response_data, server_info = client_socket.recvfrom(4096)

        print(f"Odebrano dane z {server_info[0]}:")
        print(f"Adres IP: {response_data.decode('utf-8')}")

    except socket.timeout:
        print("Błąd: Przekroczono czas oczekiwania na odpowiedź serwera.")
    except socket.error as error_info:
        print(f"Wystąpił błąd komunikacji: {error_info}")
    finally:
        client_socket.close()


if __name__ == "__main__":
    run_udp_ip_lookup_client()