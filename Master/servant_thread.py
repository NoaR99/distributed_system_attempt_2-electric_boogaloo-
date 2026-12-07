import threading
import sys
import time

"""
thread that handles each individual servant communications
"""

class ServantThread (threading.Thread):
    def __init__(self, servent_socket, wait_list, servant_jobs, client_jobs):
        super().__init__()
        self.servent_socket = servent_socket
        self.wait_list = wait_list
        self.servant_jobs = servant_jobs
        self.client_jobs = client_jobs

        def run(self):
            with self.servant_socket.makefile("r") as servant_response:
                for line in sys.stdin:
                    while True:
                        if self.wait_list.waiting_list[0] is not None:
                            self.servent_socket.sendall((str(self.wait_list.waiting_list[0]) + "\n").encode())
                            print(f"master -> servant: job \"{self.wait_list.waiting_list[0]}\" sent")
                            self.wait_list.remove_from_wait_list()

                        else:
                            time.sleep(.1)

                        response = servant_response.readline().rstrip("\n")
                        print(f"servant -> master: job \"{response}\" received")
                        self.client_jobs.add(response)






