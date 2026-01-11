import os
import time
import requests
import socket

FOLDER = "victim_file"
SERVER_IP = "127.0.0.1"
SERVER_URL = f"http://{SERVER_IP}:5002/alert"

machine = socket.gethostname()
ip = socket.gethostbyname(machine)

while True:
    for file in os.listdir(FOLDER):
        if file.endswith(".locked"):
            print("🚨 Ransomware Detected!")

            data = {
                "machine": machine,
                "ip": ip
            }

            requests.post(SERVER_URL, json=data)
            exit()

    time.sleep(2)
