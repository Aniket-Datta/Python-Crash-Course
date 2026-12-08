class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, title):
        self.songs.append(title)
        print("Added:", title)

    def remove_song(self, title):
        if title in self.songs:
            self.songs.remove(title)
            print("Removed:", title)
        else:
            print("Not found:", title)

    def show(self):
        print("Playlist:", self.name)
        for i, song in enumerate(self.songs, start=1):
            print(f" {i}. {song}")


pl = Playlist("Focus")
pl.add_song("Lo-fi Beat")
pl.add_song("Piano Loop")
pl.add_song("Rain Sounds")
pl.remove_song("Piano Loop")
pl.show()
