
import curses
import os

import fileScanner
import librarySearch

from musicPlayer import MusicPlayer


player = MusicPlayer()

musicDirectory = "/home/flight/Music"
currentDirectory = musicDirectory

view = "library"
songs = []
selected = 0
scroll = 0
searchResults = []


def getSongs():
    global songs

    if view == "library":
        songs = fileScanner.scanFiles(currentDirectory)

    elif view == "search":
        songs = searchResults

    elif view == "queue":
        songs = [
            (os.path.basename(path), False, path)
            for path in player.playlist.tracks
        ]


def drawText(stdscr, y, x, text, width, attribute=0):
    height, screenWidth = stdscr.getmaxyx()

    if y < 0 or y >= height or x >= screenWidth:
        return

    availableWidth = min(width, screenWidth - x - 1)

    if availableWidth > 0:
        stdscr.addnstr(y, x, str(text), availableWidth, attribute)


def drawProgress(stdscr, width):
    position = player.getPosition()
    duration = player.getDuration()

    if duration <= 0:
        progress = 0
    else:
        progress = position / duration

    barWidth = max(1, width - 20)
    filled = int(barWidth * progress)

    bar = "[" + "#" * filled + "-" * (barWidth - filled) + "]"

    drawText(
        stdscr,
        3,
        0,
        f"{bar} {int(position)}s / {int(duration)}s",
        width
    )


def drawInterface(stdscr):
    global selected, scroll

    stdscr.erase()

    height, width = stdscr.getmaxyx()

    drawText(stdscr, 0, 0, "MY MUSIC PLAYER", width)
    drawText(stdscr, 1, 0, f"Directory: {currentDirectory}", width)

    currentTrack = player.playlist.getCurrent()

    if currentTrack:
        drawText(
            stdscr,
            2,
            0,
            f"Now playing: {os.path.basename(currentTrack)}",
            width
        )
    else:
        drawText(stdscr, 2, 0, "Nothing playing", width)

    drawProgress(stdscr, width)

    drawText(
        stdscr,
        5,
        0,
        f"View: {view.upper()} | Shuffle: {player.playlist.shuffle} | Repeat: {player.playlist.repeat}",
        width
    )

    drawText(
        stdscr,
        6,
        0,
        "UP/DOWN Navigate | ENTER Open/Play | A Add to queue | L Queue",
        width
    )

    drawText(
        stdscr,
        7,
        0,
        "P Pause | O Resume | N Next | S Stop | Z Shuffle | R Repeat",
        width
    )

    drawText(
        stdscr,
        8,
        0,
        "/ Search | B Library | BACKSPACE Back | D Remove | Q Quit",
        width
    )

    visibleSongs = max(1, height - 11)

    if selected < scroll:
        scroll = selected

    if selected >= scroll + visibleSongs:
        scroll = selected - visibleSongs + 1

    for index in range(
        scroll,
        min(scroll + visibleSongs, len(songs))
    ):

        name, isDirectory, path = songs[index]

        if isDirectory:
            name = "[DIR] " + name

        row = index - scroll + 10

        if index == selected:
            drawText(
                stdscr,
                row,
                0,
                "> " + name,
                width,
                curses.A_REVERSE
            )
        else:
            drawText(
                stdscr,
                row,
                0,
                "  " + name,
                width
            )

    stdscr.refresh()


def searchLibrary(stdscr):
    global searchResults, view, selected, scroll

    curses.echo()

    height, width = stdscr.getmaxyx()

    drawText(stdscr, height - 1, 0, "Search: ", width)
    stdscr.refresh()

    query = stdscr.getstr(
        height - 1,
        8,
        max(1, width - 10)
    ).decode("utf-8")

    curses.noecho()

    if query.strip():
        searchResults = librarySearch.searchMusic(
            musicDirectory,
            query
        )

        view = "search"
        selected = 0
        scroll = 0


def handleInput(stdscr, key):
    global selected, scroll
    global currentDirectory, view

    if key == curses.KEY_UP:
        selected = max(0, selected - 1)

    elif key == curses.KEY_DOWN:
        selected = min(len(songs) - 1, selected + 1)

    elif key in (10, 13, curses.KEY_ENTER):

        if not songs:
            return

        name, isDirectory, path = songs[selected]

        if isDirectory:
            currentDirectory = path
            view = "library"
            selected = 0
            scroll = 0

        else:
            player.play(path)

    elif key == ord("a"):

        if songs and not songs[selected][1]:
            player.playlist.add(songs[selected][2])

    elif key == ord("l"):
        view = "queue"
        selected = 0
        scroll = 0

    elif key == ord("d"):

        if view == "queue" and songs:
            player.playlist.remove(selected)

            selected = min(
                selected,
                len(player.playlist.tracks) - 1
            )

    elif key == ord("n"):
        player.next()

    elif key == ord("p"):
        player.pause()

    elif key == ord("o"):
        player.resume()

    elif key == ord("s"):
        player.stop()

    elif key == ord("z"):
        player.playlist.toggleShuffle()

    elif key == ord("r"):
        player.playlist.toggleRepeat()

    elif key == ord("/"):
        searchLibrary(stdscr)

    elif key == ord("b"):
        view = "library"
        selected = 0
        scroll = 0

    elif key in (curses.KEY_BACKSPACE, 127, 8):

        if view == "queue" or view == "search":
            view = "library"
            selected = 0
            scroll = 0

        elif currentDirectory != musicDirectory:
            currentDirectory = os.path.dirname(currentDirectory)
            selected = 0
            scroll = 0

    elif key == ord("q"):
        return False

    return True


def main(stdscr):
    global selected, scroll

    curses.curs_set(0)
    stdscr.keypad(True)
    stdscr.timeout(200)

    getSongs()

    running = True

    while running:

        player.update()

        getSongs()

        if selected >= len(songs):
            selected = max(0, len(songs) - 1)

        drawInterface(stdscr)

        key = stdscr.getch()

        if key != -1:
            running = handleInput(stdscr, key)

    player.close()


if __name__ == "__main__":
    curses.wrapper(main)
