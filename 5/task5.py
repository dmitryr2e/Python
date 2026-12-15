import math
import sys

w, h, s = map(int, sys.stdin.readline().split())
n = int(sys.stdin.readline())

pts = []
for i in range(n):
    x, y = map(int, sys.stdin.readline().split())
    k = x // s
    y_key = y if k % 2 == 0 else -y
    pts.append((k, y_key, x, y))

pts.sort()

ans = 0.0
for i in range(1, n):
    ans += math.hypot(pts[i][2] - pts[i - 1][2], pts[i][3] - pts[i - 1][3])

print(ans)
