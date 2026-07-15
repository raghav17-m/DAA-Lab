def interpolation_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high and target >= arr[low] and target <= arr[high]:

        if low == high:
            if arr[low] == target:
                return low
            return -1

        if arr[high] == arr[low]:
            return -1

        pos = low + ((target - arr[low]) * (high - low)) // (arr[high] - arr[low])

        if arr[pos] == target:
            return pos
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1

    return -1


# Existing sorted array
arr = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

target = int(input("Enter the element to search: "))

result = interpolation_search(arr, target)

print("Array:", arr)

if result != -1:
    print(f"Element {target} found at index {result}")
else:
    print(f"Element {target} not found in the array")