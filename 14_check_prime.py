# Program 14: Check whether an integer greater than 1 is prime using recursion

def is_prime(n, divisor=2):
    # numbers <= 1 are not prime
    if n <= 1:
        return False
    # base case 1: no divisor found up to sqrt(n), so n is prime
    if divisor * divisor > n:
        return True
    # base case 2: n is divisible by current divisor, so not prime
    if n % divisor == 0:
        return False
    # recursive case: check the next possible divisor
    return is_prime(n, divisor + 1)


# test with smallest prime (2), a prime, and a composite number
print("Is 2 prime?", is_prime(2))
print("Is 17 prime?", is_prime(17))
print("Is 18 prime?", is_prime(18))
