import base64
import json
import socket
import struct
from pathlib import Path

NODOS = [('192.168.50.11', 5000), ('192.168.50.12', 5000)]
MAX_BYTES = 65536

def recibir_exacto(conexion, n):
    datos = bytearray()
    while len(datos) < n:
        bloque = conexion.recv(n - len(datos))
        if not bloque:
            raise ConnectionError('Conexión interrumpida')
        datos.extend(bloque)
    return bytes(datos)

codigo = Path('tarea_agente.py').read_bytes()
paquete = {
    'codigo': base64.b64encode(codigo).decode('ascii'),
    'estado': {'contador': 0, 'visitas': []}
}
for ip, puerto in NODOS:
    print(f'\n[Origen] Enviando código y estado a {ip}:{puerto}')
    with socket.create_connection((ip, puerto), timeout=5) as conexion:
        conexion.settimeout(10)
        datos = json.dumps(paquete).encode('utf-8')
        conexion.sendall(struct.pack('!I', len(datos)) + datos)
        tamano = struct.unpack('!I', recibir_exacto(conexion, 4))[0]
        if tamano > MAX_BYTES:
            raise ValueError('Respuesta demasiado grande')
        respuesta = json.loads(recibir_exacto(conexion, tamano).decode('utf-8'))
        if not respuesta['ok']:
            raise RuntimeError(f'{ip}: {respuesta["error"]}')
        paquete['estado'] = respuesta['estado']
        print(f'[Origen] Contador: {paquete["estado"]["contador"]}')
print('\n[Origen] Resultado final:')
print(json.dumps(paquete['estado'], indent=2, ensure_ascii=False))
