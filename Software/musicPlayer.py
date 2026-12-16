
from just_playback import Playback
from playlist import Playlist


class MusicPlayer:

    def __init__(self):

        self.playback = Playback()
        self.playlist = Playlist()

        self.currentSong = None
        self.started = False

        self.volume = 0.8

        self.playback.set_volume(self.volume)


    def play(self, path):

        self.playlist.setCurrent(path)
        self.loadTrack(path)


    def loadTrack(self, path):

        try:
            self.playback.load_file(path)
            self.playback.set_volume(self.volume)
            self.playback.play()

            self.currentSong = path
            self.started = True

            return True

        except Exception as error:
            print(error)
            return False


    def pause(self):

        self.playback.pause()


    def resume(self):

        self.playback.resume()


    def stop(self):

        self.playback.stop()

        self.started = False
        self.currentSong = None


    def next(self):

        path = self.playlist.nextTrack()

        if path is None:
            self.stop()
            return

        self.loadTrack(path)


    def update(self):

        # Detect when a song finishes naturally
        if self.started and not self.playback.active:

            self.started = False
            self.next()


    def getPosition(self):

        return self.playback.curr_pos


    def getDuration(self):

        return self.playback.duration


    def getProgress(self):

        duration = self.getDuration()

        if duration <= 0:
            return 0

        return self.getPosition() / duration


    def seek(self, position):

        self.playback.seek(position)


    def setVolume(self, volume):

        self.volume = max(0.0, min(1.0, volume))
        self.playback.set_volume(self.volume)


    def close(self):

        self.playback.close()
