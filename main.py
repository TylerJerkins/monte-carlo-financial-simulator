import random


stock_price = int(input("What is the starting price? "))
daily_returns = []
sim_length = int(input("Sim length in days: "))
day = 0
for returns in range(sim_length):
     day += 1
     price_change = random.uniform(-0.10, 0.10)
     daily_returns.append(price_change)
     adjusted_percent = 1 + daily_returns[returns]
     stock_price *= adjusted_percent
     print(f"Day {day}: ${stock_price:.2f}")