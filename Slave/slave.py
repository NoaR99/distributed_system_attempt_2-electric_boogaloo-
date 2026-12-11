
import time 
import sys
import socket
import ast
import threading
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
   
def main():

    # reading the host and port number from command line args
    if len(sys.argv) != 3:
        print("Usage: python slave_server.py <host name> <port number>", file=sys.stderr)
        sys.exit(1)

    host_name = sys.argv[1]
    port_number = int(sys.argv[2])

    try:
        # create a socket as a server and binds to host/port
        # waits for incoming connection
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind((host_name, port_number))
            server_socket.listen(1)
            print(f"\n[SERVER] Listening on port {host_name}:{port_number}\n") 

            # accept connection from client
            client_socket, client_address = server_socket.accept()
            print(f"[SERVER] Client connected from {client_address} \n")

            #  creating slaveA and slaveB
            socket_lock = threading.Lock()
            slaveA = Slave("A", client_socket, socket_lock)
            slaveB = Slave("B", client_socket, socket_lock)
            slaveA.start()
            slaveB.start()

            # read from incoming socket
            with client_socket, client_socket.makefile("r") as response_reader:
                for line in response_reader:
                    # 1) Read the message from the client
                    # "A:12:B\n"
                    job_response = line.rstrip()
                    if not job_response:
                        continue

                    # 2) print job received
                    # "A:12:B"
                    print(f"[JOB INFO RECEIVED] \"{job_response}\"\n")

                    #  3) parse the job info
                    # example: job type = "A", job_id = "12", process_type = "B"
                    job_info = job_response.split(":")
                    # ["A":"12":"B"]
                    job_type, job_id, process_type = job_info[0], job_info[1], job_info[2]

                    # 3) print the job
                    print(f"[JOB RECEIVED] Job type: {job_type}, Job ID: {job_id}, Processing on: Slave {process_type}\n")

                    # 4) process the job - sends to slaveA or slaveB based on process type 
                    # job_type and process_type may not match --> 
                    # ex: A slave may be type A but sent to slave B
                    if process_type == 'A':
                        slaveA.job_q.put((job_type, job_id))
                        
                    else:
                        slaveB.job_q.put((job_type, job_id))
                # when finished, add None to the Qs to make sure slaves finish work so not prematurely shut down
                slaveA.job_q.put(None)
                slaveB.job_q.put(None)
                slaveA.join()
                slaveB.join()          
            print("[SERVER] Client disconnected. Shutting down.")

    except socket.gaierror:
        print(f"Don't know about host {host_name}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Couldn't get I/O for the connection to {host_name}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()


# print on screen
# sending to master: job id 
# also fix print statement where mixed up job type and id