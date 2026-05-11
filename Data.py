import yfinance 

def GetPrice(symbol):
    stock = yfinance.Ticker(symbol)
    data = stock.history(period="1d", interval="1m")
    return data["Close"].iloc[-1]

def GetHistory(symbol, period=14):
    stock = yfinance.Ticker(symbol)
    data = stock.history(period="1d", interval="1m")

    closes = list(data["Close"])

    # return last N values
    return closes[-period:]