# Problem Statement:
# Implement Dijkstra's shortest path algorithm.

import heapq

graph = {
    0: [(1,10), (3,30), (4,100)],
    1: [(0,10), (2,50)],
    2: [(1,50), (3,20), (4,10)],
    3: [(0,30), (2,20), (4,60)],
    4: [(0,100), (2,10), (3,60)]
}

def dijkstra(start):

    dist = {node: float('inf') for node in graph}
    dist[start] = 0

    pq = [(0, start)]

    while pq:

        current_dist, current_node = heapq.heappop(pq)

        for neighbor, weight in graph[current_node]:

            distance = current_dist + weight

            if distance < dist[neighbor]:

                dist[neighbor] = distance

                heapq.heappush(pq, (distance, neighbor))

    return dist

print(dijkstra(0))
