from datetime import datetime, timezone, timedelta
import json
import yfinance as yf

CODES = [
    "8035", "6857", "6146", "6920", "6501", "285A",
    "186A", "9348", "5595", "290A", "7011", "7013",
    "9984", "6758", "7974", "9697", "9983", "4661",
    "7203", "7261", "7267", "8306", "8058",
    "4502", "4519", "4503", "2160", "4592", "4588",
]

rates = {}
for code in CODES:
    try:
        hist = yf.Ticker(f"{code}.T").history(period="5d")
        closes = hist["Close"].dropna()
        if len(closes) >= 2:
            prev_close = float(closes.iloc[-2])
            last_close = float(closes.iloc[-1])
            if prev_close != 0:
                rates[code] = round((last_close - prev_close) / prev_close * 100, 2)
    except Exception:
        continue

jst = timezone(timedelta(hours=9))
payload = {
    "updated_at": datetime.now(jst).strftime("%Y-%m-%d %H:%M JST"),
    "rates": rates,
}

with open("chg.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)
