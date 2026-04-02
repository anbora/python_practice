dict_port_map = {
    'http' : '8080',
    'https': '443',
    'ftp' : '23'
}


def checkPortDuplicacy(L):
    L3=[]
    for url in L:
        L2= url.split(':') # ['http', 'hostname', 'port']

        if len(L2) <3:
            print("port is not specified: special case")
            print(L2[0])
            p = dict_port_map[L2[0]]
            L2.append(p)

        lastPort = L3[-1]
        if lastPort == L2[-1]:
            L3.append(L2[-1])
        else:
            print("NO")
            break

    #result = [x for x in L3 if L3.count(x) > 1]
   # ['5080', '8080', '8080', '8080', '8080']
    a = len(L3)
    print(a)
    print(L3)
    b = L3.count(L3[0])
    print(b)
    if a == b:
        print("YES")
    else:
        print("NO")


L=["http://bvbv:8080", "http://bvb/", "http://bvbv:8080/nbnb"]

checkPortDuplicacy(L)



