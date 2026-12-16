import socket
import pickle

agente = {
    'codigo': 'sumar_estado',
    'estado': 0,
    'historial': []
}

nodos = [
    ('localhost', 5000),
    ('localhost', 5001)
]

for host, port in nodos:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(pickle.dumps(agente))
        data = s.recv(4096)
        agente = pickle.loads(data)
        agente['historial'].append(f"{host}:{port}")

print(agente)