from typing import Any
import os
from just_playback import Playback
scannedFiles: list[Any] = []
#targetDirectory = input('; ')
#if targetDirectory == "":
targetDirectory = ('/home/flight/Music')

def scanFiles():
    with os.scandir(targetDirectory) as entries:
        if PermissionError:
            print('Perm error')
        index = 0
        for entry in entries:
            
            if entry.is_dir(follow_symlinks=False):
                scannedFiles.append(f"/{entry.name}/")
            elif entry.is_file(follow_symlinks=False):
                scannedFiles.append(f"/{entry.name}")
    
    #print(scannedFiles)
    index = -1
    for i in scannedFiles:
        index += 1
        print(str(index)+i)

scanFiles()
song =input()
playback = Playback()
#playback.load_file(targetDirectory+scannedFiles[int(song)])
playback.load_file(r'/home/flight/Music/mirage/mirage.ogg')
playback.
playback.set_volume(0.8)
playback.play()