import numpy as np
import random

class GeneticAlgorithm:
    def __init__(self, population_size, mutation_rate):
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        self.population = [np.random.randn(16) for _ in range(population_size)]

    def select_parents(self, fitness_scores):
        selected = np.argsort(fitness_scores)[-2:]
        return self.population[selected[0]], self.population[selected[1]]

    def crossover(self, parent1, parent2):
        crossover_point = random.randint(0, len(parent1) - 1)
        child = np.concatenate([parent1[:crossover_point], parent2[crossover_point:]])
        return child

    def mutate(self, child):
        if random.random() < self.mutation_rate:
            mutation_index = random.randint(0, len(child) - 1)
            child[mutation_index] += np.random.randn()
        return child

    def generate_new_population(self, fitness_scores):
        new_population = []
        parent1, parent2 = self.select_parents(fitness_scores)

        for _ in range(self.population_size):
            child = self.crossover(parent1, parent2)
            child = self.mutate(child)
            new_population.append(child)

        self.population = new_population
