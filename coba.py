from datetime import datetime
import socket

hostname = socket.gethostname()
waktu = datetime.now()
print(f"Hostname : {hostname}")
print(f"Waktu    : {waktu}")
