from typing import Any
import os

scannedFiles: list[Any] = []
#targetDirectory = input('; ')
#if targetDirectory == "":
targetDirectory = ('/home/flight/Music')

def scanFiles():
    with os.scandir(targetDirectory) as entries:
        if PermissionError:
            print('Perm error')
        for entry in entries:
            if entry.is_dir(follow_symlinks=False):
                scannedFiles.append(f"/{entry.name}")
            elif entry.is_file(follow_symlinks=False):
                scannedFiles.append(f"{entry.name}")
    
    #print(scannedFiles)
    index = 0
    for i in scannedFiles:
        index += 1
        print(index,'.',i)

scanFiles()