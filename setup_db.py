import sqlite3

conn= sqlite3.connect("twitter.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS tweet (
    tweet_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    tweet_ts DATETIME DEFAULT CURRENT_TIMESTAMP,
    tweet_text TEXT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS follows (
    follower_id INTEGER,
    followee_id INTEGER
);
""")

cur.execute("CREATE INDEX IF NOT EXISTS idx_follows_follower ON follows(follower_id);")
cur.execute("CREATE INDEX IF NOT EXISTS idx_follows_followee ON follows(followee_id);")
cur.execute("CREATE INDEX IF NOT EXISTS idx_tweet_user_ts ON tweet(user_id, tweet_ts DESC);")


conn.commit()
conn.close()

print("Database created successfully")
