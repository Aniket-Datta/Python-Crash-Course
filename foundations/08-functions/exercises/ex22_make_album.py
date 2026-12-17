# tracks is optional: only add it to the dict when it was given
def make_album(artist, title, tracks=None):
    album = {"artist": artist, "title": title}
    if tracks:
        album["tracks"] = tracks
    return album


print(make_album("Adele", "21"))
print(make_album("Daft Punk", "Discovery", 14))
print(make_album("Queen", "Jazz", 13))
