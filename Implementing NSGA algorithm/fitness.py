def count_active_connections(genome):
    count = 0
    for phase in genome:
        count += sum(phase)
    return count

def compute_flops(genome):
    active = count_active_connections(genome)
    return active * 10

def compute_error(genome):
    active = count_active_connections(genome)
    return 1.0 / (1 + active)

def evaluate_individual(ind):
    ind.obj1 = compute_error(ind.genome)
    ind.obj2 = compute_flops(ind.genome)

def evaluate_population(population):
    for ind in population:
        evaluate_individual(ind)
