course = [ {'title': 'Ancient Civilizations', 'genre': 'history'}, {'title': 'CorporateFinance', 'genre': 'commerce'}, {'title': 'Modern World History', 'genre': 'history'} ]
z = list(filter(lambda x:x['genre'] == 'history',course))
for i in z:
    print(i['title'])
