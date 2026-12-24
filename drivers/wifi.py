import time


class Wifi:
    def __init__(self):
        self._wlan = None

    def setup(self, ssid, pasword, timeout=10):
        try:
            import network
        except ImportError as error:
            raise RuntimeError(
                "Wi-Fi доступен только при запуске main.py на MicroPython "
                "(например, Raspberry Pi Pico W), а не на обычном ПК."
            ) from error
        
        self._wlan = network.WLAN(network.STA_IF)
        self._wlan.active(True)
        if hasattr(network.WLAN, "PM_NONE"):
            self._wlan.config(pm=network.WLAN.PM_NONE)
        self._wlan.connect(ssid, pasword)

        start = time.ticks_ms()
        while not self._wlan.isconnected():
            if time.ticks_diff(time.ticks_ms(), start) > timeout * 1000:
                raise RuntimeError(self._wlan.status())
            time.sleep(0.5)
        
