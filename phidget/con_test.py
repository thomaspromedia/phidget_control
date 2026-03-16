from Phidget22.PhidgetException import *
from Phidget22.Phidget import *
from Phidget22.Devices.DigitalInput import *
import traceback
import time
import socket


# Target Brightsign device
# Virtuelles Kraftwerk
UDP_IP = "192.168.254.46"
UDP_PORT = 5005


def send_cmd(cmd):
    """Send commands:Station 4.1

    String Befehl	Event

    touch_trigger1	play 4.1 DE 260120.wav
    touch_trigger2	play 4.2 DE 260120.wav
    touch_trigger3	play 4.3 DE 260120.wav
    touch_trigger4	play 4.4 DE 260120.wav
    touch_trigger5	play 4.5 DE 260120.wav
    touch_trigger6	play 4.6 DE 260120.wav
    touch_trigger7	play 4.7 DE 260120.wav
    touch_trigger8	play 4.8 DE 260120.wav
    """
    sock.sendto(cmd.encode(), (UDP_IP, UDP_PORT))


def onDigitalInput0_StateChange(self, state):
    print("State [0]: " + str(state))
    if state == True:
        send_cmd("touch_trigger1")


def onDigitalInput0_Attach(self):
    print("Attach [0]!")


def onDigitalInput0_Detach(self):
    print("Detach [0]!")


def onDigitalInput1_StateChange(self, state):
    print("State [1]: " + str(state))
    if state == True:
        send_cmd("touch_trigger2")


def onDigitalInput1_Attach(self):
    print("Attach [1]!")


def onDigitalInput1_Detach(self):
    print("Detach [1]!")


def onDigitalInput2_StateChange(self, state):
    print("State [2]: " + str(state))
    if state == True:
        send_cmd("touch_trigger3")


def onDigitalInput2_Attach(self):
    print("Attach [2]!")


def onDigitalInput2_Detach(self):
    print("Detach [2]!")


def onDigitalInput3_StateChange(self, state):
    print("State [3]: " + str(state))
    if state == True:
        send_cmd("touch_trigger4")


def onDigitalInput3_Attach(self):
    print("Attach [3]!")


def onDigitalInput3_Detach(self):
    print("Detach [3]!")


def onDigitalInput4_StateChange(self, state):
    print("State [4]: " + str(state))
    if state == True:
        send_cmd("touch_trigger5")


def onDigitalInput4_Attach(self):
    print("Attach [4]!")


def onDigitalInput4_Detach(self):
    print("Detach [4]!")


def onDigitalInput5_StateChange(self, state):
    print("State [5]: " + str(state))
    if state == True:
        send_cmd("touch_trigger6")


def onDigitalInput5_Attach(self):
    print("Attach [5]!")


def onDigitalInput5_Detach(self):
    print("Detach [5]!")


def onDigitalInput6_StateChange(self, state):
    print("State [6]: " + str(state))
    if state == True:
        send_cmd("touch_trigger7")


def onDigitalInput6_Attach(self):
    print("Attach [6]!")


def onDigitalInput6_Detach(self):
    print("Detach [6]!")


def onDigitalInput7_StateChange(self, state):
    print("State [7]: " + str(state))
    if state == True:
        send_cmd("touch_trigger8")


def onDigitalInput7_Attach(self):
    print("Attach [7]!")


def onDigitalInput7_Detach(self):
    print("Detach [7]!")


def main():
    try:
        digitalInput0 = DigitalInput()
        digitalInput1 = DigitalInput()
        digitalInput2 = DigitalInput()
        digitalInput3 = DigitalInput()
        digitalInput4 = DigitalInput()
        digitalInput5 = DigitalInput()
        digitalInput6 = DigitalInput()
        digitalInput7 = DigitalInput()
        digitalInput8 = DigitalInput()

        digitalInput0.setHubPort(0)
        digitalInput0.setChannel(0)
        digitalInput1.setHubPort(0)
        digitalInput1.setChannel(1)
        digitalInput2.setHubPort(0)
        digitalInput2.setChannel(2)
        digitalInput3.setHubPort(0)
        digitalInput3.setChannel(3)
        digitalInput4.setHubPort(0)
        digitalInput4.setChannel(4)
        digitalInput5.setHubPort(0)
        digitalInput5.setChannel(5)
        digitalInput6.setHubPort(0)
        digitalInput6.setChannel(6)
        digitalInput7.setHubPort(0)
        digitalInput7.setChannel(7)
        digitalInput8.setHubPort(0)
        digitalInput8.setChannel(8)

        digitalInput0.setOnStateChangeHandler(onDigitalInput0_StateChange)
        digitalInput0.setOnAttachHandler(onDigitalInput0_Attach)
        digitalInput0.setOnDetachHandler(onDigitalInput0_Detach)
        digitalInput1.setOnStateChangeHandler(onDigitalInput1_StateChange)
        digitalInput1.setOnAttachHandler(onDigitalInput1_Attach)
        digitalInput1.setOnDetachHandler(onDigitalInput1_Detach)
        digitalInput2.setOnStateChangeHandler(onDigitalInput2_StateChange)
        digitalInput2.setOnAttachHandler(onDigitalInput2_Attach)
        digitalInput2.setOnDetachHandler(onDigitalInput2_Detach)
        digitalInput3.setOnStateChangeHandler(onDigitalInput3_StateChange)
        digitalInput3.setOnAttachHandler(onDigitalInput3_Attach)
        digitalInput3.setOnDetachHandler(onDigitalInput3_Detach)
        digitalInput4.setOnStateChangeHandler(onDigitalInput4_StateChange)
        digitalInput4.setOnAttachHandler(onDigitalInput4_Attach)
        digitalInput4.setOnDetachHandler(onDigitalInput4_Detach)
        digitalInput5.setOnStateChangeHandler(onDigitalInput5_StateChange)
        digitalInput5.setOnAttachHandler(onDigitalInput5_Attach)
        digitalInput5.setOnDetachHandler(onDigitalInput5_Detach)
        digitalInput6.setOnStateChangeHandler(onDigitalInput6_StateChange)
        digitalInput6.setOnAttachHandler(onDigitalInput6_Attach)
        digitalInput6.setOnDetachHandler(onDigitalInput6_Detach)
        digitalInput7.setOnStateChangeHandler(onDigitalInput7_StateChange)
        digitalInput7.setOnAttachHandler(onDigitalInput7_Attach)
        digitalInput7.setOnDetachHandler(onDigitalInput7_Detach)

        digitalInput0.openWaitForAttachment(5000)
        digitalInput1.openWaitForAttachment(5000)
        digitalInput2.openWaitForAttachment(5000)
        digitalInput3.openWaitForAttachment(5000)
        digitalInput4.openWaitForAttachment(5000)
        digitalInput5.openWaitForAttachment(5000)
        digitalInput6.openWaitForAttachment(5000)
        digitalInput7.openWaitForAttachment(5000)
        digitalInput8.openWaitForAttachment(5000)

        try:
            input("Press Enter to Stop\n")
        except (Exception, KeyboardInterrupt):
            pass

        digitalInput0.close()
        digitalInput1.close()
        digitalInput2.close()
        digitalInput3.close()
        digitalInput4.close()
        digitalInput5.close()
        digitalInput6.close()
        digitalInput7.close()
        digitalInput8.close()

    except PhidgetException as ex:
        traceback.print_exc()
        print("")
        print(
            "PhidgetException "
            + str(ex.code)
            + " ("
            + ex.description
            + "): "
            + ex.details
        )


try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
except Exception as e:
    print("Failed to create socket. Check communication, cause: ", e)
main()
