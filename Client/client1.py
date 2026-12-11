import socket
import sys
import threading
import random
import time

jobs = []
str_to_be_sent = []
completed = []
locksmith = threading.Lock()

# class to create one job
class Job():
    def __init__(self, c_id, j_id, p_state):
        self.c_id = c_id
        self.j_id = j_id
        self.p_state = p_state

# Generates jobs
def create_jobs(c_num):
    for i in range(8):
        a = Job(c_num,i, random.choice("AB"))  #Randomly choses that job type 
        print(f"{a.c_id} Job: {a.j_id}{a.p_state} has been created")
        jobs.append(a) #job is added to job list

# decides which jobs should be sent
def decide_sending(num_jobs):
    
    to_be_sent = jobs[0:num_jobs] #adds a  slice of jobs from the generated jobs list using a randomly generated number for where it should cut off
    del jobs[0:num_jobs] #jobs are removed from the job list so the are not sent twice
    
    for i in to_be_sent:
        str_to_be_sent.append(i.p_state+ ":"+(str(i.j_id))+':'+i.c_id ) #all of the jobs now in to_be_sent are converted into a string to sent ot master


# function that sends the jobs to the master 
def send_jobs(sock):
        for user_input in str_to_be_sent:
            user_input = user_input.rstrip("\n")
            sock.sendall((user_input + "\n").encode())

# creates a lock and simulates different sleeping times before sending the jobs over
def shaliach_tzibbur(client_socket):
    
        while True:
            with locksmith:
                 if not jobs:
                      break
                 num_jobs = random.randint(1,15)
                
                 decide_sending(num_jobs)
            send_jobs(client_socket)
            with locksmith: # the lock
                print(f"sending {str_to_be_sent}")
                str_to_be_sent.clear()
                if not jobs:
                     break
                    
            time.sleep(random.randint(2,10)) #decides whethere it sleeps for 2 or 10 seconds between sending jobs

# function to get jobs back with a lock
def receive_jobs(response, sending = False):
  
        while sending:
            server_response = response.readline().rstrip("\n")

            if server_response == "DONE" or server_response == "":
                sending = False 
            else:
                with locksmith:    #the lock
                    completed.append(server_response)
                    print(f"job{server_response}is complete")
  
#the fun
def main():
    if len(sys.argv) != 4:
        print("Usage: python echo_client.py <host name> <port number> <client number>", file=sys.stderr)
        sys.exit(1)

    host_name = sys.argv[1]
    port_number = int(sys.argv[2])
    client_num =  sys.argv[3]
    
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.connect((host_name, port_number))

            with client_socket.makefile("r") as response_reader:
                recieve_threads =  threading.Thread(target = receive_jobs, args= (response_reader,True) )
                create_jobs(client_num)
                recieve_threads.start()
                sending_thread = threading.Thread(target=shaliach_tzibbur, args = (client_socket,) )
                sending_thread.start()
                recieve_threads.join()
                sending_thread.join()   

    except socket.gaierror:
        print(f"Don't know about host {host_name}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Couldn't get I/O for the connection to {host_name}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
