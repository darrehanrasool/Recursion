# Program 15: Generate all distinct permutations of a string using recursion

def permutations(s, current="", seen=None):
    # initialize set on first call to track already printed permutations
    if seen is None:
        seen = set()
    # base case: all characters used, print if not seen before
    if len(s) == 0:
        if current not in seen:
            seen.add(current)
            print(current)
        return
    # recursive case: try picking each character at index 0..len(s)-1
    pick_char(s, 0, current, seen)


def pick_char(s, i, current, seen):
    # base case: all character positions have been tried
    if i == len(s):
        return
    # take character at index i and recurse on the remaining string
    permutations(s[:i] + s[i + 1:], current + s[i], seen)
    # recursive case: move to the next character index
    pick_char(s, i + 1, current, seen)


# test with distinct characters, repeated characters, and single character
print("Permutations of 'abc':")
permutations("abc")

print("\nDistinct permutations of 'aab':")
permutations("aab")

print("\nPermutations of 'x':")
permutations("x")
