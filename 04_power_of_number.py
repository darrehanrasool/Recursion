# Program 4: Calculate a raised to the power b without using ** operator

def power(a, b):
    # base case: any number raised to power 0 is 1
    if b == 0:
        return 1
    # recursive case: multiply a by a^(b - 1)
    return a * power(a, b - 1)


# test with standard and zero-exponent inputs
print("2^5 =", power(2, 5))
print("7^0 =", power(7, 0))
print("3^4 =", power(3, 4))
