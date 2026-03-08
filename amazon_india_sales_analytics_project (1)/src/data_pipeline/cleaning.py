
import pandas as pd
import numpy as np
import re

def clean_order_date(df):
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    return df

def clean_price(price):
    if pd.isna(price):
        return np.nan
    price = str(price)
    price = price.replace('₹','').replace(',','')
    if "Price on Request" in price:
        return np.nan
    try:
        return float(price)
    except:
        return np.nan

def clean_rating(val):
    if pd.isna(val):
        return np.nan
    val = str(val)
    val = val.replace("stars","").replace("/5.0","").replace("/5","")
    try:
        return float(val)
    except:
        return np.nan

def standardize_city(city):
    mapping = {
        "Bangalore":"Bengaluru",
        "Bombay":"Mumbai",
        "New Delhi":"Delhi"
    }
    city = str(city).title()
    return mapping.get(city, city)

def clean_boolean(val):
    true_vals = ['true','yes','1','y']
    false_vals = ['false','no','0','n']
    if str(val).lower() in true_vals:
        return True
    if str(val).lower() in false_vals:
        return False
    return np.nan
