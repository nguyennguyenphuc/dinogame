import numpy as np
from game.dino import Dinosaur
from game.obstacle import Obstacle
class Genetic:
    def __init__(self,num_gen=10,num_pop=100):
        self.num_gen = num_gen
        self.num_pop = num_pop
        self.gen_count = 0
        self.gen = []
        self.gen_best = []
        self.best_fitness = np.zeros(5)+0.2
        self.best_score = 0
        for _ in range(self.num_pop):
            self.gen.append(Dinosaur())

    def crossover(self,dino1,dino2):
        child = Dinosaur()
        choice1 = np.random.randint(2, size = dino1.W.shape).astype(bool)
        choice2 = np.random.randint(2, size = dino1.W2.shape).astype(bool)
        child.W = np.where(choice1,dino1.W,dino2.W)
        child.W2 = np.where(choice2,dino1.W2,dino2.W2)
        return child

    def mutation(self,dino):
        dummy = Dinosaur()
        choice1 = np.random.choice([1.,0.],p = [0.9,0.1], size = dino.W.shape).astype(bool)
        choice2 = np.random.choice([1.,0.],p = [0.9,0.1], size = dino.W2.shape).astype(bool)
        dino.W = np.where(choice1,dino.W,dummy.W)
        dino.W2 = np.where(choice2,dino.W2,dummy.W2)
        return dino

    def fitness(self,dino):
        return dino.score

    def reset(self):
        self.gen = []
    
    def next_gen(self):
        for dino in self.gen_best:
            dino.score = 0
            self.gen.append(dino)
        for i in range(10):
            self.gen.append(Dinosaur())
        while len(self.gen) < self.num_pop:
            if np.random.rand()>0.5:
                dino1,dino2 = np.random.choice(self.gen_best,size=2,p=self.best_fitness / np.sum(self.best_fitness),replace=False)
            else:
                dino1,dino2 = np.random.choice(self.gen[:10],size=2,replace=False)
            if np.random.rand() < 1:
                child = self.crossover(dino1,dino2)
            if np.random.rand()<0.5:
                self.gen.append(self.mutation(child))
            else:
                self.gen.append(child)
    
    def evaluate(self):
        fitness = [self.fitness(dino) for dino in self.gen]
        self.gen_best = np.array(self.gen)[np.argsort(fitness)][-5:]
        self.best_fitness = np.array(fitness)[np.argsort(fitness)][-5:]
        if self.best_fitness[-1] > self.best_score:
            self.best_score = self.best_fitness[-1]
        self.reset()
        self.w = self.gen_best[-1].W
        self.w2 = self.gen_best[-1].W2
        # print(self.gen_best)
        print(f'Top Fitness:{self.best_fitness}')