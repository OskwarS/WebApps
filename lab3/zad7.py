import socket
import sys


def check_port_and_service():
    if len(sys.argv) < 3:
        print("Sposób użycia: python nazwa_pliku.py <adres_serwera> <numer_portu>")
        return

    server_address = sys.argv[1]
    try:
        server_port = int(sys.argv[2])
    except ValueError:
        print("Błąd: Numer portu musi być liczbą.")
        return

    try:
        target_ip = socket.gethostbyname(server_address)
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.settimeout(3)

        result = client_socket.connect_ex((target_ip, server_port))

        if result == 0:
            try:
                service_name = socket.getservbyport(server_port, "tcp")
            except:
                service_name = "nieznana"

            print(f"Port {server_port} jest OTWARTY na serwerze {server_address} ({target_ip}).")
            print(f"Zidentyfikowana usługa: {service_name}")
        else:
            print(f"Port {server_port} jest ZAMKNIĘTY na serwerze {server_address} ({target_ip}).")

        client_socket.close()

    except socket.gaierror:
        print(f"Błąd: Nie można rozwiązać nazwy hosta '{server_address}'.")
    except Exception as error:
        print(f"Wystąpił nieoczekiwany błąd: {error}")


if __name__ == "__main__":
    check_port_and_service()