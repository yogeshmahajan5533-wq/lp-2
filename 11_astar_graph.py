# Problem Statement:
# Implement A* Algorithm for Graph Search (Minimum Cost).

from queue import PriorityQueue

graph = {
    'A': [('B',4), ('C',3)],
    'B': [('F',5), ('E',12)],
    'C': [('E',10), ('D',7)],
    'D': [('E',2)],
    'E': [('Z',5)],
    'F': [('Z',16)]
}

heuristic = {
    'A':14,
    'B':12,
    'C':11,
    'D':6,
    'E':4,
    'F':11,
    'Z':0
}

def astar(start, goal):

    pq = PriorityQueue()
    pq.put((0, start))

    cost = {start:0}
    parent = {start:None}

    while not pq.empty():

        _, current = pq.get()

        if current == goal:

            path = []

            while current:
                path.append(current)
                current = parent[current]

            return path[::-1]

        for neighbor, weight in graph[current]:

            new_cost = cost[current] + weight

            if neighbor not in cost or new_cost < cost[neighbor]:

                cost[neighbor] = new_cost
                priority = new_cost + heuristic[neighbor]

                pq.put((priority, neighbor))
                parent[neighbor] = current

print(astar('A', 'Z'))
