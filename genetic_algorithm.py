import random

class GeneticAlgorithm:

    def __init__(self, target):
        self.target = target.lower()
        self.population = []

    def create_population(self, size=6):

        letters = "abcdefghijklmnopqrstuvwxyz"

        self.population = []

        for _ in range(size):

            word = ""

            for c in self.target:

                if random.random() < 0.6:
                    word += c
                else:
                    word += random.choice(letters)

            self.population.append(word)

        return self.population

    def fitness(self, word):

        score = 0

        for a, b in zip(word, self.target):

            if a == b:
                score += 1

        return score / len(self.target)

    def show_fitness(self):

        hasil = []

        for w in self.population:

            hasil.append((w, self.fitness(w)))

        return hasil

    def roulette(self):

        fitnesses = [self.fitness(i) for i in self.population]

        total = sum(fitnesses)

        if total == 0:
            return random.choice(self.population)

        pick = random.uniform(0, total)

        current = 0

        for individual, fit in zip(self.population, fitnesses):

            current += fit

            if current >= pick:
                return individual

    def crossover(self, p1, p2):

        point = len(self.target)//2

        child = p1[:point] + p2[point:]

        return child

    def mutation(self, child, rate=0.1):

        letters = "abcdefghijklmnopqrstuvwxyz"

        child = list(child)

        for i in range(len(child)):

            if random.random() < rate:

                child[i] = random.choice(letters)

        return "".join(child)

    def new_generation(self):

        new_pop = []

        for _ in range(len(self.population)):

            p1 = self.roulette()

            p2 = self.roulette()

            child = self.crossover(p1, p2)

            child = self.mutation(child)

            new_pop.append(child)

        self.population = new_pop