# 14_prime_numbers_upto_n.py
# Topic: Loops - nested loops with a primality test
# This program prints all prime numbers from 2 up to n.

n = 30  # change this value to try your own input

primes = []
for num in range(2, n + 1):
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(num)

print("Prime numbers up to", n, ":")
print(primes)
print("Count:", len(primes))

# Sample run:
#   $ python3 14_prime_numbers_upto_n.py
#   Output:
#   Prime numbers up to 30 :
#   [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
#   Count: 10
