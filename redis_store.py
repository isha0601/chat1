# # import os
# # import json

# # USE_REDIS = False  # change to True if you actually have Redis running

# # if USE_REDIS:
# #     import redis
# #     r = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

# # HISTORY_FILE = "history.json"

# # def save_history(session_id, messages):
# #     if USE_REDIS:
# #         r.set(session_id, json.dumps(messages))
# #     else:
# #         with open(HISTORY_FILE, "w") as f:
# #             json.dump({session_id: messages}, f)

# # def load_history(session_id):
# #     if USE_REDIS:
# #         data = r.get(session_id)
# #         return json.loads(data) if data else []
# #     else:
# #         if os.path.exists(HISTORY_FILE):
# #             with open(HISTORY_FILE, "r") as f:
# #                 data = json.load(f)
# #                 return data.get(session_id, [])
# #         return []



# import redis
# import json
# import os

# USE_REDIS = True  # ✅ set to True to use Redis

# REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
# REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

# if USE_REDIS:
#     r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

# def save_history(session_id, messages):
#     """Save conversation history for a session."""
#     if USE_REDIS:
#         r.set(session_id, json.dumps(messages))
#     else:
#         with open(f"{session_id}_history.json", "w") as f:
#             json.dump(messages, f)

# def load_history(session_id):
#     """Load conversation history for a session."""
#     if USE_REDIS:
#         data = r.get(session_id)
#         return json.loads(data) if data else []
#     else:
#         if os.path.exists(f"{session_id}_history.json"):
#             with open(f"{session_id}_history.json", "r") as f:
#                 return json.load(f)
#         return []


import os
import json
from typing import List, Dict, Any
from upstash_redis import Redis

# --- Config ---
USE_UPSTASH = True  # ✅ set True for Upstash, False for local Redis

# Local Redis (if you still want it)
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
# Upstash Redis
UPSTASH_URL = os.getenv("UPSTASH_REDIS_REST_URL")
UPSTASH_TOKEN = os.getenv("UPSTASH_REDIS_REST_TOKEN")
if USE_UPSTASH:
    r = Redis(url=UPSTASH_URL, token=UPSTASH_TOKEN)
else:
    import redis
    r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
def _key(session_id: str) -> str:
    return f"chat:history:{session_id}"
def save_history(session_id: str, messages: List[Dict[str, Any]]):
    r.set(_key(session_id), json.dumps(messages))
def load_history(session_id: str) -> List[Dict[str, Any]]:
    data = r.get(_key(session_id))
    if not data:
        return []
    if isinstance(data, (bytes, str)):
        try:
            return json.loads(data)
        except Exception:
            return []
    return []
def reset_history(session_id: str):
    r.delete(_key(session_id))
