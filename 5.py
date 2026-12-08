
import heapq

def a_star(graph, heuristic, start, goal):

    if start not in graph:
        print("Invalid start node")
        return

    if goal not in graph:
        print("Goal node does not exist")
        return

    pq = []
    heapq.heappush(pq, (heuristic[start], 0, start))

    g = {start: 0}
    parent = {start: None}
    visited = set()

    while pq:

        f, cost, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            path = []
            node = goal

            while node is not None:
                path.append(node)
                node = parent[node]

            path.reverse()

            print("Optimal Path:", " -> ".join(path))
            print("Total Cost:", g[goal])
            return

        for neighbour, weight in graph[current].items():

            new_cost = g[current] + weight

            if neighbour not in g or new_cost < g[neighbour]:

                g[neighbour] = new_cost
                parent[neighbour] = current

                new_f = new_cost + heuristic[neighbour]

                heapq.heappush(
                    pq, (new_f, new_cost, neighbour)
                )

    print("No path exists")


# BASE GRAPH (Test Cases 1-5 and 7-8)

graph = {
    'A': {'B': 1, 'C': 2, 'H': 7},
    'B': {'D': 4, 'E': 6},
    'C': {'F': 3, 'G': 2},
    'D': {'E': 7},
    'E': {},
    'F': {'H': 1},
    'G': {'H': 2},
    'H': {}
}

heuristic = {
    'A': 5, 'B': 3, 'C': 4, 'D': 2,
    'E': 6, 'F': 3, 'G': 1, 'H': 0
}


# TEST CASE 1: Find Optimal Path
print("\nTEST CASE 1")
a_star(graph, heuristic, 'A', 'H')


# TEST CASE 2: Start Node is Goal Node
print("\nTEST CASE 2")
a_star(graph, heuristic, 'A', 'A')


# TEST CASE 3: Intermediate Goal Node
print("\nTEST CASE 3")
a_star(graph, heuristic, 'A', 'D')


# TEST CASE 4: Another Branch
print("\nTEST CASE 4")
a_star(graph, heuristic, 'A', 'F')


# TEST CASE 5: Goal Node Does Not Exist
print("\nTEST CASE 5")
a_star(graph, heuristic, 'A', 'Z')


# TEST CASE 6: Goal Node is Disconnected

print("\nTEST CASE 6")

graph6 = {
    'A': {'B': 2},
    'B': {'A': 2},
    'C': {}
}

heuristic6 = {
    'A': 2,
    'B': 1,
    'C': 0
}

a_star(graph6, heuristic6, 'A', 'C')


# TEST CASE 7: Direct Path vs Alternative Path
print("\nTEST CASE 7")
a_star(graph, heuristic, 'A', 'H')


# TEST CASE 8: Invalid Start Node
print("\nTEST CASE 8")
a_star(graph, heuristic, 'X', 'H')
