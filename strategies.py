"""
Trading strategies triggered by Slack slash commands.

/limit_order <ticker> <volume> <limit_price>
    Place a limit order for the given ticker.
    Example: /limit_order AAPL 100 189.50

/twap <ticker> <volume> <duration_minutes>
    Execute a TWAP order spread over the given number of minutes.
    Example: /twap MSFT 500 30
"""

from trader import TradeResult, execute_limit_order, execute_twap


def parse_limit_order(text: str) -> tuple[str, float, float]:
    """Parse '/limit_order AAPL 100 189.50' arguments."""
    parts = text.strip().split()
    if len(parts) != 3:
        raise ValueError("Usage: /limit_order <ticker> <volume> <limit_price>")
    ticker = parts[0]
    volume = float(parts[1])
    limit_price = float(parts[2])
    if volume <= 0 or limit_price <= 0:
        raise ValueError("Volume and limit_price must be positive")
    return ticker, volume, limit_price


def parse_twap(text: str) -> tuple[str, float, int]:
    """Parse '/twap MSFT 500 30' arguments."""
    parts = text.strip().split()
    if len(parts) != 3:
        raise ValueError("Usage: /twap <ticker> <volume> <duration_minutes>")
    ticker = parts[0]
    volume = float(parts[1])
    duration = int(parts[2])
    if volume <= 0 or duration <= 0:
        raise ValueError("Volume and duration_minutes must be positive")
    return ticker, volume, duration


def run_limit_order(text: str) -> TradeResult:
    ticker, volume, limit_price = parse_limit_order(text)
    print(f"[strategy] limit_order ticker={ticker} volume={volume} limit_price={limit_price}")
    return execute_limit_order(ticker, volume, limit_price)


def run_twap(text: str) -> TradeResult:
    ticker, volume, duration = parse_twap(text)
    print(f"[strategy] twap ticker={ticker} volume={volume} duration_minutes={duration}")
    return execute_twap(ticker, volume, duration)
