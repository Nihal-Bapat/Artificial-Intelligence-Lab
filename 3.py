
# Iterative Deepening Search (IDS)

def depth_limited_search(node, goal, graph, limit, path):
    if node == goal:
        return path + [node]

    if limit == 0:
        return None

    for child in graph.get(node, []):
        if child not in path:
            result = depth_limited_search(
                child, goal, graph, limit - 1, path + [node]
            )

            if result is not None:
                return result

    return None


def iterative_deepening_search(initial, goal, graph, maximum_depth):
    for depth in range(maximum_depth + 1):
        print("Searching at depth:", depth)

        result = depth_limited_search(
            initial, goal, graph, depth, []
        )

        if result is not None:
            print("Goal Found!")
            print("Solution Path:", " -> ".join(result))
            print("Solution Depth:", len(result) - 1)
            return

    print("Goal not found within maximum depth", maximum_depth)


# TEST CASE 1: Goal at Depth 1
print("\nTEST CASE 1")

graph1 = {
    'A': ['B', 'C'],
    'B': [],
    'C': []
}

iterative_deepening_search('A', 'B', graph1, 3)


# TEST CASE 2: Goal at Depth 2
print("\nTEST CASE 2")

graph2 = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

iterative_deepening_search('A', 'G', graph2, 3)


# TEST CASE 3: Goal Not Present
print("\nTEST CASE 3")

graph3 = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

iterative_deepening_search('A', 'Z', graph3, 2)


# TEST CASE 4: Goal at Maximum Depth
print("\nTEST CASE 4")

graph4 = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

iterative_deepening_search('A', 'G', graph4, 2)


# TEST CASE 5: Goal Not Present (Additional)
print("\nTEST CASE 5")

graph5 = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

iterative_deepening_search('A', 'Z', graph5, 2)
