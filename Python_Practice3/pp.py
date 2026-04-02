def xx(list):
    z=[list.count(e) for e in list]
    map=dict(zip(list,z))
    print(map)

    x=sorted(map.items(),key=lambda x:x[1],reverse=True)[1][0]
    print(x)
    return x

sample_list=[50,30,20,20,50,50]

print(xx(sample_list))