def min_max(arr, low, high):
    """
    Returns (minimum, maximum) using Divide and Conquer
    Time Complexity: O(n)
    """

    # Base Case: Only one element
    if low == high:
        return arr[low], arr[low]

    # Base Case: Two elements
    if high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    # Divide
    mid = (low + high) // 2

    left_min, left_max = min_max(arr, low, mid)
    right_min, right_max = min_max(arr, mid + 1, high)

    # Combine
    minimum = min(left_min, right_min)
    maximum = max(left_max, right_max)

    return minimum, maximum


# ---------------- Main Program ---------------- #

arr = [45, 12, 89, 34, 67, 23, 90, 11, 56, 78]

minimum, maximum = min_max(arr, 0, len(arr) - 1)

print("Array:", arr)
print("Minimum Element:", minimum)
print("Maximum Element:", maximum)