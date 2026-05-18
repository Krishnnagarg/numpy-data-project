

prices = [100,200,300,400,500]

discount = 10
final_prices = []

for price in prices:
    f_price = price - ( price * discount / 100)
    final_prices.append(f_price)
    
print(final_prices)

