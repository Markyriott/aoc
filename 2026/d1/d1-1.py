# First try
#
# ids = {}
# commonList = [0,0,0]
# commonSet = set()
# 
# 
# with open("input.txt", "r", encoding="utf-8") as f:
#     for l in f:
#         line = l.strip()
#         ids[line] = ids.get(line, 0) + 1
# 
#         for i in range(len(commonList)):
#             if commonList[i] == 0:
#                 commonList[i] = line
#                 commonSet.add(line)
#             elif line not in commonSet and ids[commonList[i]] < ids[line]:
#                 commonSet.discard(commonList[i])
#                 commonList[i] = line
#                 commonSet.add(line)
# 
# print(commonList, int(commonList[0]) * int(commonList[1]) * int(commonList[2]))


ids = {}

with open("input.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        ids[line] = ids.get(line, 0) + 1

top = sorted(ids, key=ids.get, reverse=True)[:3]
print(top, int(top[0]) * int(top[1]) * int(top[2]))

