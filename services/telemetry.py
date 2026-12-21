from drivers.udp_client import UDPClient
from drivers.distance_sensor import DistanceSensor
from services.speedometer import SpeedometerService
from logic.payload import serialize_payload

class TelemetryService:
    def __init__(
        self,
        udp_client: UDPClient,
        distance_sensor: DistanceSensor,
        speedometer_service: SpeedometerService
        ) -> None:
        self._udp = udp_client
        self._distance_sensor = distance_sensor
        self._speedometer_service = speedometer_service
        
    def loop(self):
        data = {
            "RPM": self._speedometer_service.find_speed(),
            "MIDDLE": self._distance_sensor.read(),
            "LEFT": 0,
            "RIGHT": 0,
            "FAR_LEFT": 0,
            "FAR_RIGHT": 0,
        }
        print("[TELEMETRY]", data)
        self._udp.send(serialize_payload(data))
        