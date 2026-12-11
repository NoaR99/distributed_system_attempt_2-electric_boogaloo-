import socket
import sys
import threading
import random
import time

jobs = []
str_to_be_sent = []
completed = []
locksmith = threading.Lock()

class Job():
    def __init__(self, c_id, j_id, p_state):
        self.c_id = c_id
        self.j_id = j_id
        self.p_state = p_state

def create_jobs(c_num):
    for i in range(10,20):
        a = Job(c_num,i, random.choice("AB"))
        print(f"{a.c_id} Job: {a.j_id}{a.p_state} has been created")
        jobs.append(a)


def decide_sending(num_jobs):
    
    to_be_sent = jobs[0:num_jobs]
    del jobs[0:num_jobs]
    # print(to_be_sent)
    
    for i in to_be_sent:
        # print(i.j_id, i.p_state)
        str_to_be_sent.append(i.p_state+ ":"+(str(i.j_id))+':'+i.c_id ) #need to figure out formatting

    
def send_jobs(sock):
        for user_input in str_to_be_sent:
            user_input = user_input.rstrip("\n")
            sock.sendall((user_input + "\n").encode()) 
def shaliach_tzibbur(client_socket):
    
        while True:
            with locksmith:
                 if not jobs:
                      break
                 num_jobs = random.randint(1,15)
                
                 decide_sending(num_jobs)
            send_jobs(client_socket)
            with locksmith:
                print(f"sending {str_to_be_sent}")
                str_to_be_sent.clear()
                if not jobs:
                     break
                    
            time.sleep(random.randint(2,10))
        # client_socket.sendall(("DONE\n").encode())

def receive_jobs(response, sending = False):
  
        while sending:
            server_response = response.readline().rstrip("\n")

            if server_response == "DONE" or server_response == "":
                sending = False
            else:
                with locksmith:    
                    completed.append(server_response)
                    print(f"job{server_response}is complete")
  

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
