import random
import time
import sqlite3
from twitter_api import getHomeTimeline

DB_PATH = "twitter.db"
NUM_CALLS = 50 

def get_all_follower_ids():
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT DISTINCT follower_id FROM follows;").fetchall()
    conn.close()
    return [r[0] for r in rows]

def main():
    users = get_all_follower_ids()

    start = time.perf_counter()
    for _ in range(NUM_CALLS):
        uid = random.choice(users)
        getHomeTimeline(uid)
    elapsed = time.perf_counter() - start

    print("Timeline calls:", NUM_CALLS)
    print("Seconds:", elapsed)
    print("getHomeTimeline calls/sec:", NUM_CALLS / elapsed if elapsed > 0 else 0)

if __name__ == "__main__":
    main()
