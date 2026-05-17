import heapq

grafo = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [],
    'E': [('F', 1)],
    'F': []
}

heuristica = {
    'A': 5,
    'B': 6,
    'C': 3,
    'D': 1,
    'E': 2,
    'F': 0
}

def a_star(inicio, objetivo):
    cola = [(0, inicio)]
    visitados = set()
    costos = {inicio: 0}
    padres = {inicio: None}

    while cola:
        _, actual = heapq.heappop(cola)

        if actual == objetivo:
            break

        visitados.add(actual)

        for vecino, costo in grafo[actual]:
            nuevo_costo = costos[actual] + costo

            if vecino not in costos or nuevo_costo < costos[vecino]:
                costos[vecino] = nuevo_costo
                prioridad = nuevo_costo + heuristica[vecino]

                heapq.heappush(cola, (prioridad, vecino))

                padres[vecino] = actual

    return padres


resultado = a_star('A', 'F')

print("Camino encontrado:")
print(resultado)