from src.data_collection.twitter_scraper import TwitterScraper
from src.data_processing.cleaner import DataCleaner
from src.utils.logger import get_logger
import pandas as pd

logger = get_logger()

def main():
    logger.info('Starting Data Collection...')
    scraper = TwitterScraper(hashtags=['nifty50','sensex','intraday','banknifty'])
    tweets = scraper.collect(limit=2000)

    logger.info('Cleaning Data...')
    cleaner = DataCleaner()
    df = cleaner.clean(tweets)

    logger.info('Saving Data...')
    df.to_parquet('data/processed/tweets.parquet', engine='pyarrow', index=False)
    logger.info('Data saved successfully!')

if __name__ == '__main__':
    main()
