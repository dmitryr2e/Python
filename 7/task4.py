import sys

n = int(sys.stdin.readline())
v = list(map(int, sys.stdin.readline().split()))

if n <= 1:
    print(0)
else:
    pref = [0] * n
    pref[0] = v[0]
    for i in range(1, n):
        pref[i] = min(pref[i - 1], v[i])

    suf = [0] * n
    suf[n - 1] = v[n - 1]
    for i in range(n - 2, -1, -1):
        suf[i] = min(suf[i + 1], v[i])

    ans = 0
    for i in range(n - 1):
        in_flow = v[0] if i == 0 else pref[i - 1]
        out_flow = suf[i + 1]
        if in_flow > out_flow and v[i] > out_flow:
            ans += v[i] - out_flow

    print(ans)
