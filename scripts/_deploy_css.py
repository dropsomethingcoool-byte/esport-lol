#!/usr/bin/env python3
"""Upload le SEUL fichier assets/css/style.css vers le FTP (déploiement chirurgical)."""
import os
import ftplib
import socket

# Force IPv4 (VPN : IPv6 cassé fait pendre getaddrinfo)
_orig = socket.getaddrinfo
def _v4(host, port, family=0, type=0, proto=0, flags=0):
    return _orig(host, port, socket.AF_INET, type, proto, flags)
socket.getaddrinfo = _v4

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCAL = os.path.join(ROOT, "assets", "css", "style.css")
REMOTE = "assets/css/style.css"

env = {}
with open(os.path.join(ROOT, ".ftp.env"), encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()

host, user, pw, path = env["FTP_HOST"], env["FTP_USER"], env["FTP_PASSWORD"], env["FTP_PATH"].strip("/")

print(f"Connexion FTP {host} ({user}) -> /{path}/ ...")
ftp = ftplib.FTP(host, timeout=60)
ftp.login(user, pw)
ftp.set_pasv(True)
ftp.encoding = "utf-8"
ftp.cwd(path)

with open(LOCAL, "rb") as fh:
    ftp.storbinary(f"STOR {REMOTE}", fh)
size = os.path.getsize(LOCAL)
print(f"✓ uploadé {REMOTE} ({size} octets)")

# Confirme la taille côté serveur
remote_size = ftp.size(REMOTE)
print(f"✓ taille serveur : {remote_size} octets {'(OK)' if remote_size == size else '(MISMATCH !)'}")
ftp.quit()
print("Terminé.")
