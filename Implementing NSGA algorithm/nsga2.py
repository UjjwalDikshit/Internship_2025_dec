def dominates(a, b):
    return (
        (a.obj1 <= b.obj1 and a.obj2 <= b.obj2) and
        (a.obj1 < b.obj1 or a.obj2 < b.obj2)
    )


def non_dominated_sort(population):
    fronts = []
    S = {}   # who each individual dominates
    n = {}   # domination count

    front0 = []

    for p in population:
        S[p] = []
        n[p] = 0
        for q in population:
            if dominates(p, q):
                S[p].append(q)
            elif dominates(q, p):
                n[p] += 1
        if n[p] == 0:
            front0.append(p)

    fronts.append(front0)

    i = 0
    while fronts[i]:
        next_front = []
        for p in fronts[i]:
            for q in S[p]:
                n[q] -= 1
                if n[q] == 0:
                    next_front.append(q)
        i += 1
        fronts.append(next_front)

    return fronts[:-1]


def crowding_distance(front):
    distance = {ind: 0.0 for ind in front}
    if len(front) == 0:
        return distance

    objectives = ['obj1', 'obj2']

    for obj in objectives:
        front.sort(key=lambda x: getattr(x, obj))
        distance[front[0]] = float('inf')
        distance[front[-1]] = float('inf')

        min_val = getattr(front[0], obj)
        max_val = getattr(front[-1], obj)
        if max_val == min_val:
            continue

        for i in range(1, len(front) - 1):
            prev_val = getattr(front[i - 1], obj)
            next_val = getattr(front[i + 1], obj)
            distance[front[i]] += (next_val - prev_val) / (max_val - min_val)

    return distance


def nsga2_selection(population, pop_size):
    fronts = non_dominated_sort(population)
    new_population = []

    for front in fronts:
        if len(new_population) + len(front) <= pop_size:
            new_population.extend(front)
        else:
            dist = crowding_distance(front)
            front.sort(key=lambda x: dist[x], reverse=True)
            needed = pop_size - len(new_population)
            new_population.extend(front[:needed])
            break

    return new_population