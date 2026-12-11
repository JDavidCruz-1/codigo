import json
import os
import platform
import socket
import sys

estado = json.load(sys.stdin)
visitas = estado.setdefault('visitas', [])
visitas.append({
    'nodo': socket.gethostname(),
    'sistema': platform.system(),
    'version': platform.release(),
    'paso': len(visitas) + 1
})
estado['contador'] = estado.get('contador', 0) + 1
print(json.dumps(estado, ensure_ascii=False))
