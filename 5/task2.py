n = int(input())
nums = list(map(int, input().split()))

nums.sort(key=lambda x: abs(x) * 2 + (x > 0))

print(*nums)
