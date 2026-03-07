# Segundo examen – Algoritmos voraces (Greedy) – LeetCode

Segundo examen del curso: **5 ejercicios de algoritmos greedy** en LeetCode. Debes resolver cada problema aplicando una estrategia voraz, justificando brevemente la elección y dando el análisis de complejidad (tiempo y espacio) en notación Big O.

---

## Información general

| Aspecto | Descripción |
|--------|-------------|
| **Tema** | Algoritmos voraces (greedy). |
| **Número de ejercicios** | 5. |
| **Plataforma** | LeetCode (código en Python recomendado). |
| **Entregables** | Código aceptado en LeetCode + justificación greedy + análisis de complejidad por ejercicio. |

---

## Ejercicio 1: Assign Cookies (LeetCode 455)

🔗 **https://leetcode.com/problems/assign-cookies/**

- **Entrada:** `greed[i]` = grado de “avaricia” del niño i (tamaño mínimo de galleta que acepta); `size[j]` = tamaño de la galleta j.
- **Restricción:** Cada niño como máximo una galleta. La galleta `s` puede asignarse al niño i solo si `s >= greed[i]`.
- **Objetivo:** Maximizar el **número de niños satisfechos**.

**Qué se pide:** Solución greedy (por ejemplo ordenar niños y galletas y usar dos punteros), justificación del criterio y análisis O(·).

---

## Ejercicio 2: Non-overlapping Intervals (LeetCode 435)

🔗 **https://leetcode.com/problems/non-overlapping-intervals/**

- **Entrada:** Arreglo de intervalos `intervals[i] = [start_i, end_i]`. Dos intervalos se solapan si comparten algún punto.
- **Objetivo:** Devolver el **mínimo número de intervalos que hay que eliminar** para que los restantes no se solapen.

**Qué se pide:** Estrategia greedy (p. ej. ordenar por `end` y elegir o descartar en una pasada), justificación y complejidad.

---

## Ejercicio 3: Jump Game (LeetCode 55)

🔗 **https://leetcode.com/problems/jump-game/**

- **Entrada:** Arreglo `nums`, donde `nums[i]` es el salto máximo desde la posición i.
- **Objetivo:** Determinar si se puede **llegar al último índice** partiendo del índice 0 (sin pasar el final del arreglo).

**Qué se pide:** Solución greedy (p. ej. mantener el “alcance” máximo alcanzable y actualizarlo en cada paso), justificación y análisis de complejidad.

---

## Ejercicio 4: Best Time to Buy and Sell Stock II (LeetCode 122)

🔗 **https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/**

- **Entrada:** Arreglo `prices[i]` = precio del activo en el día i. Se pueden hacer **múltiples** operaciones comprar/vender (una tras otra), pero solo se puede tener un activo a la vez.
- **Objetivo:** Maximizar el **beneficio total** (suma de ganancias de cada operación).

**Qué se pide:** Estrategia greedy (p. ej. “comprar en valle y vender en pico” o sumar solo ganancias positivas consecutivas), justificación y complejidad.

---

## Ejercicio 5: Merge Intervals (LeetCode 56)

🔗 **https://leetcode.com/problems/merge-intervals/**

- **Entrada:** Arreglo de intervalos `intervals[i] = [start_i, end_i]`.
- **Objetivo:** Fusionar todos los intervalos que se solapan y devolver una lista de intervalos **no solapados** que cubran los mismos puntos que la entrada.

**Qué se pide:** Enfoque greedy (p. ej. ordenar por `start` y fusionar en una pasada), justificación y análisis O(·).

---

## Criterios de evaluación (orientativos)

Para cada uno de los 5 ejercicios:

1. **Correctitud:** La solución debe ser aceptada en LeetCode (Accepted).
2. **Estrategia greedy:** Código que implemente una decisión voraz clara (criterio de orden, regla de inclusión/exclusión o de avance).
3. **Justificación:** Breve explicación de por qué el criterio elegido conduce a una solución correcta (o óptima).
4. **Complejidad:** Análisis de tiempo y espacio en notación Big O.

---

## Entrega

Según indicación del docente (repositorio, plataforma o correo):

1. **Por cada ejercicio:**  
   - Enlace al problema en LeetCode.  
   - Código de la solución (Python).  
   - Pantallazo o comprobante de **Accepted** (opcional si el docente lo pide).  
   - Párrafo o comentarios con **justificación greedy** y **análisis de complejidad**.

2. **Formato:** Un documento o carpeta que agrupe los 5 ejercicios (por ejemplo un README por ejercicio o un solo PDF/MD con las cinco soluciones).

---

**Fecha del examen / entrega:** Según indicación del profesor en clase o en Teams.
