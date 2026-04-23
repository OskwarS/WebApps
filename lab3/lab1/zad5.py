import socket
import sys


def resolve_hostname_to_ip():
    # 1. Sprawdzenie, czy użytkownik podał argument w linii poleceń
    if len(sys.argv) < 2:
        print("Błąd: Nie podano nazwy hosta jako argumentu.")
        print("Użycie: python nazwa_pliku.py <hostname>")
        return

    hostname_input = sys.argv[1]

    try:
        # 2. Próba pobrania adresu IP na podstawie nazwy hosta
        ip_address = socket.gethostbyname(hostname_input)

        print(f"Adres IP dla hosta '{hostname_input}' to: {ip_address}")

    except socket.gaierror:
        # Błąd gaierror występuje, gdy nazwa hosta jest niepoprawna lub nie istnieje w DNS
        print(
            f"Błąd: Nie można odnaleźć adresu IP dla hosta '{hostname_input}'. Sprawdź pisownię lub połączenie z siecią.")


if __name__ == "__main__":
    resolve_hostname_to_ip()