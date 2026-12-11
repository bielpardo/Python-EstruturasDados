import heapq

def dijkstra(graph, start):
    dist = {v: float('inf') for v in graph}
    dist[start] = 0
    heap = [(0, start)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]: 
            continue
        for v, peso in graph[u].items():
            nova_dist = d + peso
            if nova_dist < dist[v]:
                dist[v] = nova_dist
                heapq.heappush(heap, (nova_dist, v))
    return dist

# Exemplo de uso
graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'C': 3, 'D': 2, 'E': 3},
    'C': {'B': 1, 'D': 4, 'E': 5},
    'D': {'E': 1},
    'E': {}
}

print(dijkstra(graph, 'A'))
