"""
I'm keeping this file because there are pieces of code that I want to keep but updates should not be put here
"""


import threading
import socket
import sys

# ASSUMING client sends ex: "A: 12: 1" where A is the job type 12 is the job id and 2 is the client id
# Sending to slave "A: 12: B" job of type A job id 12 being processed by slave B
# Make each incoming client a new thread


class ClientThread(threading.Thread):
    def __init__(self, client_name, port_number):
        super().__init__()

        self.client_name = client_name
        self.port_number = port_number
        self.client_lock = threading.Lock()
        self.a_waiting_list = []   #jobs waiting to be sent to servant a [["id", "type"]]
        self.b_waiting_list = []    #jobs waiting to be sent to servant b [["id", "type"]]
        self.outgoing_jobs = {}     #jobs waiting to be sent back out to the client {id: client_id}
        self.a_wait_time = 0        #used to calculate how long a job will take
        self.b_wait_time = 0

    def open_client_socket(self, port_number):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
                server_socket.bind(('', port_number))
                server_socket.listen()
                client_socket, client_address = server_socket.accept()
                with client_socket:
                    with client_socket.makefile('r') as client_request:
                        with self.client_lock:
                            for line in client_request:
                                print(f"job: \"{line}\" received")
                                # extract job info from client
                                this_job = line.strip().split(":")
                                #this_job ex: ["A", "12", "2"]
                                self.outgoing_jobs[this_job[1]] = this_job[2]

                                #determine which servant should get this_job prioritizing job completion time
                                # if type == a and a waiting list is empty
                                if this_job[0] == "A" and len(self.a_waiting_list) == 0:
                                    #TODO send the job straight to servant a
                                #check how long the waiting list for a is:
                                elif this_job[0] == "B" and len(self.b_waiting_list) == 0:
                                    #TODO send this job straight to servant b
                                else:
                                    for job in self.a_waiting_list:
                                        if self.a_waiting_list[job[1]] == "A":
                                            self.a_wait_time += 2
                                        else:
                                            self.a_wait_time += 10
                                    for job in self.b_waiting_list:
                                        if self.b_waiting_list[job[1]] == "B":
                                            self.b_wait_time += 2
                                        else:
                                            self.b_wait_time += 10
                                    if this_job[0] == "A":
                                        self.a_wait_time += 2
                                        self.b_wait_time += 10
                                    else:
                                        self.a_wait_time += 10
                                        self.b_wait_time += 2

                                if self.a_wait_time < self.b_wait_time:
                                    self.a_waiting_list.append([this_job[0], this_job[1]])
                                elif self.a_wait_time >= self.b_wait_time:
                                    self.b_waiting_list.append([this_job[0], this_job[1]])









        except OSError as e:
            print(f"Exception caught when trying to listen on port {port_number} "
                  f"or listening for a connection")
            print(e)