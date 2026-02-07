import sqlite3

DB_PATH = "twitter.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def postTweet(user_id, tweet_text):
    conn = get_connection()
    conn.execute(
        "INSERT INTO tweet (user_id, tweet_text) VALUES (?, ?)",
        (user_id, tweet_text),
    )
    conn.commit()
    conn.close()

def getHomeTimeline(user_id):
    conn = get_connection()
    rows = conn.execute("""
        SELECT t.user_id, t.tweet_text, t.tweet_ts
        FROM tweet t
        JOIN follows f ON t.user_id = f.followee_id
        WHERE f.follower_id = ?
        ORDER BY t.tweet_ts DESC
        LIMIT 10;
    """, (user_id,)).fetchall()
    conn.close()
    return rows
