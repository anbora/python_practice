import os

search_folder='F:\MY_Code'
all_files=[]
ext='.py'
py_files=[]

for current_dir,dirs,files in os.walk(search_folder):
    print(current_dir)
    #print(dirs)
    for f in files:
        all_files.append(f)
        if f.endswith(ext):
            py_files.append(f)

        print(os.path.join(current_dir,f))
print(all_files)
print(len(all_files))
print(py_files)
print(len(py_files))
