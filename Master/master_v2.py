"""
Things I Need:
- waiting list for servant a
- waiting list for servant b
- a port for the client
- a port for the servant
"""

#open socket to receive messages from clients
#open sockets to servants
#determine which servant should receive job
#send job info to correct servent
#receive completed job from server
#send completed job back to correct client

import sys
import socket
import threading

from Master.servant_socket import ServantSocket
from waiting_lists import WaitList
from client_thread_v2 import *
from client_socket import *

def main():
    wait_list_a = WaitList("A")
    wait_list_b = WaitList("B")

    if len(sys.argv) != 4:
        print("Usage: python echo_server.py <port number>", file=sys.stderr)
        sys.exit(1)

    client_port_number = sys.argv[1]
    host_name = sys.argv[2]
    servant_port_number = sys.argv[3]

    c_socket = ClientSocket(client_port_number, wait_list_a, wait_list_b)
    c_socket.start()
    s_socket = ServantSocket(servant_port_number, host_name)
    s_socket.start()




