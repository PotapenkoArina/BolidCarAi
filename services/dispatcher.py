from services.state import StateService

class DispatcherService:
    def __init__(self, state_service: StateService):
        self._state_service = state_service

    def handle(self, payload: dict):
        command = payload.get("cmd")
        
        if command == "state:run":
            self._state_service.on_run()
        elif command == "state:stop":
            self._state_service.on_stop()

        