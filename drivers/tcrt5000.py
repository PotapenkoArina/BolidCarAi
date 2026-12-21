from machine import Pin
import time

class TCRT5000:
    def __init__(self, pin_id: int) -> None:
        self._last_ticks_us = 0
        self._last_ticks_ms = 0
        self._count_pulses = 0
        self._delta_us = 0
        
        self._pin = Pin(pin_id, Pin.IN, Pin.PULL_UP)
        self._pin.irq(self._on_pulse, Pin.IRQ_RISING)
    
    def _on_pulse(self, _):
        now = time.ticks_us()
        
        if self._count_pulses > 0:
            diff = time.ticks_diff(now, self._last_ticks_us)
            
            if diff < 2000:
                return
            
            self._delta_us = diff
        
        self._count_pulses += 1
        self._last_ticks_us = now
        self._last_ticks_ms = time.ticks_ms()
        
    def find_delta_us(self):
        now = time.ticks_ms()
        diff = time.ticks_diff(now, self._last_ticks_ms)
        if diff < 500:
            return 0
        
        return self._delta_us