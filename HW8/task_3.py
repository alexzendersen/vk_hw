def longest_balanced_subarray(nums):
    first_index = {0: -1}
    balance = 0
    best = 0
    for i, num in enumerate(nums):
        balance += 1 if num == 1 else -1
        if balance in first_index:
            best = max(best, i - first_index[balance])
        else:
            first_index[balance] = i
    return best


print(longest_balanced_subarray([1, 1, 0, 0, 1]))
print(longest_balanced_subarray([0, 0]))
