import threading
import time
from log_analyzer import analyser
from alerter import alerter

def surveiller_logs():
    with open("logs_test.txt", encoding="utf-8-sig") as f:
        f.seek(0, 2)
        while True:
            ligne = f.readline()
            if not ligne:
                time.sleep(1)
                continue
            ip = analyser(ligne)
            if ip:
                alerter(ip, "Tentative de Force Brute detectee")

threading.Thread(target=surveiller_logs, daemon=True).start()
import port_monitor  # lance les ports pieges