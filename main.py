LINE = 'It is 3 PM, I am holding only your coffee ring, and the spreadsheet is winning; refill me before we both start typing in lowercase.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
