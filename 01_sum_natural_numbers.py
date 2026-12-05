# Program 1: Calculate the sum of the first N natural numbers using recursion

def sum_natural(n):
    # base case: sum of 0 or fewer natural numbers is 0
    if n <= 0:
        return 0
    # recursive case: add n to the sum of first (n - 1) numbers
    return n + sum_natural(n - 1)


# test with normal and boundary inputs
print("Sum of first 5 natural numbers:", sum_natural(5))
print("Sum of first 1 natural number:", sum_natural(1))
print("Sum of first 0 natural numbers:", sum_natural(0))
