def naive(a, b, c, ys):
    n = 0
    for y in ys:
        r = 1
        for _ in range(y):
            r = r * a % b
        if r == c:
            n += 1
    return n


def fastpow(a, b, c, ys):
    return sum(pow(a, y, b) == c for y in ys)


def iterative(a, b, c, ys):
    r = 1
    n = 0
    for y in range(b):
        if r == c and y in ys:
            n += 1
        r = r * a % b
    return n


def sparse(b):
    return {i * (b - 1) // 499 for i in range(500)}


def count_naive(a: int, b: int, c: int) -> int:
    return naive(a, b, c, range(b))


def count_fastpow(a: int, b: int, c: int) -> int:
    return fastpow(a, b, c, range(b))


def count_iter(a: int, b: int, c: int) -> int:
    return iterative(a, b, c, range(b))


def count_sp_naive(a: int, b: int, c: int) -> int:
    return naive(a, b, c, sparse(b))


def count_sp_fastpow(a: int, b: int, c: int) -> int:
    return fastpow(a, b, c, sparse(b))


def count_sp_iter(a: int, b: int, c: int) -> int:
    return iterative(a, b, c, sparse(b))


def neighbors(p):
    a, b, c = p
    qs = []
    for d in (-1, 1):
        qs.append(((a + d) % b, b, c))
        qs.append((a, b, (c + d) % b))
        if b + d >= 2:
            qs.append((a % (b + d), b + d, c % (b + d)))
    return qs


def sensitivity(p, q, count=count_iter):
    d = max(abs(x - y) / max(abs(x), 1) for x, y in zip(p, q))
    if d == 0:
        return None
    n = count(*p)
    return abs(count(*q) - n) / max(n, 1) / d


def kappa(p, count=count_iter):
    k = 0
    for q in neighbors(p):
        s = sensitivity(p, q, count)
        if s is not None:
            k = max(k, s)
    return k
