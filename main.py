import sys


    

import credentials
from drivers.led import Led
from drivers.wifi import Wifi

# Временно оставлена только проверка подключения к Wi-Fi.
led = Led()
wifi = Wifi()
wifi.setup(credentials.WIFI_SSID, credentials.WIFI_PASS)
led.on()

# Оригинальный запуск приложения временно отключен:
# from drivers.udp_client import UDPClient
# from logic.payload import deserialize_payload
# from services.dispatcher import DispatcherService
# from services.state import StateService
# from drivers.led import Led
# from drivers.tb6612fng import TB6612FNG
# from drivers.distance_sensor import DistanceSensor
# from services.telemetry import TelemetryService
# from services.speedometer import SpeedometerService
# from drivers.tcrt5000 import TCRT5000
# import config
#
# led = Led()
# wifi = Wifi()
# udp = UDPClient(credentials.SERVER_IP, credentials.SERVER_PORT, 5005)
# motor = TB6612FNG(
#     config.MOTOR_IN1_PIN,
#     config.MOTOR_IN2_PIN,
#     config.MOTOR_PWM_PIN
# )
# distance_sensor = DistanceSensor(
#     config.SENSOR_SCL_PIN,
#     config.SENSOR_SDA_PIN
# )
# speed_sensor = TCRT5000(config.SPEED_SENSOR_PIN)
#
# speedometer_service = SpeedometerService(speed_sensor)
# state_service = StateService(led, motor)
# dispatcher_service = DispatcherService(state_service)
# telemetry_service = TelemetryService(udp, distance_sensor, speedometer_service)
#
# def setup():
#     wifi.setup(credentials.WIFI_SSID, credentials.WIFI_PASS)
#     udp.send("")
#     return True
#
# def loop():
#     telemetry_service.loop()
#
# while setup():
#     try:
#         raw_data = udp.receive()
#         if raw_data is not None:
#             print(raw_data)
#             dispatcher_service.handle(deserialize_payload(raw_data))
#         loop()
#     except KeyboardInterrupt:
#         print("stop")
#         break
#     except Exception as error:
#         print(f"Exception: {error}")