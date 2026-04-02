def findNextLarge(num,n):

    for i in range(n-1,0,-1):
        if num[i-1] < num[i]:
            break

    x = num[i-1]
    smallest = num[i]

    for j in range(i+1,n):
        if num[j] > x and num[j] < smallest:
            smallest = num[j]
    print(num)
    print(num[i-1])
    num[j], num[i-1]= num[i-1], num[j]

    print(num)

    x = 0
    for j in range(i):
        x = x*10 + num[j]
        print(x)

    num = sorted(num[i:])
    for j in range(n-i):
        x = x*10 + num[j]
    print("Next number with set of digits is ", x)


# Driver Program to test above function
digits = "534976"

# converting into integer array,
# number becomes [5,3,4,9,7,6]
number = list(map(int, digits))
print(type(number))
findNextLarge(number, len(digits))