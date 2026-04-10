# 🚀 Network Event Monitoring System using UDP

## 📌 Overview

This project implements a distributed network event monitoring system where multiple client nodes monitor system conditions and send event data to a centralized server using UDP communication. The server receives, classifies, and aggregates events to provide a unified view of system status.

---

## ⚙️ Features

* 📡 UDP-based communication
* ⚠️ Event Detection (CPU_HIGH, LOW_LOAD, NODE_DOWN)
* 🧠 Event Classification (Warning, Critical, Info)
* 📊 Aggregated Event Summary
* 🔁 Packet Loss Tolerance (duplicate message sending)
* 🚦 Edge Filtering (only significant events are sent)

---

## 🏗️ System Architecture

Multiple distributed clients monitor local conditions and send event notifications to a central server.

```
Clients (Nodes)  --->  UDP Messages  --->  Monitoring Server
```

---

## 🧠 Concepts Used

* Distributed Systems
* Event-Driven Architecture
* UDP Socket Programming
* Centralized Monitoring

---

## ▶️ How to Run

### Step 1: Run Server

```bash
python server.py
```

### Step 2: Run Client(s)

```bash
python client.py
```

👉 Run multiple clients in different terminals to simulate multiple nodes.

---

## 📊 Sample Output

### Server Output

```
⚠ WARNING | NODE23 -> CPU_HIGH (91%) at 10:45:12

📊 Aggregated Summary:
CPU_HIGH: 3
LOW_LOAD: 1
NODE_DOWN: 1

--------------------------------------------------
```

---

## ⚠️ Notes

* Both server and clients must be on the same network for multi-device setup.
* Update the server IP in client code when running on different machines.

---

## 🚀 Future Improvements

* GUI-based dashboard
* Real-time graph visualization
* Advanced packet loss handling
* Logging system

---

## 👨‍💻 Technologies Used

* Python
* UDP Sockets

---

## 📌 Summary

This project simulates a real-world distributed monitoring system where multiple nodes detect abnormal conditions and report them to a centralized server for analysis.

---
