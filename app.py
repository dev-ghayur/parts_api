from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import time

app = FastAPI()


# In memory cache
cache = {} # store timestamp and data, data will expire after 30 seconds
CACHE_LT = 30 # Cache life time

# In memory rate limiting
rate_limit_store = {}
MAX_REQUESTS = 10
TIME_WINDOW = 60 # Time in seconds

# Dummy database
parts_db =  {
    1: {"name": "Part A", "price": 10},
    2: {"name": "Part B", "price": 20},
    }


# Function to check the rate limit condition
def check_rate_limit(user_id: str):
    now = time.time()
    request_times = rate_limit_store.get(user_id, [])

    # Remove timestamps which are older than the time window
    # If the user has made 10 requests in 60 seconds, then he will be blocked until 
    # the time window
    recent_request_times = []

    for t in request_times:
        time_since_request = now - t

        # Keep the request only if it's within the time window
        if time_since_request < TIME_WINDOW:
            recent_request_times.append(t)

    # Replace the old list with the filtered list
    request_times = recent_request_times

    if len(request_times) >= MAX_REQUESTS:
        return False
    
    # Record the latest request
    request_times.append(now)
    rate_limit_store[user_id] = request_times
    return True

# get parts endpoint
@app.get("/parts/{part_id}")
async def get_part(request: Request, part_id: int):
    user_id = request.client.host

    # Rate limit check
    if not check_rate_limit(user_id):
        raise HTTPException(status_code = 429, detail = "Too many requests. Try again later.")

    # Cache data
    cache_key = f"{user_id}:{part_id}"
    if cache_key in cache:
        timestamp, data = cache[cache_key]
        if time.time() - timestamp < CACHE_LT:
            return JSONResponse(content = {"source": "cache", "data": data})
        else:
            del cache[cache_key]
    
    # get data from dummy database
    part = parts_db.get(part_id)
    if not part:
        raise HTTPException(status_code = 404, detail = "Part not found")
    
    # store the data in cache with timestamp
    cache[cache_key] = (time.time(), part)
    return JSONResponse(content = {"source": "db", "data": part})
