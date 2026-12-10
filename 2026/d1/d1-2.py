ids = {}

with open("input.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        ids[line] = ids.get(line, 0) + 1

top = sorted(ids, key=ids.get)[:3]

print(top, int(top[0]) * int(top[1]) * int(top[2]))

