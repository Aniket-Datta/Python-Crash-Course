# pop() takes the last song, insert(0, ...) puts it at the front
playlist = ["Song A", "Song B", "Song C", "Song D"]
print("Before:", playlist)

last_song = playlist.pop()
playlist.insert(0, last_song)

print("After:", playlist)
