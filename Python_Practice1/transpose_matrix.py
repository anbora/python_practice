matrix=[
        [1,2,3,4],
        
        [5,6,7,8],
        
        [9,10,11,12]
        ]

transposed=[]

for i in range(4):
    transposed.append([row[i] for row in matrix]) #for i=0 we take row[0] element from each row of matrix and append
    print(transposed)
    
print(transposed)    