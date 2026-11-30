preus1 = {'pa': 1.2, 'llet': 0.9}
preus2 = {'formatge': 2.5, 'pa': 1.1}

preus_fusionats = {**preus1, **preus2}
print(preus_fusionats)

stock1 = {'pa': 10, 'llet': 5}
stock2 = {'formatge': 3, 'pa': 4}

stock_total = stock1.copy()

for producte, quantitat in stock2.items():
  stock_total[producte] = stock_total.get(producte, 0) + quantitat

print(stock_total)


