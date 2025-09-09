initial_state = [1, 2, 3, 4, 5, 6, 0, 7, 8]
goal_state = [1, 2, 3, 4, 5, 6, 7, 8, 0]

def manhattan_distance(state, goal):
    distance = 0
    for i in range(len(state)):
        if state[i] != 0:
            goal_pos = goal.index(state[i])
            distance += abs(i // 3 - goal_pos // 3) + abs(i % 3 - goal_pos % 3)
    return distance

def generate_neighbors(state):
    neighbors = []
    empty_index = state.index(0)
    moves = [(-1, 0, 'Up'), (1, 0, 'Down'), (0, -1, 'Left'), (0, 1, 'Right')]
    row, col = empty_index // 3, empty_index % 3

    for move in moves:
        new_row, new_col = row + move[0], col + move[1]
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_index = new_row * 3 + new_col
            new_state = state[:]
            new_state[empty_index], new_state[new_index] = new_state[new_index], new_state[empty_index]
            neighbors.append((new_state, move[2]))
    return neighbors

def hill_climbing(initial, goal, heuristic):
    current = initial
    path = [current]
    steps = 0
    move_directions = []

    while current != goal:
        neighbors = generate_neighbors(current)
        neighbors_sorted = sorted(neighbors, key=lambda x: heuristic(x[0], goal))
        best_state, direction = neighbors_sorted[0]

        if heuristic(best_state, goal) >= heuristic(current, goal):
            return current, path, steps, move_directions

        current = best_state
        path.append(current)
        move_directions.append(direction)
        steps += 1

    return current, path, steps, move_directions

chosen_heuristic = manhattan_distance
final_state, path, steps, moves = hill_climbing(initial_state, goal_state, chosen_heuristic)

if final_state == goal_state:
    print("Solution found!\n")
    print("Total steps:", steps)
    print("Path of states:\n")
    for i, state in enumerate(path):
        print(f"Step {i}:")
        for j in range(0, 9, 3):
            print(state[j:j+3])
        if i > 0:
            print("Move:", moves[i-1])
        print()
else:
    print("o solution found. Final state:")
    for j in range(0, 9, 3):
        print(final_state[j:j+3])
