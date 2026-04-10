import socket
import time
import os

HOST = "0.0.0.0"   # IMPORTANT: allows other devices to connect
PORT = 12345

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

clients = {}

print("📡 Monitoring Dashboard Running...\n")

def clear():
    os.system("cls" if os.name == "nt" else "clear")

while True:
    try:
        server.settimeout(1)

        try:
            data, addr = server.recvfrom(1024)
            message = data.decode()

            node, ip, port, cpu, memory, event, timestamp = message.split("|")

            clients[node] = {
                "ip": ip,
                "port": port,
                "cpu": cpu,
                "memory": memory,
                "event": event,
                "last_seen": time.time()
            }

        except socket.timeout:
            pass

        clear()

        print("📊 LIVE NETWORK MONITORING DASHBOARD\n")
        print("-" * 95)

        print(f"{'NODE':<12} {'IP':<15} {'PORT':<8} {'CPU%':<8} {'MEM%':<8} {'EVENT':<12} {'STATUS':<10}")
        print("-" * 95)

        for node, info in clients.items():
            if time.time() - info["last_seen"] > 5:
                status = "INACTIVE"
            else:
                status = "ACTIVE"

            print(f"{node:<12} {info['ip']:<15} {info['port']:<8} {info['cpu']:<8} {info['memory']:<8} {info['event']:<12} {status:<10}")

        print("-" * 95)

        time.sleep(1)

    except KeyboardInterrupt:
        print("\n🛑 Server stopped.")
        break