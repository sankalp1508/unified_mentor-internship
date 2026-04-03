import yfinance as yf
import pandas as pd

def fetch_data(ticker="KO"):
    data = yf.download(ticker, start="2015-01-01")
    data.reset_index(inplace=True)
    data.columns = [col[0] if isinstance(col, tuple) else col for col in data.columns]
    return data