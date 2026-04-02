import json,os


a=os.getcwd()
print(a)
x=os.path.abspath('places.txt')
f=open(x,'r')
r=f.readlines()

y=[line.strip() for line in r]
print(r)
print(y)
file=open('output_json.json','w')
s=json.dumps(y,file)
file.write(s)
print(s)

"""y=os.path.abspath('json_file.json')
f1=open(y,'r')
print(f1.read())

file=open('output_json.txt','w')
json.loads(f1.read())"""