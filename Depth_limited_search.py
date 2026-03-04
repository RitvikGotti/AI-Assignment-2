import time

capacities = (8,5,3)
start = (8,0,0) #im using the same question as the one given in the minor-1 paper

depth_limit = 10


def is_goal(state):
    return 4 in state


def get_next_states(state):

    jugs = list(state)
    caps = list(capacities)

    next_states = []

    for i in range(3):
        for j in range(3):

            if i != j:

                if jugs[i] > 0 and jugs[j] < caps[j]:

                    pour = min(jugs[i], caps[j] - jugs[j])

                    new = jugs.copy()

                    new[i] -= pour
                    new[j] += pour

                    next_states.append(tuple(new))

    return next_states


def depth_limited_search():

    start_time = time.time()

    stack = [(start,0)]
    visited = set([start])
    parent = {}

    states_explored = 0

    while stack:

        state,depth = stack.pop()
        states_explored += 1

        if is_goal(state):

            path = []
            final_state = state

            while state:
                path.append(state)
                state = parent.get(state)

            path.reverse()

            end_time = time.time()

            print("\nDEPTH LIMITED SEARCH RESULT\n")

            for i,state in enumerate(path):
                print(f"Step {i}: {state}")

            print("\nFinal State:", final_state)

            print("Steps taken to reach goal:", len(path)-1)
            print("States explored:", states_explored)
            print("Time taken:", end_time - start_time)

            return

        if depth < depth_limit:

            for next_state in get_next_states(state):

                if next_state not in visited:

                    visited.add(next_state)
                    parent[next_state] = state
                    stack.append((next_state, depth+1))


depth_limited_search()