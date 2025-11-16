def calculate_bullish_score(data):
    """
    Calculates a score for a bullish stock based on its technical indicators.

    :param data: A pandas Series containing the latest technical indicator data for a stock.
    :return: A score between 0 and 100.
    """
    score = 0
    weights = {
        'RSI': 15,
        'MACD': 15,
        'Supertrend': 15,
        'EMA': 10,
        'VWAP': 10,
        'ADX': 10,
        'Volume': 10,
        'BollingerBands': 5,
        'CPR': 10
    }

    # RSI Score
    if 50 < data['RSI_14'] < 70:
        score += weights['RSI']
    elif 30 < data['RSI_14'] < 50:
        score += 0
    else:
        score += 5 # Neutral

    # MACD Score
    if data['MACD'] > data['MACD_Signal'] and data['MACD_Hist'] > 0:
        score += weights['MACD']

    # Supertrend Score
    if data['Supertrend'] < data['Close']:
        score += weights['Supertrend']

    # EMA Score
    if data['Close'] > data['EMA_20'] and data['Close'] > data['EMA_50']:
        score += weights['EMA']

    # VWAP Score
    if data['Close'] > data['VWAP']:
        score += weights['VWAP']

    # ADX Score
    if data['ADX_14'] > 20:
        score += weights['ADX']

    # Volume Score
    if data['Volume_Spike_%'] > 150:
        score += weights['Volume']

    # Bollinger Bands Score
    if data['Close'] > data['BB_Upper']:
        score += weights['BollingerBands']

    # CPR Score
    if data['Close'] > data['CPR_TC']:
        score += weights['CPR']

    return score

def calculate_bearish_score(data):
    """
    Calculates a score for a bearish stock based on its technical indicators.

    :param data: A pandas Series containing the latest technical indicator data for a stock.
    :return: A score between 0 and 100.
    """
    score = 0
    weights = {
        'RSI': 15,
        'MACD': 15,
        'Supertrend': 15,
        'EMA': 10,
        'VWAP': 10,
        'ADX': 10,
        'Volume': 10,
        'BollingerBands': 5,
        'CPR': 10
    }

    # RSI Score
    if 30 < data['RSI_14'] < 50:
        score += weights['RSI']
    elif 50 < data['RSI_14'] < 70:
        score += 0
    else:
        score += 5 # Neutral

    # MACD Score
    if data['MACD'] < data['MACD_Signal'] and data['MACD_Hist'] < 0:
        score += weights['MACD']

    # Supertrend Score
    if data['Supertrend'] > data['Close']:
        score += weights['Supertrend']

    # EMA Score
    if data['Close'] < data['EMA_20'] and data['Close'] < data['EMA_50']:
        score += weights['EMA']

    # VWAP Score
    if data['Close'] < data['VWAP']:
        score += weights['VWAP']

    # ADX Score
    if data['ADX_14'] > 20:
        score += weights['ADX']

    # Volume Score
    if data['Volume_Spike_%'] > 150:
        score += weights['Volume']

    # Bollinger Bands Score
    if data['Close'] < data['BB_Lower']:
        score += weights['BollingerBands']

    # CPR Score
    if data['Close'] < data['CPR_BC']:
        score += weights['CPR']

    return score
