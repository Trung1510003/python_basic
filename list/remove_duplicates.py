lists = list(map(int, input().split()))
lists.sort()
first = lists[0]
print(lists)
index = 1
for i in lists[1:]:
    if i == first:
        lists.pop(index)
    else:
        first = lists[index]
        index += 1
print(lists)