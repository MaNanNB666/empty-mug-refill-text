LINE = "hey. 3pm. i'm bone-dry, you're running on fumes, and that spreadsheet can smell weakness — refill me before we both crash."

assert 0 < len(LINE) < 140, len(LINE)
print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
