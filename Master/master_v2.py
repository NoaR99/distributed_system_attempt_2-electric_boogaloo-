"""
Things I Need:
- waiting list for servant a
- waiting list for servant b
- a port for the client
- a port for the servant
"""
import sys
import socket
import threading
from waiting_lists import WaitList
from client_thread_v2 import *

def main():
    wait_list_a = WaitList("A")
    wait_list_b = WaitList("B")

    if len(sys.argv) != 4:
        print("Usage: python echo_server.py <port number>", file=sys.stderr)
        sys.exit(1)

    client_port_number = sys.argv[1]
    host_name = sys.argv[2]
    servant_port_number = sys.argv[3]

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind(('', client_port_number))
            server_socket.listen()
            while True:
                client_socket, client_address = server_socket.accept()
                client_thread = ClientThread(client_socket, client_address, wait_list_a, wait_list_b)
                client_thread.start()
