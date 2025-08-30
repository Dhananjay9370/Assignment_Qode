# Technical Documentation

## Approach
1. **Data Collection:** Using `snscrape` to fetch tweets from last 24 hours with required hashtags.
2. **Data Processing:** Cleaning, normalizing, deduplicating tweets.
3. **Storage:** Data stored in Parquet format for efficiency.
4. **Error Handling:** Logging implemented using `loguru`.
5. **Scalability:** Code modularized into collection, processing, and utils.

## Running the Project
```bash
pip install -r requirements.txt
python src/main.py
```
