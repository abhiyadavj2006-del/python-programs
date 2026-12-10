# 01_sieve_of_eratosthenes.py
# Topic: Math and Number Theory - Sieve of Eratosthenes
# This program finds all primes up to n with the sieve: cross
# out the multiples of each prime, and what is left is prime.

def sieve(n):
    """Return all prime numbers up to n."""
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            for multiple in range(i * i, n + 1, i):
                is_prime[multiple] = False
    return [i for i, prime in enumerate(is_prime) if prime]


n = 50  # change this value to try your own input

print("Primes up to", n, ":")
print(sieve(n))

# Sample run:
#   $ python3 01_sieve_of_eratosthenes.py
#   Output:
#   Primes up to 50 :
#   [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
