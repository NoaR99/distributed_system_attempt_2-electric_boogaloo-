import socket
import threading
import sys
from servant_thread import ServantThread

"""
thread that opens the socket between master and servant
"""

class ServantSocket(threading.Thread):
    def __init__(self, port, host, wait_list_a, wait_list_b, servant_jobs, client_jobs):
        super().__init__()
        self.host = host
        self.port = port
        self.servant_jobs = servant_jobs
        self.client_jobs = client_jobs
        self.wait_list_a = wait_list_a
        self.wait_list_b = wait_list_b

    def run(self):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servant_socket:
                servant_socket.connect((self.host, self.port))
                servant_a = ServantThread(servant_socket, self.wait_list_a, self.servant_jobs, self.client_jobs)
                servant_a.start()
                servant_b = ServantThread(servant_socket, self.wait_list_b, self.servant_jobs, self.client_jobs)
                servant_b.start()













        except socket.gaierror:
            print(f"Don't know about host {self.host}", file=sys.stderr)
            sys.exit(1)
        except OSError as e:
            print(f"Couldn't get I/O for the connection to {self.host}", file=sys.stderr)
            sys.exit(1)
