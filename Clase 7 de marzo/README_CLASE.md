# Clase 7 de marzo – Introducción a Programación Dinámica

Material de clase: introducción teórica a la **programación dinámica (DP)**, condiciones para aplicarla, y **dos ejercicios de LeetCode** resueltos paso a paso en Python (Climbing Stairs y Maximum Subarray).

---

## 1. Introducción teórica a la Programación Dinámica

### 1.1 ¿Qué es la programación dinámica?

La **programación dinámica** es una técnica algorítmica que sirve para resolver problemas descomponiéndolos en **subproblemas más pequeños**, de forma que:

- La solución del problema original se obtiene **combinando** las soluciones de esos subproblemas.
- Se **reutilizan** las soluciones de subproblemas que se repiten muchas veces, guardándolas en memoria (tabla o diccionario) en lugar de recalcularlas.

Así se evita el coste de una recursión “ingenua” que recalcula una y otra vez lo mismo (complejidad exponencial) y se pasa a un coste mucho menor (típicamente polinomial).

---

### 1.2 Cuándo aplicar programación dinámica

Suele aplicarse cuando el problema cumple:

1. **Subestructura óptima**  
   Una solución óptima del problema se puede obtener a partir de soluciones óptimas de **subproblemas**. Es decir, las decisiones óptimas en cada paso dependen solo de subproblemas bien definidos (por ejemplo, “el mejor resultado hasta la posición i”).

2. **Subproblemas solapados (overlapping subproblems)**  
   Al resolver el problema de forma recursiva, **los mismos subproblemas aparecen muchas veces**. Si los calculamos cada vez, el tiempo crece de forma explosiva; si guardamos cada resultado la primera vez que lo calculamos y lo reutilizamos, el tiempo se reduce mucho.

La programación dinámica puede implementarse de dos maneras típicas:

- **Memoización (top-down):** recursión + una estructura (diccionario, lista) donde se guardan los resultados ya calculados; si el subproblema ya está resuelto, se devuelve ese valor.
- **Tabulación (bottom-up):** se rellenan una o varias tablas en orden (por ejemplo de 0 a n), de modo que al calcular la casilla i ya se dispone de todas las dependencias (por ejemplo i−1, i−2). Suele ser más eficiente en espacio cuando solo hacen falta las últimas filas o columnas.

---

### 1.3 Pasos típicos para plantear un problema en DP

1. **Definir subproblemas**  
   Decidir qué significa “el problema hasta el índice i” (o hasta el paso k, etc.).

2. **Escribir la relación de recurrencia**  
   Expresar la solución del subproblema i en función de subproblemas más pequeños (por ejemplo `dp[i] = f(dp[i-1], dp[i-2], ...)`).

3. **Establecer casos base**  
   Valores iniciales que no dependen de otros (por ejemplo `dp[0]`, `dp[1]`).

4. **Elegir orden de cálculo**  
   En tabulación: orden en que se rellenan las celdas para que al calcular `dp[i]` ya estén calculados los subproblemas de los que depende.

5. **Analizar complejidad**  
   Tiempo: normalmente número de subproblemas × coste por subproblema. Espacio: tamaño de la tabla (a veces se puede reducir a unas pocas variables).

---

### 1.4 Ejemplo introductorio: Fibonacci con programación dinámica

La sucesión de **Fibonacci** es el ejemplo más sencillo para ver la diferencia entre recursión ingenua (costosa) y programación dinámica (eficiente).

**Definición:** \(F_0 = 0\), \(F_1 = 1\), y \(F_n = F_{n-1} + F_{n-2}\) para \(n \geq 2\).

#### Versión recursiva ingenua (sin DP)

```python
def fib_naive(n: int) -> int:
    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)
```

- **Problema:** Para calcular `fib_naive(n)` se calculan muchas veces los mismos valores (por ejemplo `fib_naive(2)` se repite una y otra vez). El árbol de llamadas crece de forma exponencial.
- **Complejidad:** Tiempo O(2^n), espacio O(n) por la pila de recursión.

#### Versión con memoización (top-down)

Guardamos cada resultado la primera vez que lo calculamos y lo reutilizamos.

```python
def fib_memo(n: int) -> int:
    memo = {}
    def rec(i: int) -> int:
        if i <= 1:
            return i
        if i in memo:
            return memo[i]
        memo[i] = rec(i - 1) + rec(i - 2)
        return memo[i]
    return rec(n)
```

- **Complejidad:** Tiempo O(n) — cada subproblema se resuelve una sola vez. Espacio O(n) por el diccionario y la pila.

#### Versión con tabulación (bottom-up)

Rellenamos una tabla en orden, de 0 a n.

```python
def fib_tab(n: int) -> int:
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[0] = 0
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]
```

- **Complejidad:** Tiempo O(n), espacio O(n) por el arreglo.

#### Versión optimizada en espacio (solo dos variables)

Como solo necesitamos \(F_{i-1}\) y \(F_{i-2}\) para calcular \(F_i\):

```python
def fib_opt(n: int) -> int:
    if n <= 1:
        return n
    prev2 = 0
    prev1 = 1
    for i in range(2, n + 1):
        actual = prev1 + prev2
        prev2, prev1 = prev1, actual
    return prev1
```

- **Complejidad:** Tiempo O(n), espacio **O(1)**.

**Resumen:** Fibonacci tiene subproblemas solapados (los mismos \(F_k\) se calculan muchas veces en la recursión ingenua). Al guardar los resultados (memoización o tabulación) pasamos de tiempo exponencial a lineal. Este mismo patrón aparece en Climbing Stairs y en muchos otros problemas de DP.

A continuación se desarrollan **dos problemas clásicos de LeetCode** con esta metodología, paso a paso en Python.

---

## 2. Ejercicio 1: Climbing Stairs (LeetCode 70)

### 2.1 Enunciado

- Estás subiendo una escalera de **n** escalones.
- En cada paso puedes subir **1** o **2** escalones.
- Objetivo: **cuántas formas distintas** hay de llegar al escalón n.

**Ejemplos:**

- `n = 2` → 2 formas: (1+1) o (2).
- `n = 3` → 3 formas: (1+1+1), (1+2), (2+1).

🔗 **https://leetcode.com/problems/climbing-stairs/**

---

### 2.2 Paso 1: Subproblemas y recurrencia

- **Subproblema:** `dp[i]` = número de formas distintas de llegar al escalón `i`.
- **Casos base:**
  - `dp[0] = 1` (una forma de “estar” en 0: no subir).
  - `dp[1] = 1` (solo subir 1 escalón).
- **Recurrencia:** Para llegar al escalón `i`, la última acción fue subir 1 escalón (viniendo de `i-1`) o subir 2 (viniendo de `i-2`). Como son opciones distintas:
  \[
  dp[i] = dp[i-1] + dp[i-2].
  \]
  Es la misma recurrencia que la sucesión de Fibonacci.

---

### 2.3 Paso 2: Solución con tabulación (tabla)

Se rellena un arreglo `dp[0..n]` en orden ascendente.

```python
def climb_stairs_tab(n: int) -> int:
    if n <= 1:
        return 1
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n) |
| Espacio     | O(n) por el arreglo `dp` |

---

### 2.4 Paso 3: Optimización de espacio (solo dos variables)

Para calcular `dp[i]` solo hacen falta `dp[i-1]` y `dp[i-2]`. Se pueden usar dos variables que se van actualizando.

```python
def climbStairs(n: int) -> int:
    """LeetCode 70 - Climbing Stairs. DP con O(1) espacio."""
    if n <= 1:
        return 1
    prev2 = 1   # formas de llegar al escalón 0
    prev1 = 1   # formas de llegar al escalón 1
    for i in range(2, n + 1):
        actual = prev1 + prev2
        prev2, prev1 = prev1, actual
    return prev1
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n) |
| Espacio     | O(1) |

---

### 2.5 Paso 4: Versión con memoización (top-down)

La misma recurrencia se puede implementar con recursión y un diccionario que guarda los resultados ya calculados.

```python
def climb_stairs_memo(n: int) -> int:
    memo = {}
    def rec(i: int) -> int:
        if i <= 1:
            return 1
        if i in memo:
            return memo[i]
        memo[i] = rec(i - 1) + rec(i - 2)
        return memo[i]
    return rec(n)
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n) — cada subproblema se calcula una vez |
| Espacio     | O(n) por la pila de recursión y el diccionario |

---

### 2.6 Resumen Ejercicio 1

| Concepto        | Aplicación en Climbing Stairs |
|-----------------|-------------------------------|
| Subproblema     | `dp[i]` = formas de llegar al escalón i |
| Recurrencia     | `dp[i] = dp[i-1] + dp[i-2]` |
| Casos base      | `dp[0] = dp[1] = 1` |
| Solapamiento    | Sin memoización/tabulación se repetirían muchas veces los mismos i |
| Solución final  | `dp[n]`; con optimización de espacio solo dos variables |

---

## 3. Ejercicio 2: Maximum Subarray (LeetCode 53)

### 3.1 Enunciado

- Dado un arreglo de enteros `nums` (pueden ser negativos).
- Objetivo: encontrar la **suma máxima** de un **subarreglo contiguo** (al menos un elemento).

**Ejemplos:**

- `nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]` → la suma máxima es **6** (subarreglo `[4, -1, 2, 1]`).
- `nums = [1]` → **1**.
- `nums = [5, 4, -1, 7, 8]` → **23** (todo el arreglo).

🔗 **https://leetcode.com/problems/maximum-subarray/**

---

### 3.2 Paso 1: Subproblemas y recurrencia (algoritmo de Kadane)

- **Subproblema:** `dp[i]` = suma máxima de un subarreglo que **termina exactamente en** la posición `i` (incluyendo `nums[i]`).
- **Casos base:**  
  - `dp[0] = nums[0]` (el único subarreglo que termina en 0 es ese elemento).
- **Recurrencia:** Para el subarreglo que termina en `i` tenemos dos opciones:
  - Extender el subarreglo óptimo que termina en `i-1`: suma = `dp[i-1] + nums[i]`.
  - Empezar solo en `i`: suma = `nums[i]`.

  Elegimos la que dé mayor suma:
  \[
  dp[i] = \max(dp[i-1] + nums[i],\ nums[i]) = nums[i] + \max(dp[i-1], 0).
  \]

La respuesta del problema no es `dp[n-1]`, sino el **máximo** de todos los `dp[i]`, porque el subarreglo de suma máxima puede terminar en cualquier posición.

---

### 3.3 Paso 2: Implementación con tabla

```python
def max_subarray_tab(nums: list[int]) -> int:
    if not nums:
        return 0
    n = len(nums)
    dp = [0] * n
    dp[0] = nums[0]
    for i in range(1, n):
        dp[i] = max(dp[i - 1] + nums[i], nums[i])
    return max(dp)
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n) |
| Espacio     | O(n) por el arreglo `dp` |

---

### 3.4 Paso 3: Optimización de espacio (una variable)

Solo se usa `dp[i-1]` para calcular `dp[i]`. Se mantiene una variable `cur` (suma máxima del subarreglo que termina en la posición actual) y `best` (máximo global).

```python
def maxSubArray(nums: list[int]) -> int:
    """LeetCode 53 - Maximum Subarray. Kadane con O(1) espacio."""
    if not nums:
        return 0
    cur = nums[0]
    best = nums[0]
    for i in range(1, len(nums)):
        cur = max(cur + nums[i], nums[i])
        best = max(best, cur)
    return best
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n) |
| Espacio     | O(1) |

---

### 3.5 Paso 4: Ejemplo numérico

`nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]`

| i | nums[i] | cur (terminando en i) | best |
|---|---------|------------------------|------|
| 0 | -2      | -2                     | -2   |
| 1 | 1       | max(-2+1, 1) = 1       | 1    |
| 2 | -3      | max(1-3, -3) = -2      | 1    |
| 3 | 4       | max(-2+4, 4) = 4       | 4    |
| 4 | -1      | 4-1 = 3                | 4    |
| 5 | 2       | 3+2 = 5                | 5    |
| 6 | 1       | 5+1 = 6                | **6** |
| 7 | -5      | 6-5 = 1                | 6    |
| 8 | 4       | 1+4 = 5                | 6    |

Resultado: **6**.

---

### 3.6 Resumen Ejercicio 2

| Concepto        | Aplicación en Maximum Subarray |
|-----------------|--------------------------------|
| Subproblema     | `dp[i]` = suma máxima de un subarreglo que termina en i |
| Recurrencia     | `dp[i] = max(dp[i-1] + nums[i], nums[i])` |
| Caso base       | `dp[0] = nums[0]` |
| Respuesta       | max de todos los `dp[i]` |
| Nombre común    | Algoritmo de Kadane |

---

## 4. Resumen de la clase

| Tema | Contenido |
|------|-----------|
| **Definición DP** | Resolver por subproblemas reutilizando resultados (evitar recalcular). |
| **Condiciones** | Subestructura óptima + subproblemas solapados. |
| **Implementación** | Memoización (top-down) o tabulación (bottom-up); a veces se puede reducir espacio a O(1). |
| **Ejemplo intro** | Fibonacci: recursión O(2^n) vs memoización/tabulación O(n) vs optimización O(1) espacio. |
| **Ejercicio 1** | Climbing Stairs: recurrencia tipo Fibonacci, tabulación y optimización a O(1) espacio. |
| **Ejercicio 2** | Maximum Subarray: Kadane, subproblema “mejor subarreglo que termina en i”, respuesta = max(dp). |

El enunciado del **segundo examen** (5 ejercicios greedy en LeetCode) está en **[ENUNCIADO_EXAMEN2.md](ENUNCIADO_EXAMEN2.md)**.
