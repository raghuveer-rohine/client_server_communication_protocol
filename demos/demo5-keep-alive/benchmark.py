"""
Demo 5: Keep-Alive vs No Keep-Alive — Performance Comparison

This script fires 100 HTTP requests to the same server endpoint.
- Round 1: Connection: close (new TCP connection every time)
- Round 2: Connection: keep-alive (reuse the same TCP connection)

The time difference is dramatic and proves why Keep-Alive matters.
"""
import time
import sys
import http.client

SERVER = sys.argv[1] if len(sys.argv) > 1 else "server"
PORT = 5000
REQUESTS = 100


def test_no_keepalive():
    """Each request opens a NEW TCP connection and closes it."""
    start = time.time()
    for i in range(REQUESTS):
        conn = http.client.HTTPConnection(SERVER, PORT)
        conn.request("GET", "/api/data", headers={"Connection": "close"})
        resp = conn.getresponse()
        resp.read()
        conn.close()  # Force close — new handshake next time
    elapsed = time.time() - start
    return elapsed


def test_keepalive():
    """All requests reuse the SAME persistent TCP connection."""
    start = time.time()
    conn = http.client.HTTPConnection(SERVER, PORT)
    for i in range(REQUESTS):
        conn.request("GET", "/api/data", headers={"Connection": "keep-alive"})
        resp = conn.getresponse()
        resp.read()
    conn.close()
    elapsed = time.time() - start
    return elapsed


if __name__ == "__main__":
    print("=" * 60)
    print(f"  DEMO 5: Keep-Alive vs No Keep-Alive ({REQUESTS} requests)")
    print("=" * 60)

    print(f"\n[Round 1] Connection: close — new TCP connection per request...")
    t1 = test_no_keepalive()
    print(f"  Result: {REQUESTS} requests in {t1:.3f} seconds")

    print(f"\n[Round 2] Connection: keep-alive — reusing single connection...")
    t2 = test_keepalive()
    print(f"  Result: {REQUESTS} requests in {t2:.3f} seconds")

    speedup = t1 / t2 if t2 > 0 else 0
    print(f"\n{'=' * 60}")
    print(f"  Keep-Alive is {speedup:.1f}x FASTER")
    print(f"  Time saved: {t1 - t2:.3f} seconds over {REQUESTS} requests")
    print(f"  That's the TCP handshake tax you pay without Keep-Alive!")
    print(f"{'=' * 60}")
