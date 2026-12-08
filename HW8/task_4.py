def rotation_index(arr):
    if not arr:
        return -1

    left = 0
    right = len(arr) - 1
    while left < right:
        mid = (left + right) // 2
        if arr[mid] > arr[right]:
            left = mid + 1
        elif arr[mid] < arr[right]:
            right = mid
        else:
            if arr[right - 1] > arr[right]:
                return right
            right -= 1
    return left


print(rotation_index([4, 5, 1, 2, 3]))
print(rotation_index([1, 1, 2, 1]))
print(rotation_index([1, 2, 3]))
