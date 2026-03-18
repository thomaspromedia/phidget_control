# nuitka-project: --include-package=Phidget22

from Phidget22.PhidgetException import *
from Phidget22.Phidget import *
from Phidget22.Devices.DigitalInput import *
import traceback
import time
import socket
import logging
from Phidget22.Net import *

# Target Brightsign device
UDP_IP = "192.168.254.20"
UDP_PORT = 5005
DEVICE_SERIAL = 801187

# Phidget adress
PHID_SERVE = "192.168.254.145"
PHID_NAME = "station21"
running = True
DEBUG = True
sock = None

DEBOUNCE_MS = 2000
first_impulse = {}

# Configure logging with rotation to avoid file locking issues
logger = logging.getLogger("umfrage1")
logger.setLevel(logging.INFO)

# File handler with rotation (max 1MB, keep 5 backups)
try:
    from logging.handlers import RotatingFileHandler

    handler = RotatingFileHandler(
        "app_umfrage1.log", maxBytes=1024 * 1024, backupCount=5
    )
    handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
    logger.addHandler(handler)
except Exception:
    pass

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


def debug_print(message: str):
    if DEBUG:
        print(message)
        logger.info(message)


def send_cmd(cmd):
    global sock
    try:
        if sock:
            sock.sendto(cmd.encode(), (UDP_IP, UDP_PORT))
            debug_print("Message sent Umfr 2.1")
    except Exception as e:
        logger.error(f"Failed to send command: {e}")


def onDigitalInput0_StateChange(self, state):
    print("State [0]: " + str(state))
    if state:
        now = time.time() * 1000
        if 0 not in first_impulse:
            first_impulse[0] = now
        elif now - first_impulse[0] <= DEBOUNCE_MS:
            del first_impulse[0]
            send_cmd("touch_trigger1")
        else:
            first_impulse[0] = now


def onDigitalInput0_Attach(self):
    print("Attach [0]!")
    logger.info("Channel 0 attached")


def onDigitalInput0_Detach(self):
    print("Detach [0]!")
    logger.warning("Channel 0 detached")


def onDigitalInput1_StateChange(self, state):
    print("State [1]: " + str(state))
    if state:
        now = time.time() * 1000
        if 1 not in first_impulse:
            first_impulse[1] = now
        elif now - first_impulse[1] <= DEBOUNCE_MS:
            del first_impulse[1]
            send_cmd("touch_trigger2")
        else:
            first_impulse[1] = now


def onDigitalInput1_Attach(self):
    print("Attach [1]!")
    logger.info("Channel 1 attached")


def onDigitalInput1_Detach(self):
    print("Detach [1]!")
    logger.warning("Channel 1 detached")


def onDigitalInput2_StateChange(self, state):
    print("State [2]: " + str(state))
    if state:
        now = time.time() * 1000
        if 2 not in first_impulse:
            first_impulse[2] = now
        elif now - first_impulse[2] <= DEBOUNCE_MS:
            del first_impulse[2]
            send_cmd("touch_trigger3")
        else:
            first_impulse[2] = now


def onDigitalInput2_Attach(self):
    print("Attach [2]!")
    logger.info("Channel 2 attached")


def onDigitalInput2_Detach(self):
    print("Detach [2]!")
    logger.warning("Channel 2 detached")


def onDigitalInput3_StateChange(self, state):
    print("State [3]: " + str(state))
    if state:
        now = time.time() * 1000
        if 3 not in first_impulse:
            first_impulse[3] = now
        elif now - first_impulse[3] <= DEBOUNCE_MS:
            del first_impulse[3]
            send_cmd("touch_trigger4")
        else:
            first_impulse[3] = now


def onDigitalInput3_Attach(self):
    print("Attach [3]!")
    logger.info("Channel 3 attached")


def onDigitalInput3_Detach(self):
    print("Detach [3]!")
    logger.warning("Channel 3 detached")


def onDigitalInput4_StateChange(self, state):
    print("State [4]: " + str(state))
    if state:
        now = time.time() * 1000
        if 4 not in first_impulse:
            first_impulse[4] = now
        elif now - first_impulse[4] <= DEBOUNCE_MS:
            del first_impulse[4]
            send_cmd("touch_trigger5")
        else:
            first_impulse[4] = now


def onDigitalInput4_Attach(self):
    print("Attach [4]!")
    logger.info("Channel 4 attached")


def onDigitalInput4_Detach(self):
    print("Detach [4]!")
    logger.warning("Channel 4 detached")


def onDigitalInput5_StateChange(self, state):
    print("State [5]: " + str(state))
    if state:
        now = time.time() * 1000
        if 5 not in first_impulse:
            first_impulse[5] = now
        elif now - first_impulse[5] <= DEBOUNCE_MS:
            del first_impulse[5]
            send_cmd("touch_trigger6")
        else:
            first_impulse[5] = now


def onDigitalInput5_Attach(self):
    print("Attach [5]!")
    logger.info("Channel 5 attached")


def onDigitalInput5_Detach(self):
    print("Detach [5]!")
    logger.warning("Channel 5 detached")


def onDigitalInput6_StateChange(self, state):
    print("State [6]: " + str(state))
    if state:
        now = time.time() * 1000
        if 6 not in first_impulse:
            first_impulse[6] = now
        elif now - first_impulse[6] <= DEBOUNCE_MS:
            del first_impulse[6]
            send_cmd("touch_trigger7")
        else:
            first_impulse[6] = now


def onDigitalInput6_Attach(self):
    print("Attach [6]!")
    logger.info("Channel 6 attached")


def onDigitalInput6_Detach(self):
    print("Detach [6]!")
    logger.warning("Channel 6 detached")


def onDigitalInput7_StateChange(self, state):
    print("State [7]: " + str(state))
    if state:
        now = time.time() * 1000
        if 7 not in first_impulse:
            first_impulse[7] = now
        elif now - first_impulse[7] <= DEBOUNCE_MS:
            del first_impulse[7]
            send_cmd("touch_trigger8")
        else:
            first_impulse[7] = now


def onDigitalInput7_Attach(self):
    print("Attach [7]!")
    logger.info("Channel 7 attached")


def onDigitalInput7_Detach(self):
    print("Detach [7]!")
    logger.warning("Channel 7 detached")


def main():
    global sock
    sock = None
    digitalInputs = []
    try:
        print("Umfr1 running")
        logger.info("Starting umfrage1")
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(1)
        try:
            Net.addServer(PHID_NAME, PHID_SERVE, 5661, "", 0)
        except PhidgetException as ex:
            if ex.code == 0x1B:  # Duplicate - server already registered
                logger.debug(f"Server already registered: {PHID_NAME}")
            else:
                raise

        digitalInput0 = DigitalInput()
        digitalInput1 = DigitalInput()
        digitalInput2 = DigitalInput()
        digitalInput3 = DigitalInput()
        digitalInput4 = DigitalInput()
        digitalInput5 = DigitalInput()
        digitalInput6 = DigitalInput()
        digitalInput7 = DigitalInput()

        digitalInputs = [
            digitalInput0,
            digitalInput1,
            digitalInput2,
            digitalInput3,
            digitalInput4,
            digitalInput5,
            digitalInput6,
            digitalInput7,
        ]

        for i, di in enumerate(digitalInputs):
            di.setDeviceSerialNumber(DEVICE_SERIAL)
            di.setChannel(i)
            di.setOnStateChangeHandler(globals()[f"onDigitalInput{i}_StateChange"])
            di.setOnAttachHandler(globals()[f"onDigitalInput{i}_Attach"])
            di.setOnDetachHandler(globals()[f"onDigitalInput{i}_Detach"])
            di.openWaitForAttachment(5000)

        logger.info("All channels opened, waiting for input")

        while running:
            time.sleep(0.1)

        logger.info("Closing channels")

    except PhidgetException as ex:
        logger.error(f"PhidgetException {ex.code}: {ex.description} - {ex.details}")
        traceback.print_exc()
        raise  # Re-raise for WorkerThread to catch
    except Exception as ex:
        logger.error(f"Unexpected error: {ex}")
        traceback.print_exc()
        raise
    finally:
        # Cleanup
        for di in digitalInputs:
            try:
                di.close()
            except Exception:
                pass
        if sock:
            try:
                sock.close()
            except Exception:
                pass
        logger.info("Cleanup completed")
