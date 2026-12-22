n, m = map(int, input().split())

nums = list(range(1, n + 1))
for i in range(m):
    a, b = map(int, input().split())
    nums[a - 1], nums[b - 1] = nums[b - 1], nums[a - 1]

print(*nums)
