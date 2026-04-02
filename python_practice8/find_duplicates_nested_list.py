from collections import Counter

# Sample nested list
nested_list = [[1, 2], [3, 4], [1, 2], [5, 6], [3, 4], [3, 4]]

tuple_list = [tuple(x) for x in nested_list]

count_dict = {}

for item in tuple_list:
    if item in count_dict:
        count_dict[item] = count_dict[item] + 1
    else:
        count_dict[item] = 1

dup = { k:v for k, v in count_dict.items() if v > 1}