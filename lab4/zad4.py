import socket


def calculate_expression(num1_str, operator, num2_str):
    try:
        num1 = float(num1_str)
        num2 = float(num2_str)

        if operator == '+':
            return str(num1 + num2)
        elif operator == '-':
            return str(num1 - num2)
        elif operator == '*':
            return str(num1 * num2)
        elif operator == '/':
            if num2 == 0:
                return "Błąd: Dzielenie przez zero"
            return str(num1 / num2)
        else:
            return "Błąd: Nieznany operator"
    except ValueError:
        return "Błąd: Błędny format liczb"


def run_server():
    host = '127.0.0.1'
    port = 65434

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))

    print(f"Serwer kalkulatora UDP nasłuchuje na {host}:{port}...")

    while True:
        received_data, client_address = server_socket.recvfrom(1024)
        decoded_message = received_data.decode('utf-8')

        print(f"Odebrano zapytanie od {client_address}: {decoded_message}")

        expression_parts = decoded_message.split()

        if len(expression_parts) == 3:
            calculation_result = calculate_expression(expression_parts[0], expression_parts[1], expression_parts[2])
        else:
            calculation_result = "Błąd: Oczekiwany format to 'liczba operator liczba' oddzielone spacją (np. 5 + 3)"

        server_socket.sendto(calculation_result.encode('utf-8'), client_address)


if __name__ == "__main__":
    run_server()