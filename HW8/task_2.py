def count_subarrays(nums, k):
    counts = {0: 1}
    total = 0
    result = 0
    for num in nums:
        total += num
        result += counts.get(total - k, 0)
        counts[total] = counts.get(total, 0) + 1
    return result


print(count_subarrays([1, 1, 1], 2))
print(count_subarrays([1, -1, 0], 0))
