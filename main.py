import time

import credentials
from drivers.led import Led
from drivers.udp_client import UDPClient
from drivers.wifi import Wifi
from logic.payload import deserialize_payload, serialize_payload
from services.dispatcher import DispatcherService
from services.state import StateService

LOCAL_PORT = 5005
HELLO_INTERVAL_MS = 500


led = Led()
wifi = Wifi()
state_service = StateService(led)
dispatcher_service = DispatcherService(state_service)


def main():
    # Wi-Fi та сокет налаштовуються ОДИН раз
    wifi.setup(credentials.WIFI_SSID, credentials.WIFI_PASS)
    udp = UDPClient(credentials.SERVER_IP, credentials.SERVER_PORT, LOCAL_PORT)
    hello = serialize_payload({"hello": 1})

    print("Плата готова, сервер:", credentials.SERVER_IP, credentials.SERVER_PORT)

    udp.send(hello)
    last_hello = time.ticks_ms()

    while True:
        try:
            # "hello" повторюється, щоб застосунок знайшов плату,
            # навіть якщо його запустили пізніше
            if time.ticks_diff(time.ticks_ms(), last_hello) >= HELLO_INTERVAL_MS:
                udp.send(hello)
                last_hello = time.ticks_ms()

            raw_data = udp.receive()
            if raw_data is not None:
                dispatcher_service.handle(deserialize_payload(raw_data))

            time.sleep_ms(10)
        except KeyboardInterrupt:
            led.off()
            print("stop")
            break
        except Exception as error:
            print(f"Exception: {error}")


main()