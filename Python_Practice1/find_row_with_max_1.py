
"""rows are filled with 1 followed by 0
Adobe :"""

L=[[1,1,1,0,0,0,0],
   [1,1,0,0,0,0,0],
   [1,1,1,1,1,0,0],
   [1,1,1,1,1,1,0]]

C=7 #len of each row

def last_one(L,low,high):

    if high>=low:
        mid=low+(high-low)/2
        if L[mid]==1 and L[mid+1]==0:
            return mid
        elif L[mid]==0:
            return last_one(L,low,mid-1)

        else:
            return last_one(L,mid+1,high)

    return -1


def row_with_max_1s(L):
    max_row_index=0
    max=-1
    for i,row in enumerate(L):
        index=last_one(row,0,C-1)
        if index!=-1 and index>max:
            max=index
            max_row_index=i

    return max_row_index


res=row_with_max_1s(L)

print(res)







