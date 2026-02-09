import random

def crossover_genome(parent1, parent2):
    child_genome = []

    for phase1, phase2 in zip(parent1.genome, parent2.genome):
        child_phase = []
        for b1, b2 in zip(phase1, phase2):
            if b1 == b2:
                child_phase.append(b1)
            else:
                child_phase.append(random.randint(0, 1))
        child_genome.append(child_phase)

    return child_genome


from encoding import Individual

def crossover(parent1, parent2):
    genome = crossover_genome(parent1, parent2)
    return Individual(genome)



def generate_offspring(population):
    offspring = []
    pop_size = len(population)

    for _ in range(pop_size):
        p1 = random.choice(population)
        p2 = random.choice(population)
        child = crossover(p1, p2)
        offspring.append(child)

    return offspring
