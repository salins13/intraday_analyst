import pandas_ta as ta
import pandas as pd
from src.data.fetcher import get_intraday_data

def calculate_pivot_points(data):
    """
    Calculates pivot points and Camarilla pivot points.
    """
    pp = (data['High'] + data['Low'] + data['Close']) / 3
    r1 = 2 * pp - data['Low']
    s1 = 2 * pp - data['High']
    r2 = pp + (data['High'] - data['Low'])
    s2 = pp - (data['High'] - data['Low'])
    r3 = data['High'] + 2 * (pp - data['Low'])
    s3 = data['Low'] - 2 * (data['High'] - pp)

    c_r1 = data['Close'] + 1.1 * (data['High'] - data['Low']) / 12
    c_s1 = data['Close'] - 1.1 * (data['High'] - data['Low']) / 12
    c_r2 = data['Close'] + 1.1 * (data['High'] - data['Low']) / 6
    c_s2 = data['Close'] - 1.1 * (data['High'] - data['Low']) / 6
    c_r3 = data['Close'] + 1.1 * (data['High'] - data['Low']) / 4
    c_s3 = data['Close'] - 1.1 * (data['High'] - data['Low']) / 4
    c_r4 = data['Close'] + 1.1 * (data['High'] - data['Low']) / 2
    c_s4 = data['Close'] - 1.1 * (data['High'] - data['Low']) / 2

    return pd.DataFrame({
        'PP': pp, 'R1': r1, 'S1': s1, 'R2': r2, 'S2': s2, 'R3': r3, 'S3': s3,
        'C_R1': c_r1, 'C_S1': c_s1, 'C_R2': c_r2, 'C_S2': c_s2, 'C_R3': c_r3, 'C_S3': c_s3, 'C_R4': c_r4, 'C_S4': c_s4
    })

def calculate_cpr(prev_day_data):
    """
    Calculates the Central Pivot Range (CPR) levels.
    """
    prev_high = prev_day_data['High']
    prev_low = prev_day_data['Low']
    prev_close = prev_day_data['Close']

    pivot = (prev_high + prev_low + prev_close) / 3
    bc = (prev_high + prev_low) / 2
    tc = (pivot - bc) + pivot

    return {'CPR_TC': tc, 'CPR_Pivot': pivot, 'CPR_BC': bc}

def calculate_indicators(data, prev_day_data=None):
    """
    Calculates a comprehensive set of technical indicators for the given stock data.

    :param data: Pandas DataFrame with OHLCV data.
    :param prev_day_data: Pandas Series with the previous day's OHLC data.
    :return: Pandas DataFrame with the original data and the calculated indicators.
    """
    if data is None or data.empty:
        return None

    # Create a new DataFrame for the indicators
    indicators_df = pd.DataFrame(index=data.index)

    # Trend Indicators
    indicators_df['EMA_9'] = ta.ema(data['Close'], length=9)
    indicators_df['EMA_20'] = ta.ema(data['Close'], length=20)
    indicators_df['EMA_50'] = ta.ema(data['Close'], length=50)
    indicators_df['EMA_200'] = ta.ema(data['Close'], length=200)
    indicators_df['SMA_20'] = ta.sma(data['Close'], length=20)
    indicators_df['SMA_50'] = ta.sma(data['Close'], length=50)

    # Supertrend
    supertrend = ta.supertrend(data['High'], data['Low'], data['Close'], length=7, multiplier=3)
    if supertrend is not None and not supertrend.empty:
        indicators_df['Supertrend'] = supertrend['SUPERT_7_3']

    # ADX
    adx = ta.adx(data['High'], data['Low'], data['Close'], length=14)
    if adx is not None and not adx.empty:
        indicators_df['ADX_14'] = adx['ADX_14']

    # Momentum Indicators
    indicators_df['RSI_14'] = ta.rsi(data['Close'], length=14)

    # MACD
    macd = ta.macd(data['Close'], fast=12, slow=26, signal=9)
    if macd is not None and not macd.empty:
        indicators_df['MACD'] = macd['MACD_12_26_9']
        indicators_df['MACD_Signal'] = macd['MACDs_12_26_9']
        indicators_df['MACD_Hist'] = macd['MACDh_12_26_9']

    # Stochastic Oscillator
    stoch = ta.stoch(data['High'], data['Low'], data['Close'], k=14, d=3, smooth_k=3)
    if stoch is not None and not stoch.empty:
        indicators_df['Stoch_K'] = stoch['STOCHk_14_3_3']
        indicators_df['Stoch_D'] = stoch['STOCHd_14_3_3']

    # Volume-based Indicators
    indicators_df['VWAP'] = ta.vwap(data['High'], data['Low'], data['Close'], data['Volume'])
    indicators_df['OBV'] = ta.obv(data['Close'], data['Volume'])
    indicators_df['MFI_14'] = ta.mfi(data['High'], data['Low'], data['Close'], data['Volume'], length=14)

    # Volume Spike %
    avg_volume_20 = data['Volume'].rolling(window=20).mean()
    indicators_df['Volume_Spike_%'] = (data['Volume'] / avg_volume_20) * 100

    # Volatility-based Indicators
    indicators_df['ATR_14'] = ta.atr(data['High'], data['Low'], data['Close'], length=14)

    # Bollinger Bands
    bbands = ta.bbands(data['Close'], length=20, std=2)
    if bbands is not None and not bbands.empty:
        indicators_df['BB_Upper'] = bbands['BBU_20_2.0_2.0']
        indicators_df['BB_Middle'] = bbands['BBM_20_2.0_2.0']
        indicators_df['BB_Lower'] = bbands['BBL_20_2.0_2.0']

    # Price-Action Indicators
    pivots = calculate_pivot_points(data)
    indicators_df = pd.concat([indicators_df, pivots], axis=1)

    if prev_day_data is not None:
        cpr_levels = calculate_cpr(prev_day_data)
        indicators_df['CPR_TC'] = cpr_levels['CPR_TC']
        indicators_df['CPR_Pivot'] = cpr_levels['CPR_Pivot']
        indicators_df['CPR_BC'] = cpr_levels['CPR_BC']

    # Combine the original data with the indicators
    data_with_indicators = pd.concat([data, indicators_df], axis=1)

    return data_with_indicators

if __name__ == '__main__':
    # This block will now require the package to be installed to run
    from src.data.fetcher import get_intraday_data
    nifty_daily = get_intraday_data('^NSEI', interval='1d', period='6mo')
    if nifty_daily is not None and len(nifty_daily) >= 2:
        prev_day = nifty_daily.iloc[-2]
        nifty_today = nifty_daily.iloc[-1:] # Get last day as a DataFrame
        nifty_with_indicators = calculate_indicators(nifty_today, prev_day_data=prev_day)
        print("Nifty 50 daily data with indicators for the last day:")
        print(nifty_with_indicators.tail())
