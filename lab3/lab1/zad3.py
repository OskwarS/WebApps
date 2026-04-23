import ipaddress

def validate_ip_address():
    ip_input = input("Podaj adres IP do sprawdzenia: ")

    try:
        valid_ip = ipaddress.ip_address(ip_input)
        print(f"Adres '{valid_ip}' jest poprawnym adresem IP.")

    except ValueError:
        print(f"'{ip_input}' nie jest prawidłowym adresem IP.")


if __name__ == "__main__":
    validate_ip_address()