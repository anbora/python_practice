
def getMaxDeletions(s):
    # Write your code here
   y=0
   x=0
   countR = s.count("R")
   countL = s.count("L")
   countX = countL + countR
   countU = s.count("U")
   countD = s.count("D")
   countY = countD + countU

   for i in s:
       if i == "U":
           y = y +1
       if i == "D":
           y = y-1
       if i == "R":
           x = x + 1
       if i == "L":
           x = x - 1

   Xd = countX - x
   Yd = countY - y
   dcount = (Xd + Yd)
   return dcount








dco = getMaxDeletions("URDRURDR")
print(dco)