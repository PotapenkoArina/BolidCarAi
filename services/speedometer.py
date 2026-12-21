import math
from drivers.tcrt5000 import TCRT5000

class SpeedometerService:
    def __init__(
        self,
        speed_sensor: TCRT5000,
        radius_mm: float = 1
        ) -> None:
        self._speed_sensor = speed_sensor
        radius_km = radius_mm / 1_000_000
        self._length = 2 * radius_km * math.pi
        
    def find_speed(self):
        delta_us = self._speed_sensor.find_delta_us()
        delta_hours = delta_us / 3_600_000_000
        
        if delta_hours == 0:
            return 0
        
        return self._length / delta_hours