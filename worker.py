import socket
import json

HOST = "0.0.0.0"   # Listen on all interfaces
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Worker ready and waiting...")

conn, addr = server.accept()
print("Connected to master:", addr)

# Receive data chunk
data = conn.recv(1024 * 1024).decode()
ratings = json.loads(data)

# Local computation
partial_sum = sum(ratings)
partial_count = len(ratings)

# Send result back
result = json.dumps({
    "sum": partial_sum,
    "count": partial_count
})

conn.sendall(result.encode())

conn.close()
server.close()
