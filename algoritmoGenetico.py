import random
import secrets

matriz = [
    [0,0,0,0],
    [0.28,0.25,0.15,0.20],
    [0.45,0.41,0.25,0.33],
    [0.65,0.55,0.40,0.42],
    [0.78,0.65,0.50,0.48],
    [0.90,0.75,0.62,0.53],
    [1.02, 0.80, 0.73, 0.56],
    [1.13,0.85,0.82,0.58],
    [1.23,0.88,0.90,0.60],
    [1.32,0.90,0.96,0.60],
    [1.38, 0.90,1.00,0.60]
]

def main():
    # population = getRandomPopulation(10)
    # printMatriz("Population", population)
    # aptitudes = getAptitudePopulation(population)
    # printMatriz("\nAptitudes: ", aptitudes)
    # bestIndividuals = calculateBestIndividuals(aptitudes)
    # printMatriz("\nBest individuals: ", bestIndividuals)
    #bestPopulation = getBestIndividuals(bestIndividuals, population)
    #printMatriz("\nBest population: ", bestPopulation)
    #getBinFormat(bestPopulation[0])

    geneticAlgorithm()

# ---- Fases del algoritmo ----

def geneticAlgorithm():
    
    # Generar Poblacion aleatoria
    population = getRandomPopulation(100)
    printMatriz("Population", population)

    # Repetir desde aqui x veces
    for i in range(20):
        print("\nGeneration: ", i)
        # Calcular aptitud de la poblacion
        aptitudes = getAptitudePopulation(population)
        printMatriz("\nAptitudes: ", aptitudes)

        # Hacer torneo entre los individuos 
        parents = getParents(aptitudes, population)
        printMatriz("\nParents: ", parents)

        # Cruzar los individuos ganadores
        newPopulation = getCrossOver(parents)
        printBinFormat("\nNew Population: ", newPopulation)

        # Mutar los individuos ganadores
        newPopulation = mutationPopulation(newPopulation)
        printBinFormat("\nNew Population Mutated: ", newPopulation)

        # Regresar de binario a decimal
        newPopulation = getDecimalPopulation(newPopulation)
        printMatriz("\nNew Population Decimal: ", newPopulation)

        # Reemplazar la poblacion
        population = newPopulation

    aptitudes = getAptitudePopulation(population)
    bestIndividual = getTheBestIndividual(aptitudes, population)
    #print("\nBest Individual: ", bestIndividual)
    # Repetir el proceso


# ---- Funciones para generacion de poblacion random ----

def randomMillionInvestment():
    individual = random.randint(0,10)
    return individual

def getRandomPopulation(number_of_individuals):
    population = []
    for i in range(number_of_individuals):
        investment = []
        for i in range(4):
            investment.append(randomMillionInvestment())

        population.append(investment)
    return population

# ---- Funciones para calcular la aptitud de un individuo ----

def getAptitude(individual):
    #print("Aptitude Function")
    #print("Individual: ", individual)
    v = getV(individual)
    benefit = getBenefit(individual)
    aptitude = benefit / ((500*v)+1)

    #print("Aptitude: ", aptitude)
    
    return aptitude

def getV(individual):
    millionsInvested = 0
    for i in individual:
        millionsInvested += i

    #print("Millions Invested: ", millionsInvested)
    v = abs(10-millionsInvested)
    #print("V: ", v)

    return v

def getBenefit(individual):
    benefit = 0
    for area, million in enumerate(individual):
        value = matriz[million][area]
        benefit += value
        #print("Value: ", value)
    benefit = round(benefit, 2)
    return benefit

def getAptitudePopulation(population):
    aptitudes = []
    values = 0
    for index, individual in enumerate(population):
        value = getAptitude(individual)
        aptitudes.append({"index": index, "value": value})
        values += value
    return aptitudes

# ---- Funciones para obtener los mejores individuos ----

def calculateWinners(aptitudes):

    #printMatriz("\nBefore sorting: ", aptitudes)
    #aptitudes.sort(key=lambda x: x["value"], reverse=True)
    #printMatriz("\nAfter sorting: ", aptitudes)
    #bestIndividuals = aptitudes[:int(len(aptitudes)*percentage)]

    bestIndividuals = []
    for _ in range(2):
        bestIndividuals.extend(list(getIndividualsByTournament(aptitudes)))

    #printMatriz("\nBest individuals: ", bestIndividuals)
    return bestIndividuals

def getIndividualsByTournament(aptitudes):
    randomOrder = random.sample(aptitudes, len(aptitudes))

    for i in range(0, len(randomOrder), 2):
        if randomOrder[i]["value"] > randomOrder[i+1]["value"]:
            yield randomOrder[i]
        else:
            yield randomOrder[i+1]

def getWinnersIndividuals(bestIndividuals, population):
    #print("\nGet best individuals: ---------------------------")
    best = []
    for i in bestIndividuals:
        best.append(population[i["index"]])
    return best

def getParents(aptitudes, population):
    winners = calculateWinners(aptitudes)
    parents = getWinnersIndividuals(winners, population)

    random.shuffle(parents)

    return parents   

def getTheBestIndividual(aptitudes, population):
    
    print("\nGet The Best Individual --------------------------")

    printMatriz("\nBefore sorting: ", aptitudes)
    aptitudes.sort(key=lambda x: x["value"], reverse=True)
    printMatriz("\nAfter sorting: ", aptitudes)
    bestIndividual = population[aptitudes[0]["index"]]

    print("\nBest Individual: ", bestIndividual)
    print("\nBest Individual Aptitude: ", aptitudes[0]["value"])

    return bestIndividual


# ---- Funciones para transformar al individuo ----

def getBinFormat(individual):
    n1, n2, n3, n4 = individual  # Ejemplo: 1010, 0101, 1000, 0001

    # Empaquetamos en un solo entero de 16 bits
    resultado_16bits = (n1 << 12) | (n2 << 8) | (n3 << 4) | n4

    #print(f"Resultado en decimal: {resultado_16bits}")
    #print(f"Resultado en binario: {resultado_16bits:016b}")
    #print(f"Binario: {resultado_16bits:019_b}".replace("_", " "))

    return resultado_16bits

def getDecimalFormat(individual):
    n1 = (individual >> 12) & 0xF
    n2 = (individual >> 8) & 0xF
    n3 = (individual >> 4) & 0xF
    n4 = individual & 0xF
    return [n1, n2, n3, n4]    

def getDecimalPopulation(population):
    decimalPopulation = []
    for individual in population:
        decimalPopulation.append(getDecimalFormat(individual))
    return decimalPopulation

def validateAndCap(individual):
    # 1. Desempaquetamos los 4 números (0-15 cada uno)
    nums = getDecimalFormat(individual)
    
    #print("\nBefore validation: ", nums)
    # 2. Aplicamos el límite: si es mayor a 10, se vuelve 10
    # Usamos una lista comprimida para hacerlo elegante
    nums_validados = [min(n, 10) for n in nums]
    #print("\nAfter validation: ", nums_validados)

    # 3. Volvemos a empaquetar en 16 bits
    return getBinFormat(nums_validados)

# ---- Funciones para cruzar individuos ----

def prepareParents(parents):
    binFormatParents = []
    for parent in parents:
        binFormatParents.append(getBinFormat(parent))
    return binFormatParents

def crossOver(individual1, individual2):
    #print("Cross Over")
    #print(f"Individuo 1: {individual1:019_b}".replace("_", " "))
    #print(f"Individuo 2: {individual2:019_b}".replace("_", " "))
    cruze1 = random.randint(0,16)
    cruze2 = random.randint(0,16)

    #print("Cruze 1: ", cruze1)
    #print("Cruze 2: ", cruze2)

    p1 = min(cruze1, cruze2)
    p2 = max(cruze1, cruze2)

    #print("P1: ", p1)
    #print("P2: ", p2)

    # Máscara 1 (bits 0-3): deja pasar los primeros 'p1' bits.
    # (1 << 4) - 1 es 1111 en binario (0F en hexa).
    mask1 = (1 << p1) - 1

    # Máscara 2 (bits 4-11): deja pasar los bits entre 'p1' y 'p2'.
    # ((1 << 12) - 1) son 12 bits. XOR '^' con 'mask1' deja los bits 4-11.
    mask2 = ((1 << p2) - 1) ^ mask1

    # Máscara 3 (bits 12-15): deja pasar los bits restantes desde 'p2' a 16.
    # ((1 << 16) - 1) son todos 1s. XOR '^' con ((1 << 12)-1) deja los bits 12-15.
    mask3 = ((1 << 16) - 1) ^ ((1 << p2) - 1)

    # Construir hijo1
    h1_seg1 = individual1 & mask1
    h1_seg2 = individual2 & mask2
    h1_seg3 = individual1 & mask3
    hijo1 = h1_seg1 | h1_seg2 | h1_seg3 # Combinar usando OR '|'

    # Construir hijo2
    h2_seg1 = individual2 & mask1
    h2_seg2 = individual1 & mask2
    h2_seg3 = individual2 & mask3
    hijo2 = h2_seg1 | h2_seg2 | h2_seg3 # Combinar usando OR '|'

    hijo1 = validateAndCap(hijo1)
    hijo2 = validateAndCap(hijo2)

    return hijo1, hijo2

def getCrossOver(parents):
    #print("\nGet Cross Over -------")
    binFormatParents = prepareParents(parents)
    #printBinFormat("\nBin Format Parents: ", binFormatParents)

    newPopulation = []

    for i in range(0, len(binFormatParents), 2):
        #crossOver(binFormatParents[i], binFormatParents[i+1])
        
        if isCrossOver():
            hijo1, hijo2 = crossOver(binFormatParents[i], binFormatParents[i+1])
            newPopulation.append(hijo1)
            newPopulation.append(hijo2)
        else:
            newPopulation.append(binFormatParents[i])
            newPopulation.append(binFormatParents[i+1])

    return newPopulation
        
def isCrossOver():
    se_cruza = secrets.randbelow(100) < 80
    #print("Se cruza: ", se_cruza)
    return se_cruza

# ---- Funciones para mutar individuos ----

def isMutation():
    mutacion = secrets.randbelow(100) < 1
    #print("Mutacion: ", mutacion)
    return mutacion

def mutationIndividual(individual):
    #print("Mutation")
    #print(f"Individuo: {individual:019_b}".replace("_", " "))

    for i in range(15, -1, -1):
        if isMutation():
            individual = individual ^ (1 << i)
            #print("S", end=" ")
        #else:
            #print("N", end=" ")
    #print(f"\nIndividuo mutado: {individual:019_b}".replace("_", " "))

    individual = validateAndCap(individual)

    return individual

def mutationPopulation(population):
    #print("\nMutation Population ------------------------")
    #printBinFormat("Population: ", population)
    newPopulation = []

    for i in range(len(population)):
        newPopulation.append(mutationIndividual(population[i]))

    return newPopulation

# ---- Funciones Generales ----

def printMatriz(message, matriz):
    print(message+"\n")
    for i in matriz:
        print(i)

def printBinFormat(message, binFormat):
    print(message+"\n")
    for i in binFormat:
        print(f"{i:019_b}".replace("_", " "))

if __name__ == "__main__":
    main()
    