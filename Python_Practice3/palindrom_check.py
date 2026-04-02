def  check_palindrom(str):
    w = ""
    for i in str:
        w = i + w
        print(w)
    if(str == w):
        print("Yes")
    else:
        print("No")


if __name__ == '__main__':
    str = "malayalam"
    check_palindrom(str)