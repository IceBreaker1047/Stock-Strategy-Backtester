def strategy_1(short_ma, long_ma):
    decision = " "
    if short_ma > long_ma:
        decision = "Buy"
    elif short_ma < long_ma:
        decision = "Sell"
    return decision

def strategy_2(RSI):
    if (RSI<30):
        decision = "Buy"
    elif(RSI>70):
        decision = "Sell"
    else:
        decision = "Hold"
    return decision
