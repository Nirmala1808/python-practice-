S1 = '''Date,Country,Production(barrels/day),Price(USD/barrel)
2025-01-01,USA,11800000,78.2
2025-01-01,Saudi Arabia,10300000,80.1
2025-01-01,Russia,9500000,77.8
2025-01-01,Canada,4600000,75.5
2025-01-01,Iraq,4300000,79.3
2025-02-01,USA,11950000,79.6
2025-02-01,Saudi Arabia,10200000,81.2
2025-02-01,Russia,9400000,78.1
2025-02-01,Canada,4650000,76.4
2025-02-01,Iraq,4350000,80.0'''

lines = S1.splitlines()[1:] # skip the header
price_values = [float(line.split(',')[3]) for line in lines]
average_price = sum(price_values) / len(price_values)
print("average price (USD/barrel):", average_price)
print(leg(lines)-1)
lines = S1.splitlines()[1:]
country_production = {}
for line in lines:
	  country = line.split(',')[1]
	  production = int(float(line.split(',')))
  if country in country_production():
  	country_production[country] += production
   else:
   	  country_production[country] = production
for country, production in country_production.items():
	print("Total Production of {country}: {production} barrels/day")