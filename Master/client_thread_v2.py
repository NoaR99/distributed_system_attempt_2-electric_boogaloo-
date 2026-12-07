import threading
import time
# ASSUMING client sends ex: "A: 12: 1" where A is the job type 12 is the job id and 2 is the client id
# Sending to slave "A: 12: B" job of type A job id 12 being processed by slave B
# Make each incoming client a new thread


class ClientThread(threading.Thread):
    def __init__(self, client_socket, client_address, wait_list_a, wait_list_b, servant_jobs, client_jobs):
        super().__init__()
        self.client_socket = client_socket
        self.client_address = client_address
        self.servant_jobs = servant_jobs
        self.client_jobs = client_jobs
        self.wait_list_a = wait_list_a
        self.wait_list_b = wait_list_b

    def run(self):
        with self.client_socket:
            with self.client_socket.makefile('r') as client_request:
                for line in client_request:
                    print(f"client -> master: job: \"{line}\" received")                  # extract job info from client
                    this_job = line.strip().split(":")                  # this job ex ["A", "12", "2"}
                    self.servant_jobs.add(this_job[1], this_job[2])       # A is job type 12 is job_id 2 is client_id

                    #determine which servant should get this job
                    if this_job[0] == "A" and self.wait_list_a.get_wait_time() == 0:            #servant A is available job is type A
                        self.wait_list_a.add_to_wait_list(f"{this_job[0]}:{this_job[1]}:A")
                    elif this_job[0] == "B" and self.wait_list_b.get_wait_time() == 0:          #servant B is available job is type B
                        self.wait_list_b.add_to_wait_list(f"{this_job[0]}:{this_job[1]}:B")
                    else:                                                                       #calculate wait times and determine which servant would be more efficient
                        if this_job[0] == "A":
                            wait_time_a = self.wait_list_a.get_wait_time()
                            wait_time_a += 2
                            wait_time_b = self.wait_list_b.get_wait_time()
                            wait_time_b += 10
                        elif this_job[0] == "B":
                            wait_time_a = self.wait_list_a.get_wait_time()
                            wait_time_a += 10
                            wait_time_b = self.wait_list_b.get_wait_time()
                            wait_time_b += 2
                        if wait_time_a < wait_time_b:
                            self.wait_list_a.add_to_wait_list(f"{this_job[0]}:{this_job[1]}:A")
                        elif wait_time_a >= wait_time_b:
                            self.wait_list_b.add_to_wait_list(f"{this_job[0]}:{this_job[1]}:B")

                    while this_job[1] not in self.client_jobs:
                        time.sleep(.1)
                    response = f"{str(this_job[1])}:{str(this_job[2])}"
                    print(f"master -> client: job: \"{response}\" sent")
                    self.client_socket.sendall((response + "\n").encode())
                    self.servant_jobs.remove(this_job[1])
                    self.client_jobs.remove(this_job[1])






