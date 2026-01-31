"""
Redis cache utilities
"""
import redis
import json
from typing import Optional, Any, Dict
from ..core.config import get_settings

settings = get_settings()


class CacheClient:
    def __init__(self):
        self.client = redis.from_url(
            settings.REDIS_URL,
            decode_responses=True,
            encoding="utf-8"
        )
    
    def get(self, key: str) -> Optional[Any]:
        value = self.client.get(key)
        if value is None:
            return None
        
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value
    
    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        if isinstance(value, (dict, list)):
            value = json.dumps(value)
        
        if ttl:
            return self.client.setex(key, ttl, value)
        else:
            return self.client.set(key, value)
    
    def delete(self, key: str) -> bool:
        return bool(self.client.delete(key))
    
    def exists(self, key: str) -> bool:
        return bool(self.client.exists(key))
    
    def incr(self, key: str) -> int:
        return self.client.incr(key)
    
    def expire(self, key: str, ttl: int) -> bool:
        return bool(self.client.expire(key, ttl))
    
    def get_many(self, keys: list[str]) -> Dict[str, Optional[Any]]:
        values = self.client.mget(keys)
        return {key: self._parse_value(value) for key, value in zip(keys, values)}
    
    def set_many(self, mapping: Dict[str, Any], ttl: Optional[int] = None) -> bool:
        pipe = self.client.pipeline()
        
        for key, value in mapping.items():
            if isinstance(value, (dict, list)):
                value = json.dumps(value)
            
            if ttl:
                pipe.setex(key, ttl, value)
            else:
                pipe.set(key, value)
        
        pipe.execute()
        return True
    
    def _parse_value(self, value: Optional[str]) -> Optional[Any]:
        if value is None:
            return None
        
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value
    
    def close(self):
        self.client.close()


cache_client = CacheClient()
