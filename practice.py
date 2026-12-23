apple = {
     "symbol": "AAPL",
     "regularstockprice": 200
     }
microsoft = {
     "symbol": "MSFT",
     "regularstockprice": 450
     }
def printstock(stocks):
      for i in stocks:
               stockname = i["symbol"]
               stockprice = i["regularstockprice"]
               print(f"The stock's name: {stockname} is currently at: ${stockprice:.2f}")

     

stocks = [apple, microsoft]
printstock(stocks)


