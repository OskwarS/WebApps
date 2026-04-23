import socket
import time


def test_tcp_speed(host, port, messages_count):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    message = b"A" * 1024

    start_time = time.time()

    client_socket.connect((host, port))
    for _ in range(messages_count):
        client_socket.sendall(message)
    client_socket.close()

    end_time = time.time()
    return end_time - start_time


def test_udp_speed(host, port, messages_count):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    message = b"A" * 1024

    start_time = time.time()

    for _ in range(messages_count):
        client_socket.sendto(message, (host, port))
    client_socket.close()

    end_time = time.time()
    return end_time - start_time


def run_benchmark():
    host = '127.0.0.1'
    tcp_port = 65440
    udp_port = 65441
    messages_count = 100000

    print(f"Rozpoczynanie testu: wysyłanie {messages_count} pakietów...")

    tcp_duration = test_tcp_speed(host, tcp_port, messages_count)
    print(f"Czas przesyłu TCP: {tcp_duration:.4f} sekund")

    udp_duration = test_udp_speed(host, udp_port, messages_count)
    print(f"Czas przesyłu UDP: {udp_duration:.4f} sekund")


if __name__ == "__main__":
    run_benchmark()