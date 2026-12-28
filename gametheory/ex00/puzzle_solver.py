
import sys
import random
from collections import deque


GOAL_STATE = (1, 2, 3,
              4, 5, 6,
              7, 8, 0)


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
        print("Usage: python3 puzzle_solver.py [9 numbers]")
        sys.exit(1)

    try:
        state = tuple(int(x) for x in sys.argv[1:])
    except ValueError:
        print("Error: all puzzle values must be integers.")
        sys.exit(1)

    if sorted(state) != list(range(9)):
        print("Error: puzzle must contain numbers 0 to 8 exactly once.")
        sys.exit(1)

    return state


def get_neighbors(state):
    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    neighbors = []

    moves = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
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


def solve_puzzle(initial_state):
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

    path = solve_puzzle(initial_state)

    if path is None:
        print("\nPuzzle is unsolvable!")
        return

    moves = len(path) - 1

    print(f"\nSolution found in {moves} steps.")

    for step, state in enumerate(path[1:], start=1):
        print(f"\nStep {step}:")
        display_state(state)


if __name__ == "__main__":
    main()
