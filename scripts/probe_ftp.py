#!/usr/bin/env python3
"""Sonde FTP : login -> cwd -> LIST -> mini STOR -> delete.
Si le STOR passe en <1s, le timeout etait transitoire -> relancer deploy.py.
Si ca echoue, c'est le VPN -> fallback SFTP.
"""
import ftplib
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env(path):
    env = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


env = load_env(os.path.join(ROOT, ".ftp.env"))
host = env.get("FTP_HOST")
user = env.get("FTP_USER")
pwd = env.get("FTP_PASSWORD")
path = env.get("FTP_PATH", "")

print(f"host={host} user={user} path={path!r}")

ftp = ftplib.FTP(timeout=30)
t0 = time.time()
ftp.connect(host, 21)
print(f"  connect OK ({time.time()-t0:.2f}s)")
ftp.login(user, pwd)
print("  login OK")
if path:
    ftp.cwd(path)
    print(f"  cwd {path} OK")
t1 = time.time()
names = ftp.nlst()
print(f"  LIST OK ({time.time()-t1:.2f}s, {len(names)} entrees)")

print("  -- test STOR --")
t2 = time.time()
try:
    ftp.storbinary("STOR __probe_test.txt", open(os.devnull, "rb"))
    dt = time.time() - t2
    print(f"  STOR OK ({dt:.2f}s)")
    try:
        ftp.delete("__probe_test.txt")
        print("  delete OK")
    except Exception as e:
        print("  delete KO:", e)
    print("=> FTP DATA OK (timeout transitoire)")
except Exception as e:
    print(f"  STOR KO apres {time.time()-t2:.2f}s : {type(e).__name__}: {e}")
    print("=> FTP DATA BLOQUE (VPN actif) -> fallback SFTP")
finally:
    try:
        ftp.quit()
    except Exception:
        ftp.close()
