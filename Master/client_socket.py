import socket
import threading
from client_thread_v2 import ClientThread

class ClientSocket(threading.Thread):
    def __init__(self, port, wait_list_a, wait_list_b, servant_jobs, client_jobs):
        super().__init__()
        self.port = port
        self.wait_list_a = wait_list_a
        self.wait_list_b = wait_list_b
        self.servant_jobs = servant_jobs
        self.client_jobs = client_jobs

    def run(self):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
                server_socket.bind(('', self.port))
                server_socket.listen()

                while True:
                    client_socket, client_address = server_socket.accept()
                    client_thread = ClientThread(client_socket, client_address, self.wait_list_a, self.wait_list_b, self.servant_jobs, self.client_jobs)
                    client_thread.start()

        except OSError as e:
            print(f"Exception caught when trying to listen on port {self.port} "
                  f"or listening for a connection")
            print(e)