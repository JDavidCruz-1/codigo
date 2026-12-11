import socket
import threading
import time

HOST, PORT = "0.0.0.0", 65432

def atender(conn, addr):
    with conn:
        print("Conectado:", addr)
        data = conn.recv(1024)
        if data:
            mensaje = data.decode("utf-8", errors="replace")
            time.sleep(3)
            conn.sendall(f"Recibido: {mensaje}".encode())
            print("Atendido:", addr)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print("Servidor concurrente listo")
    while True:
        conn, addr = server.accept()
        threading.Thread(target=atender, args=(conn, addr),
                         daemon=True).start()
