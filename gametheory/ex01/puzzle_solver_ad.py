
import sys
import random
from collections import deque


GOAL_STATE = (1, 2, 3,
              4, 5, 6,
              7, 8, 0)

MAX_DEPTH = 50
MAX_NODES = 1000000


def is_solvable(state):
    numbers = [n for n in state if n != 0]

    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0


def generate_puzzle():
    state = list(GOAL_STATE)

    while True:
        random.shuffle(state)

        if is_solvable(state) and tuple(state) != GOAL_STATE:
            return tuple(state)


def get_initial_state():
    if len(sys.argv) == 1:
        return generate_puzzle()

    if len(sys.argv) != 10:
        print("Usage: python3 puzzle_solver_ad.py [9 numbers]")
        sys.exit(1)

    try:
        state = tuple(int(x) for x in sys.argv[1:])
    except ValueError:
        print("Error: all values must be integers.")
        sys.exit(1)

    if sorted(state) != list(range(9)):
        print("Error: enter numbers 0 to 8 exactly once.")
        sys.exit(1)

    return state


def get_neighbors(state):
    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    neighbors = []

    moves = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_position = new_row * 3 + new_col

            new_state = list(state)

            new_state[zero], new_state[new_position] = (
                new_state[new_position],
                new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors



def manhattan_distance(state):
    distance = 0

    for index, value in enumerate(state):
        if value == 0:
            continue

        goal_index = GOAL_STATE.index(value)

        current_row, current_col = divmod(index, 3)
        goal_row, goal_col = divmod(goal_index, 3)

        distance += abs(current_row - goal_row)
        distance += abs(current_col - goal_col)

    return distance


def find_first_solution(initial_state):
    visited_path = {initial_state}
    path = [initial_state]
    explored = 0

    def dfs(current, depth):
        nonlocal explored

        explored += 1

        if current == GOAL_STATE:
            return path.copy()

        if depth >= MAX_DEPTH or explored >= MAX_NODES:
            return None

        neighbors = get_neighbors(current)

        neighbors.sort(key=manhattan_distance)

        for neighbor in neighbors:
            if neighbor not in visited_path:
                visited_path.add(neighbor)
                path.append(neighbor)

                result = dfs(neighbor, depth + 1)

                if result is not None:
                    return result

                path.pop()
                visited_path.remove(neighbor)

        return None

    return dfs(initial_state, 0)



def find_shortest_path(initial_state):
    queue = deque([initial_state])

    visited = {initial_state}
    parent = {initial_state: None}

    while queue:
        current = queue.popleft()

        if current == GOAL_STATE:
            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            return path[::-1]

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return None


def display_state(state):
    for i in range(0, 9, 3):
        print(*state[i:i + 3])



def main():
    initial_state = get_initial_state()

    print("Initial state of the puzzle:")
    display_state(initial_state)

    print("\nSolving the puzzle...")

    if not is_solvable(initial_state):
        print("\nPuzzle is unsolvable!")
        return

    first_path = find_first_solution(initial_state)

    if first_path is not None:
        first_moves = len(first_path) - 1
        print(f"\nSolving in {first_moves} moves")
    else:
        print("\nFirst solution was not found within search limits.")

    shortest_path = find_shortest_path(initial_state)

    if shortest_path is None:
        print("\nPuzzle is unsolvable!")
        return

    shortest_moves = len(shortest_path) - 1

    if first_path is not None and len(first_path) != len(shortest_path):
        print(f"Solving in {shortest_moves} moves")

    print(f"\nShortest path found: {shortest_moves} moves")

    for step, state in enumerate(shortest_path[1:], start=1):
        print(f"\nStep {step}:")
        display_state(state)


if __name__ == "__main__":
    main()
