import socket
import json
import pandas as pd
import numpy as np

# Replace with worker IP addresses
WORKERS = [
    ("192.168.1.101", 5000),
    ("192.168.1.102", 5000),
    ("192.168.1.103", 5000),
    ("192.168.1.104", 5000),
]

TOTAL_DEVICES = 5  # Master + 4 Workers

# Load ratings.csv
df = pd.read_csv("ratings.csv")
ratings = df["rating"].tolist()

# Split data into 5 chunks
chunks = np.array_split(ratings, TOTAL_DEVICES)

# Master computes its own chunk
master_chunk = chunks[0]
total_sum = sum(master_chunk)
total_count = len(master_chunk)

print("Master processed its own chunk")

# Send remaining chunks to workers
for worker, chunk in zip(WORKERS, chunks[1:]):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(worker)

    s.sendall(json.dumps(chunk.tolist()).encode())

    response = s.recv(1024).decode()
    result = json.loads(response)

    total_sum += result["sum"]
    total_count += result["count"]

    s.close()

# Final average
average_rating = total_sum / total_count
print("Final Average Movie Rating:", average_rating)
