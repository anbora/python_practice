# # The dictionary will be something like:
# # {'Jason Seifer': ['Ruby Foundations', 'Ruby on Rails Forms', 'Technology Foundations'],
# #  'Kenneth Love': ['Python Basics', 'Python Collections']}
# #
# # Often, it's a good idea to hold onto a max_count variable.
# # Update it when you find a teacher with more classes than
# # the current count. Better hold onto the teacher name somewhere
# # too!
# #
# # Your code goes below here.
# def most_classes(**dict1):
#   max_count=0
#   L=[]
#   print(dict1)
#   for k in dict1:
#
#       if len(dict1[k]) > max_count:
#         max_count=len(dict1[k])
#         L.insert(0,k)
#
#
#   print(L[0])
#   return L[0]
#


d={'Jason Seifer': ['Ruby Foundations', 'Ruby on Rails Forms', 'Technology Foundations'],
 'Kenneth Love': ['Python Basics', 'Python Collections']}

# str1=most_classes(**d)
# print(str1)

L=list()

x=len(d.keys())
print(x)
#for i in range(x):
#    L.append([])
i=0
L3=[]
for k,v in d.iteritems():
    print(i)
    L3.append([k,len(v)])
    #L[i].append(len(v))
    i+=1

print(L3)



#