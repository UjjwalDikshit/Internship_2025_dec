from encoding import create_population
from fitness import evaluate_population
from nsga2 import non_dominated_sort, nsga2_selection
from crossover import generate_offspring
from mutation import mutate
from bayesian import generate_bayesian_offspring
from utils import plot_pareto, extract_front_data


# parameter
POP_SIZE = 20
GENERATIONS = 20
NUM_PHASES = 3
PHASE_LENGTH = 6


# MAIN FUNCTION
def run_experiment(use_bayesian: bool):

    population = create_population()
    evaluate_population(population)

    for gen in range(GENERATIONS):

        if use_bayesian:
            fronts = non_dominated_sort(population)
            front0 = fronts[0]

            bayesian_offspring = generate_bayesian_offspring(
                front0,
                num_samples=POP_SIZE // 2,
                num_phases=NUM_PHASES,
                phase_length=PHASE_LENGTH
            )

            random_offspring = generate_offspring(population)
            offspring = bayesian_offspring + random_offspring
        else:
            offspring = generate_offspring(population)

        for child in offspring:
            mutate(child)

        evaluate_population(offspring)
        population = nsga2_selection(population + offspring, POP_SIZE)

        print(f"Generation {gen} completed")

    # Final Pareto front
    fronts = non_dominated_sort(population)
    front0 = fronts[0]

    xs, ys = extract_front_data(front0)

    if use_bayesian:
        plot_pareto(xs, ys, "Pareto Front (With Bayesian)", "with_bayesian.png")
        print("Saved: with_bayesian.png")
    else:
        plot_pareto(xs, ys, "Pareto Front (Without Bayesian)", "without_bayesian.png")
        print("Saved: without_bayesian.png")


# RUN BOTH EXPERIMENTS 
if __name__ == "__main__":

    print("\nRunning WITH Bayesian...\n")
    run_experiment(use_bayesian=True)

    print("\nRunning WITHOUT Bayesian...\n")
    run_experiment(use_bayesian=False)
