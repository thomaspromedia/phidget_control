from Phidget22.Phidget import *
from Phidget22.Devices.DigitalInput import *
import time
import socket
import time

UDP_IP = "192.168.254.17"
UDP_PORT = 5005

ip_list = ["192.168.254.20", "192.168.254.21", "192.168.254.22", "192.168.254.23"]

try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

except Exception as e:
    print("Failed to create socketCheck communication, cause: ", e)

def send_cmd():
    cmd = input("Enter string to send (shutdown, vol_up : ")
    cmd = cmd.encode()
    sock.sendto(cmd, (UDP_IP, UDP_PORT))

def send_cmd_auto(cmd:str, IP:str):
    cmd = cmd.encode()
    sock.sendto(cmd, (IP, UDP_PORT))
    print("Sent to : ", IP)

"""for send in ip_list:
    send_cmd_auto("touch_trigger2", send)
    print("sent cmd")"""

send_cmd()
