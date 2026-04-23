import socket


def resolve_ip(hostname):
    try:
        ip_address = socket.gethostbyname(hostname)
        return ip_address
    except socket.gaierror:
        return "Błąd: Nie można rozwiązać podanej nazwy hosta"
    except Exception:
        return "Błąd: Wystąpił nieoczekiwany problem z siecią"


def run_server():
    host = '127.0.0.1'
    port = 65436

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))

    print(f"Serwer DNS (hostname -> IP) UDP nasłuchuje na {host}:{port}...")

    while True:
        received_data, client_address = server_socket.recvfrom(1024)
        hostname = received_data.decode('utf-8').strip()

        print(f"Odebrano zapytanie od {client_address} dla nazwy hosta: {hostname}")

        resolved_ip = resolve_ip(hostname)

        server_socket.sendto(resolved_ip.encode('utf-8'), client_address)


if __name__ == "__main__":
    run_server()