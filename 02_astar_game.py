# Problem Statement:
# Implement A* Algorithm for any game search problem.

from queue import PriorityQueue

graph = {
    'A': [('B',1), ('C',3)],
    'B': [('D',3), ('E',1)],
    'C': [('F',5)],
    'D': [],
    'E': [('F',1)],
    'F': []
}

heuristic = {
    'A':6,
    'B':4,
    'C':4,
    'D':2,
    'E':1,
    'F':0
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

print("Path:", astar('A', 'F'))
