from pathlib import Path
import shutil
CATEGORIES={
    "Logs":{".log",".txt"},
    "Data":{".csv",".xlsx",".json"},
    "Image":{".png",".jpg",".jpeg",".gif",".webp"},
    "Docs":{".pdf",".docx",".pptx"},
    "Archives":{".zip",".rar",".7z"},
    "Installers":{".exe",".msi"},
}
def get_category(ext):
    for cat, exts in CATEGORIES.items():
        if ext.lower() in exts:
            return cat
    return "others"

downloads=Path.home()  / 'downloads' 
destfolder=Path(r'd:\caroline')
for file in downloads.iterdir():
    if file.is_file:
        category = get_category(file.suffix) 
        dest_dir = destfolder /category 
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest_file=dest_dir /file.name
        shutil.move(str(file), str(dest_file))
             
