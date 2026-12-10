# 03_functools_lru_cache.py
# Topic: Advanced Functions - caching expensive calls
# This program shows lru_cache on a function that counts how
# many times it really runs: the second call with the same
# arguments comes from the cache, so the counter does not move.

from functools import lru_cache

calls = 0


@lru_cache(maxsize=None)
def slow_power(base, exponent):
    """A pretend-expensive power function that counts its calls."""
    global calls
    calls += 1
    return base ** exponent


print("slow_power(2, 10) =", slow_power(2, 10))
print("Calls so far:", calls)
print("slow_power(2, 10) again =", slow_power(2, 10))
print("Calls so far (unchanged - served from cache):", calls)
print("slow_power(3, 4) =", slow_power(3, 4))
print("Calls so far:", calls)
print("Cache info:", slow_power.cache_info())

# Sample run:
#   $ python3 03_functools_lru_cache.py
#   Output:
#   slow_power(2, 10) = 1024
#   Calls so far: 1
#   slow_power(2, 10) again = 1024
#   Calls so far (unchanged - served from cache): 1
#   slow_power(3, 4) = 81
#   Calls so far: 2
#   Cache info: CacheInfo(hits=1, misses=2, maxsize=None, currsize=2)
