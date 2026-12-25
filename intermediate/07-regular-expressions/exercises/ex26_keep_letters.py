# [^...] matches any character that is NOT in the set
import re

messy = "He!!o, w0rld... th1s is me$$y"
clean = re.sub(r"[^a-zA-Z ]", "", messy)
print(clean)   # Heo wrld ths is mey
