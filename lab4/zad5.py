import socket


def resolve_hostname(ip_address):
    try:
        hostname, _, _ = socket.gethostbyaddr(ip_address)
        return hostname
    except socket.herror:
        return "Błąd: Nie znaleziono nazwy hosta dla podanego adresu IP"
    except Exception:
        return "Błąd: Nieprawidłowy format adresu IP lub inny błąd sieci"


def run_server():
    host = '127.0.0.1'
    port = 65435

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))

    print(f"Serwer DNS UDP nasłuchuje na {host}:{port}...")

    while True:
        received_data, client_address = server_socket.recvfrom(1024)
        ip_address = received_data.decode('utf-8').strip()

        print(f"Odebrano zapytanie od {client_address} dla adresu IP: {ip_address}")

        resolved_hostname = resolve_hostname(ip_address)

        server_socket.sendto(resolved_hostname.encode('utf-8'), client_address)


if __name__ == "__main__":
    run_server()