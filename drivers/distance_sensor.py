from lib.vl53l0x import setup_tofl_device
from machine import Pin, I2C

class DistanceSensor:
    def __init__(self, scl_pin_id: int, sda_pin_id: int) -> None:
        self._scl_pin = Pin(scl_pin_id)
        self._sda_pin = Pin(sda_pin_id)
        
        self._i2c = I2C(
            scl=self._scl_pin,
            sda=self._sda_pin,
            freq=100_000
        )
        
        self._sensor = setup_tofl_device(
            i2c=self._i2c,
            timing_budget=400_000,
            pre_range=12,
            final_range=8
        )
        
    def read(self):
        return self._sensor.ping()