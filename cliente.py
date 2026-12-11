import socket
import time

HOST = "192.168.20.11"
PORT = 65432
mensaje = input("Mensaje para el servidor: ")

inicio = time.perf_counter()
try:
    with socket.create_connection((HOST, PORT), timeout=10) as s:
        s.sendall(mensaje.encode("utf-8"))
        respuesta = s.recv(1024).decode("utf-8")
    print("Respuesta:", respuesta)
    print(f"Tiempo: {time.perf_counter()-inicio:.2f} s")
except OSError as error:
    print("Error de comunicación:", error)
