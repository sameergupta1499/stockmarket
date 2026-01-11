from typing import Dict, List
from .stock import Stock
from enums import TradeType

class StockMarket:
    def __init__(self) -> None:
        self.stocks: Dict[str, Stock] = {}

    def add_stock(self, stock: Stock) -> None:
        self.stocks[stock.symbol] = stock    #add the stockobj in self.stocks dict.

    def get_stock(self, symbol: str) -> Stock:
        if self.stocks.get(symbol,None):
            return self.stocks[symbol]
        else:
            raise ValueError(f"Stock with symbol '{symbol}' not found in the market.")

    def add_trade(self, symbol: str, quantity: int, trade_type: TradeType, price: float) -> None:
        self.get_stock(symbol).add_trade(quantity, trade_type, price)

    def get_gbce_all_share_index(self) -> float:
        prices_len=0
        product_of_prices=1

        for stock in self.stocks.values():
            p = stock.get_volume_weighted_stock_price()
            if p > 0:
                product_of_prices *= p
                prices_len += 1
        if prices_len == 0:
            return 0.0

        return round(product_of_prices ** (1 / prices_len),5)
