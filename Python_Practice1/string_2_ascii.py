while True:
    stringN=raw_input("convert string to ascii..(type stop to exit)")
    if stringN=='stop':
        break

    x= [str((ord(c))) for c in stringN]
    print(x)
    y=','.join(x)
    print(y)


