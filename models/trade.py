from datetime import datetime
from enums import TradeType
# from 
class Trade:
    def __init__(
        self,
        timestamp:datetime,
        quantity:int,
        trade_type: TradeType,
        price:float
    ) -> None:
        self.timestamp = timestamp
        self.quantity = quantity
        self.trade_type = trade_type
        self.price = price
        