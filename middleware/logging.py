import time
from fastapi import Request

async def log_request_time(request: Request, next_call):
    start_time = time.time()
    response = await next_call(request)
    process_time = time.time() - start_time
    print(f"Request: {request.url} completed in {process_time}")
    response.headers["X-Process-Time"] = str(process_time)
    return response
    