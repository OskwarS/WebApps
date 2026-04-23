import socket


def run_udp_calculator_client():
    server_host = '212.182.24.27'
    server_port = 2902

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        first_number = input("Podaj pierwszą liczbę: ")
        operator = input("Podaj operator (np. +, -, *, /): ")
        second_number = input("Podaj drugą liczbę: ")

        message = f"{first_number} {operator} {second_number}"

        client_socket.sendto(message.encode('utf-8'), (server_host, server_port))

        response_data, server_address = client_socket.recvfrom(4096)

        print("Odpowiedź z serwera:")
        print(response_data.decode('utf-8'))

    except socket.error as error_info:
        print(f"Wystąpił błąd komunikacji: {error_info}")
    finally:
        client_socket.close()


if __name__ == "__main__":
    run_udp_calculator_client()