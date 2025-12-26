target = int(input())
nums = list(map(int, input().split()))
var = {}
num = 0
for i in nums:
    x = target - i
    if x in var:
        print([var[x], num])
        break
    var[i] = num
    num+=1