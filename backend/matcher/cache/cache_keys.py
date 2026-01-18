import hashlib
import json


def generate_match_cache_key(payload: dict, page: int, page_size: int) -> str:
    """
    Generate unique cache key for a match request
    """

    raw_key = {
        "payload": payload,
        "page": page,
        "page_size": page_size,
    }

    key_string = json.dumps(raw_key, sort_keys=True)
    return "match_" + hashlib.md5(key_string.encode()).hexdigest()
