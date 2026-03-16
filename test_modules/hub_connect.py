from Phidget22.PhidgetException import *
from Phidget22.Phidget import *
from Phidget22.Net import *
from Phidget22.Devices.DigitalInput import *
import traceback
import time


def onStateChange(self, state):
    print("State: " + str(state))


def main():
    try:
        Net.addServer("ServerName", "192.168.254.47", 5661, "", 0)
        digitalInput0 = DigitalInput()

        digitalInput0.setIsHubPortDevice(True)
        digitalInput0.setHubPort(0)
        digitalInput0.setIsRemote(True)
        digitalInput0.setDeviceSerialNumber(801354)

        digitalInput0.setOnStateChangeHandler(onStateChange)

        digitalInput0.openWaitForAttachment(20000)

        try:
            input("Press Enter to Stop\n")
        except (Exception, KeyboardInterrupt):
            pass

        digitalInput0.close()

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


main()
