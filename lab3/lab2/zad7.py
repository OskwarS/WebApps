import socket
import sys


def test_port_service_connection():
    if len(sys.argv) < 3:
        print("Błąd: Brakujące argumenty.")
        print("Użycie: python nazwa_pliku.py <adres_serwera> <numer_portu>")
        return

    server_address = sys.argv[1]

    try:
        server_port = int(sys.argv[2])
    except ValueError:
        print("Błąd: Port musi być liczbą całkowitą.")
        return

    print(f"Próba połączenia z {server_address} na porcie {server_port}...")

    try:
        with socket.create_connection((server_address, server_port), timeout=5):
            try:
                service_name = socket.getservbyport(server_port, 'tcp')
            except OSError:
                service_name = "nieznana"

            print(f"Sukces! Port {server_port} jest OTWARTY.")
            print(f"Uruchomiona usługa: {service_name}")

    except ConnectionRefusedError:
        print(f"Błąd: Połączenie zostało odrzucone przez serwer {server_address} (Port ZAMKNIĘTY).")
    except socket.timeout:
        print(f"Błąd: Przekroczono czas oczekiwania na połączenie.")
    except socket.gaierror:
        print(f"Błąd: Nie można odnaleźć hosta '{server_address}'.")
    except Exception as error_info:
        print(f"Wystąpił nieoczekiwany błąd: {error_info}")


if __name__ == "__main__":
    test_port_service_connection()