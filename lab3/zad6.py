import socket


def run_udp_calculator_client(host="212.182.24.27", port=2902):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
            client_socket.settimeout(10)

            first_number = input("Podaj pierwszą liczbę: ")
            operator = input("Podaj operator (+, -, *, /): ")
            second_number = input("Podaj drugą liczbę: ")

            message_to_send = f"{first_number} {operator} {second_number}".encode('utf-8')

            client_socket.sendto(message_to_send, (host, port))

            response_data, server_address = client_socket.recvfrom(4096)

            print(f"Odpowiedź z serwera ({server_address}):")
            print(response_data.decode('utf-8'))

    except socket.timeout:
        print("Błąd: Serwer nie odpowiedział w wyznaczonym czasie.")
    except Exception as error:
        print(f"Wystąpił błąd: {error}")


if __name__ == "__main__":
    run_udp_calculator_client()