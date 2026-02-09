def learn_probabilities(front, num_phases, phase_length):
    probs = []

    for p in range(num_phases):
        phase_probs = [0.0] * phase_length
        for i in range(phase_length):
            ones = 0
            for ind in front:
                ones += ind.genome[p][i]
            phase_probs[i] = ones / len(front)
        probs.append(phase_probs)

    return probs


import random
from encoding import Individual

def sample_individual(probs):
    genome = []
    for phase_probs in probs:
        phase = []
        for p in phase_probs:
            phase.append(1 if random.random() < p else 0)
        genome.append(phase)
    return Individual(genome)


def generate_bayesian_offspring(front, num_samples, num_phases, phase_length):
    probs = learn_probabilities(front, num_phases, phase_length)
    offspring = []

    for _ in range(num_samples):
        offspring.append(sample_individual(probs))

    return offspring
