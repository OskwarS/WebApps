import socket
import sys


def test_tcp_connection():
    # 1. Sprawdzenie liczby argumentów (skrypt, adres, port)
    if len(sys.argv) < 3:
        print("Błąd: Brakujące argumenty.")
        print("Użycie: python nazwa_pliku.py <adres_serwera> <numer_portu>")
        return

    server_address = sys.argv[1]

    # 2. Próba konwersji portu na liczbę całkowitą
    try:
        server_port = int(sys.argv[2])
    except ValueError:
        print("Błąd: Port musi być liczbą całkowitą.")
        return

    print(f"Próba połączenia z {server_address} na porcie {server_port}...")

    try:
        # 3. Nawiązanie połączenia TCP z określonym czasem oczekiwania (5 sekund)
        # create_connection automatycznie rozwiązuje hostname na IP
        with socket.create_connection((server_address, server_port), timeout=5) as client_socket:
            print(f"Sukces! Udało się nawiązać połączenie z {server_address} na porcie {server_port}.")

    except ConnectionRefusedError:
        print(f"Błąd: Połączenie zostało odrzucone przez serwer {server_address}.")
    except socket.timeout:
        print(f"Błąd: Przekroczono czas oczekiwania na połączenie (serwer nie odpowiedział).")
    except socket.gaierror:
        print(f"Błąd: Nie można odnaleźć hosta '{server_address}'. Sprawdź poprawność adresu.")
    except Exception as e:
        print(f"Wystąpił nieoczekiwany błąd: {e}")


if __name__ == "__main__":
    test_tcp_connection()