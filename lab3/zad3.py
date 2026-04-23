import socket


def run_tcp_client_loop(host="212.182.24.27", port=2900):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.settimeout(15)
            client_socket.connect((host, port))
            print(f"Połączono z serwerem {host} na porcie {port}")
            print("Wpisz 'koniec', aby zamknąć połączenie.")

            while True:
                user_input = input("\nWpisz wiadomość: ")

                if user_input.lower() == 'koniec':
                    print("Zamykanie połączenia...")
                    break

                message_with_newline = user_input + "\n"
                client_socket.sendall(message_with_newline.encode('utf-8'))

                received_bytes = client_socket.recv(4096)

                if not received_bytes:
                    print("Serwer zakończył połączenie.")
                    break

                print("Surowe dane:", received_bytes)
                try:
                    decoded_text = received_bytes.decode('utf-8').strip()
                    print("Odpowiedź tekstowa:", decoded_text)
                except UnicodeDecodeError:
                    print("Nie można zdekodować odpowiedzi jako tekst.")

    except ConnectionRefusedError:
        print("Błąd: Nie można nawiązać połączenia z serwerem.")
    except socket.timeout:
        print("Błąd: Serwer przestał odpowiadać (Timeout).")
    except Exception as error:
        print(f"Wystąpił nieoczekiwany błąd: {error}")


if __name__ == "__main__":
    run_tcp_client_loop()