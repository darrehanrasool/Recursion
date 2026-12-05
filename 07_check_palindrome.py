# Program 7: Check whether a given string is a palindrome (case-sensitive) using recursion

def is_palindrome(s):
    # base case: empty string or single character is always a palindrome
    if len(s) <= 1:
        return True
    # if first and last characters differ, it is not a palindrome
    if s[0] != s[-1]:
        return False
    # recursive case: check the substring without first and last characters
    return is_palindrome(s[1:-1])


# test with palindrome, case-sensitive mismatch, and empty string
print("Is 'radar' a palindrome?", is_palindrome("radar"))
print("Is 'Radar' a palindrome?", is_palindrome("Radar"))
print("Is '' a palindrome?", is_palindrome(""))
