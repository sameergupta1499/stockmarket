from enum import Enum

class TradeType(Enum):
    BUY = 'Buy'
    SELL = 'Sell'

class StockType(Enum):
    COMMON = 'Common'
    PREFERRED = 'Preferred'