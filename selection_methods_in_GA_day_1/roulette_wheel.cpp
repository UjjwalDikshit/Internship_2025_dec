#include<bits/stdc++.h>
#include<random>

using namespace std;

random_device rd;
mt19937 gen(rd());

int rouletteSelection(vector<double>& fitness){
    double total = accumulate(fitness.begin(),fitness.end(),0.0);

    uniform_real_distribution<double> dist(0,total);
    double r = dist(gen);

    double sum = 0;

    for(int i = 0; i< fitness.size(); i++){
        sum += fitness[i];
        if(sum >= r) return i;
    }
    return fitness.size()-1;
}

int tournamentSelection(vector<double>& fitness, int k){
    uniform_int_distribution<> dist(0,fitness.size()-1);

    int best = dist(gen);

    for(int i = 1; i < k; i++){
        int candidate = dist(gen);
        if(fitness[candidate] > fitness[best]){
            best = candidate;
        }
    }
    
    return best;
}

int main(){


    return 0;
}