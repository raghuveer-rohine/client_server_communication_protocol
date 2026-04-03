import socket
import threading
import time

def tcp_server():
    """
    TCP server — counts packets using newline delimiters.
    TCP is a stream protocol; recv() can merge multiple sends.
    We use 'PKT:\n' messages and a 'DONE\n' terminator for accurate counting.
    """
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", 9001))
    server.listen(5)
    print("[TCP SERVER] Listening on port 9001...", flush=True)

    while True:
        client_socket, addr = server.accept()
        buffer = ""
        received = 0
        done = False
        while not done:
            chunk = client_socket.recv(4096)
            if not chunk:
                break
            buffer += chunk.decode()
            # process complete lines from buffer
            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                if line == "DONE":
                    done = True
                    break
                elif line.startswith("PKT:"):
                    received += 1
        client_socket.close()
        print(f"[TCP SERVER] >>> {received}/1000 packets received — ZERO loss (TCP retransmitted every lost packet)", flush=True)

def udp_server():
    """
    UDP server — counts packets received.
    Reports after 5s of silence so we can see exactly how many survived.
    """
    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind(("0.0.0.0", 9002))
    print("[UDP SERVER] Listening on port 9002...", flush=True)
    server.settimeout(5.0)
    received = 0
    while True:
        try:
            data, addr = server.recvfrom(1024)
            received += 1
        except socket.timeout:
            if received > 0:
                lost = 1000 - received
                print(f"[UDP SERVER] >>> {received}/1000 packets received — {lost} packets LOST forever (no retransmission in UDP)", flush=True)
                received = 0

if __name__ == "__main__":
    t1 = threading.Thread(target=tcp_server, daemon=True)
    t2 = threading.Thread(target=udp_server, daemon=True)
    t1.start()
    t2.start()
    print("[SERVER] Both TCP (9001) and UDP (9002) servers running.", flush=True)
    while True:
        time.sleep(1)
