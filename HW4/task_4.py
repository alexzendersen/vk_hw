def min_max_product(arr):
    if len(arr) == 0 or arr[0] is None:
        return None

    min_val = arr[0]
    i = 1
    while i < len(arr) and arr[i] is not None:
        min_val = arr[i]
        i = 2 * i + 1

    max_val = arr[0]
    i = 2
    while i < len(arr) and arr[i] is not None:
        max_val = arr[i]
        i = 2 * i + 2

    return min_val * max_val


arr = [8, 3, 10, 1, 6, None, 14]
print(min_max_product(arr))
