import threading
"""
a thread class that handles slave assignment and returning the finished job back to the client
    -> next file: servant_socket.py
"""


class ClientThread(threading.Thread):
    def __init__(self, client_socket, client_address, wait_list_a, wait_list_b, client_jobs):
        super().__init__()
        self.client_socket = client_socket
        self.client_address = client_address
        self.client_jobs = client_jobs
        self.wait_list_a = wait_list_a
        self.wait_list_b = wait_list_b

    def run(self):
        with self.client_socket:
            with self.client_socket.makefile('r') as client_request:
                for line in client_request:
                    print(f"received job {line} from Client")       # extract job info from client
                    this_job = line.strip().split(":")                  # this_job ex ["A", "12", "2"}
                                                                        # A is job type 12 is job_id 2 is client_id
                    #determine which servant should get this job
                    if this_job[0] == "A" and self.wait_list_a.get_wait_time() == 0:            #servant A is available job is type A
                        self.wait_list_a.add_to_wait_list((this_job[0], this_job[1], "A"))
                        print(f"Assigning job {this_job[1]} to Slave A")
                    elif this_job[0] == "B" and self.wait_list_b.get_wait_time() == 0:          #servant B is available job is type B
                        self.wait_list_b.add_to_wait_list((this_job[0], this_job[1], "B"))
                        print(f"Assigning job {this_job[1]} to Slave B")

                    else:     
                        
                        wait_time_a = self.wait_list_a.get_wait_time()
                        wait_time_b = self.wait_list_b.get_wait_time()
                        #calculate wait times and determine which servant would be more efficient
                        if this_job[0] == "A":
                            wait_time_a += 2
                            wait_time_b += 10
                        elif this_job[0] == "B":
                            wait_time_a += 10
                            wait_time_b += 2
                        if wait_time_a < wait_time_b:
                            self.wait_list_a.add_to_wait_list((this_job[0], this_job[1], "A"))
                            print(f"Assigning job \"{this_job[1]}\" to Slave A")
                        elif wait_time_a >= wait_time_b:
                            self.wait_list_b.add_to_wait_list((this_job[0], this_job[1], "B"))
                            print(f"Assigning job \"{this_job[1]}\" to Slave B")


                    while not self.client_jobs.check(this_job[1]):  #checks the list of completed jobs to see if this job has been added yet
                        continue
                    response = f"{str(this_job[1])}"                #send the job id back to the client to alert it that the job is complete
                    print(f"Returning completed job {response} to Client")
                    self.client_socket.sendall((response + "\n").encode())
                    self.client_jobs.remove(this_job[1])






