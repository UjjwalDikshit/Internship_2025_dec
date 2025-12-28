#include <bits/stdc++.h>
using namespace std;

/*
 -----------------------------
 GLOBAL RANDOM NUMBER GENERATOR
 -----------------------------
 */
random_device rd;          // True random seed from hardware
mt19937 gen(rd());         // Mersenne Twister RNG

/*
 -----------------------------
 GA PARAMETERS
 -----------------------------
 */
const int POP_SIZE = 20;      // Number of chromosomes
const int CHROM_LEN = 10;     // Length of binary chromosome
const int GENERATIONS = 50;
const double CROSSOVER_RATE = 0.8;
const double MUTATION_RATE = 0.01;
const int TOURNAMENT_SIZE = 3;
const int ELITE_COUNT = 2;

/*
 -----------------------------
 CHROMOSOME STRUCTURE
 -----------------------------
 */
struct Chromosome {
    vector<int> genes;   // Binary genes (0/1)
    double fitness;      // Fitness value
};

/*
 -----------------------------
 FITNESS FUNCTION
 -----------------------------
 Binary → Integer → f(x) = x^2
 -----------------------------
 */
double fitnessFunction(const Chromosome &c) {
    int value = 0;

    // Convert binary to integer
    for (int i = 0; i < CHROM_LEN; i++) {
        value = (value << 1) | c.genes[i];
    }

    // Objective function
    return value * value;
}

/*
 -----------------------------
 INITIALIZE POPULATION
 -----------------------------
 */
vector<Chromosome> initializePopulation() {
    uniform_int_distribution<> binaryDist(0, 1);

    vector<Chromosome> population(POP_SIZE);

    for (int i = 0; i < POP_SIZE; i++) {
        population[i].genes.resize(CHROM_LEN);

        for (int j = 0; j < CHROM_LEN; j++) {
            population[i].genes[j] = binaryDist(gen);
        }

        population[i].fitness = fitnessFunction(population[i]);
    }
    return population;
}

/*
 ---------------------------------------------------
 TOURNAMENT SELECTION (CORE OF DAY 9)
 ---------------------------------------------------
 Picks k random chromosomes and returns the best one
 ---------------------------------------------------
 */
Chromosome tournamentSelection(const vector<Chromosome> &population) {
    uniform_int_distribution<> indexDist(0, POP_SIZE - 1);

    // Step 1: Pick a random individual as initial best
    int bestIndex = indexDist(gen);

    // Step 2: Pick remaining k-1 individuals
    for (int i = 1; i < TOURNAMENT_SIZE; i++) {
        int challengerIndex = indexDist(gen);

        // Step 3: Compare fitness
        if (population[challengerIndex].fitness >
            population[bestIndex].fitness) {
            bestIndex = challengerIndex;
        }
    }

    // Step 4: Return the winner
    return population[bestIndex];
}

/*
 -----------------------------
 SINGLE-POINT CROSSOVER
 -----------------------------
 */
pair<Chromosome, Chromosome> crossover(
    const Chromosome &p1,
    const Chromosome &p2
) {
    uniform_real_distribution<> prob(0.0, 1.0);
    uniform_int_distribution<> pointDist(1, CHROM_LEN - 2);

    Chromosome c1 = p1;
    Chromosome c2 = p2;

    // Perform crossover with given probability
    if (prob(gen) < CROSSOVER_RATE) {
        int point = pointDist(gen);

        for (int i = point; i < CHROM_LEN; i++) {
            swap(c1.genes[i], c2.genes[i]);
        }
    }

    return {c1, c2};
}

/*
 -----------------------------
 MUTATION (BIT FLIP)
 -----------------------------
 */
void mutate(Chromosome &c) {
    uniform_real_distribution<> prob(0.0, 1.0);

    for (int i = 0; i < CHROM_LEN; i++) {
        if (prob(gen) < MUTATION_RATE) {
            c.genes[i] ^= 1;  // Flip bit
        }
    }
}

/*
 -----------------------------
 MAIN GA FUNCTION
 -----------------------------
 */
int main() {

    // Step 1: Initialize population
    vector<Chromosome> population = initializePopulation();

    for (int genNo = 1; genNo <= GENERATIONS; genNo++) {

        // Step 2: Sort population (for elitism)
        sort(population.begin(), population.end(),
            [](const Chromosome &a, const Chromosome &b) {
                return a.fitness > b.fitness;
            });

        vector<Chromosome> newPopulation;

        // Step 3: Elitism
        for (int i = 0; i < ELITE_COUNT; i++) {
            newPopulation.push_back(population[i]);
        }

        // Step 4: Generate rest of population
        while (newPopulation.size() < POP_SIZE) {

            // Selection
            Chromosome parent1 = tournamentSelection(population);
            Chromosome parent2 = tournamentSelection(population);

            // Crossover
            auto children = crossover(parent1, parent2);

            // Mutation
            mutate(children.first);
            mutate(children.second);

            // Fitness evaluation
            children.first.fitness = fitnessFunction(children.first);
            children.second.fitness = fitnessFunction(children.second);

            newPopulation.push_back(children.first);
            if (newPopulation.size() < POP_SIZE)
                newPopulation.push_back(children.second);
        }

        population = newPopulation;

        // Print best fitness
        cout << "Generation " << genNo
             << " | Best Fitness: "
             << population[0].fitness << endl;
    }

    return 0;
}
