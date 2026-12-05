# Program 6: Find the GCD of two non-negative integers using recursive Euclidean algorithm

def gcd(a, b):
    # base case: when second number is 0, first number is the GCD
    if b == 0:
        return a
    # recursive case: replace (a, b) with (b, a % b)
    return gcd(b, a % b)


# test with normal and zero-boundary inputs
print("GCD of 48 and 18:", gcd(48, 18))
print("GCD of 15 and 0:", gcd(15, 0))
print("GCD of 17 and 13:", gcd(17, 13))
