import random
import sys


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        if a >= n:
            break
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    while True:
        x = random.randrange(2, n)
        y = x
        c = random.randrange(1, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d


def get_divs(n):
    factors = {}
    stack = [n]
    while stack:
        cur = stack.pop()
        if cur == 1:
            continue
        if is_prime(cur):
            factors[cur] = factors.get(cur, 0) + 1
        else:
            d = pollard(cur)
            stack.append(d)
            stack.append(cur // d)
    divs = [1]
    for p, cnt in factors.items():
        new_divs = []
        mult = 1
        for _ in range(cnt + 1):
            for d in divs:
                new_divs.append(d * mult)
            mult *= p
        divs = new_divs
    return divs


def can_two(n, m):
    if n > m:
        n, m = m, n
    low = (n + 1) // 2
    high = n - 1
    for target in ((n * m - 1) // 2, (n * m + 1) // 2):
        if n <= 5000:
            for r in range(low, high + 1):
                if target % r == 0 and target // r < m:
                    return True
        else:
            for d in get_divs(target):
                if low <= d <= high and target // d < m:
                    return True
    return False


data = sys.stdin.read().split()
t = int(data[0])
idx = 1
res = []
for _ in range(t):
    n = int(data[idx])
    m = int(data[idx + 1])
    idx += 2
    if n % 2 == 0 or m % 2 == 0 or n == 1 or m == 1:
        res.append("1")
    elif can_two(n, m):
        res.append("2")
    else:
        res.append("3")

print("\n".join(res))
