import psutil
from datetime import datetime

time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

cpu = psutil.cpu_percent(interval=1)
ram = psutil.virtual_memory().percent
disk = psutil.disk_usage('/').percent

message = f"""
==== SERVER STATUS ====
TIME : {time}
CPU  : {cpu}%
RAM  : {ram}%
DISK : {disk}%
"""

print(message)

with open("server.log", "a") as file:
    file.write(message + "\n")