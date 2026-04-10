import heapq
from collections import deque


graph = {
    'A': {'B': 2, 'C': 5, 'D': 1},
    'B': {'A': 2, 'D': 2, 'E': 3},
    'C': {'A': 5, 'D': 2, 'F': 3},
    'D': {'A': 1, 'B': 2, 'C': 2, 'E': 1, 'F': 4},
    'E': {'B': 3, 'D': 1, 'G': 2},
    'F': {'C': 3, 'D': 4, 'G': 1},
    'G': {'E': 2, 'F': 1, 'H': 3},
    'H': {'G': 3}
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 6,
    'D': 4,
    'E': 2,
    'F': 2,
    'G': 1,
    'H': 0
}

start = 'A'
goal = 'H'



def dfs(graph, start, goal):
    visited = set()
    nodes_expanded = 0

    def dfs_helper(node, path):
        nonlocal nodes_expanded

        visited.add(node)
        nodes_expanded += 1

        if node == goal:
            return path

        for neighbor in graph[node]:
            if neighbor not in visited:
                result = dfs_helper(neighbor, path + [neighbor])
                if result:
                    return result
        return None

    path = dfs_helper(start, [start])
    return path, len(path)-1 if path else 0, nodes_expanded



def bfs(graph, start, goal):
    visited = set()
    queue = deque([(start, [start])])
    nodes_expanded = 0

    while queue:
        node, path = queue.popleft()

        if node not in visited:
            visited.add(node)
            nodes_expanded += 1

            if node == goal:
                return path, len(path)-1, nodes_expanded

            for neighbor in graph[node]:
                queue.append((neighbor, path + [neighbor]))

    return None, 0, nodes_expanded



def ucs(graph, start, goal):
    frontier = []
    heapq.heappush(frontier, (0, start, [start]))
    explored = set()
    nodes_expanded = 0

    while frontier:
        cost, node, path = heapq.heappop(frontier)

        if node not in explored:
            explored.add(node)
            nodes_expanded += 1

            if node == goal:
                return path, cost, nodes_expanded

            for neighbor, weight in graph[node].items():
                heapq.heappush(frontier, (cost + weight, neighbor, path + [neighbor]))

    return None, 0, nodes_expanded



def a_star(graph, start, goal, heuristic):
    frontier = []
    heapq.heappush(frontier, (heuristic[start], 0, start, [start]))
    explored = set()
    nodes_expanded = 0

    while frontier:
        f, cost, node, path = heapq.heappop(frontier)

        if node not in explored:
            explored.add(node)
            nodes_expanded += 1

            if node == goal:
                return path, cost, nodes_expanded

            for neighbor, weight in graph[node].items():
                g = cost + weight
                h = heuristic[neighbor]
                heapq.heappush(frontier, (g + h, g, neighbor, path + [neighbor]))

    return None, 0, nodes_expanded



if __name__ == "__main__":
    print("\n===== RESULTS =====")

    dfs_result = dfs(graph, start, goal)
    bfs_result = bfs(graph, start, goal)
    ucs_result = ucs(graph, start, goal)
    astar_result = a_star(graph, start, goal, heuristic)

    print("\nDFS:")
    print("Path:", dfs_result[0])
    print("Steps:", dfs_result[1])
    print("Nodes Expanded:", dfs_result[2])

    print("\nBFS:")
    print("Path:", bfs_result[0])
    print("Steps:", bfs_result[1])
    print("Nodes Expanded:", bfs_result[2])

    print("\nUCS:")
    print("Path:", ucs_result[0])
    print("Cost:", ucs_result[1])
    print("Nodes Expanded:", ucs_result[2])

    print("\nA*:")
    print("Path:", astar_result[0])
    print("Cost:", astar_result[1])
    print("Nodes Expanded:", astar_result[2])