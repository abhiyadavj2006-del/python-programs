# 09_memoization_fibonacci.py
# Topic: Functions - memoization with functools.lru_cache
# This program computes Fibonacci numbers with recursion, but
# caches every result so each value is computed only once.
# Without the cache, fib(30) would take millions of calls.

from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n):
    """Return the nth Fibonacci number (fib(0)=0, fib(1)=1)."""
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


print("fib(10) =", fib(10))
print("fib(30) =", fib(30))
print("Cache info:", fib.cache_info())

# Sample run:
#   $ python3 09_memoization_fibonacci.py
#   Output:
#   fib(10) = 55
#   fib(30) = 832040
#   Cache info: CacheInfo(hits=29, misses=31, maxsize=None, currsize=31)
