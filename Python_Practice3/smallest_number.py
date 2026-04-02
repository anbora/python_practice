def smallest(L):
    for i,n in enumerate(L):
        if n != 0:
            tmp = L.pop(i)
            break
    return str(tmp) + ''.join(L)


if __name__ == '__main__':
    # Converting the given numbers into string to form a list
    lst = list(str(570107))
    lst.sort()
    print(lst)

    # Calling the function using the above list
    print(smallest(lst))