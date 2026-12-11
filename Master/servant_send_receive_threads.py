import threading

"""
two thread classes one that sends jobs and one that receives them
    -> next files: job_list.py and waiting_lists.py
"""

class SendThread (threading.Thread):
    def __init__(self, wait_list, client_jobs, servant_socket, in_progress_jobs):
        super().__init__()
        self.wait_list = wait_list
        #generic waitlist because each servant socket is passed in its own waitlist info based on which servant its talking to
        self.client_jobs = client_jobs
        self.servant_socket = servant_socket
        self.in_progress_jobs = in_progress_jobs

    def run(self):
        while True:
            if len(self.wait_list) > 0:
                first = self.wait_list.get_first()
                if not self.in_progress_jobs.check(first):
                    # jobs can't be removed from the waitlist until they are completed so the calculation for wait times stays accurate
                    # in_progress_jobs hold just the jobs (2 max) that are currently being worked on
                    if first is not None:
                        self.servant_socket.sendall((f"{first[0]}:{first[1]}:{first[2]}" + "\n").encode())
                        print(f"Sending job {first[0]}:{first[1]}:{first[2]} to Slave")
                        self.in_progress_jobs.add(first)
            else:
                continue

class RecvThread (threading.Thread):
    def __init__(self, client_jobs, response_reader, in_progress_jobs, wait_list):
        super().__init__()
        self.client_jobs = client_jobs
        self.rr = response_reader
        self.in_progress_jobs = in_progress_jobs
        self.wait_list = wait_list

    def run(self):
        while True:
            if self.rr is not None:
                response = self.rr.readline().rstrip("\n")
                self.client_jobs.add(response)
                if response == self.wait_list.get_first_id():
                    self.in_progress_jobs.remove(self.wait_list.get_first())
                    self.wait_list.remove_from_wait_list()
                print(f"Received completed job \"{response}\" from Slave")
            else:
                continue






