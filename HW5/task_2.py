from heapq import heapify, heappop, heappush


def merge_sorted_arrays(arrays):
    heap = []
    for i, arr in enumerate(arrays):
        if arr:
            heap.append((arr[0], i, 0))
    heapify(heap)

    result = []
    while heap:
        value, i, j = heappop(heap)
        result.append(value)

        j += 1
        if j < len(arrays[i]):
            heappush(heap, (arrays[i][j], i, j))

    return result


arrays = [[1, 4, 7], [2, 4], [], [3, 6, 9]]
print(merge_sorted_arrays(arrays))
