import os
import sys
from math import gcd, isqrt

# Small primes for trial division (all primes <= 100).
SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
         59, 61, 67, 71, 73, 79, 83, 89, 97)

# Deterministic Miller-Rabin bases for n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    # Caller guarantees n has no prime factor <= 100 (trial division and
    # Pollard splits preserve that), so Miller-Rabin alone decides.
    if n < 2:
        return False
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


def pollard_brent(n):
    """Return a nontrivial factor of composite n (Brent cycle search,
    batched gcd)."""
    if n % 2 == 0:
        return 2
    y = 2
    c = 1
    m = 256
    while True:
        g = 1
        r = 1
        q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > m:
                    lim = m
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            # Backtrack one step at a time to isolate the factor.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g == n:
                # Degenerate polynomial; retry with the next constant.
                y = 2
                c += 1
                q = 1
                continue
        return g


def factor_into(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        factor_into(r, out)
        factor_into(r, out)
        return
    d = pollard_brent(n)
    factor_into(d, out)
    factor_into(n // d, out)


def solve_numbers(nums):
    lines = []
    for x in nums:
        facs = []
        n = x
        for p in SMALL:
            if p * p > n:
                break
            while n % p == 0:
                facs.append(p)
                n //= p
        if n > 1:
            factor_into(n, facs)
        facs.sort()
        lines.append(" ".join(map(str, facs)))
    return lines


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read().split()
        nums = list(map(int, data[1:1 + int(data[0])])) if data else []
        out = "\n".join(solve_numbers(nums)) + "\n"
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, name[:-3] + ".out")
        with open(out_path, "w") as fh:
            fh.write(out)
        os.chmod(out_path, 0o644)
    else:
        data = sys.stdin.buffer.read().split()
        nums = list(map(int, data[1:1 + int(data[0])])) if data else []
        sys.stdout.write("\n".join(solve_numbers(nums)) + "\n")


if __name__ == "__main__":
    main()
