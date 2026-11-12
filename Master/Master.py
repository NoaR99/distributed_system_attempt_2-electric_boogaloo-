"""
I'm keeping this file because there are pieces of code that I want to keep but updates should be made only to master_v2
"""

import sys
from Master.client_thread import ClientThread
from servant_thread import ServantThread

def main():
#open socket to receive messages from clients
    if len(sys.argv) != 4:
        print("Usage: python echo_server.py <port number>", file=sys.stderr)
        sys.exit(1)

    client_port_number = sys.argv[1]
    host_name = sys.argv[2]
    servant_port_number = sys.argv[3]

    client = ClientThread("client_1", client_port_number)

    servant_a = ServantThread("servant_a", host_name, servant_port_number)
    servant_b = ServantThread("servant_b", host_name, servant_port_number)

    client.start()
    servant_a.start()
    servant_b.start()




#open sockets to servants
#determine which servant should receive job
#send job info to correct servent
#receive completed job from server
#send completed job back to correct client

