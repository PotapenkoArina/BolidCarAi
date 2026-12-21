from machine import Pin

class Led:
    def __init__(self, pin_id: int | str = "LED"):
        self._pin = Pin(pin_id, Pin.OUT)
        self.off()

    def on(self):
        self._pin.value(1)

    def off(self):
        self._pin.value(0)

    
        