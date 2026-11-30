import heapq


def dijkstra(graph, start):
    distances = [float('inf')] * len(graph)
    distances[start] = 0
    heap = [(0, start)]

    while heap:
        distance, vertex = heapq.heappop(heap)
        if distance != distances[vertex]:
            continue

        for neighbor, weight in graph[vertex]:
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heapq.heappush(heap, (candidate, neighbor))

    return distances


print(dijkstra([[(1, 6), (2, 2)], [(3, 1)], [(1, 2)], [], []], 0))
