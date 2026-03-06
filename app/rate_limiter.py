import time
from fastapi import Request, HTTPException
from .cache import redis_client

RATE_LIMIT = 10
WINDOW = 60

async def rate_limit(request: Request):

    ip = request.client.host
    key = f"rate_limit:{ip}"

    now = time.time()

    pipe = redis_client.pipeline()

    # remove old timestamps
    pipe.zremrangebyscore(key, 0, now - WINDOW)

    # count remaining requests
    pipe.zcard(key)

    # add current request
    pipe.zadd(key, {now: now})

    # set expiry
    pipe.expire(key, WINDOW)

    results = pipe.execute()

    request_count = results[1]

    if request_count >= RATE_LIMIT:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")