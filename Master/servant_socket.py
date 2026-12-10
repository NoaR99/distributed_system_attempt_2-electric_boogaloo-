import socket
import threading
import sys
from servant_send_receive_threads import *

"""
thread that opens the socket between master and servant
"""

class ServantSocket(threading.Thread):
    def __init__(self, port, host, wait_list_a, wait_list_b, client_jobs, in_progress_jobs):
        super().__init__()
        self.host = host
        self.port = port
        self.client_jobs = client_jobs
        self.in_progress_jobs = in_progress_jobs
        self.wait_list_a = wait_list_a
        self.wait_list_b = wait_list_b

    def run(self):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servant_socket:
                servant_socket.connect((self.host, self.port))
                print(f"[MASTER] connecting to Slave on {self.host}:{self.port}")

                with servant_socket.makefile("r") as response_reader:
                    send = SendThread(self.wait_list_a, self.wait_list_b, self.client_jobs, servant_socket, self.in_progress_jobs)
                    send.start()
                    recv = RecvThread(self.client_jobs, response_reader, self.in_progress_jobs, self.wait_list_a, self.wait_list_b)
                    recv.start()
                    send.join()
                    recv.join()


        except socket.gaierror:
            print(f"Don't know about host {self.host}", file=sys.stderr)
            sys.exit(1)
        except OSError as e:
            print(f"Couldn't get I/O for the connection to {self.host}", file=sys.stderr)
            sys.exit(1)
