import socket
import sys
from datetime import datetime


def port_scanner():
    # 1. Sprawdzenie argumentów
    if len(sys.argv) < 2:
        print("Błąd: Nie podano adresu serwera.")
        print("Użycie: python nazwa_pliku.py <adres_IP_lub_hostname>")
        return

    target_host = sys.argv[1]

    try:
        # 2. Rozwiązanie nazwy hosta na IP (obsługuje IP i hostname)
        target_ip = socket.gethostbyname(target_host)
    except socket.gaierror:
        print(f"Błąd: Nie można odnaleźć hosta {target_host}.")
        return

    print("-" * 50)
    print(f"Skanowanie hosta: {target_host} ({target_ip})")
    print(f"Początek skanowania: {datetime.now().strftime('%H:%M:%S')}")
    print("-" * 50)

    # Lista na znalezione otwarte porty
    open_ports = []

    # 3. Pętla skanująca popularne porty (zakres 1-1024)
    try:
        for port in range(1, 1025):
            # Tworzymy gniazdo TCP
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            # Ustawiamy krótki timeout, aby skanowanie nie trwało wiecznie
            sock.settimeout(0.1)

            # Próba połączenia
            result = sock.connect_ex((target_ip, port))

            if result == 0:
                print(f"Port {port}: OTWARTY")
                open_ports.append(port)

            sock.close()

    except KeyboardInterrupt:
        print("\nSkanowanie przerwane przez użytkownika.")
        sys.exit()
    except Exception as e:
        print(f"\nWystąpił błąd: {e}")
        sys.exit()

    # 4. Podsumowanie
    print("-" * 50)
    if open_ports:
        print(f"Skanowanie zakończone. Znalezione otwarte porty: {open_ports}")
    else:
        print("Skanowanie zakończone. Nie znaleziono otwartych portów w zakresie 1-1024.")
    print("-" * 50)


if __name__ == "__main__":
    port_scanner()