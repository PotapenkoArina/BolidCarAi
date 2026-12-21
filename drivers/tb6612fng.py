from machine import Pin, PWM

class TB6612FNG:
    def __init__(
        self,
        ain1_id: int,
        ain2_id: int,
        pwma_id: int
        ) -> None:
        self._pin_ain1 = Pin(ain1_id, Pin.OUT)
        self._pin_ain2 = Pin(ain2_id, Pin.OUT)
        self._pin_pwma = Pin(pwma_id, Pin.OUT)
        self._pwm = PWM(self._pin_pwma)
        self._pwm.freq(1000)
        
    def set_speed(self, speed: int):
        if speed > 0:
            self._pin_ain1.value(1)
            self._pin_ain2.value(0)
        elif speed < 0:
            self._pin_ain1.value(0)
            self._pin_ain2.value(1)
        else:
            self._pin_ain1.value(0)
            self._pin_ain2.value(0)
            
        speed = min(abs(speed), 255)
        coef_speed = speed / 255
        self._pwm.duty_u16(int(coef_speed * 65535))