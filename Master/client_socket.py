import socket
import threading
from client_thread import ClientThread

"""
a thread class that opens a socket to run concurrently with the rest of the program
    -> next file: client_thread.py
"""

class ClientSocket(threading.Thread):
    def __init__(self, port, wait_list_a, wait_list_b, client_jobs):
        super().__init__()
        self.port = port
        self.wait_list_a = wait_list_a
        self.wait_list_b = wait_list_b
        self.client_jobs = client_jobs

    def run(self):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
                server_socket.bind(('', self.port))
                server_socket.listen()
                print(f"\n[MASTER] Listening on port: {self.port}\n")


                while True:
                    client_socket, client_address = server_socket.accept()
                    # every new connection creates its own thread so when the same client sends new jobs before the previous ones were completed they can be assigned to a slave without waiting
                    print(f"[MASTER] Client connected from {client_address} \n")
                    client_thread = ClientThread(client_socket, client_address, self.wait_list_a, self.wait_list_b, self.client_jobs)
                    client_thread.start()
                    client_thread.join()

        except OSError as e:
            print(f"Exception caught when trying to listen on port {self.port} "
                  f"or listening for a connection")
            print(e)