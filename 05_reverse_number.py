# Program 5: Reverse the digits of a non-negative integer using recursion

def reverse_number(n, rev=0):
    # base case: when no digits remain, return the reversed value
    if n == 0:
        return rev
    # extract last digit and append it to rev
    last_digit = n % 10
    # recursive case: shift rev left by one place and process remaining digits
    return reverse_number(n // 10, rev * 10 + last_digit)


# test with normal and boundary inputs
print("Reverse of 12345:", reverse_number(12345))
print("Reverse of 100:", reverse_number(100))
print("Reverse of 0:", reverse_number(0))
