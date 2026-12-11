import socket
import time

HOST = "0.0.0.0"
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Servidor TCP escuchando en puerto {PORT}")
    while True:
        conn, addr = server.accept()
        with conn:
            print("Cliente conectado:", addr)
            data = conn.recv(1024)
            if data:
                mensaje = data.decode("utf-8", errors="replace")
                print("Mensaje recibido:", mensaje)
                time.sleep(3)
                conn.sendall(f"Recibido: {mensaje}".encode())
