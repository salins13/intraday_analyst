import argparse
from src.screening.screener import screen_stocks
from texttable import Texttable

def create_results_table(stocks, title):
    """
    Creates a formatted table of screening results.
    """
    if not stocks:
        return f"No {title} stocks found."

    table = Texttable()
    table.set_deco(Texttable.HEADER)
    table.set_cols_align(["c", "c", "c", "c", "c", "c", "c", "c", "c", "c"])
    table.set_cols_valign(["m", "m", "m", "m", "m", "m", "m", "m", "m", "m"])
    header = ["Stock", "Score", "Entry", "Stop-Loss", "T1", "T2", "T3", "CPR TC", "CPR Pivot", "CPR BC"]
    table.header(header)

    for stock, score, params, cpr in stocks:
        if params:
            row = [
                stock,
                score,
                f"{params['Entry']:.2f}",
                f"{params['Stop-Loss']:.2f}",
                f"{params['Target 1']:.2f}",
                f"{params['Target 2']:.2f}",
                f"{params['Target 3']:.2f}",
                f"{cpr['TC']:.2f}",
                f"{cpr['Pivot']:.2f}",
                f"{cpr['BC']:.2f}"
            ]
            table.add_row(row)
        else:
            table.add_row([stock, score, "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A"])

    return table.draw()

def main():
    """
    The main function of the AI-Powered Intraday Stock Picking and Screening Application.
    """
    parser = argparse.ArgumentParser(description='AI-Powered Intraday Stock Picking and Screening Application')
    parser.add_argument('--stocks', nargs='+', default=[], help='A list of stock symbols to screen (e.g., RELIANCE.NS TCS.NS).')
    parser.add_argument('--interval', default='15m', help='Data interval (e.g., 1m, 5m, 15m, 30m, 60m).')
    parser.add_argument('--period', default='5d', help='Data period (e.g., 1d, 5d, 1mo).')
    args = parser.parse_args()

    # If no stocks are provided via the command line, use the default Nifty 50 list.
    if not args.stocks:
        args.stocks = [
            "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS",
            "HINDUNILVR.NS", "SBIN.NS", "BAJFINANCE.NS", "KOTAKBANK.NS", "BHARTIARTL.NS"
        ]

    print(f"Screening {len(args.stocks)} stocks for intraday trade setups...")
    print(f"Interval: {args.interval}, Period: {args.period}")

    bullish, bearish = screen_stocks(args.stocks, interval=args.interval, period=args.period)

    print("\nBullish Stocks:")
    print(create_results_table(bullish, "bullish"))

    print("\nBearish Stocks:")
    print(create_results_table(bearish, "bearish"))

if __name__ == '__main__':
    main()
