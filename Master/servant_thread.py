"""
I'm keeping this file because there are pieces of code that I want to keep but updates should not be put here
"""


import socket
import threading
import sys

class ServantThread(threading.Thread):
    def __init__(self, servant_name, host_name, port_number):
        super().__init__()

        self.servant_name = servant_name
        self.host_name = host_name
        self.port_number = port_number
        self.servant_lock = threading.Lock()

    def open_servant_socket(self, host_name, port_number):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servant_socket:
                servant_socket.connect((host_name, port_number))

                with servant_socket.makefile("r") as servant_response:
                    with self.servant_lock:
                        for line in sys.stdin:


        except socket.gaierror:
            print(f"Don't know about host {host_name}", file=sys.stderr)
            sys.exit(1)
        except OSError as e:
            print(f"Couldn't get I/O for the connection to {host_name}", file=sys.stderr)
            sys.exit(1)