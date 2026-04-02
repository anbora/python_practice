addresses = ["123 Elm Street", "531 Oak Street", "678 Maple Street"]
street = "Elm Street"
for address in addresses:
  address_length = len(address)
  street_length = len(street)
  for index in range(address_length - street_length + 1):
    substring = address[index:street_length + index]
    if substring == street:
      print(address)