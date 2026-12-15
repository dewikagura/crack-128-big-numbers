# Crack 128 Big Numbers: Fastest Python Factorer

[![competition](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/dewikagura/crack-128-big-numbers/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/dewikagura/crack-128-big-numbers/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Pure-Python prime factorization for batches of up to 128 integers below
2^62, scored on least CPU time. `main.py` reads the single file in
`/input/` and writes sorted prime factors, one line per number, to
`/output/`.

Approach: one primorial GCD strips every distinct prime factor below
10000 in C instead of a Python trial-division loop; deterministic
Miller-Rabin (seven bases, exact below 2^64) decides primality so
strong pseudoprimes and Carmichael numbers cannot slip through;
perfect squares and cubes shortcut around Pollard-Brent rho, which
runs with batch GCD every 128 steps and deterministic restarts.
Duplicate inputs are cached. Standard library only, deterministic
output bytes across runs.

Verified against all four public examples in the competition kit
(byte-identical) and a 128-number stress batch including hard
31-bit semiprimes, prime powers, pseudoprimes and duplicates.
