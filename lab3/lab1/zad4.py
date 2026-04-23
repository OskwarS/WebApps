import socket
import sys


def resolve_ip_to_hostname():
    # 1. Sprawdzenie, czy użytkownik podał argument (sys.argv[0] to nazwa skryptu)
    if len(sys.argv) < 2:
        print("Błąd: Nie podano adresu IP jako argumentu.")
        print("Użycie: python nazwa_pliku.py <adres_IP>")
        return

    ip_address = sys.argv[1]

    try:
        # 2. Próba pobrania nazwy hosta na podstawie adresu IP
        # Funkcja zwraca krotkę (hostname, aliaslist, ipaddrlist)
        hostname, _, _ = socket.gethostbyaddr(ip_address)

        print(f"Nazwa hosta dla adresu IP '{ip_address}' to: {hostname}")

    except socket.herror:
        # Błąd specyficzny dla operacji na hostach (np. nie znaleziono nazwy)
        print(f"Błąd: Nie można odnaleźć nazwy hosta dla adresu '{ip_address}'.")
    except socket.gaierror:
        # Błąd ogólny adresu (np. błędny format adresu IP)
        print(f"Błąd: Podany adres '{ip_address}' jest nieprawidłowy.")


if __name__ == "__main__":
    resolve_ip_to_hostname()