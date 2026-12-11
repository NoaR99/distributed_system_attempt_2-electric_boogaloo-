import sys

from servant_socket import ServantSocket
from waiting_lists import WaitList
from client_socket import ClientSocket
from job_lists import JobList

"""
initialize shared resources, sockets, and arguments
"""


def main():
    wait_list_a = WaitList("A")
    wait_list_b = WaitList("B")
    client_jobs = JobList()  # list of completed jobs that can be sent back to the client
    in_progress_jobs = JobList() # list of jobs currently in progress (only has max 2 items at a time


    if len(sys.argv) != 4:
        print("Usage: python echo_server.py <port number>", file=sys.stderr)
        sys.exit(1)

    client_port_number = int(sys.argv[1])
    host_name = sys.argv[2]
    servant_port_number = int(sys.argv[3])

    c_socket1 = ClientSocket(client_port_number, wait_list_a, wait_list_b, client_jobs)
    c_socket1.start()
    c_socket2 = ClientSocket(client_port_number, wait_list_b, wait_list_b, client_jobs)
    c_socket2.start()
    s_socket = ServantSocket(servant_port_number, host_name, wait_list_a, wait_list_b, client_jobs, in_progress_jobs)
    s_socket.start()

    c_socket1.join()
    c_socket2.join()
    s_socket.join()




if __name__ == "__main__":
    main()




