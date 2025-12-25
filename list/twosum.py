#this file is solve for two sum problem in leetcode
target = int(input())
flag = 0
nums = list(map(int, input().split()))
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] + nums[j] == target:
            print(i, j)
            flag = 1
            break   
        if flag == 1:
            break
