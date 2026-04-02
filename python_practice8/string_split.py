s = "apple,,banana,grape"
fruits = list(filter(None, s.split(",")))  # Removes empty strings
print(fruits)

#The filter() function removes elements based on a condition.
# When you pass None as the first argument, filter() removes all falsy values (like "", 0, None, False) from the list.

#same can be done using list comprehension

fruits = [x for x in s.split(',') if x]
print(fruits)

s = "apple,banana,grape,mango"
fruits = s.split(",", 2)  # Only split 2 times
print(fruits)