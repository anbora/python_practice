import os

def sort_files_by_size(dir,reverse=False):

    file_list1=[]
    file_list2=[]

    for basename in os.listdir(dir):
        filename=os.path.join(dir,basename)


        if os.path.isfile(filename):
            file_list1.append(filename)


    for i in range(len(file_list1)):
        file_list2.append((file_list1[i],os.path.getsize(file_list1[i])))

    file_list2.sort(key=lambda x:x[1],reverse=reverse)

    print(file_list2)

sort_files_by_size('F:\Incomplete')












