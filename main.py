
import os
from just_playback import Playback
import fileScanner

playback = Playback()

targetDirectory = input('Music directory (leave blank for default): ')

if targetDirectory == "":
    targetDirectory = '/home/flight/Music'

fileScanner.scanFiles(targetDirectory)

listOsongs = fileScanner.scan


def main():
    while True:
        print("\nAvailable songs:")
        for song in listOsongs:
            print(song)

        song = input('\nSong name (or q to quit): ')

        if song == 'q':
            break

        if song not in listOsongs:
            print("Song not found!")
            continue

        songid = listOsongs.index(song)

        songPath = str(targetDirectory + listOsongs[songid])

        playback.load_file(songPath)
        playback.set_volume(0.8)
        playback.play()

        while True:
            print('\np = pause, o = resume, n = next song, q = quit')
            next_step = input('> ')

            if next_step == 'p':
                playback.pause()

            elif next_step == 'o':
                playback.resume()

            elif next_step == 'n':
                playback.stop()
                break

            elif next_step == 'q':
                playback.stop()
                return


main()
