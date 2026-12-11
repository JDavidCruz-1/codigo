import base64
import hashlib
import json
import os
import socket
import struct
import subprocess
import sys
import tempfile

PUERTO = 5000
MAX_BYTES = 65536

def recibir_exacto(conexion, n):
    datos = bytearray()
    while len(datos) < n:
        bloque = conexion.recv(n - len(datos))
        if not bloque:
            raise ConnectionError('Conexión interrumpida')
        datos.extend(bloque)
    return bytes(datos)

def recibir(conexion):
    tamano = struct.unpack('!I', recibir_exacto(conexion, 4))[0]
    if tamano > MAX_BYTES:
        raise ValueError('Paquete demasiado grande')
    return json.loads(recibir_exacto(conexion, tamano).decode('utf-8'))

def enviar(conexion, objeto):
    datos = json.dumps(objeto, ensure_ascii=False).encode('utf-8')
    conexion.sendall(struct.pack('!I', len(datos)) + datos)

def ejecutar(paquete, hash_autorizado):
    codigo = base64.b64decode(paquete['codigo'], validate=True)
    huella = hashlib.sha256(codigo).hexdigest()
    if huella != hash_autorizado:
        raise ValueError('Código no autorizado: SHA-256 distinto')
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = os.path.join(carpeta, 'agente.py')
        with open(ruta, 'wb') as archivo:
            archivo.write(codigo)
        proceso = subprocess.run(
            [sys.executable, '-I', '-S', ruta],
            input=json.dumps(paquete['estado']),
            text=True, capture_output=True, timeout=5, cwd=carpeta,
            env={'PATH': '/usr/bin:/bin', 'LANG': 'C.UTF-8'}
        )
        if proceso.returncode != 0:
            raise RuntimeError(proceso.stderr[:500])
        return json.loads(proceso.stdout)

def main():
    with open('hash_autorizado.txt', encoding='utf-8') as archivo:
        hash_autorizado = archivo.read().strip().split()[0]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind(('0.0.0.0', PUERTO))
        servidor.listen(5)
        print(f'[Nodo] Escuchando TCP {PUERTO}', flush=True)
        while True:
            conexion, direccion = servidor.accept()
            with conexion:
                try:
                    paquete = recibir(conexion)
                    estado = ejecutar(paquete, hash_autorizado)
                    enviar(conexion, {'ok': True, 'estado': estado})
                    print(f'[Nodo] Atendido {direccion}; contador={estado["contador"]}', flush=True)
                except Exception as error:
                    enviar(conexion, {'ok': False, 'error': str(error)})
                    print(f'[Nodo] Error: {error}', flush=True)

if __name__ == '__main__':
    main()
