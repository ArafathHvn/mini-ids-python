# Mini-IDS en Python

Projet d'apprentissage : détection d'intrusions simulées.

## Fonctions
- Détection de force brute (plus de 5 échecs en moins d'une minute)
- Ports pièges sur la machine locale (127.0.0.1)
- Journal des alertes dans alertes_security.log

## Lancer
1. python main.py
2. Dans un second terminal : python simulateur.py

## Limites
main.py utilise de faux logs. L'outil ne bloque rien et ne remplace ni l'antivirus ni le pare-feu.

## Surveillance Windows
Dans PowerShell en administrateur : python windows_monitor.py
Détecte plus de 5 échecs de connexion en une minute (événement 4625).
L'audit des échecs de connexion doit être activé.

## Ce que j'ai appris
Python, expressions régulières, sockets, Git.