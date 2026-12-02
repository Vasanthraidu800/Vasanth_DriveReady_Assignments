# Output:
# Without cache: fib(35) took much longer than the cached version
# With custom cache: fib(35) is fast
# With lru_cache: fib(100) = 354224848179261915075

import time
from functools import lru_cache


def fib_uncached(n):
    if n <= 1:
        return n
    return fib_uncached(n - 1) + fib_uncached(n - 2)


# Own cache decorator

def cache(func):
    saved = {}

    def wrapper(n):
        if n not in saved:
            saved[n] = func(n)
        return saved[n]

    return wrapper


@cache
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


start = time.perf_counter()
uncached_result = fib_uncached(35)
uncached_time = time.perf_counter() - start
print(f"Without cache: fib(35) took {uncached_time:.4f} seconds")

start = time.perf_counter()
custom_result = fib(35)
custom_time = time.perf_counter() - start
print(f"With cache: fib(35) took {custom_time:.4f} seconds")
print("With cache: fib(100) =", fib(100))


@lru_cache(maxsize=None)
def fib_lru(n):
    if n <= 1:
        return n
    return fib_lru(n - 1) + fib_lru(n - 2)


print("With functools.lru_cache: fib(100) =", fib_lru(100))
assert uncached_result == custom_result == 9227465
assert fib_lru(100) == 354224848179261915075
