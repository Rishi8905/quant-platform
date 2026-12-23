# ==========================================================
# DAY 1: First data download
# Topic: importing a library, calling a function, viewing a table
# ==========================================================

# "import" loads a library; "as yf" gives it a short nickname.
import yfinance as yf

# yf.download(ticker, period) fetches price history from Yahoo Finance.
#   "RELIANCE.NS" -> ticker code (.NS = NSE, .BO = BSE)
#   period="1mo"  -> last 1 month (other options: "5d", "6mo", "1y", "max")
# The result is stored in the variable `data`, which is a DataFrame
# (a table with dates as rows and Open/High/Low/Close/Volume as columns).
data = yf.download("RELIANCE.NS", period="1mo")

# .tail() shows the last 5 rows; .head() would show the first 5.
print(data.tail())