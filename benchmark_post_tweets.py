import csv
import time
from twitter_api import postTweet

TWEETS_CSV = "tweet.csv"
MAX_TWEETS = None

def main():
    start = time.perf_counter()
    count = 0

    with open(TWEETS_CSV, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            if not row:
                continue
            user_id = int(row[0])
            tweet_text = row[1]
            postTweet(user_id, tweet_text)
            count += 1
            if MAX_TWEETS is not None and count >= MAX_TWEETS:
                break

    elapsed = time.perf_counter() - start
    print("Tweets inserted:", count)
    print("Seconds:", elapsed)
    print("postTweet calls per sec :", count / elapsed if elapsed > 0 else 0)

if __name__ == "__main__":
    main()
