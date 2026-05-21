"""
Sol Arias
 Mision 5: Deteccion de aristas y nodos criticos con el algoritmo de Tarjan
la mision que escogi fue de deteccion de aristas y nodos criticos con el algoritmo de Tarjan, el cual es un algoritmo de grafos que se utiliza para encontrar los puntos de articulacion y las aristas de corte en un grafo no dirigido.
en mi dataset de youtube va a ayudar a saber que usuarios son los mas importantes en la red, es decir, aquellos que si se eliminan, la red se fragmentaria en varias partes, lo que puede ser util para identificar a los influencers o usuarios clave en la plataforma. ademas, tambien se pueden identificar las comunidades dentro de la red y como estas se conectan entre si, lo que puede ser util para entender mejor la estructura de la red y como se propagan las informaciones dentro de ella.
misiones complementarias:
Distribucion de grados: Aqui analice cuantos usuarios tienen un numero de amigos determiandos, siguiendo el analisis de las redes sociales con la ley de potencias
componentes conexas: Aqui analice cuantas componentes conexas hay en la red, o sea cuantas partes de la red estan conectadas entre si
"""

import sys
sys.path.append(r'C:\Users\ADMIN\Documents\PROYECTO-YOUTUBE-GRAFOS')
from core.cargar_grafo import cargar_grafo

import random

sys.setrecursionlimit(50000) #se aumenta el limite de recursividad para evitar errores de stack overflow

def tarjan(grafo, nodo):
    disc={} #el diccionario almacena el momentoen que se visito el nodo
    low={}
    puentes=[]
    visitado=set() #conjunto para almacenar los nodos visitados
    timer=[0]
    puntosarticulacion=set() #conjunto para almacenar los puntos de articulacion

    def dfs(u, papa):
        visitado.add(u) #lo marcamos como visitado
        disc[u]=low[u]=timer[0] #asignamos eldisc y low
        timer[0]+=1
        hijos=0

        #recorremos los vecinos del nodo
        for v in grafo[u]:
            if v not in nodo:
                continue
            if v not in visitado:
                hijos+=1
                dfs(v, u)
                low[u]=min(low[u], low[v]) #actualizamos low del nodo actual con el low del vecino
                if low[v]>disc[u]:
                    puentes.append((u,v))
                if papa is None and hijos>1:
                    puntosarticulacion.add(u) #si el nodo es raiz y tiene mas de un hijo, es un punto de articulacion
                if papa is not None and low[v]>=disc[u]:
                    puntosarticulacion.add(u)
            elif v != papa:
                low[u]=min(low[u], disc[v])

    for nodod in nodo:
        if nodod not in visitado:
            dfs(nodod, None)

    return puentes, puntosarticulacion

def mision1(grafo):
    print("\nConstruyendo muestra...")
    semilla = random.sample(list(grafo.keys()), 3000) #seleccione una muestra aleatoria de 3000 nodos del grafo para analizar para reducir el tiempo de ejecucion del algoritmo  ya que el grafo completo es muy grande 
    muestra=set(semilla) #creamos el conjunto
    for nodo in semilla:
        muestra.update(grafo[nodo])
    print(f"Tamaño de la muestra: {len(muestra)}")

    print("\nEjecutando Tarjan...")
    print("-" * 40)
    
    puentes, puntosarticulacion = tarjan(grafo, muestra) 
    print()
    print("-" * 40)

    print(f"\nPuentes encontrados:              {len(puentes)}")
    print(f"Puntos de articulacion encontrados: {len(puntosarticulacion)}")
    print()
    print("-" * 40)

    print("\nTop 5 puentes:")
    for u, v in puentes[:5]:
        print(f"  {u} - {v}  (grado: {len(grafo[u])} - {len(grafo[v])})")
    print()
    print("-" * 40)
    print("\nTop 5 puntos de articulacion:")
    for nodo in list(puntosarticulacion)[:5]:
        print(f"  {nodo}  (grado: {len(grafo[nodo])})")
    print()
    print("-" * 40)
    
    if puentes:
        u,v=min(puentes, key=lambda x: len(grafo[x[0]])+len(grafo[x[1]]))
        print(f"  Puente con menor grado combinado: {u} - {v}")
        print(f"  Nodo {u} tiene {len(grafo[u])} amigos")
        print(f"  Nodo {v} tiene {len(grafo[v])} amigos")
        print(f"  Si eliminamos el puente {u} - {v}, la red se fragmentaria en varias partes")

def distribucion(grafo):
    conteo={}
    grados=[]
    for vecinos in grafo.values(): #se itera sobre los vecinos de cada nodo en el grafo para calcular su grado
        grado=len(vecinos)
        grados.append(grado)
        if grado in conteo:
            conteo[grado]+=1
        else:
            conteo[grado]=1

    print("\nDistribucion de grados:")
    print()
    print("-" * 40)
    print(f"  Total de usuarios:         {len(grados)}")
    print(f"  Usuario con mas amigos:    {max(grados)} amigos")
    print(f"  Usuario con menos amigos:  {min(grados)} amigos")
    print(f"  Promedio de amigos:        {sum(grados)/len(grados):.2f}")

    print("\n  Usuarios por numero de amigos:")
    for i in range(1,6): 
        cantidad=conteo.get(i, 0) #se obtiene la cantidad de usuarios con i amigos, si no hay ninguno, se devuelve 0
        print(f"    {cantidad} usuarios tienen {i} amigos")

    print("\n  Top 5 usuarios con mas amigos:")
    top5 = sorted(grafo.keys(), key=lambda n: len(grafo[n]), reverse=True)[:5]
    for nodo in top5:
        print(f"    Nodo {nodo}:  {len(grafo[nodo])} amigos")

def componentes(grafo):
    visitado=set() 
    lista_componentes=[]
    for nodo in grafo:
        if nodo not in visitado:
            componente=set()
            cola=[nodo]
            while cola:
                actual=cola.pop()
                if actual in visitado:
                    continue
                visitado.add(actual) 
                componente.add(actual)
                cola.extend(grafo[actual])
            lista_componentes.append(componente)
    lista_componentes.sort(key=len, reverse=True)

    print("\nComponentes conexas:")
    print()
    print("-" * 40)
    print(f"  Total de componentes conexas: {len(lista_componentes)}")
    print(f"  Componente mas grande:        {len(lista_componentes[0])} nodos  ({len(lista_componentes[0])/len(grafo)*100:.2f}%)")
    print(f"  Componente mas pequeña:       {len(lista_componentes[-1])} nodos  ({len(lista_componentes[-1])/len(grafo)*100:.2f}%)")

    print("\n  Top 5 componentes conexas:")
    for i, componente in enumerate(lista_componentes[:5]):
        print(f"    Componente {i+1}: {len(componente)} nodos  ({len(componente)/len(grafo)*100:.2f}%)")

    islas=[c for c in lista_componentes if len(c)==1] #solo nos interesan las componentes conexas de un solo nodo
    print(f"\n  Islas, componentes de un solo nodo: {len(islas)}")

def menu(grafo):
    while True:
        print("\nMenu de analisis:")
        print("  1. Deteccion de puentes y puntos de articulacion (Tarjan)")
        print("  2. Distribucion de grados")
        print("  3. Componentes conexas")
        print("  4. Salir")
        opcion = input("\nSeleccione una opcion: ")
        if opcion == '1':
            mision1(grafo)
        elif opcion == '2':
            distribucion(grafo)
        elif opcion == '3':
            componentes(grafo)
        elif opcion == '4':
            break
        else:
            print("Opcion no valida, intente nuevamente.")

if __name__ == "__main__":
    grafo = cargar_grafo()
    menu(grafo)