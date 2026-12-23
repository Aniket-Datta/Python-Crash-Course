# A property can summarise a list held on the object
class Playlist:
    def __init__(self, songs):
        self.songs = songs            # each song is (title, minutes)

    @property
    def total_minutes(self):
        return sum(minutes for _, minutes in self.songs)


p = Playlist([("Song A", 3), ("Song B", 4), ("Song C", 5)])
print(p.total_minutes)   # 12
