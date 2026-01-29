import asyncio
import websockets
import json

clients = set()

async def handler(ws):
    clients.add(ws)
    print("Client connected")

    try:
        async for msg in ws:
            for client in clients:
                if client != ws:
                    await client.send(msg)
    finally:
        clients.remove(ws)
        print("Client disconnected")

async def main():
    async with websockets.serve(handler, "0.0.0.0", 10000):
        print("Cloud relay running on port 10000")
        await asyncio.Future()

asyncio.run(main())
