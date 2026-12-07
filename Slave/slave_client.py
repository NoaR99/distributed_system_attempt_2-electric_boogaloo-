import socket
import time

HOST = "127.0.0.1"  # Must match the server's host
PORT = 8080         # Must match the server's port

def main():
    print(f"[CLIENT] Connecting to server at {HOST}:{PORT}...")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, PORT))
        print("[CLIENT] Connected! Sending jobs...")

        # Format expected by server: "job_type:job_id:process_type\n"
        # Example 1: Job A, ID 101, sent to Slave A (fast, matches type)
        # Example 2: Job B, ID 102, sent to Slave A (slow, mismatch)
        jobs_to_send = [
            "A:101:A\n",
            "B:102:A\n",
            "A:103:B\n",
            "B:104:B\n"
        ]

        for job in jobs_to_send:
            print(f"[CLIENT] Sending: {job.strip()}")
            client_socket.sendall(job.encode())
            time.sleep(0.5) # small delay between sending

        print("[CLIENT] All jobs sent. Waiting for completion responses from server...")

        # Listen for completed job IDs sent back by the server
        client_socket.shutdown(socket.SHUT_WR) # Tell server we are done sending
        
        with client_socket.makefile("r") as reader:
            for line in reader:
                print(f"[CLIENT RECEIVED] Job ID {line.strip()} is finished!")

    print("[CLIENT] Disconnected.")

if __name__ == "__main__":
    main()