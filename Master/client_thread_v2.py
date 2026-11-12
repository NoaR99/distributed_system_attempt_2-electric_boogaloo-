import threading


class ClientThread(threading.Thread):
    def __init__(self, client_socket, client_address, wait_list_a, wait_list_b):
        super().__init__()
        self.client_socket = client_socket
        self.client_address = client_address
        self.outgoing_jobs = {}
        self.wait_list_a = wait_list_a
        self.wait_list_b = wait_list_b

    def run(self):
        with self.client_socket:
            with self.client_socket.makefile('r') as client_request:
                for line in client_request:
                    print(f"job: \"{line}\" received")                  # extract job info from client
                    this_job = line.strip().split(":")                  # this job ex ["A", "12", "2"}
                    self.outgoing_jobs[this_job[1]] = this_job[2]       # A is job type 12 is job_id 2 is client_id

                    #determine which servant should get this job
                    if this_job[0] == "A" and self.wait_list_a.get_wait_time() == 0:            #servant A is available job is type A
                        self.wait_list_a.add_to_wait_list(f"{this_job[0]}:{this_job[1]}:A")
                    elif this_job[0] == "B" and self.wait_list_b.get_wait_time() == 0:          #servant B is available job is type B
                        self.wait_list_b.add_to_wait_list(f"{this_job[0]}:{this_job[1]}:B")



