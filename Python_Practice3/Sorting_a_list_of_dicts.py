dict_list=[{
    "Name": "Jeremy",
    "Age": 25,
    "Favorite Color": "Blue"
  },
  {
     "Name": "Ally",
     "Age": 41,
     "Favorite Color": "Magenta"
  },
  {
    "Name": "Jasmine",
    "Age": 29,
    "Favorite Color": "Aqua"
  }]

#sort by age value
#below is an implementation of selection sort
size = len(dict_list)
for i in range(size):
    min_index = i
    for j in range(i + 1, size):
        if dict_list[min_index]["Age"] > dict_list[j]["Age"]:
            min_index = j
    temp = dict_list[i]
    dict_list[i] = dict_list[min_index]
    dict_list[min_index] = temp