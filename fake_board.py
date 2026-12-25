# type: ignore
import sys
import time
import types


sys.dont_write_bytecode = True
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)


class FakePin:
    OUT = 1

    def __init__(self, pin_id, mode=None):
        self._value = None

    def value(self, new_value):
        if new_value != self._value:
            self._value = new_value
            print("ДІОД: увімкнено " if new_value else "ДІОД: вимкнено   ")


class FakeWLAN:
    def __init__(self, *args):
        pass

    def active(self, *args):
        pass

    def connect(self, *args):
        print("[емулятор] Wi-Fi підключено")

    def isconnected(self):
        return True


# модулі та функції, які є тільки в MicroPython
sys.modules["machine"] = types.SimpleNamespace(Pin=FakePin, PWM=None)
sys.modules["network"] = types.SimpleNamespace(WLAN=FakeWLAN, STA_IF=0)
time.ticks_ms = lambda: int(time.monotonic() * 1000)
time.ticks_diff = lambda a, b: a - b
time.sleep_ms = lambda ms: time.sleep(ms / 1000)

# застосунок і емулятор на одному ПК:
# адреса сервера 127.0.0.1, а локальний порт інший (5005 зайнятий застосунком)
import credentials
import drivers.udp_client

credentials.SERVER_IP = "127.0.0.1"
credentials.SERVER_PORT = 5005

RealUDPClient = drivers.udp_client.UDPClient


class LocalUDPClient(RealUDPClient):
    def __init__(self, host, port, local_port):
        super().__init__(host, port, 5006)


drivers.udp_client.UDPClient = LocalUDPClient

try:
    import main  # noqa: F401  (запускає справжній код плати)
except KeyboardInterrupt:
    print("Емулятор зупинено")