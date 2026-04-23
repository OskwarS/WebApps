import socket
import sys
from datetime import datetime


def run_port_scanner():
    if len(sys.argv) < 2:
        print("Błąd: Nie podano adresu serwera.")
        print("Użycie: python nazwa_pliku.py <adres_IP_lub_hostname>")
        return

    target_host = sys.argv[1]

    try:
        target_ip = socket.gethostbyname(target_host)
    except socket.gaierror:
        print(f"Błąd: Nie można odnaleźć hosta {target_host}.")
        return

    print("-" * 50)
    print(f"Skanowanie hosta: {target_host} ({target_ip})")
    print(f"Początek skanowania: {datetime.now().strftime('%H:%M:%S')}")
    print("-" * 50)

    open_ports = []

    try:
        for port in range(1, 1025):
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.1)

            result = sock.connect_ex((target_ip, port))

            if result == 0:
                try:
                    service_name = socket.getservbyport(port, 'tcp')
                except socket.error:
                    service_name = "nieznana"

                print(f"Port {port}: OTWARTY (Usługa: {service_name})")
                open_ports.append(port)

            sock.close()

    except KeyboardInterrupt:
        print("\nSkanowanie przerwane przez użytkownika.")
        sys.exit()
    except Exception as error_message:
        print(f"\nWystąpił błąd: {error_message}")
        sys.exit()

    print("-" * 50)
    if open_ports:
        print(f"Skanowanie zakończone. Znalezione otwarte porty: {open_ports}")
    else:
        print("Skanowanie zakończone. Nie znaleziono otwartych portów w zakresie 1-1024.")
    print("-" * 50)


if __name__ == "__main__":
    run_port_scanner()