import ctypes, subprocess, time
from alerter import alerter

if not ctypes.windll.shell32.IsUserAnAdmin():
    raise SystemExit("Lance PowerShell en administrateur.")

CMD = """Get-WinEvent -FilterHashtable @{LogName='Security';Id=4625;
StartTime=(Get-Date).AddMinutes(-1)} -ErrorAction SilentlyContinue |
ForEach-Object { ([xml]$_.ToXml()).Event.EventData.Data |
Where-Object Name -eq 'IpAddress' | ForEach-Object { $_.'#text' } }"""

derniere = {}
print("Surveillance Windows active (Ctrl+C pour arreter)")
while True:
    r = subprocess.run(["powershell", "-NoProfile", "-Command", CMD],
                       capture_output=True, text=True)
    ips = r.stdout.split()
    for ip in set(ips):
        nombre = ips.count(ip)
        if nombre > 5 and time.time() - derniere.get(ip, 0) > 60:
            alerter(ip, f"Force Brute Windows ({nombre} echecs)")
            derniere[ip] = time.time()
    time.sleep(10)