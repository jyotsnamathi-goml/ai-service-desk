import time
from fastapi import Request

async def response_time_middleware(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = (time.perf_counter() - start_time)*1000
    response.headers["X-Response-Time"] = f"{process_time:.0f}ms"
    return response
