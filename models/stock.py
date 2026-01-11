from collections import deque
from datetime import datetime, timedelta
from typing import Deque, Optional

from enums import StockType, TradeType
from .trade import Trade

class Stock:
    def __init__(
        self,
        symbol: str,
        stock_type: StockType,
        last_divident: float,
        par_value: float,
        fixed_divident: Optional[float] = None
    ) -> None:
        self.symbol = symbol
        self.stock_type = stock_type
        self.last_divident = last_divident
        self.par_value = par_value
        self.fixed_divident = fixed_divident

        self.trades: Deque[Trade] = deque()
        self.sum_price_quantity = 0.0
        self.sum_quantity = 0

    def get_dividend_yield(self, price: float) -> float:
        if price <= 0:
            return 0.0
        if self.stock_type == StockType.COMMON:
            return round(self.last_divident / price,5)
        return round((self.fixed_divident * self.par_value) / price,5)

    def get_per_ratio(self, price: float) -> float:
        if self.last_divident == 0:
            return float("inf")
        return price / self.last_divident

    def add_trade(self, quantity: int, trade_type: TradeType, price: float) -> None:
        trade = Trade(datetime.now(), quantity, trade_type, price)
        self.trades.append(trade)
        self.sum_price_quantity += price * quantity
        self.sum_quantity += quantity

    def get_volume_weighted_stock_price(self) -> float:
        #Checking oldest trade time and removing if it's more than 5 minutes old. 
        now = datetime.now()
        valid_trade_time_cutoff = now - timedelta(minutes=5)

        while self.trades and self.trades[0].timestamp < valid_trade_time_cutoff:
            old = self.trades.popleft()      #removing the left most trade in deque
            self.sum_price_quantity -= old.price * old.quantity      #updating the sum price and sum quantity
            self.sum_quantity -= old.quantity

        if self.sum_quantity == 0:
            return 0

        return round(self.sum_price_quantity / self.sum_quantity,5)
