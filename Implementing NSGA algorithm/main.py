from encoding import create_population
from fitness import evaluate_population
from nsga2 import non_dominated_sort
from nsga2 import nsga2_selection
from crossover import generate_offspring
from mutation import mutate
from bayesian import generate_bayesian_offspring
from nsga2 import non_dominated_sort
from utils import plot_pareto



population = create_population()
evaluate_population(population)
# fronts = non_dominated_sort(population)

# for i, ind in enumerate(population[:3]):
#     print("Individual", i)
#     print("Error :", ind.obj1)
#     print("FLOPs :", ind.obj2)
#     print()

# for i, front in enumerate(fronts):
#     print(f"Front {i} size:", len(front))


# population = nsga2_selection(population, 20)

# print("Selected population size:", len(population))


# for ind in population[:5]:
#     print(ind.obj1, ind.obj2)

# # --------
# offspring = generate_offspring(population)

# print("Parent genome:")
# print(population[0].genome)

# print("Child genome:")
# print(offspring[0].genome)

# #----
# for child in offspring:
#     mutate(child)


#----------------

from fitness import evaluate_population
from nsga2 import nsga2_selection
from crossover import generate_offspring

POP_SIZE = 20

# initial population
population = create_population()
evaluate_population(population)

for gen in range(20):

    fronts = non_dominated_sort(population)
    front0 = fronts[0]

    bayesian_offspring = generate_bayesian_offspring(
        front0,
        num_samples=POP_SIZE // 2,
        num_phases=3,
        phase_length=6
    )

    random_offspring = generate_offspring(population)

    offspring = bayesian_offspring + random_offspring

    for child in offspring:
        mutate(child)

    evaluate_population(offspring)

    population = nsga2_selection(population + offspring, POP_SIZE)

    print(f"Generation {gen} completed")

fronts = non_dominated_sort(population)
print("Final Pareto front size:", len(fronts[0]))



fronts = non_dominated_sort(population)
front0 = fronts[0]

xs, ys = extract_front_data(front0)
plot_pareto(xs, ys, "Final Pareto Front (With Bayesian)")
