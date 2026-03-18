# nuitka-project: --windows-console-mode=disable
# nuitka-project: --mode=standalone
# nuitka-project: --include-package=Phidget22
# nuitka-project: --include-package=Phidget22
# nuitka-project: --include-module=Phidget22.PhidgetSupport
# nuitka-project: --include-windows-runtime-dlls=yes
import threading
import time
import signal
import sys
import logging

from phidget import umfrage1
from phidget import umfrage2
from phidget import umfrage3
from phidget import capacitive

# Configure logging
logging.basicConfig(
    filename="app_room_control.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)

running = True
restart_delay = 5  # Sekunden vor Neustart eines abgestürzten Threads


class WorkerThread(threading.Thread):
    """Thread-Wrapper mit automatischem Neustart bei Crash"""

    def __init__(self, name, target):
        super().__init__(daemon=True)
        self.name = name
        self.target_func = target
        self.restart_count = 0
        self.max_restarts = 30  # Maximale Neustart-Versuche pro Thread

    def run(self):
        global running
        while running:
            try:
                logger.info(f"Starting {self.name}")
                self.target_func()
                logger.info(f"{self.name} finished normally")
                break  # Bei normalem Ende nicht neu starten
            except Exception as e:
                self.restart_count += 1
                logger.error(f"{self.name} crashed: {e}")
                if self.restart_count >= self.max_restarts:
                    logger.error(
                        f"{self.name} exceeded max restarts ({self.max_restarts}), stopping"
                    )
                    break
                logger.info(
                    f"Restarting {self.name} in {restart_delay}s (attempt {self.restart_count}/{self.max_restarts})"
                )
                time.sleep(restart_delay)


threads = []


def signal_handler(sig, frame):
    global running
    logger.info("Shutdown signal received")
    print("\nShutting down...")
    running = False
    for t in threads:
        t.join(timeout=3)
    logger.info("All threads stopped")
    sys.exit(0)


def main():
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    t1 = WorkerThread("umfrage1", umfrage1.main)
    t2 = WorkerThread("umfrage2", umfrage2.main)
    t3 = WorkerThread("umfrage3", umfrage3.main)
    t4 = WorkerThread("capacitive", capacitive.main)

    threads.extend([t1, t2, t3, t4])

    t1.start()
    t2.start()
    t3.start()
    t4.start()

    logger.info("All workers started")

    # Haupt-Thread überwacht die Worker
    while running:
        time.sleep(1)
        for t in threads:
            if not t.is_alive() and running:
                logger.warning(f"Thread {t.name} died unexpectedly")


if __name__ == "__main__":
    main()
