import os
import sys
from math import gcd, isqrt, prod

# Sieve of Eratosthenes for the primes below 10000, built once at start.
_B = 10000
_bs = bytearray(b"\x01") * _B
_bs[0:2] = b"\x00\x00"
for _i in range(2, 100):
    if _bs[_i]:
        _bs[_i * _i:_B:_i] = b"\x00" * len(_bs[_i * _i:_B:_i])
PRIMES = [i for i in range(_B) if _bs[i]]
# Primorial: one gcd against this strips every distinct prime factor
# below 10000 at once, in C, instead of a Python trial-division loop.
PRIMORIAL = prod(PRIMES)
# Deterministic Miller-Rabin bases for every integer below 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """Pollard-Brent rho: a nontrivial divisor of composite n."""
    c = 2
    while True:
        y = 2
        r = 1
        g = 1
        while g == 1 and r <= 1 << 21:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                lim = 128 if r - k > 128 else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += lim
            r *= 2
        if g == n:
            # Both factors collided inside one batch: replay it slowly.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if 1 < g < n:
            return g
        c += 1


def factor(n, out):
    if n == 1:
        return
    if n < 100000000:
        # No prime factor below 10000 remains, and a composite with all
        # factors >= 10000 would exceed 10007^2 > 10^8: n is prime.
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, out)
        factor(r, out)
        return
    if is_prime(n):
        out.append(n)
        return
    # Perfect cube shortcut (prime cubes would otherwise cost a rho run).
    r = round(n ** (1.0 / 3.0))
    while r * r * r > n:
        r -= 1
    while (r + 1) * (r + 1) * (r + 1) <= n:
        r += 1
    if r * r * r == n:
        factor(r, out)
        factor(r, out)
        factor(r, out)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def solve_one(n):
    out = []
    while n > 1:
        g = gcd(n, PRIMORIAL)
        if g == 1:
            break
        m = g
        fg = []
        for p in PRIMES:
            if p * p > m:
                break
            while m % p == 0:
                fg.append(p)
                m //= p
        if m > 1:
            fg.append(m)
        while n % g == 0:
            n //= g
            out.extend(fg)
    if n > 1:
        factor(n, out)
    out.sort()
    return " ".join(map(str, out))


def main():
    if os.path.isdir("/input"):
        name = os.listdir("/input")[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
    else:
        name = "sample.in"
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    nums = nums[1:1 + nums[0]] if nums else []
    cache = {}
    lines = []
    for n in nums:
        line = cache.get(n)
        if line is None:
            line = solve_one(n)
            cache[n] = line
        lines.append(line)
    text = "\n".join(lines) + ("\n" if lines else "")
    if os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        stem = name.rsplit(".", 1)[0]
        with open(os.path.join("/output", stem + ".out"), "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
