dictionary = {"Name": "Harry", "Age": 17}
x=dictionary.get('Year', 'No available data')  #it takes default value when key is not present

print(x)

y=dictionary[year] #it throws exception when key is not present
print(y)