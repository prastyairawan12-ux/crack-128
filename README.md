# Crack 128 Big Numbers: Fastest Python Factorer

[![Bounty](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) [![Rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/prastyairawan12-ux/crack-128/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) [![Reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/prastyairawan12-ux/crack-128/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Factors batches of up to 128 integers (each at most 2^62 - 1) into
primes, fastest wins. Strategy: trial division by primes up to 100,
deterministic Miller-Rabin for 64-bit integers, an integer-square-root
shortcut for squares, and Pollard's rho with Brent cycle search and
batched gcd for the hard semiprimes.

## Run it

```bash
python3 main.py < sample.txt
```

In the grader it reads the single `/input/<id>.in` file and writes
`/output/<id>.out`, one line of space-separated prime factors per
input number, in non-decreasing order.

Bounty: https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb
