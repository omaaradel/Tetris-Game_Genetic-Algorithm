import tetris_base as game
import matplotlib.pyplot as plt

chromosomes = [[1.1704832017151825, 2.9641141746085804, 0.6835215315376605, 0.10456315720194442, 1.873804720135389, 0.055301690095969414]]


def evaluate_fitness(chromosome, values):
    fitness_scores = 0
    for i in range(len(chromosome)):
        fitness_scores += chromosome[i] * values[i]

    return fitness_scores


for chromosome in chromosomes:
    score = game.main(chromosome, evaluate_fitness, 600, test=True)
    if score >= 10000:
        print("you win")

best_scores = [
    1272,	2169,	2169,	2169,	2372,	2372,
	3864,	2892,	2892,	2892,	4577,	4279,
    4577,	7320,	7320,	7320,	9100,	9100,
	7320,	9100,	8620,	8740,	8740,   8860
]

second_best_scores = [
    1192,	1272,	2169,	2169,	2214,	2372,
	2372,	2372,	2169,	2892,	3058,	3615,
    4279,	5865,	7320,	7320,	7320,	7320,
	7320,	8740,	8620,	8740,	8740,   8740
]

states = [i + 1 for i in range(24)]

plt.plot(states, best_scores, label='Best Chromosome 1', color='blue')
plt.plot(states, second_best_scores, label='Best Chromosome 2', color='red')

plt.xlabel('States')
plt.ylabel('Score')
plt.title('Progress of Best Two Chromosomes')
plt.legend()

plt.grid(True)
plt.show()
