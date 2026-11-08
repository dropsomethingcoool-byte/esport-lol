import socket
# Forcer IPv4 : le VPN casse la résolution IPv6 et fait pendre ftplib.
_o = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: [x for x in _o(*a, **k) if x[0] == socket.AF_INET]

import runpy, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
runpy.run_path('scripts/deploy.py', run_name='__main__')
