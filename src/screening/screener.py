import pandas as pd
from src.data.fetcher import get_intraday_data, get_daily_data
from src.features.indicators import calculate_indicators
from src.scoring.scorer import calculate_bullish_score, calculate_bearish_score
from src.trading.parameters import generate_bullish_trade_parameters, generate_bearish_trade_parameters

def screen_stocks(stock_list, interval='15m', period='1mo'):
    """
    Screens a list of stocks for bullish and bearish intraday trade setups.

    :param stock_list: A list of stock symbols to screen.
    :param interval: Data interval (e.g., '1m', '5m', '15m', '30m', '60m').
    :param period: Data period (e.g., '1d', '5d', '1mo').
    :return: A tuple of two lists of tuples: (bullish_stocks, bearish_stocks).
             Each tuple contains (symbol, score, trade_parameters, cpr_levels).
    """
    bullish_stocks = []
    bearish_stocks = []

    for symbol in stock_list:
        # Fetch data
        intraday_data = get_intraday_data(symbol, interval=interval, period=period)
        daily_data = get_daily_data(symbol, period='2d')

        if intraday_data is None or intraday_data.empty or daily_data is None or len(daily_data) < 2:
            continue

        prev_day_data = daily_data.iloc[-2]
        data_with_indicators = calculate_indicators(intraday_data, prev_day_data)

        if data_with_indicators is None or data_with_indicators.empty:
            continue

        # Get the latest data point
        latest_data = data_with_indicators.iloc[-1]

        cpr_levels = {
            'TC': latest_data['CPR_TC'],
            'Pivot': latest_data['CPR_Pivot'],
            'BC': latest_data['CPR_BC']
        }

        # Bullish Screening Conditions
        if (latest_data['Close'] > latest_data['VWAP'] and
            latest_data['Close'] > latest_data['EMA_20'] and
            latest_data['Close'] > cpr_levels['TC'] and # CPR Breakout
            latest_data['Volume_Spike_%'] > 150 and
            50 < latest_data['RSI_14'] < 65 and
            latest_data['MACD'] > latest_data['MACD_Signal'] and
            latest_data['MACD_Hist'] > 0 and
            latest_data['Supertrend'] < latest_data['Close'] and
            latest_data['ADX_14'] > 20):
            score = calculate_bullish_score(latest_data)
            trade_params = generate_bullish_trade_parameters(latest_data)
            bullish_stocks.append((symbol, score, trade_params, cpr_levels))

        # Bearish Screening Conditions
        if (latest_data['Close'] < latest_data['VWAP'] and
            latest_data['Close'] < latest_data['EMA_20'] and
            latest_data['Close'] < cpr_levels['BC'] and # CPR Breakdown
            latest_data['Volume_Spike_%'] > 150 and
            30 < latest_data['RSI_14'] < 40 and
            latest_data['MACD'] < latest_data['MACD_Signal'] and
            latest_data['MACD_Hist'] < 0 and
            latest_data['Supertrend'] > latest_data['Close'] and
            latest_data['ADX_14'] > 20):
            score = calculate_bearish_score(latest_data)
            trade_params = generate_bearish_trade_parameters(latest_data)
            bearish_stocks.append((symbol, score, trade_params, cpr_levels))

    # Sort stocks by score in descending order
    bullish_stocks.sort(key=lambda x: x[1], reverse=True)
    bearish_stocks.sort(key=lambda x: x[1], reverse=True)

    return bullish_stocks, bearish_stocks

if __name__ == '__main__':
    # This block will now require the package to be installed to run
    nifty50_stocks = [
        "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS",
        "HINDUNILVR.NS", "SBIN.NS", "BAJFINANCE.NS", "KOTAKBANK.NS", "BHARTIARTL.NS"
    ]

    print("Screening Nifty 50 stocks for intraday trade setups...")
    bullish, bearish = screen_stocks(nifty50_stocks, interval='15m', period='5d')

    print("\nBullish Stocks:")
    if bullish:
        for stock, score, params, cpr in bullish:
            print(f"- {stock} (Score: {score})")
            for key, value in params.items():
                print(f"  {key}: {value:.2f}")
            print(f"  CPR: TC={cpr['TC']:.2f}, P={cpr['Pivot']:.2f}, BC={cpr['BC']:.2f}")

    else:
        print("No bullish stocks found.")

    print("\nBearish Stocks:")
    if bearish:
        for stock, score, params, cpr in bearish:
            print(f"- {stock} (Score: {score})")
            for key, value in params.items():
                print(f"  {key}: {value:.2f}")
            print(f"  CPR: TC={cpr['TC']:.2f}, P={cpr['Pivot']:.2f}, BC={cpr['BC']:.2f}")
    else:
        print("No bearish stocks found.")
