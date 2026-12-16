# .replace(old, new) swaps text; removesuffix drops the ending
filename = "monthly_sales_report.txt"

name = filename.removesuffix(".txt")   # drop .txt
name = name.replace("_", " ")          # _ becomes space
title = name.title()                   # Title Case

print(f"{filename} -> {title}")
