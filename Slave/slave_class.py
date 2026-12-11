
import threading
import time
import socket
import queue
# slave class
# creates worker with specialty "A" or "B"
# process_job() checks if the job matches the slaves specialty
class Slave(threading.Thread):
    def __init__(self, slave_type:str, client_socket:socket.socket, socket_lock:threading.Lock):
        super().__init__()
        # shared socket to write to when jobs are complete:
        self.client_socket = client_socket
        self.socket_lock = socket_lock

        # slave can be type A or type B
        self.slave_type = slave_type
        # job queue
        # main will put jobs in each slaves queue
        self.job_q = queue.Queue()

    # execution is faster when job and slave type match
    def process_job(self, job_type, job_id):
        # when the q is empty, .get blocks and doesnt throw an error 
        # it wakes up the next time something is .put() by main
        
        if self.slave_type == job_type:
            time.sleep(2)
        else:
            time.sleep(10)
        with self.socket_lock:
                    print(f"Job {job_id} is complete\n")
                    print(f"Sending to master: {job_id}\n")
                    self.client_socket.sendall(f"{str(job_id)}\n".encode())
    def run(self):
        while True:
            item = self.job_q.get()
            if item is None:
                break
            job_type, job_id = item
            self.process_job(job_type, job_id)
   