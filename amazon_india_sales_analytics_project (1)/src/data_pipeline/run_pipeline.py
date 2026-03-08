
import pandas as pd
from cleaning import *

def run():
    df = pd.read_csv('data/raw/amazon_transactions.csv')

    df = clean_order_date(df)

    df['original_price_inr'] = df['original_price_inr'].apply(clean_price)
    df['customer_rating'] = df['customer_rating'].apply(clean_rating)
    df['customer_city'] = df['customer_city'].apply(standardize_city)

    df['is_prime_member'] = df['is_prime_member'].apply(clean_boolean)

    df = df.drop_duplicates()

    df.to_csv('data/cleaned/clean_transactions.csv', index=False)

if __name__ == "__main__":
    run()
