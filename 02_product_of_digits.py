# Program 2: Find the product of all digits of a non-negative integer using recursion

def product_of_digits(n):
    # base case: single-digit number is its own digit product
    if n < 10:
        return n
    # recursive case: multiply last digit by product of remaining digits
    return (n % 10) * product_of_digits(n // 10)


# test with multi-digit, zero-containing, and boundary inputs
print("Product of digits of 234:", product_of_digits(234))
print("Product of digits of 507:", product_of_digits(507))
print("Product of digits of 0:", product_of_digits(0))
