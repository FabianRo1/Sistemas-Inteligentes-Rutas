import heapq

# 1. BASE DE CONOCIMIENTO (Conexiones reales y costos/minutos)
grafo = {
    'A': {'B': 9, 'C': 5},
    'B': {'A': 9, 'D': 2},
    'C': {'A': 5, 'D': 4},
    'D': {'B': 2, 'C': 4, 'F': 3, 'E': 6},
    'E': {'D': 6, 'F': 1},
    'F': {'D': 3, 'E': 1}
}

# 2. HEURÍSTICA (Estimación de qué tan cerca está cada estación del destino 'B')
# Esto es lo que Jeison explica como 'h' en el minuto [00:01:05]
heuristica = {'A': 10, 'B': 0, 'C': 7, 'D': 2, 'E': 8, 'F': 5}

# 3. REGLA LÓGICA: Estaciones en mantenimiento o cerradas
estaciones_cerradas = ['E'] # Si pones 'E', el sistema la esquivará

def algoritmo_a_estrella(inicio, destino):
    prioridad = [(0 + heuristica[inicio], 0, inicio, [])]
    visitados = set()

    while prioridad:
        (f, g, actual, camino) = heapq.heappop(prioridad)

        if actual in visitados:
            continue
        
        # REGLA: Si la estación está cerrada, saltarla (Minuto [00:01:48] del video)
        if actual in estaciones_cerradas:
            print(f"--- Regla activada: Saltando {actual} por mantenimiento ---")
            continue

        camino = camino + [actual]

        if actual == destino:
            return camino, g

        visitados.add(actual)

        for vecino, costo_tramo in grafo.get(actual, {}).items():
            if vecino not in visitados:
                nuevo_g = g + costo_tramo
                nuevo_f = nuevo_g + heuristica[vecino]
                heapq.heappush(prioridad, (nuevo_f, nuevo_g, vecino, camino))

    return None, 0

# --- INTERFAZ PARA TU VIDEO ---
print("SISTEMA INTELIGENTE DE RUTAS")
print(f"Estaciones disponibles: {list(grafo.keys())}")
print(f"Regla activa: Evitar estaciones {estaciones_cerradas}")

punto_inicio = input("Ingrese estación inicial: ").upper()
punto_destino = input("Ingrese estación de destino: ").upper()

ruta_final, costo_total = algoritmo_a_estrella(punto_inicio, punto_destino)

if ruta_final:
    print(f"\nRuta óptima: {' -> '.join(ruta_final)}")
    print(f"Costo total (G): {costo_total} minutos")
else:
    print("No se encontró una ruta disponible.")
    import heapq

# Mapa de estaciones y tiempos (Grafo)
conexiones = {
    'A': {'B': 9, 'C': 5},
    'B': {'A': 9, 'D': 2},
    'C': {'A': 5, 'D': 4},
    'D': {'B': 2, 'C': 4, 'F': 3, 'E': 6},
    'E': {'D': 6, 'F': 1},
    'F': {'D': 3, 'E': 1}
}

# Valores de la heuristica hacia el destino B
h = {'A': 10, 'B': 0, 'C': 7, 'D': 2, 'E': 8, 'F': 5}

# Estaciones que no se pueden usar (Regla de negocio)
bloqueadas = ['E'] 

def buscar_camino(start, end):
    # (prioridad, costo_real, nodo_actual, ruta)
    agenda = [(0 + h[start], 0, start, [])]
    pasados = set()

    while agenda:
        (f, g, nodo, path) = heapq.heappop(agenda)

        if nodo in pasados:
            continue
        
        # Validar si la estacion esta en la lista de bloqueadas
        if nodo in bloqueadas:
            print(f"Alerta: Estacion {nodo} cerrada.")
            continue

        path = path + [nodo]

        if nodo == end:
            return path, g

        pasados.add(nodo)

        for vecino, peso in conexiones.get(nodo, {}).items():
            if vecino not in pasados:
                nuevo_g = g + peso
                nuevo_f = nuevo_g + h[vecino]
                heapq.heappush(agenda, (nuevo_f, nuevo_g, vecino, path))

    return None, 0

# --- Ejecucion ---
print("--- BUSCADOR DE RUTAS ---")
print("Estaciones: A, B, C, D, E, F")

origen = input("Desde: ").upper()
destino = input("Hasta: ").upper()

resultado, tiempo = buscar_camino(origen, destino)

if resultado:
    print("\nMejor ruta encontrada:")
    print(" -> ".join(resultado))
    print(f"Tiempo total: {tiempo} min")
else:
    print("No hay rutas.")