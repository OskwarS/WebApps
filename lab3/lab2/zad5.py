import socket


def run_udp_interactive_client():
    target_host = "212.182.24.27"
    target_port = 2901

    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        print(f"Połączono (UDP) z {target_host}:{target_port}")
        print("Wpisz 'exit', aby wyjść.")

        while True:
            message = input("Wpisz wiadomość: ")

            if message.lower() == 'exit':
                break

            udp_socket.sendto(message.encode('utf-8'), (target_host, target_port))

            response_data, address = udp_socket.recvfrom(4096)
            print(f"Odpowiedź z {address}: {response_data.decode('utf-8')}")

    except socket.error as error_info:
        print(f"Wystąpił błąd sieci: {error_info}")
    finally:
        udp_socket.close()
        print("Klient został zamknięty.")


if __name__ == "__main__":
    run_udp_interactive_client()