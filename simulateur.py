import socket
from datetime import datetime

with open("logs_test.txt", "a", encoding="utf-8") as f:
    for i in range(10):
        f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - IP: 192.168.1.99 - STATUS: FAILED\n")

for port in [2222, 9999]:
    try:
        socket.create_connection(("127.0.0.1", port), timeout=2).close()
    except OSError:
        print("Port ferme :", port)

print("Simulation terminee")