from models.stock_market import StockMarket
from models.stock import Stock
from enums import StockType, TradeType

market = StockMarket()
market.add_stock(Stock("POP", StockType.COMMON, 0, 100)) #Add the Stock obj in StockMarket stocks dict. 
market.add_stock(Stock("TEA", StockType.COMMON, 8, 100))
market.add_stock(Stock("ALE", StockType.COMMON, 23, 60))
market.add_stock(Stock("GIN", StockType.PREFERRED, 8, 100, 0.02))
market.add_stock(Stock("JOE", StockType.COMMON, 13, 250))

market.add_trade("TEA", 10, TradeType.BUY, 120)  # 2.a.iii. record a trade, with timestamp, quantity, buy or sell indicator and price 
market.add_trade("TEA", 5, TradeType.SELL, 125)

tea = market.get_stock("TEA")   #object of Stock class

current_price = 120
print("Dividend Yield:", tea.get_dividend_yield(current_price))  # 2.a.i Given any price as input, calculate the dividend yield 
print("P/E Ratio:", tea.get_per_ratio(current_price))    # 2.a.i Given any price as input,  calculate the P/E Ratio
print("Volume Weighted Stock Price:", tea.get_volume_weighted_stock_price())
print("GBCE All Share Index:", market.get_gbce_all_share_index())
