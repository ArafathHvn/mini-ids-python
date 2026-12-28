import re
from datetime import datetime

MOTIF = re.compile(r"(.+) - IP:\s*(\S+) - STATUS: (\w+)")
echecs = {}

def analyser(ligne):
    resultat = MOTIF.search(ligne)
    if not resultat:
        return None
    date, ip, statut = resultat.groups()
    if statut != "FAILED":
        return None
    heure = datetime.strptime(date, "%Y-%m-%d %H:%M:%S")
    recents = [h for h in echecs.get(ip, []) if (heure - h).total_seconds() < 60]
    recents.append(heure)
    echecs[ip] = recents
    if len(recents) > 5:
        return ip

if __name__ == "__main__":
    for ligne in open("logs_test.txt", encoding="utf-8-sig"):
        ip = analyser(ligne)
        if ip:
            print("ALERTE : Force Brute depuis", ip)