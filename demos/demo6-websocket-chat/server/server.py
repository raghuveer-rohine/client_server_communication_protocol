"""
WebSocket Chat Server — Full-Duplex Demo.

When a message comes in from any client, it broadcasts to ALL connected clients instantly.
No polling. No request-response. Pure push.
"""
import asyncio
import websockets
import json
from datetime import datetime

connected_clients = set()

async def handler(websocket):
    connected_clients.add(websocket)
    addr = websocket.remote_address
    print(f"[WS SERVER] Client connected: {addr} | Total clients: {len(connected_clients)}", flush=True)

    # Notify everyone a new user joined
    join_msg = json.dumps({
        "type": "system",
        "message": f"A new user joined! ({len(connected_clients)} online)",
        "time": datetime.now().strftime("%H:%M:%S")
    })
    await broadcast(join_msg)

    try:
        async for message in websocket:
            data = json.loads(message)
            print(f"[WS SERVER] {data.get('user', 'anon')}: {data.get('message', '')}", flush=True)

            # Broadcast to ALL connected clients (including sender)
            broadcast_msg = json.dumps({
                "type": "chat",
                "user": data.get("user", "Anonymous"),
                "message": data.get("message", ""),
                "time": datetime.now().strftime("%H:%M:%S")
            })
            await broadcast(broadcast_msg)
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        connected_clients.discard(websocket)
        print(f"[WS SERVER] Client disconnected: {addr} | Total clients: {len(connected_clients)}", flush=True)
        leave_msg = json.dumps({
            "type": "system",
            "message": f"A user left. ({len(connected_clients)} online)",
            "time": datetime.now().strftime("%H:%M:%S")
        })
        await broadcast(leave_msg)

async def broadcast(message):
    if connected_clients:
        await asyncio.gather(*[client.send(message) for client in connected_clients])

async def main():
    print("[WS SERVER] WebSocket server running on ws://0.0.0.0:8765", flush=True)
    async with websockets.serve(handler, "0.0.0.0", 8765):
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    asyncio.run(main())
