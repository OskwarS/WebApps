import socket
import datetime


def run_server():
    host = '127.0.0.1'
    port = 65432

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)

    print(f"Serwer nasłuchuje na {host}:{port}...")

    while True:
        client_connection, client_address = server_socket.accept()
        print(f"Podłączono klienta o adresie: {client_address}")

        try:
            received_data = client_connection.recv(1024)
            if received_data:
                print(f"Otrzymano wiadomość od klienta: {received_data.decode('utf-8')}")

                current_datetime = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                response_message = f"Aktualna data i czas to: {current_datetime}"

                client_connection.sendall(response_message.encode('utf-8'))
        finally:
            client_connection.close()
            print("Zakończono połączenie z klientem.\n")


if __name__ == "__main__":
    run_server()