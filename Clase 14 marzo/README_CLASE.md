# Clase 14 de marzo – Continuación y cierre de Programación Dinámica

Material de clase: **continuación y cierre del tema de programación dinámica (DP)**. Se repasa lo visto en la clase del 7 de marzo, se introduce **DP en dos dimensiones**, problemas clásicos (Coin Change, Unique Paths) y **dos ejercicios de LeetCode** resueltos paso a paso en Python. Incluye **video recomendado**, **material adicional** y una **tarea de 2 ejercicios** para cerrar el bloque de DP.

---

## 1. Recuerdo: lo visto en la clase del 7 de marzo

En la primera clase de DP vimos:

| Tema | Contenido breve |
|------|------------------|
| **Definición** | Resolver por subproblemas reutilizando resultados (evitar recalcular). |
| **Condiciones** | Subestructura óptima + subproblemas solapados. |
| **Memoización** | Top-down: recursión + diccionario/tabla para guardar resultados. |
| **Tabulación** | Bottom-up: rellenar tabla en orden para que al calcular `dp[i]` ya estén `dp[i-1]`, etc. |
| **Fibonacci** | Ejemplo base: recursión O(2^n) → DP O(n) tiempo, y optimización a O(1) espacio. |
| **Climbing Stairs (70)** | `dp[i] = dp[i-1] + dp[i-2]`; optimización a dos variables. |
| **Maximum Subarray (53)** | Kadane: `dp[i] = max(dp[i-1] + nums[i], nums[i])`; respuesta = max(dp). |

Los problemas vistos tenían **una dimensión**: el subproblema dependía de un solo índice (por ejemplo `i`). Ahora ampliamos a **subproblemas con dos índices** y a patrones típicos de DP que cierran el tema.

---

## 2. Programación dinámica en dos dimensiones

### 2.1 ¿Cuándo aparece una tabla 2D?

Cuando el subproblema queda determinado por **dos variables** (por ejemplo posición en un arreglo y un “presupuesto”, o fila y columna en una cuadrícula):

- **Ejemplos:** número de caminos en una cuadrícula `(i, j)`; mínimo número de monedas para formar cantidad `amount` usando las primeras `i` monedas; subsecuencia común más larga entre dos cadenas `s[0..i]` y `t[0..j]`.

En esos casos se define `dp[i][j]` y la **recurrencia** relaciona `dp[i][j]` con entradas como `dp[i-1][j]`, `dp[i][j-1]`, `dp[i-1][j-1]`, etc., según el problema.

### 2.2 Orden de relleno

En tabulación hay que rellenar la tabla en un orden tal que, al calcular `dp[i][j]`, **todas** las celdas de las que depende ya estén calculadas. En problemas 2D suele ser:

- Por **filas** de arriba a abajo y dentro de cada fila de izquierda a derecha, o
- Por **columnas**, o
- En diagonal, según la recurrencia.

Los **casos base** suelen ser la primera fila, la primera columna o la diagonal, según cómo se definan los índices.

### 2.3 Complejidad típica

- **Tiempo:** \(O(n \cdot m)\) si la tabla es de tamaño \(n \times m\) y cada celda se calcula en \(O(1)\) o en tiempo constante respecto a un número fijo de vecinos.
- **Espacio:** \(O(n \cdot m)\) con la tabla completa. En algunos problemas se puede **reducir espacio** a una o dos filas (o columnas) si la recurrencia solo depende de la fila anterior.

---

## 3. Patrones adicionales y cuándo usar top-down vs bottom-up

### 3.1 Top-down (memoización)

- **Ventaja:** Se escribe muy cerca de la recurrencia matemática; solo se calculan los subproblemas que realmente se alcanzan desde la llamada inicial.
- **Desventaja:** Pila de recursión (riesgo de stack overflow en entradas grandes) y overhead de llamadas.
- **Cuándo usar:** Cuando el número de subproblemas alcanzables es mucho menor que el tamaño total de la tabla, o cuando te resulta más natural pensar en recursión.

### 3.2 Bottom-up (tabulación)

- **Ventaja:** Sin límite de pila; a menudo más rápido en la práctica y más fácil de optimizar en espacio (por ejemplo pasar de tabla 2D a una o dos filas).
- **Desventaja:** Se rellenan todas las celdas en el orden definido, aunque no todas sean necesarias para la respuesta.
- **Cuándo usar:** Cuando quieres garantizar buen comportamiento en espacio (optimización a una fila) o cuando el problema pide “rellenar por etapas” de forma natural.

### 3.3 Reducción de espacio en DP 2D

Si la recurrencia para la fila \(i\) solo depende de la fila \(i-1\) (y quizá de la fila \(i\)), se puede usar solo **dos filas** (o una si se rellenan en orden adecuado) en lugar de toda la tabla, pasando de espacio \(O(n \cdot m)\) a \(O(m)\) u \(O(n)\).

---

## 4. Ejercicio 1: Coin Change (LeetCode 322)

### 4.1 Enunciado

- **Entrada:** Arreglo `coins` (valores de monedas, cantidad ilimitada de cada una) y un entero `amount`.
- **Objetivo:** Calcular el **mínimo número de monedas** necesarias para formar `amount`. Si no es posible, devolver \(-1\).

**Ejemplos:**

- `coins = [1, 2, 5]`, `amount = 11` → **3** (por ejemplo 5 + 5 + 1).
- `coins = [2]`, `amount = 3` → **-1**.
- `coins = [1]`, `amount = 0` → **0**.

🔗 **https://leetcode.com/problems/coin-change/**

---

### 4.2 Subproblemas y recurrencia

- **Subproblema:** `dp[a]` = mínimo número de monedas para formar la cantidad `a` (usando las monedas disponibles).
- **Caso base:** `dp[0] = 0` (cero monedas para formar 0).
- **Recurrencia:** Para \(a \geq 1\), probamos usar cada moneda `c`: si \(c \leq a\), podemos formar `a` con 1 moneda de valor `c` más la solución óptima para `a - c`. Así:
  \[
  dp[a] = 1 + \min\bigl\{ dp[a - c] : c \in \text{coins},\ c \leq a \bigr\}.
  \]
  Si ningún `c` es válido (por ejemplo no hay monedas de 1), podemos definir \(dp[a] = +\infty\) y al final devolver \(-1\) si \(dp[\text{amount}] = +\infty\).

Implementación típica: inicializar `dp[0] = 0` y `dp[a] = inf` para \(a \geq 1\); recorrer `a` de 1 a `amount` y para cada moneda `c` tal que `c <= a` hacer `dp[a] = min(dp[a], 1 + dp[a-c])`. Respuesta: `dp[amount]` si es finito, si no \(-1\).

---

### 4.3 Implementación (tabulación)

```python
def coinChange(coins: list[int], amount: int) -> int:
    """LeetCode 322 - Coin Change. DP 1D: dp[a] = mínimo de monedas para formar a."""
    if amount == 0:
        return 0
    INF = amount + 1  # cota superior: nunca más de 'amount' monedas de 1
    dp = [INF] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], 1 + dp[a - c])
    return dp[amount] if dp[amount] != INF else -1
```

- **Tiempo:** \(O(\text{amount} \times \text{len(coins)})\).
- **Espacio:** \(O(\text{amount})\).

---

### 4.4 Versión con memoización (top-down)

```python
def coin_change_memo(coins: list[int], amount: int) -> int:
    """Coin Change con memoización."""
    memo = {}
    def rec(a: int) -> int:
        if a == 0:
            return 0
        if a in memo:
            return memo[a]
        best = amount + 1
        for c in coins:
            if c <= a:
                best = min(best, 1 + rec(a - c))
        memo[a] = best
        return memo[a]
    ans = rec(amount)
    return ans if ans <= amount else -1
```

---

### 4.5 Resumen Ejercicio 1

| Concepto | Aplicación en Coin Change |
|----------|---------------------------|
| Subproblema | `dp[a]` = mínimo número de monedas para formar cantidad `a`. |
| Caso base | `dp[0] = 0`. |
| Recurrencia | `dp[a] = 1 + min{ dp[a-c] }` para cada moneda `c` con `c ≤ a`. |
| Respuesta | `dp[amount]` o \(-1\) si es imposible. |
| Complejidad | Tiempo \(O(\text{amount} \cdot \text{coins})\), espacio \(O(\text{amount})\). |

---

## 5. Ejercicio 2: Unique Paths (LeetCode 62)

### 5.1 Enunciado

- **Entrada:** Cuadrícula de `m` filas y `n` columnas. Se empieza en la esquina superior izquierda `(0, 0)` y se termina en la esquina inferior derecha `(m-1, n-1)`. En cada paso solo se puede mover **un paso a la derecha** o **un paso hacia abajo**.
- **Objetivo:** Número de **caminos distintos** desde `(0, 0)` hasta `(m-1, n-1)`.

**Ejemplos:**

- `m = 3`, `n = 7` → **28**.
- `m = 1`, `n = 1` → **1**.

🔗 **https://leetcode.com/problems/unique-paths/**

---

### 5.2 Subproblemas y recurrencia (tabla 2D)

- **Subproblema:** `dp[i][j]` = número de caminos distintos desde `(0, 0)` hasta `(i, j)`.
- **Casos base:**  
  - `dp[0][0] = 1`.  
  - Primera fila: solo se puede llegar desde la izquierda: `dp[0][j] = 1` para todo \(j\).  
  - Primera columna: solo desde arriba: `dp[i][0] = 1` para todo \(i\).
- **Recurrencia:** Para llegar a `(i, j)` el último paso fue desde `(i-1, j)` (abajo) o desde `(i, j-1)` (derecha). Como son opciones disjuntas:
  \[
  dp[i][j] = dp[i-1][j] + dp[i][j-1].
  \]

La respuesta es `dp[m-1][n-1]`.

---

### 5.3 Implementación con tabla completa

```python
def uniquePaths(m: int, n: int) -> int:
    """LeetCode 62 - Unique Paths. DP 2D: dp[i][j] = caminos hasta (i,j)."""
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = 1
    for j in range(1, n):
        dp[0][j] = 1
    for i in range(1, m):
        dp[i][0] = 1
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    return dp[m - 1][n - 1]
```

- **Tiempo:** \(O(m \cdot n)\).  
- **Espacio:** \(O(m \cdot n)\).

---

### 5.4 Optimización de espacio (una fila)

Para calcular la fila `i` solo necesitamos la fila `i-1` y la parte ya calculada de la fila `i` (columnas menores que `j`). Podemos usar una sola fila que vamos actualizando de izquierda a derecha: `dp[j]` pasa a representar “caminos hasta la celda actual de la fila que estamos rellenando”. Al iterar `j`, `dp[j-1]` ya es el nuevo valor de la misma fila y `dp[j]` aún guarda el valor de la fila anterior (equivalente a `dp[i-1][j]`).

```python
def uniquePaths_opt(m: int, n: int) -> int:
    """Unique Paths con espacio O(n). Una sola fila."""
    row = [1] * n
    for i in range(1, m):
        for j in range(1, n):
            row[j] = row[j] + row[j - 1]
    return row[n - 1]
```

- **Espacio:** \(O(n)\).

---

### 5.5 Resumen Ejercicio 2

| Concepto | Aplicación en Unique Paths |
|----------|----------------------------|
| Subproblema | `dp[i][j]` = número de caminos desde (0,0) hasta (i,j). |
| Casos base | Primera fila y primera columna = 1. |
| Recurrencia | `dp[i][j] = dp[i-1][j] + dp[i][j-1]`. |
| Respuesta | `dp[m-1][n-1]`. |
| Optimización | Una fila: espacio \(O(n)\). |

---

## 6. Resumen del bloque de Programación Dinámica (clases 7 y 14)

| Tema | Contenido |
|------|-----------|
| **Condiciones DP** | Subestructura óptima + subproblemas solapados. |
| **Implementaciones** | Memoización (top-down) y tabulación (bottom-up); optimización de espacio cuando solo dependen unas pocas filas/variables. |
| **Clase 7** | Fibonacci, Climbing Stairs (1D), Maximum Subarray (Kadane). |
| **Clase 14** | DP 2D (Unique Paths), DP con “cantidad” (Coin Change); cuándo usar top-down vs bottom-up; reducción de espacio en 2D. |
| **Patrones** | Definir subproblema → recurrencia → casos base → orden de cálculo → complejidad. |

Con esto se cierra el bloque de **programación dinámica** en el curso. El siguiente tema (segundo examen) es **algoritmos voraces (greedy)**; el enunciado está en la carpeta **[Clase 7 de marzo](../Clase%207%20de%20marzo/ENUNCIADO_EXAMEN2.md)**.

---

## 7. Video recomendado y material adicional

### 7.1 Video para ver en casa

Se recomienda ver **al menos uno** de los siguientes para afianzar DP (en inglés, con subtítulos):

- **NeetCode – Dynamic Programming (Full Course):**  
  🔗 **https://www.youtube.com/watch?v=oBt53YbR9Kk**  
  Curso completo de DP: patrones, memoización, tabulación y varios problemas clásicos (Fibonacci, grid, coin change, etc.).

- **freeCodeCamp – Dynamic Programming:**  
  🔗 **https://www.youtube.com/watch?v=aPQY__2H3tE**  
  Explicación clara de qué es DP, cuándo usarlo y ejemplos.

- **Back To Back SWE – Dynamic Programming:**  
  🔗 **https://www.youtube.com/watch?v=VC4a0qX4htU**  
  Enfoque en cómo pensar la recurrencia y pasar de recursión a DP.

*(Puedes sustituir por un video en español que uses en tu curso; deja aquí el enlace que prefieras.)*

### 7.2 Material adicional (lecturas y práctica)

- **LeetCode – Dynamic Programming:**  
  🔗 **https://leetcode.com/tag/dynamic-programming/**  
  Lista de problemas etiquetados como DP; ideal para practicar después de la clase.

- **CP-Algorithms – Dynamic Programming:**  
  🔗 **https://cp-algorithms.com/dynamic_programming/intro-to-dp.html**  
  Introducción y ejemplos (LIS, LCS, knapsack, etc.) con fórmulas y complejidad.

- **GeeksforGeeks – Dynamic Programming:**  
  🔗 **https://www.geeksforgeeks.org/dynamic-programming/**  
  Artículos y códigos sobre muchos problemas clásicos de DP.

- **MIT 6.006 – Lecture 19 (Dynamic Programming):**  
  Si tienes acceso a OpenCourseWare, la clase 19 de 6.006 repasa subestructura óptima y ejemplos (weighted interval scheduling, knapsack).

Usar este material para repasar antes del examen de greedy y para tener DP bien asentado de cara a problemas más avanzados.

---

## 8. Tarea (2 ejercicios)

La **tarea** con 2 ejercicios de DP para entregar está en **[TAREA.md](TAREA.md)**. Debes resolver cada uno con programación dinámica (memoización o tabulación), indicar subproblema y recurrencia, y dar el análisis de complejidad en notación Big O.
