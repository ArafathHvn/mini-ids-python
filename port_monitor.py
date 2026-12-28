import socket
import select
from alerter import alerter

pieges = []
for port in [2222, 8080, 9999, 2323, 5050]:
    s = socket.socket()
    try:
        s.bind(("127.0.0.1", port))
    except OSError:
        print("Port indisponible, ignore :", port)
        s.close()
        continue
    s.listen()
    pieges.append(s)
    print("Piege actif sur le port", port)

print("Surveillance active (Ctrl+C pour arrêter)")
while True:
    prets, _, _ = select.select(pieges, [], [], 1)
    for s in prets:
        client, adresse = s.accept()
        port = s.getsockname()[1]
        alerter(adresse[0], f"Scan de ports detecte (port {port})")
        client.close()