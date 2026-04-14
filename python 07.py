#list out all the process
import psutil
def allprocess():
    print("Running processes:\n")

    for p in psutil.process_iter(['pid' , 'name']):
        print(p.info)

allprocess()


