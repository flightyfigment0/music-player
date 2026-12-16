
import curses
import os
from just_playback import Playback
import fileScanner

playback = Playback()

targetDirectory = '/home/flight/Music'

fileScanner.scanFiles(targetDirectory)
listOsongs = fileScanner.scan


def main(stdscr):

    selected = 0
    scroll = 0
    playing = "Nothing"

    curses.curs_set(0)

    while True:

        stdscr.clear()

        height, width = stdscr.getmaxyx()
        visibleSongs = height - 7

        stdscr.addstr(0, 0, "MUSIC PLAYER")
        stdscr.addstr(1, 0, "UP/DOWN: Navigate | ENTER: Play | Q: Quit | P: Pause | O: Resume ")

        stdscr.addstr(2, 0, f"Now playing: {playing[:max(0, width - 15)]}")

        if selected < scroll:
            scroll = selected

        elif selected >= scroll + visibleSongs:
            scroll = selected - visibleSongs + 1

        for index in range(scroll, min(scroll + visibleSongs, len(listOsongs))):

            song = listOsongs[index]

            if index == selected:
                stdscr.addnstr(index - scroll + 4, 0, "> " + song, width - 1, curses.A_REVERSE)

            else:
                stdscr.addnstr(index - scroll + 4, 0, "  " + song, width - 1)

        key = stdscr.getch()

        if key == curses.KEY_UP:
            selected = max(0, selected - 1)

        elif key == curses.KEY_DOWN:
            selected = min(len(listOsongs) - 1, selected + 1)

        elif key in (10, 13, curses.KEY_ENTER):

            songPath = os.path.join(targetDirectory, listOsongs[selected].strip('/'))

            if os.path.isfile(songPath):

                playback.load_file(songPath)
                playback.set_volume(0.8)
                playback.play()

                playing = os.path.basename(songPath)

        elif key == ord('p'):
            playback.pause()

        elif key == ord('o'):
            playback.resume()

        elif key == ord('s'):
            playback.stop()
            playing = "Nothing"

        elif key == ord('q'):
            playback.stop()
            break


curses.wrapper(main)
