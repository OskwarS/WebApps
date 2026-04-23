import socket
import itertools
import time


def run_port_knocker():
    host = '212.182.24.27'
    tcp_target_port = 2913

    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_socket.settimeout(0.2)

    print("Skanowanie portów UDP w poszukiwaniu sekwencji...")

    discovered_ports = []

    for current_port in range(666, 65536, 1000):
        try:
            udp_socket.sendto(b"PING", (host, current_port))
            response, _ = udp_socket.recvfrom(1024)
            if b"PONG" in response:
                print(f"Otrzymano PONG z portu: {current_port}")
                discovered_ports.append(current_port)
        except socket.timeout:
            continue
        except Exception:
            continue

    if not discovered_ports:
        print("Nie znaleziono żadnych portów odpowiadających na PING.")
        udp_socket.close()
        return

    print(f"Zidentyfikowano porty UDP: {discovered_ports}")
    print("Odgadywanie prawidłowej kolejności i próba połączenia TCP...")

    success = False

    for sequence in itertools.permutations(discovered_ports):
        for port in sequence:
            udp_socket.sendto(b"PING", (host, port))
            time.sleep(0.1)

        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as tcp_socket:
                tcp_socket.settimeout(2.0)
                tcp_socket.connect((host, tcp_target_port))

                received_data = tcp_socket.recv(1024)
                print(f"Udało się! Odpowiedź z ukrytej usługi: {received_data.decode('utf-8')}")
                success = True
                break
        except Exception:
            continue

    if not success:
        print("Błąd: Nie udało się połączyć z portem TCP pomimo przetestowania sekwencji.")

    udp_socket.close()


if __name__ == "__main__":
    run_port_knocker()