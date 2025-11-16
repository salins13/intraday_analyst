import yfinance as yf
import pandas as pd

def get_intraday_data(symbol, interval='5m', period='1d'):
    """
    Fetches intraday data for a given stock symbol.

    :param symbol: Stock symbol (e.g., 'RELIANCE.NS' for Reliance on NSE).
    :param interval: Data interval (e.g., '1m', '5m', '15m', '30m', '60m', '90m', '1h', '1d', '5d', '1wk', '1mo', '3mo').
    :param period: Data period (e.g., '1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max').
    :return: Pandas DataFrame with OHLCV data.
    """
    try:
        stock = yf.Ticker(symbol)
        data = stock.history(period=period, interval=interval)
        return data
    except Exception as e:
        print(f"Error fetching data for {symbol}: {e}")
        return None

def get_daily_data(symbol, period='2d'):
    """
    Fetches daily data for a given stock symbol.

    :param symbol: Stock symbol (e.g., 'RELIANCE.NS' for Reliance on NSE).
    :param period: Data period (e.g., '2d', '5d', '1mo').
    :return: Pandas DataFrame with OHLCV data.
    """
    try:
        stock = yf.Ticker(symbol)
        data = stock.history(period=period, interval='1d')
        return data
    except Exception as e:
        print(f"Error fetching data for {symbol}: {e}")
        return None


if __name__ == '__main__':
    # Example usage:
    reliance_data = get_intraday_data('RELIANCE.NS', interval='5m', period='1d')
    if reliance_data is not None:
        print("Reliance Industries 5-minute data for the last day:")
        print(reliance_data.head())

    nifty_data = get_daily_data('^NSEI', period='1mo')
    if nifty_data is not None:
        print("\nNifty 50 daily data for the last month:")
        print(nifty_data.head())
