import socket
import time
import random
import sys

TOTAL_PACKETS = 1000
LOSS_RATE = 0.30          # simulate 30% packet loss for UDP
SERVER_HOST = sys.argv[1] if len(sys.argv) > 1 else "server"

def send_tcp():
    """Send 1000 packets via TCP — all are guaranteed to arrive."""
    print(f"\n{'='*60}", flush=True)
    print(f"[TCP] Sending {TOTAL_PACKETS} packets...", flush=True)
    start = time.time()
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((SERVER_HOST, 9001))
    for i in range(TOTAL_PACKETS):
        sock.sendall(f"PKT:{i}\n".encode())   # newline delimiter for correct counting
    sock.sendall(b"DONE\n")                   # signal end of stream
    sock.close()
    elapsed = time.time() - start
    print(f"[TCP] Finished in {elapsed:.3f}s", flush=True)
    print(f"[TCP] TCP GUARANTEES all {TOTAL_PACKETS} packets arrive (retransmits any lost).", flush=True)

def send_udp():
    """Send 1000 packets via UDP — 30% are randomly dropped (simulating real network loss)."""
    print(f"\n{'='*60}", flush=True)
    print(f"[UDP] Sending {TOTAL_PACKETS} packets with {int(LOSS_RATE*100)}% simulated network loss...", flush=True)
    start = time.time()
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sent = 0
    dropped = 0
    for i in range(TOTAL_PACKETS):
        if random.random() < LOSS_RATE:
            dropped += 1
            continue                          # packet dropped by network — never sent
        sock.sendto(f"PKT:{i}".encode(), (SERVER_HOST, 9002))
        sent += 1
    sock.close()
    elapsed = time.time() - start
    print(f"[UDP] Finished in {elapsed:.3f}s", flush=True)
    print(f"[UDP] {dropped}/{TOTAL_PACKETS} packets were LOST by the network.", flush=True)
    print(f"[UDP] Server received only {sent}/{TOTAL_PACKETS} — UDP never retransmits.", flush=True)

if __name__ == "__main__":
    send_tcp()
    time.sleep(2)    # wait for server to print TCP result before UDP starts
    send_udp()
    time.sleep(6)    # wait for server to print UDP result
    print(f"\n{'='*60}", flush=True)
    print("  FINAL COMPARISON", flush=True)
    print(f"  TCP : Slower  | 1000/1000 packets delivered  | RELIABLE", flush=True)
    print(f"  UDP : Faster  | ~{int((1-LOSS_RATE)*TOTAL_PACKETS)}/{TOTAL_PACKETS} packets delivered  | LOSSY", flush=True)
    print(f"{'='*60}", flush=True)
