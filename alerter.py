from datetime import datetime

def alerter(ip, attaque):
    ligne = f"{datetime.now():%Y-%m-%d %H:%M:%S} - IP: {ip} - {attaque}"
    print("ALERTE :", ligne)
    with open("alertes_security.log", "a", encoding="utf-8") as f:
        f.write(ligne + "\n")