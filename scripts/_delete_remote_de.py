#!/usr/bin/env python3
"""Supprime récursivement le dossier /de/ distant (fichiers fantômes du silo DE)."""
import os
import ftplib
import socket

# Force IPv4 (VPN actif -> IPv6 cassé -> ftplib pend)
_o = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: [x for x in _o(*a, **k) if x[0] == socket.AF_INET]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env():
    d = {}
    p = os.path.join(ROOT, ".ftp.env")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                d[k.strip()] = v.strip()
    return d


def rmtree_remote(ftp, path):
    try:
        entries = list(ftp.mlsd(path))
    except Exception:
        entries = None
    if entries is None:
        # mlsd non supporté -> on tente nlst (fichiers uniquement)
        try:
            names = ftp.nlst(path)
            for n in names:
                if n in (path, "."):
                    continue
                ftp.delete(f"{path}/{n}")
        except Exception:
            pass
        try:
            ftp.rmd(path)
        except Exception:
            pass
        return
    for name, facts in entries:
        if name in (".", ".."):
            continue
        full = f"{path}/{name}"
        if facts.get("type") == "dir":
            rmtree_remote(ftp, full)
        else:
            try:
                ftp.delete(full)
            except Exception:
                pass
    try:
        ftp.rmd(path)
    except Exception:
        pass


def main():
    env = dict(os.environ)
    env.update(load_env())
    host = env.get("FTP_HOST")
    user = env.get("FTP_USER")
    pw = env.get("FTP_PASSWORD")
    path = (env.get("FTP_PATH") or "public_html").strip("/")
    ftp = ftplib.FTP(host, timeout=60)
    ftp.login(user, pw)
    ftp.set_pasv(True)
    ftp.cwd(path)
    target = "de"
    try:
        ftp.mlsd(target)
    except Exception:
        print("dossier /de/ absent côté serveur — rien à supprimer")
        ftp.quit()
        return
    rmtree_remote(ftp, target)
    ftp.quit()
    print("dossier /de/ distant supprimé")


if __name__ == "__main__":
    main()
