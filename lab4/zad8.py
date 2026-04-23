import socket
import sys


def check_port_and_communicate():
    if len(sys.argv) < 3:
        print("Sposób użycia: python zad8.py <adres_serwera> <numer_portu>")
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
        client_socket.settimeout(5)

        result = client_socket.connect_ex((target_ip, server_port))

        if result == 0:
            try:
                service_name = socket.getservbyport(server_port, "tcp")
            except:
                service_name = "nieznana"

            print(f"Port {server_port} jest OTWARTY na serwerze {server_address} ({target_ip}).")
            print(f"Zidentyfikowana usługa: {service_name}")

            message_to_send = "Testowa wiadomosc 20".encode('utf-8')
            expected_length = 20

            total_sent = 0
            while total_sent < expected_length:
                sent_bytes = client_socket.send(message_to_send[total_sent:])
                if sent_bytes == 0:
                    print("Błąd: Połączenie zostało zerwane podczas wysyłania.")
                    break
                total_sent += sent_bytes

            print(f"Udało się z całą pewnością wysłać {total_sent} bajtów.")

            received_data = bytearray()
            while len(received_data) < expected_length:
                chunk = client_socket.recv(expected_length - len(received_data))
                if not chunk:
                    print("Błąd: Połączenie zerwane przez serwer podczas oczekiwania na dane.")
                    break
                received_data.extend(chunk)

            if len(received_data) == expected_length:
                decoded_response = received_data.decode('utf-8', errors='ignore')
                print(f"Udało się z całą pewnością odebrać {len(received_data)} bajtów: {decoded_response}")
            else:
                print(
                    f"Ostrzeżenie: Odebrano niepełną wiadomość - {len(received_data)} z {expected_length} oczekiwanych bajtów.")

        else:
            print(f"Port {server_port} jest ZAMKNIĘTY na serwerze {server_address} ({target_ip}).")

        client_socket.close()

    except socket.gaierror:
        print(f"Błąd: Nie można rozwiązać nazwy hosta '{server_address}'.")
    except Exception as error:
        print(f"Wystąpił nieoczekiwany błąd: {error}")


if __name__ == "__main__":
    check_port_and_communicate()