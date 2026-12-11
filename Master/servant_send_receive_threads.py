import threading
import time

class SendThread (threading.Thread):
    def __init__(self, wait_list_a, wait_list_b, client_jobs, servant_socket, in_progress_jobs):
        super().__init__()
        self.wait_list_a = wait_list_a
        self.wait_list_b = wait_list_b
        self.client_jobs = client_jobs
        self.servant_socket = servant_socket
        self.in_progress_jobs = in_progress_jobs

    def run(self):
        while True:
            if len(self.wait_list_a) > 0:
                first_a = self.wait_list_a[0]
                if not self.in_progress_jobs.check(first_a):
                    self.servant_socket.sendall((str(self.wait_list_a.waiting_list[0]) + "\n").encode())
                    print(f"Sending job \"{self.wait_list_a.waiting_list[0]}\" to Slave")
                    self.in_progress_jobs.add(self.wait_list_a[0])
            if len(self.wait_list_b) > 0:
                first_b = self.wait_list_b[0]
                if not self.in_progress_jobs.check(first_b):
                    self.servant_socket.sendall((str(self.wait_list_b.waiting_list[0]) + "\n").encode())
                    print(f"Sending job \"{self.wait_list_b.waiting_list[0]}\" to Slave")
                    self.in_progress_jobs.add(self.wait_list_a[0])
            else:
                continue

class RecvThread (threading.Thread):
    def __init__(self, client_jobs, response_reader, in_progress_jobs, wait_list_a, wait_list_b):
        super().__init__()
        self.client_jobs = client_jobs
        self.rr = response_reader
        self.in_progress_jobs = in_progress_jobs
        self.wait_list_a = wait_list_a
        self.wait_list_b = wait_list_b

    def run(self):
        while True:
            if self.rr is not None:
                response = self.rr.readline().rstrip("\n")
                self.client_jobs.add(response)
                if response == self.wait_list_a[0][1]:
                    self.in_progress_jobs.remove(self.wait_list_a[0])
                    self.wait_list_a.remove_from_wait_list()
                if response == self.wait_list_b[0][1]:
                    self.in_progress_jobs.remove(self.wait_list_b[0])
                    self.wait_list_b.remove_from_wait_list()
                print(f"Received completed job \"{response}\" from Slave")
            else:
                continue






