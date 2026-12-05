# Program 9: Find the sum of all elements in a list using recursion (without built-in sum)

def list_sum(arr):
    # base case: an empty list has sum 0
    if len(arr) == 0:
        return 0
    # recursive case: add first element to the sum of the rest of the list
    return arr[0] + list_sum(arr[1:])


# test with non-empty and empty lists
print("Sum of [10, 20, 30, 40]:", list_sum([10, 20, 30, 40]))
print("Sum of [-5, 12, 3]:", list_sum([-5, 12, 3]))
print("Sum of []:", list_sum([]))
