from drivers.led import Led
from drivers.tb6612fng import TB6612FNG

class StateService:
    STATE_STOP = "stop"
    STATE_RUN = "run"
    
    def __init__(self, led: Led, motor: TB6612FNG):
        self._led = led
        self._motor = motor
        self.on_stop()
        
    def on_run(self):
        self._state = self.STATE_RUN
        self._led.on()
        self._motor.set_speed(255)

    def on_stop(self):
        self._state = self.STATE_STOP
        self._led.off()
        self._motor.set_speed(0)
