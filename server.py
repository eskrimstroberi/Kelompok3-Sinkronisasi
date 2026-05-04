import socket
from datetime import datetime, timezone
import time
import random

HOST = "0.0.0.0"
PORT = 12345

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

print(f"Server aktif di port {PORT}")

while True:
    conn, addr = server.accept()
    data = conn.recv(1024).decode()

    # simulasi delay
    time.sleep(random.uniform(0.1, 0.3))

    now = datetime.now(timezone.utc)
    conn.send(now.isoformat().encode())

    conn.close()
