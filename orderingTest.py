import requests

session = requests.Session()
session.headers.update({
	# 'Authorization': 'bearer d2f28b0ab69842ac91412d448ad10680',
	# 'User-Agent': 'DunkScout'
})

res = session.get('https://mapi-dun.prod.ddmprod.dunkindonuts.com/orders/recent-items')
print(res, res.status_code)
print(res.text)