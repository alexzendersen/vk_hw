def longest_palindrome(s):
    n = len(s)
    dp = [[False] * n for _ in range(n)]
    best_start = best_length = 0

    for length in range(1, n + 1):
        for left in range(n - length + 1):
            right = left + length - 1
            dp[left][right] = s[left] == s[right] and (
                length <= 2 or dp[left + 1][right - 1]
            )
            if dp[left][right] and length > best_length:
                best_start = left
                best_length = length

    return s[best_start:best_start + best_length]


print(longest_palindrome("babad"))
print(longest_palindrome("cbbd"))
