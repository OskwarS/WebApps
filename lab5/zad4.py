import socket
import threading


def run_tcp_server(host, port):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)

    while True:
        client_connection, _ = server_socket.accept()
        try:
            while True:
                data = client_connection.recv(1024)
                if not data:
                    break
        finally:
            client_connection.close()


def run_udp_server(host, port):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))

    while True:
        server_socket.recvfrom(1024)


def run_servers():
    host = '127.0.0.1'
    tcp_port = 65440
    udp_port = 65441

    print("Uruchamianie serwerów testowych TCP i UDP...")

    tcp_thread = threading.Thread(target=run_tcp_server, args=(host, tcp_port))
    tcp_thread.daemon = True
    tcp_thread.start()

    udp_thread = threading.Thread(target=run_udp_server, args=(host, udp_port))
    udp_thread.daemon = True
    udp_thread.start()

    tcp_thread.join()
    udp_thread.join()


if __name__ == "__main__":
    run_servers()