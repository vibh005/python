from collections import deque

goal = [1, 2, 3, 4, 5, 6, 7, 8, 0]

def get_moves(state):
    moves = []
    pos = state.index(0)

    for step in [-3, 3, -1, 1]:
        new_pos = pos + step

        if 0 <= new_pos < 9:
            if pos % 3 == 0 and new_pos == pos - 1:
                continue
            if pos % 3 == 2 and new_pos == pos + 1:
                continue

            new_state = state[:]
            new_state[pos], new_state[new_pos] = new_state[new_pos], new_state[pos]
            moves.append(new_state)

    return moves

def solve(start):
    queue = deque([(start, [])])
    visited = []

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path + [state]

        if state not in visited:
            visited.append(state)

            for next_state in get_moves(state):
                queue.append((next_state, path + [state]))

    return None

def show(state):
    for i in range(0, 9, 3):
        print(state[i], state[i+1], state[i+2])
    print()

start = [1, 2, 3, 4, 0, 5, 6, 7, 8]

answer = solve(start)

if answer:
    print("Solution found:\n")
    for step in answer:
        show(step)
else:
    print("No solution")