import random

def mutate(individual, mutation_rate=0.1):
    if random.random() > mutation_rate:
        return

    genome = individual.genome

    phase_idx = random.randint(0, len(genome) - 1)
    bit_idx = random.randint(0, len(genome[phase_idx]) - 1)

    genome[phase_idx][bit_idx] ^= 1   # flip bit
