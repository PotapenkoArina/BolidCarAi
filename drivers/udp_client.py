import socket

class UDPClient:
    def __init__(
            self,
            server_host: str,
            server_port: int,
            local_port: int,
            max_packet_size: int = 1024
        ):
        self._max_packet_size = max_packet_size
        self._server_address = socket.getaddrinfo(server_host, server_port)[0][-1]
        self._socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self._socket.bind(("0.0.0.0", local_port))
        self._socket.setblocking(False)

    def send(self, payload: str):
        try:
            self._socket.sendto(payload.encode(), self._server_address)
            print(payload.encode(), self._server_address)
            return True
        except OSError as error:
            print(error)
            return False

    def receive(self):
        try:
            payload, _address = self._socket.recvfrom(self._max_packet_size)
        except OSError:
            return None
        return payload.decode()