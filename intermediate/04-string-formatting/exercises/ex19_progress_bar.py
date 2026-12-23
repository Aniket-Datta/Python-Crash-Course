# A text progress bar built from repeated characters
percent = 60
width = 10
filled = percent * width // 100        # how many blocks are done
bar = "#" * filled + "-" * (width - filled)
print(f"[{bar}] {percent}%")   # [######----] 60%
