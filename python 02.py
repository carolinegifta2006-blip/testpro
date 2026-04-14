#finds the top n large files
from pathlib import Path

FOLDER =Path(r'D:\caroline\others')
TOP_N=5

files=[]
for p in FOLDER.rglob("*"):
    if p.is_file():
        try:
            files.append((p.stat().st_size,p))
        except PermissionError:
            pass

files.sort(reverse=True, key=lambda x: x[0])

print(f"Top {TOP_N} biggest files in {FOLDER}:")
for size, Path in files[:TOP_N]:
    mb=size/(1924*1024)
    print(f"{mb:8.2f} MB {Path}")
