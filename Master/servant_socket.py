import socket
import threading
import sys

class ServantSocket(threading.Thread):
    def __init__(self, port, host):
        super().__init__()
        self.host = host
        self.port = port

    def run(self):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servant_socket:
                servant_socket.connect((self.host, self.port))

                with servant_socket.makefile("r") as servant_response:
                    for line in sys.stdin:


        except socket.gaierror:
            print(f"Don't know about host {self.host}", file=sys.stderr)
            sys.exit(1)
        except OSError as e:
            print(f"Couldn't get I/O for the connection to {self.host}", file=sys.stderr)
            sys.exit(1)
