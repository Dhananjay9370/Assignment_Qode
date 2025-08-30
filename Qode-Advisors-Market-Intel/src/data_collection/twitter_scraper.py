import snscrape.modules.twitter as sntwitter
import pandas as pd
from datetime import datetime, timedelta

class TwitterScraper:
    def __init__(self, hashtags):
        self.hashtags = hashtags

    def collect(self, limit=2000):
        data = []
        since = (datetime.utcnow() - timedelta(days=1)).strftime('%Y-%m-%d')
        for hashtag in self.hashtags:
            query = f'#{hashtag} since:{since}'
            for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
                if i >= limit:
                    break
                data.append({
                    'username': tweet.user.username,
                    'timestamp': tweet.date,
                    'content': tweet.content,
                    'retweets': tweet.retweetCount,
                    'likes': tweet.likeCount,
                    'replies': tweet.replyCount,
                    'hashtags': [ht for ht in tweet.hashtags] if tweet.hashtags else [],
                    'mentions': [m.username for m in tweet.mentionedUsers] if tweet.mentionedUsers else []
                })
        return pd.DataFrame(data)
