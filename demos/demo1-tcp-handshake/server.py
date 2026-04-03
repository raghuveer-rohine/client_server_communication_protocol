import socket
import time

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", 9000))
    server.listen(5)
    print("[TCP SERVER] Listening on port 9000... Waiting for handshake.", flush=True)

    while True:
        client_socket, addr = server.accept()
        print(f"[TCP SERVER] 3-Way Handshake COMPLETE with {addr}", flush=True)
        client_socket.sendall(b"Hello from TCP server! Handshake was successful.\n")
        time.sleep(1)
        client_socket.close()
        print(f"[TCP SERVER] Connection with {addr} CLOSED (4-way teardown sent).", flush=True)

if __name__ == "__main__":
    main()
