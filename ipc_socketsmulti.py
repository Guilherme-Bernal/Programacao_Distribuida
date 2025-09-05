import argparse
import socket
import threading

HOST = 'localhost'
PORT = 50007  

def client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.sendall(b'Hello, world')
        data = s.recv(1024)
    print('Received', repr(data))

def handle_client(conn, addr):
    print('Connected by', addr)
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            conn.sendall(data)

def server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen(10)
        print("Escutando em", (HOST, PORT))
        try:
            while True:
                conn, addr = s.accept()
                # Cria uma thread para cada cliente
                t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
                t.start()
        except KeyboardInterrupt:
            print("\nEncerrando servidor...")

parser = argparse.ArgumentParser()
parser.add_argument('-s', '--server', action='store_true')
args = parser.parse_args()
if args.server:
    server()
else:
    client()
