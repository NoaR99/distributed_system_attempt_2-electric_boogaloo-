import sys
import socket
import threading

from Master.servant_socket import ServantSocket
from waiting_lists import WaitList
from client_thread_v2 import *
from client_socket import *
from job_lists import *

"""
initialize shared resources, sockets, and arguments
"""

def main():
    wait_list_a = WaitList("A")
    wait_list_b = WaitList("B")
    servant_jobs = JobDict()
    client_jobs = JobList()


    if len(sys.argv) != 4:
        print("Usage: python echo_server.py <port number>", file=sys.stderr)
        sys.exit(1)

    client_port_number = int(sys.argv[1])
    host_name = sys.argv[2]
    servant_port_number = int(sys.argv[3])

    c_socket = ClientSocket(client_port_number, wait_list_a, wait_list_b, servant_jobs, client_jobs)
    c_socket.start()
    s_socket = ServantSocket(servant_port_number, host_name, wait_list_a, wait_list_b, servant_jobs, client_jobs)
    s_socket.start()




