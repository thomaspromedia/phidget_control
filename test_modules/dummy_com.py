

import os
import socket

UDP_IP = "127.0.0.1"

UDP_PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # UDP

sock.bind((UDP_IP, UDP_PORT))

print("Running shutdowner.")

while True:
    data, addr = sock.recvfrom(1024)  # buffer size is 1024 bytes
    if data == b"shutdown":
        os.system("shutdown -s -t 0")
        print("Data", data)


