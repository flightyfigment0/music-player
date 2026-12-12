import os


    
scan = []
def scanFiles(target):
    
    try:
        with os.scandir(target) as entries:
            
            index = 0
            for entry in entries:
                
                if entry.is_dir(follow_symlinks=False):
                    scan.append(f"/{entry.name}/")
                elif entry.is_file(follow_symlinks=False):
                    scan.append(f"/{entry.name}")
        
        #print(scannedFiles)
        index = -1
        for i in scan:
            index += 1
            print(str(index)+i)
    except PermissionError:
            print('Perm error')
    
