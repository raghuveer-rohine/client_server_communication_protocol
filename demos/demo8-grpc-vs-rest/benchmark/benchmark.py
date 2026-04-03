"""
Benchmark: gRPC vs REST — Same data, same server, head-to-head speed test.

Fires N requests to both servers and compares total time.
"""
import time
import sys
import json
import http.client
import grpc
import user_pb2
import user_pb2_grpc

REQUESTS = 5000
REST_HOST = sys.argv[1] if len(sys.argv) > 1 else "rest-server"
GRPC_HOST = sys.argv[2] if len(sys.argv) > 2 else "grpc-server"


def benchmark_rest():
    """Fire N requests to REST API over a single keep-alive connection."""
    conn = http.client.HTTPConnection(REST_HOST, 5000)
    start = time.time()
    for _ in range(REQUESTS):
        conn.request("GET", "/api/users/1")
        resp = conn.getresponse()
        data = resp.read()
        # Parse JSON
        json.loads(data)
    conn.close()
    return time.time() - start


def benchmark_grpc():
    """Fire N requests to gRPC server over a single HTTP/2 channel."""
    channel = grpc.insecure_channel(f"{GRPC_HOST}:50051")
    stub = user_pb2_grpc.UserServiceStub(channel)
    start = time.time()
    for _ in range(REQUESTS):
        response = stub.GetUser(user_pb2.UserRequest(id=1))
        # Access fields (already deserialized — no JSON parsing needed)
        _ = response.name
    channel.close()
    return time.time() - start


if __name__ == "__main__":
    print("=" * 60)
    print(f"  DEMO 8: gRPC vs REST — {REQUESTS} requests each")
    print("=" * 60)

    print(f"\n[REST]  Sending {REQUESTS} requests (JSON over HTTP/1.1)...")
    rest_time = benchmark_rest()
    print(f"  REST:  {rest_time:.3f} seconds  ({REQUESTS/rest_time:.0f} req/sec)")

    print(f"\n[gRPC]  Sending {REQUESTS} requests (Protobuf over HTTP/2)...")
    grpc_time = benchmark_grpc()
    print(f"  gRPC:  {grpc_time:.3f} seconds  ({REQUESTS/grpc_time:.0f} req/sec)")

    speedup = rest_time / grpc_time if grpc_time > 0 else 0

    print(f"\n{'=' * 60}")
    print(f"  RESULT: gRPC is {speedup:.1f}x faster than REST")
    print(f"")
    print(f"  WHY?")
    print(f"    1. Protobuf binary is smaller than JSON text")
    print(f"    2. No JSON parse/stringify overhead")
    print(f"    3. HTTP/2 multiplexing vs HTTP/1.1 sequential")
    print(f"    4. Connection reuse is built-in to gRPC channels")
    print(f"{'=' * 60}")
