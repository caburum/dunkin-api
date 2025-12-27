import requests
from api import get_menu, find_item_price

item_name = "Dunkin' Lemonade Refreshers"
modifications = ('Large', 'Lemonade', 'Mango Pineapple', 'Less Ice')

loc = '40.641859,-74.386969' # nj
tax = 1.06625

# loc = '40.0985064,-88.2316586' # uiuc
# tax = 1.115

map = requests.post('https://www.dunkindonuts.com/bin/servlet/dsl', data={
	'service': 'DSL',
	'origin': loc,
	'radius': '22',
	'maxMatches': '30',
	'pageSize': '1',
	'units': 'mi',
	'ambiguities': 'ignore',
}).json()

prices = []

for store in map['data']['storeAttributes']:
	id = store['recordId']

	price = find_item_price(get_menu(id), item_name, modifications)

	prices.append((store['address'], id, round(price, 2), round(price * tax, 2)))

prices.sort(key=lambda x: x[2])
for address, id, price, price_taxed in prices:
	print(f'${price} (${price_taxed})\t{address} [{id}]')