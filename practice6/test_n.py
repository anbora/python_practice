inputStr = "my,: name,is,anirban"

#"anirban is name my"


delimMap = {"comma" : ","}

L = []

for i in inputStr.split(delimMap["comma"]):
    L.append(i)


x = ""
for i in L:
    x = x + i + " "

print(L)
print(x.strip(" "))