import pandas as pd
import os

def moving_aevrage(df,days):
    sum = 0
    for i in range (1,days+1):
        sum = sum + df.iloc[-i]["Close"]
    avg = sum/days
    return avg

def RSI(df):
    temp = df.iloc[-16:]
    gain = 0
    loss = 0
    for i in range(15):
        difference = temp.iloc[i+1]["Close"]-temp.iloc[i]["Close"]
        if(difference>=0):
            gain = gain+difference
        elif(difference<0):
            loss = loss-difference
    avg_gain = gain/14
    avg_loss = loss/14
    RS = avg_gain/avg_loss
    RSI = 100-(100/(1+RS))
    return RSI
