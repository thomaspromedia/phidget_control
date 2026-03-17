# nuitka-project: --include-package=Phidget22

from Phidget22.PhidgetException import *
from Phidget22.Phidget import *
from Phidget22.Devices.VoltageInput import VoltageInput
from Phidget22.Devices import Log
from Phidget22.Net import *
from Phidget22.LogLevel import *
import traceback
import time
import socket
import logging

# Target Brightsign device
# Sponsorcapab
UDP_IP = "192.168.254.40"
UDP_PORT = 5005

DEBUG = False
running = True
sock = None

# Configure logging with rotation
logger = logging.getLogger("capacitive")
logger.setLevel(logging.INFO)

try:
    from logging.handlers import RotatingFileHandler

    handler = RotatingFileHandler(
        "app_capacitive.log", maxBytes=1024 * 1024, backupCount=5
    )
    handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
    logger.addHandler(handler)
except Exception:
    pass


def debug_print(message: str):
    if DEBUG:
        print(message)
        logger.info(message)


def send_cmd(cmd):
    """Send commands:Station 4.1 EnergieimWandel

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
    global sock
    try:
        if sock:
            sock.sendto(cmd.encode(), (UDP_IP, UDP_PORT))
            debug_print("Command sent")
    except Exception as e:
        logger.error(f"Failed to send command: {e}")


def oncapacitive_input0_StateChange(self, state):
    debug_print("State [0] chagned: " + str(state))
    if state > 5:
        if DEBUG:
            debug_print("Command sent")
        send_cmd("touch_trigger1")


def oncapacitive_input0_Attach(self):
    debug_print("Attach [0]!")


def oncapacitive_input0_Detach(self):
    debug_print("Detach [0]!")


def oncapacitive_input0_StateChange(self, state):
    debug_print("State [0] changed: " + str(state))
    if state > 5:
        debug_print("Command sent")
        send_cmd("touch_trigger1")


def oncapacitive_input0_Attach(self):
    debug_print("Attach [0]!")


def oncapacitive_input0_Detach(self):
    debug_print("Detach [0]!")


def oncapacitive_input1_StateChange(self, state):
    debug_print("State [1] changed: " + str(state))
    if state > 5:
        debug_print("Command sent")
        send_cmd("touch_trigger2")


def oncapacitive_input1_Attach(self):
    debug_print("Attach [1]!")


def oncapacitive_input1_Detach(self):
    debug_print("Detach [1]!")


def oncapacitive_input2_StateChange(self, state):
    debug_print("State [2] changed: " + str(state))
    if state > 5:
        debug_print("Command sent")
        send_cmd("touch_trigger3")


def oncapacitive_input2_Attach(self):
    debug_print("Attach [2]!")


def oncapacitive_input2_Detach(self):
    debug_print("Detach [2]!")


def oncapacitive_input3_StateChange(self, state):
    debug_print("State [3] changed: " + str(state))
    if state > 5:
        debug_print("Command sent")
        send_cmd("touch_trigger4")


def oncapacitive_input3_Attach(self):
    debug_print("Attach [3]!")


def oncapacitive_input3_Detach(self):
    debug_print("Detach [3]!")


def oncapacitive_input4_StateChange(self, state):
    debug_print("State [4] changed: " + str(state))
    if state > 5:
        debug_print("Command sent")
        send_cmd("touch_trigger5")


def oncapacitive_input4_Attach(self):
    debug_print("Attach [4]!")


def oncapacitive_input4_Detach(self):
    debug_print("Detach [4]!")


def oncapacitive_input5_StateChange(self, state):
    debug_print("State [5] changed: " + str(state))
    if state > 5:
        debug_print("Command sent")
        send_cmd("touch_trigger6")


def oncapacitive_input5_Attach(self):
    debug_print("Attach [5]!")


def oncapacitive_input5_Detach(self):
    debug_print("Detach [5]!")


def oncapacitive_input6_StateChange(self, state):
    debug_print("State [6] changed: " + str(state))
    if state > 5:
        debug_print("Command sent")
        send_cmd("touch_trigger7")


def oncapacitive_input6_Attach(self):
    debug_print("Attach [6]!")


def oncapacitive_input6_Detach(self):
    debug_print("Detach [6]!")


def oncapacitive_input7_StateChange(self, state):
    debug_print("State [7] changed: " + str(state))
    if state > 5:
        debug_print("Command sent")
        send_cmd("touch_trigger8")


def oncapacitive_input7_Attach(self):
    debug_print("Attach [7]!")


def oncapacitive_input7_Detach(self):
    debug_print("Detach [7]!")


def onStateChange(self, state):
    debug_print("State: " + str(state))


def main():
    global sock
    sock = None
    capacitive_inputs = []
    try:
        print("Capacitive running")
        logger.info("Starting capacitive")
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(1)
        try:
            Net.addServer("energiesystemwandeltouch", "192.168.254.47", 5661, "", 0)
        except PhidgetException as ex:
            if ex.code == 0x1B:  # Duplicate - server already registered
                logger.debug("Server already registered: energiesystemwandeltouch")
            else:
                raise

        capacitive_input0 = VoltageInput()
        capacitive_input1 = VoltageInput()
        capacitive_input2 = VoltageInput()
        capacitive_input3 = VoltageInput()
        capacitive_input4 = VoltageInput()
        capacitive_input5 = VoltageInput()
        capacitive_input6 = VoltageInput()
        capacitive_input7 = VoltageInput()

        capacitive_inputs = [
            capacitive_input0,
            capacitive_input1,
            capacitive_input2,
            capacitive_input3,
            capacitive_input4,
            capacitive_input5,
            capacitive_input6,
            capacitive_input7,
        ]

        capacitive_input0.setChannel(0)
        capacitive_input0.setOnVoltageChangeHandler(oncapacitive_input0_StateChange)
        capacitive_input0.setOnAttachHandler(oncapacitive_input0_Attach)
        capacitive_input0.setOnDetachHandler(oncapacitive_input0_Detach)
        capacitive_input0.openWaitForAttachment(5000)

        capacitive_input1.setChannel(1)
        capacitive_input1.setOnVoltageChangeHandler(oncapacitive_input1_StateChange)
        capacitive_input1.setOnAttachHandler(oncapacitive_input1_Attach)
        capacitive_input1.setOnDetachHandler(oncapacitive_input1_Detach)
        capacitive_input1.openWaitForAttachment(5000)

        capacitive_input2.setChannel(2)
        capacitive_input2.setOnVoltageChangeHandler(oncapacitive_input2_StateChange)
        capacitive_input2.setOnAttachHandler(oncapacitive_input2_Attach)
        capacitive_input2.setOnDetachHandler(oncapacitive_input2_Detach)
        capacitive_input2.openWaitForAttachment(5000)

        capacitive_input3.setChannel(3)
        capacitive_input3.setOnVoltageChangeHandler(oncapacitive_input3_StateChange)
        capacitive_input3.setOnAttachHandler(oncapacitive_input3_Attach)
        capacitive_input3.setOnDetachHandler(oncapacitive_input3_Detach)
        capacitive_input3.openWaitForAttachment(5000)

        capacitive_input4.setChannel(4)
        capacitive_input4.setOnVoltageChangeHandler(oncapacitive_input4_StateChange)
        capacitive_input4.setOnAttachHandler(oncapacitive_input4_Attach)
        capacitive_input4.setOnDetachHandler(oncapacitive_input4_Detach)
        capacitive_input4.openWaitForAttachment(5000)

        capacitive_input5.setChannel(5)
        capacitive_input5.setOnVoltageChangeHandler(oncapacitive_input5_StateChange)
        capacitive_input5.setOnAttachHandler(oncapacitive_input5_Attach)
        capacitive_input5.setOnDetachHandler(oncapacitive_input5_Detach)
        capacitive_input5.openWaitForAttachment(5000)

        capacitive_input6.setChannel(6)
        capacitive_input6.setOnVoltageChangeHandler(oncapacitive_input6_StateChange)
        capacitive_input6.setOnAttachHandler(oncapacitive_input6_Attach)
        capacitive_input6.setOnDetachHandler(oncapacitive_input6_Detach)
        capacitive_input6.openWaitForAttachment(5000)

        capacitive_input7.setChannel(7)
        capacitive_input7.setOnVoltageChangeHandler(oncapacitive_input7_StateChange)
        capacitive_input7.setOnAttachHandler(oncapacitive_input7_Attach)
        capacitive_input7.setOnDetachHandler(oncapacitive_input7_Detach)
        capacitive_input7.openWaitForAttachment(5000)

        logger.info("All channels opened, waiting for input")

        while running:
            time.sleep(0.1)

        logger.info("Closing channels")

    except PhidgetException as ex:
        logger.error(f"PhidgetException {ex.code}: {ex.description} - {ex.details}")
        traceback.print_exc()
        raise
    except Exception as ex:
        logger.error(f"Unexpected error: {ex}")
        traceback.print_exc()
        raise
    finally:
        for ci in capacitive_inputs:
            try:
                ci.close()
            except Exception:
                pass
        if sock:
            try:
                sock.close()
            except Exception:
                pass
        logger.info("Cleanup completed")
