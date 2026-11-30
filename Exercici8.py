preus = {'motxilla': 45, 'llapis': 1, 'calculadora': 25}

mes_car = {producte: preu for producte, preu in preus.items() if preu > 20}

print(mes_car)