def longest_increasing_run(arr):
    if not arr:
        return 0

    current = longest = 1
    for i in range(1, len(arr)):
        if arr[i] > arr[i - 1]:
            current += 1
        else:
            current = 1
        longest = max(longest, current)

    return longest


print(longest_increasing_run([3, 2, 8, 9, 5, 10]))
print(longest_increasing_run([1, 2, 7, 9, 0, 10]))
print(longest_increasing_run([8, 8, 8, 8]))
