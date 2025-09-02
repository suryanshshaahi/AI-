def is_goal(state, goal):
    return state == goal

def get_empty_pos(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def swap(state, pos1, pos2):
    new_state = [list(row) for row in state]
    x1, y1 = pos1
    x2, y2 = pos2
    new_state[x1][y1], new_state[x2][y2] = new_state[x2][y2], new_state[x1][y1]
    return tuple(tuple(row) for row in new_state)

def get_neighbors(state):
    neighbors = []
    x, y = get_empty_pos(state)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            neighbors.append(swap(state, (x, y), (nx, ny)))
    return neighbors

def dfs(state, goal, visited, path):
    if is_goal(state, goal):
        return path + [state]
    visited.add(state)
    for neighbor in get_neighbors(state):
        if neighbor not in visited:
            result = dfs(neighbor, goal, visited, path + [state])
            if result:
                return result
    return None

start = (
    (5, 1, 6),
    (2, 0, 3),
    (7, 4, 8)
)

goal = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)

visited = set()
solution_path = dfs(start, goal, visited, [])

if solution_path:
    print("Solution found in", len(solution_path) - 1, "moves:")
    for step in solution_path:
        for row in step:
            print(row)
        print()
else:
    print("No solution found.")
