import gzip #como el dataset esta comprimido, se importa gzip para poder leerlo
from collections import defaultdict 
 

def cargar_grafo(ruta=r'C:\Users\ADMIN\Documents\PROYECTO-YOUTUBE-GRAFOS\com-youtube.ungraph.txt.gz'):
    grafo = defaultdict(set) #se crea un grafo vacio utilizando un diccionario de conjuntos
    aristas = 0 
    print(f"vamos a cargar el grafo")
    with gzip.open(ruta, 'rt') as f: #se abre el archivo comprimido en modo lectura de texto
        for linea in f: #se itera sobre cada linea del archivo
            if linea.startswith('#'): #si la linea comienza con #, se ignora ya que es un comentario
                continue
            partes=linea.strip().split() #se separan los nodos de la arista y se convierten a enteros
            nodo1, nodo2 = int(partes[0]), int(partes[1]) #se incrementa el contador de aristas en 1
            grafo[nodo1].add(nodo2) #se agrega el nodo2 al conjunto de vecinos del nodo1
            grafo[nodo2].add(nodo1) 
            aristas+= 1
    print(f"ya se cargo el grafo con {len(grafo)} nodos y {aristas} aristas")
    return grafo