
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
        print("Usage: python echo_client.py <host name> <port number>", file=sys.stderr)
        sys.exit(1)

    host_name = sys.argv[1]
    port_number = int(sys.argv[2])

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.connect((host_name, port_number))

            with client_socket.makefile("r") as response_reader:
                # 1) Read the welcome message from the server
                welcome_response = response_reader.readline().rstrip("\n")
                print(f"[SERVER MESSAGE] \"{welcome_response}\"\n")
                
                # 2) inital connection request to master
                request = "Slave connected to master"
                print(f"[RESPONDING] {request}\n")
                client_socket.sendall((f"{request}\n").encode())  

                # 3) read response to request
                server_response = response_reader.readline().rstrip("\n")
                print(f"[MASTER RESPONSE] \"{server_response}\"\n")

                # revert the string back to a list
                job_info = ast.literal_eval(server_response)
                job_type, job_id, process_type = job_info[0], job_info[1], job_info[2]

                # 4) display on console that job was received
                print(f"[JOB RECEIVED] Job type: {job_type}, Job ID: {job_id}, Sending to: Slave {process_type}\n")

                # process the job
                # job_type and process_type may not match --> 
                # ex: A slave may be type A but sent to slave B
                if process_type == 'A':
                    slaveA.process_job(job_type, job_id)
                    
                else:
                    slaveB.process_job(job_type, job_id)
                                        
                # display on console that job is complete
                print(f"Job {job_id} is complete\n")
                # tell master that job is complete
                client_socket.sendall(f"[JOB COMPLETION] Informing master Job {str(job_id)} complete\n".encode())


# only send job id as a string to the master so it can use that info easily
# this should be a server

    except socket.gaierror:
        print(f"Don't know about host {host_name}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Couldn't get I/O for the connection to {host_name}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()




 