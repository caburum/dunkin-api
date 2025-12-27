import requests

session = requests.Session()
session.headers.update({
	'Authorization': 'bearer d2f28b0ab69842ac91412d448ad10680',
	# 'User-Agent': 'DunkScout'
})

def get_menu(storeId):
	res = session.get(f'https://mapi-dun.prod.ddmprod.dunkindonuts.com/menu-management/v1/menus/v4/{storeId}')
	# print(res, res.status_code)

	# dump text to file
	# with open(f'menu-{storeId}.json', 'w') as f:
	# 	f.write(res.text)

	data = res.json()

	return data

def find_item_price(data, item_name, modifications):
	if isinstance(data, dict):
		if "menuItems" in data:
			for item in data["menuItems"]:
				if item.get("displayName") == item_name:
					# print(item)

					basePrice = item.get("price", 0)
					selectedOptions = []

					# 1. Identify and store the full modifier objects
					for group in item.get('modifierGroups', []):
						# if group['displayName'] in ('Size', 'Variety', 'Flavor', 'Ice'):
						for option in group.get('modifierGroupValues', []):
							if option['displayName'] in modifications:
								selectedOptions.append(option)

					# Get a set of IDs for quick lookup in overrides
					selectedIds = {opt['menuItemId'] for opt in selectedOptions}
					
					# 2. Check for Overrides
					activeOverride = None
					overrideIds = set()

					for override in item.get('priceOverrides', []):
						keys = set(override.get('priceOverrideKey', []))
						if keys.issubset(selectedIds):
							activeOverride = override['price']
							overrideIds = keys
							break

					# 3. Sum up prices for options NOT covered by the override
					# If no override exists, overrideIds is empty, so all prices are summed
					modPrice = sum(opt.get('price', 0) for opt in selectedOptions if opt['menuItemId'] not in overrideIds)

					# 4. Final Calculation
					if activeOverride is not None:
						return activeOverride + modPrice
					
					return basePrice + modPrice

		for key in data:
			result = find_item_price(data[key], item_name, modifications)
			if result is not None:
					return result

	elif isinstance(data, list):
		for item in data:
			result = find_item_price(item, item_name, modifications)
			if result is not None:
				return result

	return None