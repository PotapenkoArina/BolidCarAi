import network
import time


class Wifi:
    def __init__(self):
        self._wlan = network.WLAN(network.STA_IF)
    def setup(self, ssid, pasword, timeout=10):
        self._wlan.active(True)
        self._wlan.config(pm=network.WLAN.PM_NONE)
        self._wlan.connect(ssid, pasword)

        start = time.time()
        while not self._wlan.isconnected():
            if time.time() - start > timeout:
                raise RuntimeError(self._wlan.status())
            time.sleep(0.5)

