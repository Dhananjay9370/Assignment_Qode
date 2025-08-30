import pandas as pd

class DataCleaner:
    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.drop_duplicates(subset=['username','timestamp','content'])
        df['content'] = df['content'].str.replace('\n',' ', regex=False)
        df = df.reset_index(drop=True)
        return df
