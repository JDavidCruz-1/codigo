import socket
import pickle

HOST = '0.0.0.0'
PORT = 5000

def ejecutar_agente(agente):
    agente['estado'] += 1
    return agente

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    
    while True:
        conn, addr = s.accept()
        with conn:
            data = conn.recv(4096)
            agente = pickle.loads(data)
            agente = ejecutar_agente(agente)
            conn.sendall(pickle.dumps(agente))