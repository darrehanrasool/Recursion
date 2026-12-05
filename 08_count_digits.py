# Program 8: Count the number of digits in an integer using recursion (0 is 1 digit)

def count_digits(n):
    # convert negative number to positive first
    if n < 0:
        return count_digits(-n)
    # base case: single-digit numbers (0 to 9) have 1 digit
    if n < 10:
        return 1
    # recursive case: count 1 for the last digit plus digits in n // 10
    return 1 + count_digits(n // 10)


# test with multi-digit, negative, and zero inputs
print("Digits in 98765:", count_digits(98765))
print("Digits in -42:", count_digits(-42))
print("Digits in 0:", count_digits(0))
