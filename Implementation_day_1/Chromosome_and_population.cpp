#include <bits/stdc++.h>
#include <random>

using namespace std;

random_device rd;
mt19937 gen(rd());
uniform_int_distribution<> binaryDist(0, 1);

const int POP_SIZE = 200;
const int CHROMOSOME_LENGTH = 50;

struct Chromosome
{
    vector<int> genes;
    double fitness;

    Chromosome(int length)
    {
        genes.resize(length);
        fitness = 0.0;
    }
};

struct Population
{
    vector<Chromosome> individuals;
    int popSize;
    int chromosomeLength;

    Population(int popSize, int chromosomeLength)
    {
        this->popSize = popSize;
        this->chromosomeLength = chromosomeLength;
        individuals.reserve(popSize);
    }
};

Chromosome createRandomChromosome(int length)
{
    Chromosome ch(length);
    for (int i = 0; i < length; i++)
    {
        ch.genes[i] = binaryDist(gen);
    }
    return ch;
}
void initializePopulation(Population &pop)
{
    for (int i = 0; i < pop.popSize; i++)
    {
        Chromosome ch = createRandomChromosome(pop.chromosomeLength);
        pop.individuals.push_back(ch);
    }
}

int main()
{
    Population pop(POP_SIZE, CHROMOSOME_LENGTH);
    initializePopulation(pop);

    // Debug print
    for (int i = 0; i < 5; i++)
    {
        for (int g : pop.individuals[i].genes)
            cout << g;
        cout << endl;
    }

    return 0;
}
