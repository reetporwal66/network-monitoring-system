import socket
import time
from datetime import datetime
import psutil
import os

# 🔹 Take server IP from user
SERVER_IP = input("Enter Server IP: ")
SERVER_PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.bind(("", 0))

node_id = f"NODE_{os.getpid()}"
local_ip = socket.gethostbyname(socket.gethostname())
local_port = client.getsockname()[1]

print(f"🚀 {node_id} started on {local_ip}:{local_port}")
print(f"📡 Sending data to server at {SERVER_IP}:{SERVER_PORT}\n")

while True:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent

    event = "NORMAL"

    if cpu > 80:
        event = "CPU_HIGH"
    elif cpu < 20:
        event = "LOW_LOAD"

    timestamp = datetime.now().strftime("%H:%M:%S")

    message = f"{node_id}|{local_ip}|{local_port}|{cpu:.2f}|{memory:.2f}|{event}|{timestamp}"

    client.sendto(message.encode(), (SERVER_IP, SERVER_PORT))

    print(f"📤 Sent: {message}")

    time.sleep(2)