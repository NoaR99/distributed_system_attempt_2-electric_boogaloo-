import sys

from servant_socket import ServantSocket
from waiting_lists import WaitList
from client_socket import ClientSocket
from job_lists import JobList

"""
initialize shared resources, and sockets 
    -> next file: client_socket.py
"""


def main():
    wait_list_a = WaitList("A")
    wait_list_b = WaitList("B")
    client_jobs = JobList()  # list of completed jobs that can be sent back to the client
    in_progress_jobs = JobList() # list of jobs currently in progress (only has max 2 items at a time


    if len(sys.argv) != 7:
        print("Usage: python echo_server.py <port number>", file=sys.stderr)
        sys.exit(1)

    client_port_number1 = int(sys.argv[1])
    client_port_number2 = int(sys.argv[2])
    host_name_a = sys.argv[3]
    host_name_b = sys.argv[4]
    servant_port_number_a = int(sys.argv[5])
    servant_port_number_b = int(sys.argv[6])


    c_socket1 = ClientSocket(client_port_number1, wait_list_a, wait_list_b, client_jobs)
    c_socket1.start()
    c_socket2 = ClientSocket(client_port_number2, wait_list_b, wait_list_b, client_jobs)
    c_socket2.start()
    s_socket_a = ServantSocket(servant_port_number_a, host_name_a, wait_list_a, client_jobs, in_progress_jobs)
    s_socket_a.start()
    s_socket_b = ServantSocket(servant_port_number_b, host_name_b, wait_list_b, client_jobs, in_progress_jobs)
    s_socket_b.start()


    c_socket1.join()
    c_socket2.join()
    s_socket_a.join()
    s_socket_b.join()




if __name__ == "__main__":
    main()




