import random

NUM_PHASES = 3
PHASE_LENGTH = 6
POPULATION_SIZE = 20

class Individual:
    def __init__(self, genome):
        self.genome = genome
        self.obj1 = None
        self.obj2 = None

def random_genome():
    genome = []
    for _ in range(NUM_PHASES):
        phase = [random.randint(0, 1) for _ in range(PHASE_LENGTH)]
        genome.append(phase)
    return genome

def create_population():
    population = []
    for _ in range(POPULATION_SIZE):
        population.append(Individual(random_genome()))
    return population
