"""Stub trade executor. Replace internals with real brokerage API calls."""

import random
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum


class OrderType(Enum):
    LIMIT = "LIMIT"
    MARKET = "MARKET"


@dataclass
class TradeResult:
    success: bool
    strategy: str
    ticker: str
    executed_volume: float
    executed_price: float
    timestamp: datetime
    order_type: OrderType
    error: str = ""

    def format_reply(self) -> str:
        if not self.success:
            return f":x: Trade failed — {self.error}"
        ts = self.timestamp.strftime("%Y-%m-%d %H:%M:%S UTC")
        return (
            f":white_check_mark: *Trade executed* via `{self.strategy}`\n"
            f">Ticker: `{self.ticker}`\n"
            f">Volume: `{self.executed_volume:,.2f}`\n"
            f">Price: `${self.executed_price:,.4f}`\n"
            f">Order type: `{self.order_type.value}`\n"
            f">Timestamp: `{ts}`\n"
            f">Total value: `${self.executed_volume * self.executed_price:,.2f}`"
        )


def execute_limit_order(ticker: str, volume: float, limit_price: float) -> TradeResult:
    """Stub: place a limit order. Returns filled result."""
    # TODO: replace with real brokerage API call
    fill_price = round(limit_price * random.uniform(0.998, 1.002), 4)
    return TradeResult(
        success=True,
        strategy="limit_order",
        ticker=ticker.upper(),
        executed_volume=volume,
        executed_price=fill_price,
        timestamp=datetime.now(timezone.utc),
        order_type=OrderType.LIMIT,
    )


def execute_twap(ticker: str, volume: float, duration_minutes: int) -> TradeResult:
    """Stub: execute TWAP over given duration. Returns average fill."""
    # TODO: replace with real TWAP execution engine
    slices = max(1, duration_minutes)
    avg_price = round(random.uniform(95.0, 200.0), 4)
    filled_volume = round(volume * random.uniform(0.98, 1.0), 2)
    return TradeResult(
        success=True,
        strategy="twap",
        ticker=ticker.upper(),
        executed_volume=filled_volume,
        executed_price=avg_price,
        timestamp=datetime.now(timezone.utc),
        order_type=OrderType.MARKET,
    )
