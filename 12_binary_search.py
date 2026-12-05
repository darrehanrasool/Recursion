# Program 12: Implement recursive binary search on a sorted list

def binary_search(arr, target, low, high):
    # base case 1: search range is empty, target not found
    if low > high:
        return -1
    # find the middle index
    mid = (low + high) // 2
    # base case 2: target found at mid
    if arr[mid] == target:
        return mid
    # recursive case: search left half if target is smaller
    if target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    # recursive case: search right half if target is larger
    return binary_search(arr, target, mid + 1, high)


# test with present element, absent element, and empty list
nums = [2, 5, 8, 12, 16, 23, 38]
print("Index of 16:", binary_search(nums, 16, 0, len(nums) - 1))
print("Index of 10:", binary_search(nums, 10, 0, len(nums) - 1))
print("Index in empty list:", binary_search([], 5, 0, -1))
