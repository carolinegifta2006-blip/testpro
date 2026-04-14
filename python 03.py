from pathlib import Path
from collections import defaultdict

ROOT =Path(r'D:\caroline\duplicates')

name_map=defaultdict(list)
for p in ROOT.rglob("*"):
    if p.is_file():
        name_map[p.name.lower()].append(p)

dupes = {k:v for k,v in name_map.items() if len(v) > 1}

for name, Paths in  dupes.items():
    print (f"\n[DUPLICATE NAME] {name}")
    for x in Paths:
        print (" ",x)

print(f"\nTotal dublicate names: {len(dupes)}")
