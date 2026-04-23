import socket


def run_guessing_client():
    host = '127.0.0.1'
    port = 2913

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.connect((host, port))
            print(f"Połączono z serwerem {host}:{port}.")

            while True:
                user_guess = input("Podaj liczbę do odgadnięcia: ")

                client_socket.sendall(user_guess.encode('utf-8'))

                response = client_socket.recv(1024)

                if not response:
                    print("Połączenie z serwerem zostało zerwane.")
                    break

                decoded_response = response.decode('utf-8')
                print(f"Odpowiedź z serwera: {decoded_response}")

                if "Zgadłeś" in decoded_response:
                    break

    except ConnectionRefusedError:
        print("Błąd: Serwer odrzucił połączenie.")
    except Exception as error:
        print(f"Wystąpił nieoczekiwany błąd: {error}")


if __name__ == "__main__":
    run_guessing_client()