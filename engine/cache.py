#engine/cache.py
from typing import Any, Dict

class QueryCache:
    def __init__(self):
        self._cache: Dict[str, Any] = {}

    def get(self, key: str):
        return self._cache.get(key)

    def set(self, key: str, value: Any) -> None:
        self._cache[key] = value

    def exists(self, key: str) -> bool:
        return key in self._cache