import time
import socket
import os

class Teleplot:
    def __init__(self, host='127.0.0.1', port=47269):
        os.system('echo nc -u -w0 127.0.0.1 47269')
        self.teleplotAddr = (host, port)
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def _format_name(self, name, widget_label=None):
        if widget_label:
            return f"{name},{widget_label}"
        return name

    def sendTelemetry(self, name, value, widget_label=None):
        now = time.time() * 1000
        formatted_name = self._format_name(name, widget_label)
        msg = f"{formatted_name}:{now}:{value}"
        self.sock.sendto(msg.encode(), self.teleplotAddr)

    def sendBatchTelemetry(self, data_dict):
        """data_dict: {name: (value, widget_label)} — widget_label may be None."""
        now = time.time() * 1000
        try:
            for name, (value, widget_label) in data_dict.items():
                formatted_name = self._format_name(name, widget_label)
                msg = f"{formatted_name}:{now}:{value}"
                self.sock.sendto(msg.encode(), self.teleplotAddr)
            return True  # Successfully sent
        except Exception as e:
            print(f"Error in sendBatchTelemetry: {e}")
            return False
