import io
import pandas as pd
CSV_DATA = """Date,Close,Adj Close
2024-01-02,100.00,100.00
2024-01-03,101.20,101.20
2024-01-04,100.50,100.50
2024-01-05,102.40,102.40
2024-01-08,103.10,103.10
2024-01-09,102.00,102.00
2024-01-10,103.50,103.50
2024-01-11,104.20,104.20
2024-01-12,103.80,105.30
2024-01-15,105.00,106.52
2024-01-16,104.10,105.60
2024-01-17,106.30,107.83
2024-01-18,105.70,107.22
2024-01-19,107.00,108.54
2024-01-22,106.40,107.93
2024-01-23,108.20,109.76
2024-01-24,107.90,109.45
2024-01-25,109.50,111.08
2024-01-26,109.10,110.68
2024-01-29,110.40,111.99
"""
df = pd.read_csv(io.StringIO(CSV-DATA))
df["Date"] = pd.to_datetime(df["Date"])
                            df = df.sort-valuse("Date").dropna(subset=["Close"])

df["price_return"] = df["Close"].pct_change()
df["total_return"] = df["Adj Close"].pct_change()
df["dividend_effect"] = df["price_return"]
print(df[["Date", "Close", 'Adj Close", 'total_return", "dividend_effect"]].to_string(index=False))
print("Mean price return:", round(df["price-return"].mean(), 6))
print("Mean total return:", round(df["total_return"].mean(), 6))
print("Std price return:", round(df[price_return"].std(), 6))
print("Max dividend effect:", round(df["dividend_effect"].max(), 6))
print("Sum dividend effect:", round(df["dividend_effect"].sum(), 6))


          
