import socket

def run_udp_client_loop(host="212.182.24.27", port=2901):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
            client_socket.settimeout(10)
            print(f"Gotowy do wysyłania pakietów UDP do {host}:{port}")
            print("Wpisz 'koniec', aby wyjść.")

            while True:
                user_message = input("\nWpisz wiadomość: ")

                if user_message.lower() == 'koniec':
                    print("Zamykanie programu...")
                    break

                encoded_message = user_message.encode('utf-8')
                client_socket.sendto(encoded_message, (host, port))

                try:
                    response_data, server_address = client_socket.recvfrom(4096)
                    decoded_response = response_data.decode('utf-8')
                    print(f"Odpowiedź z {server_address}:")
                    print(decoded_response)
                except socket.timeout:
                    print("Błąd: Serwer nie odpowiedział w wyznaczonym czasie.")
                except Exception as error:
                    print(f"Wystąpił błąd podczas odbierania: {error}")

    except Exception as error:
        print(f"Wystąpił błąd krytyczny: {error}")

if __name__ == "__main__":
    run_udp_client_loop()