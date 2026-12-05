# Program 13: Generate all subsequences of a string including the empty subsequence

def subsequences(s, current=""):
    # base case: when string is empty, return the built subsequence
    if len(s) == 0:
        return [current]
    # recursive case 1: include the first character
    with_char = subsequences(s[1:], current + s[0])
    # recursive case 2: exclude the first character
    without_char = subsequences(s[1:], current)
    # combine both lists of subsequences
    return with_char + without_char


# test with a 3-character string and an empty string
print("Subsequences of 'abc':", subsequences("abc"))
print("Subsequences of '':", subsequences(""))
