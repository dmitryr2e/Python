import sys

n = int(sys.stdin.readline())
v = list(map(int, sys.stdin.readline().split()))

min_v = v[n - 1]
ans = 0
for i in range(n - 2, -1, -1):
    if v[i] < min_v:
        min_v = v[i]
    ans += v[i] - min_v

print(ans)
