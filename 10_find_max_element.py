# Program 10: Find the largest element in a non-empty list using recursion (without built-in max)

def find_max(arr):
    # base case: a single-element list has that element as its maximum
    if len(arr) == 1:
        return arr[0]
    # recursive case: find the maximum of the remaining elements
    rest_max = find_max(arr[1:])
    # compare first element with the maximum of the rest
    if arr[0] > rest_max:
        return arr[0]
    return rest_max


# test with multi-element and single-element lists
print("Max of [3, 17, 9, 42, 5]:", find_max([3, 17, 9, 42, 5]))
print("Max of [-10, -3, -25]:", find_max([-10, -3, -25]))
print("Max of [7]:", find_max([7]))
