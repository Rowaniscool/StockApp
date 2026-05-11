import requests

WEBHOOK_URL = "https://discord.com/api/webhooks/1499123979020009584/XMcaEz7Byq99WXVJuKg10KeaZAoSQSBcFKjLcsN89dj1s3tW-9vjb6YrfHwNce7nk9wB"

def SendAlert(message):
    data = {"content": message}
    try:
        requests.post(WEBHOOK_URL, json=data)
    except Exception as e:
        print("Alert error:", e)

def CalculateRSI(prices, period=14):
    if len(prices) < period + 1:
        return None

    gains = 0
    losses = 0

    for i in range(-period, 0):
        change = prices[i] - prices[i-1]

        if change > 0:
            gains += change
        else:
            losses -= change

    avg_gain = gains / period
    avg_loss = losses / period

    if avg_loss == 0:
        return 100

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    return rsi


def Analyze(price, prev_price, rsi):
    if prev_price == 0:
        return "WAIT", 0

    change_percent = ((price - prev_price) / prev_price) * 100

    if rsi is None:
        return "WAIT", change_percent

    # Oversold zone → look for stabilization or bounce
    if rsi < 30:
        if price >= prev_price:
            return "BUY", change_percent
        return "WATCH", change_percent

    # Overbought zone → look for weakness
    if rsi > 70:
        if price <= prev_price:
            return "SELL", change_percent
        return "WATCH", change_percent

    # Trend continuation logic (optional upgrade)
    if 40 < rsi < 60:
        if change_percent > 0.5:
            return "BUY", change_percent
        elif change_percent < -0.5:
            return "SELL", change_percent

    return "HOLD", change_percent