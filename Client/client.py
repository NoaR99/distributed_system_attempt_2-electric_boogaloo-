#what i need:
# socket to connect to master
# connections to threads from master
# some kind of user class that going to submit jobs
# two separate client programs?
# how do we want to generate ids?

# defnitely going to need a jobs class with type, id and maybe which client its coming from
# some kind of loop to continuously send jobs
# should these jobs be generated before

# what i have so far:
    # a Job class
    # a function that decides how many to send and and converts into a string for sending
    # a function for reading responses sent back and printing the output

# what i still need:
    #  onnections for sending and receiving
    # figuring out how to implement threads
    # potentially creating user and client classes
    # Add in client type
    # make more than one client 
# MAKE SURE THE ONLY THING THAT IS SENT IS INFO NOT THAT SOMETHING
import socket
import sys
import threading
import random
import time


completed = []

class Job():
    def __init__(self, j_id, p_state):
        self.j_id = j_id
        self.p_state = p_state
jobs = []
str_to_be_sent = []
completed_jobs = []
def create_jobs():
    for i in range(60):
        a = Job(i, random.choice("AB"))
        jobs.append(a)


def decide_sending(num_jobs):
    to_be_sent = jobs[1:num_jobs]
    del jobs[1:num_jobs]
    print(to_be_sent)
    
    for i in to_be_sent:
        print(i.j_id, i.p_state)
        str_to_be_sent.append(i.p_state+ ":"+(str(i.j_id)))

    print(str_to_be_sent)
    print(f"time{i}")
    str_to_be_sent.clear()    
    
# convert to string
def read_response(server_response):
    for i in server_response:
        completed.append(i)
        print(f"job{i}is complete")
def send_jobs(sock):
        for user_input in str_to_be_sent:
            user_input = user_input.rstrip("\n")
            sock.sendall((user_input + "\n").encode()) 
def receive_jobs(response, sending = False):
     while sending:
        server_response = response.readline().rstrip("\n")
        
        
        # server_response = response_reader.readline().rstrip("\n")
        if server_response == "DONE":
            sending = False
        
                                        # Adds the package to the received package list
        else:    
            completed_jobs.append(server_response)
            read_response()
  
t1 = threading.Thread()
t2 = threading.Thread()


# connection to master???
def main():
    if len(sys.argv) != 3:
        print("Usage: python echo_client.py <host name> <port number>", file=sys.stderr)
        sys.exit(1)

    host_name = sys.argv[1]
    port_number = int(sys.argv[2])
    
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.connect((host_name, port_number))

            with client_socket.makefile("r") as response_reader:
                recieve_threads =  threading.Thread(target = receive_jobs, args= (response_reader,True) )
                recieve_threads.start()
                for i in range(100):
                    num_jobs = random.randint(1,15)
                    create_jobs()
                    decide_sending(num_jobs)
                    send_jobs(client_socket)
                    

                
                
                sending = True
                    
                     #Determines if line should be kept open to keep reading from server
                         
                    # print(f"SERVER RESPONDS: \"{server_response}\"")
                    


    except socket.gaierror:
        print(f"Don't know about host {host_name}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Couldn't get I/O for the connection to {host_name}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()



# connect to master
# "user" is going to generate jobs and pass them to client to send- maybe ask for actual user input- "how many jobs do you want to send? or random generator for number of jobs"
# send jobs - use thread and a loop.  use a random number generator to decide how many its going to send at a time and then a random number generator for how long it waits before it sends more messages
# receive completed jobs - use a thread and add them to a list
# print this stuff to the terminal

# actual_user = int(input("how many jobs do you want to send? "))








    


