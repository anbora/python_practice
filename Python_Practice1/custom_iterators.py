class MyIterator:
    def __init__(self,s,N):
        self.s=s
        self.N=N
        self.pos=self.count=0

    def __iter__(self):
        return self

    def next(self):

        if self.pos==len(self.s):
            raise StopIteration
        result=self.s[self.pos]
        self.count+=1
        if self.count==self.N:
            self.count=0
            self.pos+=1
        return result


for i in (MyIterator('abc',4)):
    print(i)

