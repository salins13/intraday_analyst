def generate_bullish_trade_parameters(data):
    """
    Generates trade parameters for a bullish stock.

    :param data: A pandas Series containing the latest technical indicator data for a stock.
    :return: A dictionary containing the entry price, stop-loss, and target levels.
    """
    entry_price = data['Close']
    stop_loss = entry_price - (2 * data['ATR_14'])
    target_1 = entry_price + (1.5 * (entry_price - stop_loss))
    target_2 = entry_price + (2 * (entry_price - stop_loss))
    target_3 = entry_price + (3 * (entry_price - stop_loss))

    return {
        'Entry': entry_price,
        'Stop-Loss': stop_loss,
        'Target 1': target_1,
        'Target 2': target_2,
        'Target 3': target_3,
    }

def generate_bearish_trade_parameters(data):
    """
    Generates trade parameters for a bearish stock.

    :param data: A pandas Series containing the latest technical indicator data for a stock.
    :return: A dictionary containing the entry price, stop-loss, and target levels.
    """
    entry_price = data['Close']
    stop_loss = entry_price + (2 * data['ATR_14'])
    target_1 = entry_price - (1.5 * (stop_loss - entry_price))
    target_2 = entry_price - (2 * (stop_loss - entry_price))
    target_3 = entry_price - (3 * (stop_loss - entry_price))

    return {
        'Entry': entry_price,
        'Stop-Loss': stop_loss,
        'Target 1': target_1,
        'Target 2': target_2,
        'Target 3': target_3,
    }
