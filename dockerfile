FROM python:3.11-slim

WORKDIR /app

COPY agente_server.py .

CMD ["python", "agente_server.py"]