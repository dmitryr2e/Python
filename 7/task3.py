n, m = map(int, input().split())
path = list(map(int, input().split()))

mat = []
for i in range(n):
    mat.append([0] * n)

for i in range(m - 1):
    u = path[i] - 1
    v = path[i + 1] - 1
    mat[u][v] = 1
    mat[v][u] = 1

for row in mat:
    print(*row)
