
import socket
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python echo_server.py <port number>", file=sys.stderr)
        sys.exit(1)

    port_number = int(sys.argv[1])

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind(("", port_number))
            server_socket.listen(1)
            print(f"\n[LISTENING] Server is listening on port {port_number}\n") 

            # waiting for client connection
            client_socket, client_address = server_socket.accept()
            print(f"[CONNECTED] A client has connected from {client_address} \n")

            with client_socket:
                # 1) send first message to the client when they connect
                welcome_message = "Welcome to the master server\n"
                client_socket.sendall(welcome_message.encode())

                with client_socket.makefile("r") as response_reader:
                    for users_request in response_reader:
                
                        # 2) RECEIVING
                        # displays the slaves request
                        users_request = users_request.rstrip("\n")
                        print(f"[SLAVE REQUEST] \"{users_request}\"\n")
                        
                        # 3) SENDING

                        # initial request to send packets
                        if users_request == "Slave connected to master":
                            # job [job_type, job_id]
                            response = "['A', '001', 'A']"
                            print(f"[RESPONDING] {response}\n")
                            client_socket.sendall((f"{response} \n").encode())  
            

    except OSError as e:
        print(f"Exception caught when trying to listen on port {port_number} "
              f"or listening for a connection")
        print(e)


if __name__ == "__main__":
    main()