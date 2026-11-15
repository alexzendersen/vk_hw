from heapq import heappush, heapreplace


def kth_element(arr, k, largest=False):
    if k < 1 or k > len(arr):
        raise ValueError("k должно быть от 1 до длины массива")

    heap = []
    for value in arr:
        key = value if largest else -value

        if len(heap) < k:
            heappush(heap, key)
        elif key > heap[0]:
            heapreplace(heap, key)

    return heap[0] if largest else -heap[0]


arr = [7, 2, 9, 2, 5]
print(kth_element(arr, 2))
print(kth_element(arr, 2, largest=True))
