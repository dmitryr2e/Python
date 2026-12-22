n = int(input())
temps = list(map(int, input().split()))

cur = 0
ans = 0
for t in temps:
    if t > 0:
        cur += 1
        if cur > ans:
            ans = cur
    else:
        cur = 0

print(ans)
