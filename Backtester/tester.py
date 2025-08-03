import pandas as pd
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Utils.utils import moving_aevrage
from Utils.utils import RSI

from Strategies.strategies import strategy_1
from Strategies.strategies import strategy_2

ticker_symbol = "IOB.NS"
filename = ticker_symbol.replace(".","_") + ".csv"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

filepath = os.path.join(BASE_DIR, "Data", filename)

df = pd.read_csv(filepath)


intial_cash = 100000

def act(decision,price,i,cash,position,portfolio):
    if (decision == "Buy" and position==0):
            position = cash // price
            cash = cash - (position*price)
    elif(decision == "Sell"):
        if (position!=0):
                cash = cash + (position*price)
                position = 0

        portfolio_value = cash + (position*price)
        portfolio.append(portfolio_value)
        print(f"Day {i}: Price={price:.2f}, Decision={decision}, Postion={position}, Portfolio={portfolio_value}")

    return cash,position

def backtest1(df):
    cash = intial_cash
    position = 0
    portfolio = []
    
    for i in range(200,len(df)):
        data_slice = df.iloc[:i]
        
        short_ma = moving_aevrage(data_slice,50)
        long_ma = moving_aevrage(data_slice,200)

        price = df.iloc[i]["Close"]

        decision = strategy_1(short_ma, long_ma)
        cash,position = act(decision,price,i,cash,position,portfolio)
        
    return portfolio

def backtest2(df):
    cash = intial_cash
    position = 0
    portfolio = []

    for i in range (16,len(df)):
        data_slice = df.iloc[:i]

        rsi = RSI(data_slice)
        price = df.iloc[i]["Close"]
        decision = strategy_2(rsi)

        cash,position = act(decision,price,i,cash,position,portfolio)
    
    return portfolio

results_1 = backtest1(df)
results_2 = backtest2(df)

def results(result):
    final_value = result[-1]
    profit = final_value - intial_cash
    profit_percentage = profit*100/intial_cash
    
    return profit,profit_percentage


profit1,profit_percentage1 = results(results_1)
print("Strategy 1: ")
print(f"Profit={profit1}, {profit_percentage1}%")

profit2,profit_percentage2 = results(results_2)
print("Strategy 2: ")
print(f"Profit={profit2}, {profit_percentage2}%")