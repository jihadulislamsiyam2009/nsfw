import redis
import json
import functools
import os
from typing import Any

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
r = redis.from_url(REDIS_URL)

def cache_response(expire: int = 60):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            # Create a cache key based on function name and arguments
            key = f"cache:{func.__name__}:{str(args)}:{str(kwargs)}"
            
            cached_val = r.get(key)
            if cached_val:
                return json.loads(cached_val)
            
            result = await func(*args, **kwargs)
            r.setex(key, expire, json.dumps(result))
            return result
        return wrapper
    return decorator
