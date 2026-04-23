import socket
import sys


def scan_ports_with_services():
    if len(sys.argv) < 2:
        print("Sposób użycia: python nazwa_pliku.py <adres_serwera>")
        return

    server_host = sys.argv[1]

    try:
        target_ip = socket.gethostbyname(server_host)
        print(f"Rozpoczynanie skanowania dla: {server_host} ({target_ip})")
        print("-" * 50)

        for port in range(1, 1025):
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client_socket.settimeout(0.1)

            result = client_socket.connect_ex((target_ip, port))

            if result == 0:
                try:
                    service_name = socket.getservbyport(port, "tcp")
                except:
                    service_name = "nieznana usługa"

                print(f"Port {port}: OTWARTY | Usługa: {service_name}")

            client_socket.close()

        print("-" * 50)
        print("Skanowanie zakończone.")

    except socket.gaierror:
        print("Błąd: Nie można rozwiązać nazwy hosta.")
    except KeyboardInterrupt:
        print("\nPrzerwano skanowanie przez użytkownika.")
    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    scan_ports_with_services()