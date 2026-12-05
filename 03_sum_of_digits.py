# Program 3: Calculate the sum of the digits of an integer using recursion

def sum_of_digits(n):
    # handle negative numbers by converting to positive
    if n < 0:
        return sum_of_digits(-n)
    # base case: single-digit number returns itself
    if n < 10:
        return n
    # recursive case: add last digit to sum of remaining digits
    return (n % 10) + sum_of_digits(n // 10)


# test with positive, negative, and zero inputs
print("Sum of digits of 1234:", sum_of_digits(1234))
print("Sum of digits of -456:", sum_of_digits(-456))
print("Sum of digits of 0:", sum_of_digits(0))
