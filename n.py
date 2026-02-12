import random


size = 100
generations = 200
Mutation_rate = 0.1

list_for_size = [(1, 0), (0, 1), (-1, 0), (0, -1)]

list_for_final = []


def create_individual():
    moves = []
    for i in range(n):
        move =random.choice(list_for_size)
        moves.append(move)
    return moves
n = 5
individual =create_individual()
print(individual)


start = (0, 0)
goal = (n-1, n-1)
blocked_cells = []


def fitness(individual,start ,goal ,blocked_cells) :
    x ,y =start
    score = 0

    for move in individual:
        dx , dy = move
        new_x = x + dx
        new_y = y + dy


        if new_x < 0 or new_x >= n:
            score -= 100
            break


        if new_y < 0 or new_y >= n:
            score -= 100
            break

        if (new_x , new_y)   in  blocked_cells:
            score -= 100
            break

        x , y = new_x , new_y

    distance = abs(goal[0] - x) + abs(goal[1] - y)
    score += (n*2  - distance)

    if (x , y )== goal:
        score += 1000

    return score



def selection (population):
    scored_population =[]
    for individual in population:
        score = fitness(individual,start ,goal ,blocked_cells)
        scored_population.append((score,individual))

    scored_population.sort(reverse=True , key=lambda  x : x[0])

    top_n  = int(0.2*len(scored_population))
    parents = []
    for score,individual in scored_population [:top_n]:
        parents.append(individual)
    return parents



def crossover (parent1,parent2):
    point = random.randint(1,len(parent1) - 1)
    child = parent1[:point] + parent2[point:]
    return child


def Mutation(individual , Mutation_rate):
    for i in range(len(individual)):
        if random.randint(0,100) < Mutation_rate:
            individual[i] = random.choice(list_for_size)
    return individual




population  = []
for _ in range(size):
    individual = create_individual()
    population.append(individual)

for Generation in range(generations) :
    fitness_scores = []
    for ind in population:
        score = fitness(ind,start, goal, blocked_cells)
        fitness_scores.append(score)
    best_score = -float('inf')
    best_individual = None
    for ind in population:
        score = fitness(ind, start, goal, blocked_cells)
        if score > best_score:
            best_score = score
            best_individual = ind

    if fitness(best_individual ,start, goal, blocked_cells) > 1000:
        print("Goal reached!")
        print(best_individual)
        break

    parents = selection(population)

    new_population = []
    while len(new_population) < size :
        parent1 = random.choice(parents)
        parent2 = random.choice(parents)
        child = crossover(parent1 , parent2)
        child = Mutation(child,Mutation_rate)
        new_population.append(child)

    population = new_population


x , y = start
positions =[(x , y)]

for move in best_individual:
    dx ,dy = move
    x += dx
    y += dy
    if 0 <= x < n and 0 <= y < n:
        positions.append((x , y))

print("Positions during the path:")
print(positions)


