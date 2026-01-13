products = [
{'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True},
{'id': 2, 'name': 'smartphone', 'category': 'electronics', 'price': 800, 'instock':
False}
]
z = list(filter(lambda x: x['instock'] == True,products))
#print(z[0]['name'])
for y in z:
    print(y["name"])