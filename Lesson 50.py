#Take a number input from the user and check if it is prime
import math

def is_prime(num):
    if num <= 1:
        return False
    if num == 2:
        return True 
    if num % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(num)) + 1, 2):
        if num % i == 0:
            return False
    return True 
try:
    user_input = int(input("Enter an integer to check if it is prime: "))
    if is_prime(user_input):
        print(f"{user_input} is a prime number!")
    else:
        print(f"{user_input} is NOT a prime number.")
except ValueError:
    print("Please enter a valid integer.")
#Implementation of Sieve of Eratosthenes
def sieve_of_eratosthenes(limit):
    prime_flags = [True] * (limit + 1)
    prime_flags[0] = prime_flags[1] = False

    for p in range(2, int(limit**0.5) + 1):
        if prime_flags[p]:
            for i in range(p * p, limit + 1, p):
                prime_flags[i] = False
    primes = [num for num, is_prime in enumerate(prime_flags) if is_prime]
    return primes
limit_val = 100
print(f"Prime numbers up to {limit_val}:")
print(sieve_of_eratosthenes(limit_val))
#Implementation of Sieve of Eratosthenes for a given range
def sieve_range(low, high):
    if low > high:
        return []
    prime_flags = [True] * (high + 1)
    if high >= 0:
        prime_flags[0] = False
    if high >= 1:
        prime_flags[1] = False
    for p in range(2, int(high**0.5) + 1):
        if prime_flags[p]:
            for i in range(p * p, high + 1, p):
                prime_flags[i] = False
    primes_in_range = [num for num in range(low, high + 1) if prime_flags[num]]
    return primes_in_range
if __name__ == "__main__":
    lower_bound = 20
    upper_bound = 80
    print(f"Generating prime numbers between {lower_bound} and {upper_bound}:")
    range_result = sieve_range(lower_bound, upper_bound)
    print(range_result)