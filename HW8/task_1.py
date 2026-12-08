def max_subarray_sum(arr, k):
    if not 1 <= k <= len(arr):
        raise ValueError("k должно быть от 1 до длины массива")

    prefix = [0]
    for num in arr:
        prefix.append(prefix[-1] + num)

    best = prefix[k]
    for right in range(k + 1, len(prefix)):
        best = max(best, prefix[right] - prefix[right - k])
    return best


print(max_subarray_sum([2, -1, 5, 3, -2], 2))
print(max_subarray_sum([-4, -2, -5], 2))
