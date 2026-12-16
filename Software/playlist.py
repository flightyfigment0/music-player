
import random


class Playlist:

    def __init__(self):

        self.tracks = []
        self.currentIndex = -1

        self.shuffle = False
        self.repeat = "off"


    def add(self, path):

        self.tracks.append(path)


    def remove(self, index):

        if index < 0 or index >= len(self.tracks):
            return

        self.tracks.pop(index)

        if index < self.currentIndex:
            self.currentIndex -= 1

        elif index == self.currentIndex:
            self.currentIndex = -1


    def setCurrent(self, path):

        if path not in self.tracks:
            self.add(path)

        self.currentIndex = self.tracks.index(path)


    def getCurrent(self):

        if self.currentIndex == -1:
            return None

        if not self.tracks:
            return None

        return self.tracks[self.currentIndex]


    def nextTrack(self):

        if not self.tracks:
            return None

        if self.currentIndex == -1:
            self.currentIndex = 0
            return self.getCurrent()

        if self.repeat == "one":
            return self.getCurrent()

        if self.shuffle:

            if len(self.tracks) == 1:
                return self.getCurrent()

            choices = [
                i for i in range(len(self.tracks))
                if i != self.currentIndex
            ]

            self.currentIndex = random.choice(choices)

        else:

            nextIndex = self.currentIndex + 1

            if nextIndex >= len(self.tracks):

                if self.repeat == "all":
                    nextIndex = 0

                else:
                    return None

            self.currentIndex = nextIndex

        return self.getCurrent()


    def toggleShuffle(self):

        self.shuffle = not self.shuffle


    def toggleRepeat(self):

        modes = ["off", "all", "one"]

        index = modes.index(self.repeat)
        self.repeat = modes[(index + 1) % len(modes)]
