import yfinance as yf
import os 
import pandas as pd

ticker_symbol = "IOB.NS"

# print(ticker.info) This is to get complete info of the stock 
# print("\nFinancials")
# print(ticker.financials)

# print("\nStock Acrtions: ")
# print(ticker.actions)

def data_download(ticker_symbol,filename=None):
    ticker = yf.Ticker(ticker_symbol)
    
    data = ticker.history(period="5y")
    data = data.drop(columns=["Stock Splits"])

    if not filename:
        filename = ticker_symbol.replace(".","_") + ".csv"

    filepath = os.path.join("data",filename)
    data.to_csv(filepath)

    print("Data has been successfully saved at ", filepath)

data_download(ticker_symbol)