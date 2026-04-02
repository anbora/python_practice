def retail(inum):
    no_of_int = 10
    # Taking an extra array to keep
    # record for character count in string
    hash1 = [0] * no_of_int

    string = str(inum)


    for i in range(0,len(string)):
        hash1[int(string[i])] = hash1[int(string[i])] + 1

    result = 0
    m = 1

    for i in range(10):
        while hash1[i] > 0:
            result = result + (i*m)
            hash1[i] = hash1[i] - 1
            m = m*10
    print(result)
    return result

retail(600074)





