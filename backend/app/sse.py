import asyncio
import json
from fastapi import Request
from fastapi.responses import StreamingResponse
from typing import List

class EventBroadcaster:
    def __init__(self):
        self.listeners: List[asyncio.Queue] = []

    async def push(self, payload: dict):
        for queue in list(self.listeners):
            try:
                await queue.put(payload)
            except Exception as e:
                print(f"Error pushing to queue: {e}")

    async def stream(self, request: Request):
        async def event_generator(q: asyncio.Queue):
            try:
                while True:
                    if await request.is_disconnected():
                        break

                    try:
                        payload = await asyncio.wait_for(q.get(), timeout=30.0)
                        yield f"data: {json.dumps(payload)}\n\n"
                    except asyncio.TimeoutError:
                        yield f": keepalive\n\n"
                    except asyncio.CancelledError:
                        break
            except Exception as e:
                print(f"Event generator error: {e}")
            finally:
                if q in self.listeners:
                    self.listeners.remove(q)

        queue = asyncio.Queue()
        self.listeners.append(queue)

        return StreamingResponse(
            event_generator(queue),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"
            }
        )
