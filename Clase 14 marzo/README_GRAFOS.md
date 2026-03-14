# Introducción a grafos

Material de **introducción a grafos**: definición, representaciones en memoria, conceptos básicos (grado, camino, ciclo, conectividad) y nociones de recorrido (BFS y DFS). Sirve como base para clases posteriores sobre algoritmos en grafos.

---

## 1. ¿Qué es un grafo?

Un **grafo** \(G = (V, E)\) consta de:

- **V:** conjunto de **vértices** (nodos).
- **E:** conjunto de **aristas** (edges). Cada arista relaciona dos vértices (o uno mismo en el caso de un bucle).

**Ejemplos de uso:** redes (sociales, carreteras, redes de datos), dependencias entre tareas, estados de un juego, moléculas, circuitos.

---

## 2. Grafos dirigidos y no dirigidos

### 2.1 Grafo no dirigido (undirected)

Las aristas no tienen dirección: si hay una arista entre \(u\) y \(v\), se puede “ir” de \(u\) a \(v\) y de \(v\) a \(u\).  
Ejemplo: amistad entre personas, carreteras de doble sentido.

### 2.2 Grafo dirigido (directed)

Las aristas son pares ordenados \((u, v)\): la arista va de \(u\) a \(v\). Puede haber arista de \(u\) a \(v\) y no de \(v\) a \(u\).  
Ejemplo: seguidores en una red social, calles de un solo sentido, dependencias entre módulos.

En lo que sigue, “grafo” puede referirse a cualquiera de los dos; se indicará cuando importe la dirección.

---

## 3. Representaciones en memoria

### 3.1 Lista de adyacencia (adjacency list)

Para cada vértice se guarda una lista (o conjunto) de sus **vecinos**: los vértices con los que está conectado por una arista.

- **No dirigido:** si hay arista \(\{u,v\}\), \(v\) está en la lista de \(u\) y \(u\) en la de \(v\).
- **Dirigido:** si hay arista \((u,v)\), \(v\) está en la lista de adyacencia **saliente** de \(u\).

**Ventajas:** Ocupa \(O(|V| + |E|)\). Ideal para grafos dispersos (pocas aristas). Recorrer los vecinos de un vértice es directo.  
**Desventajas:** Consultar si existe la arista \((u,v)\) puede ser \(O(\text{grado}(u))\) si no se usa una estructura de búsqueda adicional.

**Ejemplo en Python (grafo no dirigido):**

```python
# Grafo con vértices 0, 1, 2, 3; aristas 0-1, 1-2, 2-3, 0-2
n = 4
adj = [[] for _ in range(n)]
adj[0] = [1, 2]
adj[1] = [0, 2]
adj[2] = [1, 3, 0]
adj[3] = [2]
```

Para grafos dirigidos solo se añade el vecino en la dirección del arco (por ejemplo, de \(u\) a \(v\) solo en `adj[u]`).

### 3.2 Matriz de adyacencia (adjacency matrix)

Matriz \(A\) de tamaño \(|V| \times |V|\) (por ejemplo índices \(0..n-1\)):

- **No dirigido:** \(A[u][v] = 1\) si hay arista entre \(u\) y \(v\), y \(0\) si no. La matriz es simétrica.
- **Dirigido:** \(A[u][v] = 1\) si hay arista de \(u\) a \(v\), y \(0\) si no.

Si las aristas tienen **peso**, se puede guardar el peso en lugar de 1 (y un valor especial para “no hay arista”).

**Ventajas:** Consultar si existe la arista \((u,v)\) es \(O(1)\).  
**Desventajas:** Espacio \(O(|V|^2)\). Para grafos con pocas aristas resulta ineficiente.

**Ejemplo en Python:**

```python
n = 4
# Inicializar matriz de ceros
matrix = [[0] * n for _ in range(n)]
# Aristas 0-1, 1-2, 2-3, 0-2 (grafo no dirigido)
edges = [(0, 1), (1, 2), (2, 3), (0, 2)]
for u, v in edges:
    matrix[u][v] = 1
    matrix[v][u] = 1
```

---

## 4. Conceptos básicos

### 4.1 Grado de un vértice

- **Grafo no dirigido:** El **grado** de un vértice \(v\) es el número de aristas que inciden en \(v\) (cada arista cuenta una vez). Un bucle suele contarse como 2.
- **Grafo dirigido:** Se distingue **grado de entrada** (aristas que llegan a \(v\)) y **grado de salida** (aristas que salen de \(v\)).

### 4.2 Camino (path)

Secuencia de vértices \(v_0, v_1, \ldots, v_k\) tal que hay arista entre \(v_i\) y \(v_{i+1}\) para cada \(i\) (en dirigido, la arista va de \(v_i\) a \(v_{i+1}\)). La **longitud** del camino es el número de aristas (por ejemplo \(k\)).

### 4.3 Ciclo

Camino que empieza y termina en el mismo vértice y tiene al menos una arista. Grafo **acíclico** = sin ciclos (por ejemplo un DAG en dirigidos).

### 4.4 Conectividad (grafos no dirigidos)

- Dos vértices están **conectados** si existe un camino entre ellos.
- **Componente conexa:** subconjunto máximo de vértices tal que cada par está conectado. Un grafo puede tener varias componentes conexas.

### 4.5 Conectividad en grafos dirigidos

- **Fuertemente conexo:** desde cualquier vértice se puede llegar a cualquier otro siguiendo aristas en su dirección.
- **DAG (Directed Acyclic Graph):** grafo dirigido sin ciclos. Muy usado en ordenamiento topológico y dependencias.

---

## 5. Recorridos básicos: BFS y DFS

### 5.1 Idea general

Dado un grafo y un vértice (o conjunto de vértices) de partida, queremos **visitar** todos los vértices alcanzables. La diferencia está en **el orden** en que se visitan.

### 5.2 BFS (Breadth-First Search)

- Se explora **por niveles**: primero los vecinos a distancia 1, luego a distancia 2, etc.
- Se usa una **cola**: se procesa el frente, se añaden los vecinos no visitados al final.
- **Uso típico:** distancias mínimas en número de aristas (grafos sin pesos o con pesos unitarios), verificar conectividad.

**Complejidad:** \(O(|V| + |E|)\) con lista de adyacencia.

### 5.3 DFS (Depth-First Search)

- Se explora **hacia adelante** hasta llegar a un “callejón sin salida”, luego se retrocede (backtrack) y se prueba otra rama.
- Se implementa con **pila** (explícita o con recursión).
- **Uso típico:** detectar ciclos, componentes conexas, ordenamiento topológico en DAGs, recorrer todo el grafo.

**Complejidad:** \(O(|V| + |E|)\) con lista de adyacencia.

En una clase posterior se pueden ver implementaciones completas y problemas de LeetCode que usen BFS/DFS.

---

## 6. Resumen

| Tema | Contenido |
|------|-----------|
| **Grafo** | \(G=(V,E)\): vértices y aristas. |
| **Dirigido / no dirigido** | Aristas con o sin dirección. |
| **Lista de adyacencia** | Por vértice, lista de vecinos; espacio \(O(V+E)\). |
| **Matriz de adyacencia** | Tabla \(V\times V\); consulta \(O(1)\), espacio \(O(V^2)\). |
| **Conceptos** | Grado, camino, ciclo, componente conexa, DAG. |
| **Recorridos** | BFS (cola, por niveles) y DFS (pila/recursión); ambos \(O(V+E)\). |

Este README sirve como **introducción**; los algoritmos concretos (implementación de BFS/DFS, detección de ciclos, ordenamiento topológico, caminos mínimos) se pueden desarrollar en una siguiente clase con ejercicios y código.
