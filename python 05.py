import os

def get_size(path):
    total=0
    for dirpath,dirnames,filenames in os.walk(path):
        for f in filenames:
            total+= os.path.getsize(os.path.join(dirpath,f))
    return total/ (1024**2)

folder=r"c:\windows\logs"
print(f"calcuating size of '(folder)' ...")
size = get_size(folder)
print(f"Total size: {size:2f} MB")
