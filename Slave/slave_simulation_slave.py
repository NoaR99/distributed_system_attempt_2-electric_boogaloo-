
import time 
import sys
import socket
import ast

# slave class
class Slave:
    def __init__(self, slave_type:str):
        # slave can be type A or type B
        self.slave_type = slave_type

    # execution is faster when job and slave type match
    def process_job(self, job_type:str, job_id:str):
        if self.slave_type == job_type:
            time.sleep(2)
        else:
            time.sleep(10)

   
def main():
    # creating slaveA and slaveB
    slaveA = Slave("A")
    slaveB = Slave("B")

    if len(sys.argv) != 3:
        print("Usage: python slave_server.py <host name> <port number>", file=sys.stderr)
        sys.exit(1)

    host_name = sys.argv[1]
    port_number = int(sys.argv[1])

    try:
        # create a socket as a server
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind((host_name, port_number))
            server_socket.listen(1)
            print(f"\n[SERVER] Listening on port {host_name}:{port_number}\n") 

            # accept connection from client
            client_socket, client_address = server_socket.accept()
            print(f"[SERVER] Client connected from {client_address} \n")
            
            with client_socket.makefile("r") as response_reader:

                # 1) Read the message from the client
                client_message = response_reader.readline().rstrip("\n")
                print(f"[CLIENT MESSAGE] \"{client_message}\"\n")
                
                # 2) read the job info sent by client
                job_response = response_reader.readline().rstrip("\n")
                print(f"[JOB INFO RECEIVED] \"{job_response}\"\n")

                # revert the string back to a list
                job_info = ast.literal_eval(job_response)
                job_type, job_id, process_type = job_info[0], job_info[1], job_info[2]

                # 3) display on console that job was received
                print(f"[JOB RECEIVED] Job type: {job_type}, Job ID: {job_id}, Processing on: Slave {process_type}\n")

                # 4) process the job
                # job_type and process_type may not match --> 
                # ex: A slave may be type A but sent to slave B
                if process_type == 'A':
                    slaveA.process_job(job_type, job_id)
                    
                else:
                    slaveB.process_job(job_type, job_id)
                                   
                # 5) display on console that job is complete
                print(f"Job {job_id} is complete\n")
                # tell client that job is complete -- send over just the job id as string
                client_socket.sendall(f"{str(job_id)}\n".encode())

    except socket.gaierror:
        print(f"Don't know about host {host_name}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Couldn't get I/O for the connection to {host_name}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

# TODO: make sure it parses the job info correctly
# TODO: make slave A and slave B each separate threads so that both slaves are working at the same time