import socket
import sys


def get_server_time(host, port):
    try:
        network_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        network_socket.settimeout(10)

        print(f"Łączenie z serwerem {host} na porcie {port}...")

        network_socket.connect((host, port))
        server_response = network_socket.recv(1024)

        if server_response:
            print("Otrzymano dane z serwera:")
            print(server_response.decode('utf-8').strip())
        else:
            print("Serwer nie przesłał żadnych danych.")

    except socket.error as error_message:
        print(f"Wystąpił błąd połączenia: {error_message}")

    finally:
        network_socket.close()
        print("Połączenie zakończone.")


if __name__ == '__main__':
    target_host = "ntp.task.gda.pl"
    target_port = 13

    get_server_time(target_host, target_port)