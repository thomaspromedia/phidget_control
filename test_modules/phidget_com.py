from Phidget22.Phidget import *
from Phidget22.Devices.DigitalInput import *
import time
import socket

UDP_IP = "127.0.0.1"
UDP_PORT = 5005

try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # UDP
except Exception as e:
    print("Failed to create socket. Check communication, cause: ", e)


def onStateChange(self, state):
    print("State: " + str(state))
    if sock:
        sock.sendto(state, (UDP_IP, UDP_PORT))


def main():
    digitalInput0 = DigitalInput()

    digitalInput0.setOnStateChangeHandler(onStateChange)

    try:
        digitalInput0.openWaitForAttachment(5000)
    except PhidgetException as e:
        print("", e)

    try:
        input("Press Enter to Stop\n")
    except (Exception, KeyboardInterrupt):
        pass

    digitalInput0.close()


main()
