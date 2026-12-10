import threading
import time

class SendThread (threading.Thread):
    def __init__(self, wait_list_a, wait_list_b, client_jobs, servant_socket):
        super().__init__()
        self.wait_list_a = wait_list_a
        self.wait_list_b = wait_list_b
        self.client_jobs = client_jobs
        self.servant_socket = servant_socket

    def run(self):
        while True:
            if len(self.wait_list_a) > 0:
                self.servant_socket.sendall((str(self.wait_list_a.waiting_list[0]) + "\n").encode())
                print(f"Sending job \"{self.wait_list_a.waiting_list[0]}\" to Slave")
                self.wait_list_a.remove_from_wait_list()
            if len(self.wait_list_b) > 0:
                self.servant_socket.sendall((str(self.wait_list_b.waiting_list[0]) + "\n").encode())
                print(f"Sending job \"{self.wait_list_b.waiting_list[0]}\" to Slave")
                self.wait_list_b.remove_from_wait_list()
            else:
                continue

class RecvThread (threading.Thread):
    def __init__(self, client_jobs, response_reader):
        super().__init__()
        self.client_jobs = client_jobs
        self.rr = response_reader

    def run(self):
        while True:
            if self.rr is not None:
                response = self.rr.readline().rstrip("\n")
                self.client_jobs.add(response)
                print(f"Received job \"{response}\" from Slave")
            else:
                continue






