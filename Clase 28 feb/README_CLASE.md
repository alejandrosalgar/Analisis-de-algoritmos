# Clase 21 de marzo – Algoritmos voraces (Greedy)

Material del **segundo tema** del curso: introducción teórica a los algoritmos voraces, justificación de la estrategia, análisis de complejidad y ejercicios resueltos (enfoque ineficiente o incorrecto vs. enfoque greedy).  
Evaluación asociada: 20% (según capítulo XII del RE).

---

## 1. Introducción teórica a los algoritmos voraces

### 1.1 ¿Qué es un algoritmo voraz (greedy)?

Un **algoritmo voraz** (en inglés *greedy*) es una estrategia algorítmica que construye la solución **paso a paso**, tomando en cada paso la **decisión que parece mejor en ese momento**, sin volver atrás. Es decir:

- **No** reconsidera decisiones ya tomadas.
- **No** explora todas las posibilidades (a diferencia de fuerza bruta o backtracking).
- En cada paso elige **una opción localmente óptima** con la esperanza de que eso lleve a una **solución globalmente óptima**.

Por eso se dice que el algoritmo es “voraz”: “se queda” con lo que en ese instante parece más beneficioso, sin mirar las consecuencias a largo plazo de forma explícita.

---

### 1.2 Problemas de optimización

Los algoritmos voraces se aplican sobre todo a **problemas de optimización**, donde hay:

- Un **conjunto de candidatos** (objetos, intervalos, tareas, etc.).
- Una **función objetivo** que hay que maximizar o minimizar (ganancia, cantidad de elementos seleccionados, costo, etc.).
- **Restricciones** que debe cumplir cualquier solución válida.

En muchos de estos problemas, la estrategia greedy consiste en:

1. **Ordenar** los candidatos según algún criterio (por tiempo de fin, por tamaño, por valor unitario, etc.).
2. **Recorrer** en ese orden y, en cada paso, decidir si se incluye o no el candidato actual según las restricciones y el criterio elegido.

La clave está en **elegir bien el criterio** (y a veces el orden). Si el criterio es correcto, la solución greedy coincide con la óptima; si no, puede dar soluciones malas o incorrectas.

---

### 1.3 ¿Cuándo un algoritmo voraz es correcto?

No todos los problemas admiten una solución greedy correcta. Para que una estrategia voraz produzca **siempre** la solución óptima, el problema suele tener que cumplir dos propiedades (en la formulación que se da en muchos libros de algoritmos):

1. **Propiedad de la subestructura óptima**  
   Una solución óptima del problema contiene dentro de sí soluciones óptimas de **subproblemas** (por ejemplo, si la solución óptima incluye cierto elemento, el “resto” del problema también se resuelve de forma óptima con las decisiones restantes).

2. **Propiedad de la elección voraz (greedy choice)**  
   Existe una forma de elegir un elemento “localmente óptimo” de tal manera que esa elección forme parte de **alguna** solución óptima global. Es decir, no nos equivocamos al ser voraces en ese paso.

En la práctica, muchas veces se **justifica** el greedy mediante un argumento de tipo “si hubiera una solución óptima que no hiciera esta elección, podríamos sustituir algo por nuestra elección voraz y obtener una solución al menos tan buena”. Eso es lo que haremos en los ejercicios.

---

### 1.4 Ventajas y desventajas

| Aspecto | Descripción |
|--------|-------------|
| **Ventajas** | Fácil de pensar e implementar; normalmente **muy eficientes** en tiempo y a menudo en espacio (un solo recorrido, ordenar + una pasada). |
| **Desventajas** | **No** sirve para todos los problemas; si el problema no cumple las propiedades anteriores, el greedy puede dar soluciones incorrectas o de mala calidad. Hay que **justificar** por qué el criterio elegido lleva al óptimo. |

---

### 1.5 Ejemplos clásicos donde greedy funciona

- **Monedas (con sistema “normal”)**: Dar cambio con el mínimo número de monedas; en muchos sistemas monetarios basta con elegir siempre la moneda de mayor valor que no se pase del resto a devolver. (En sistemas arbitrarios esto puede fallar y hace falta programación dinámica.)
- **Actividades / intervalos**: Dado un conjunto de intervalos (actividades con inicio y fin), elegir el **máximo número de intervalos sin solapamiento**. La estrategia típica: ordenar por **tiempo de fin** y en cada paso elegir el siguiente que empiece después de que termine el último elegido.
- **Mochila fraccional**: Objetos con peso y valor; se puede tomar fracciones. El greedy por “valor por unidad de peso” (ordenar por valor/peso decreciente) da la solución óptima.
- **Código de Huffman**: Construcción de códigos prefijo óptimos para compresión; en cada paso se unen los dos símbolos (o nodos) de menor frecuencia.

En esta clase nos centramos en problemas de **selección de intervalos** y de **asignación/elección** que se resuelven bien con greedy, y comparamos con enfoques “malos” (fuerza bruta o estrategia incorrecta) para ver por qué el greedy es mejor.

---

### 1.6 Complejidad típica

- **Ordenar** los datos: O(n log n).
- **Una pasada** sobre los datos: O(n).
- **Total** típico: **O(n log n)** en tiempo. Espacio adicional a menudo O(1) o O(n) si guardamos una copia ordenada.

A continuación veremos dos problemas completos: uno de **intervalos no solapados** y otro de **asignación de recursos** (tipo “galletas y niños”), cada uno con una solución “mala” y la solución greedy correcta, con justificación y análisis de complejidad.

---

## 2. Ejercicio 1: Máximo número de intervalos no solapados

### 2.1 Enunciado

Se tienen **n** intervalos `[inicio_i, fin_i]`. Dos intervalos **se solapan** si comparten algún punto (por ejemplo `[1, 3]` y `[2, 4]` se solapan). Se quiere elegir el **máximo número de intervalos** de forma que **no haya dos que se solapen**.

Este problema es equivalente al de “scheduling” de actividades: cada intervalo es una actividad; queremos hacer el mayor número de actividades sin que dos se superpongan en el tiempo.

---

### 2.2 Solución “mala”: fuerza bruta (probar todos los subconjuntos)

Una idea directa es: probar **todos los subconjuntos** de intervalos, quedarse con los que sean válidos (sin solapamientos) y entre esos elegir uno de tamaño máximo.

**Problemas de este enfoque:**

- Número de subconjuntos = 2^n → **tiempo exponencial**.
- Para cada subconjunto hay que comprobar que no haya solapamientos: O(n²) en el peor caso por subconjunto.
- **Complejidad total**: O(2^n · n²), inaceptable para n grande.

Implementación de idea similar (generar combinaciones y ver cuántos intervalos no solapados podemos tener; aquí se simplifica con recursión que explora “tomar o no” cada intervalo, sin podas):

```python
def no_se_solapan(a: tuple, b: tuple) -> bool:
    """True si [a0,a1] y [b0,b1] no se solapan."""
    return a[1] <= b[0] or b[1] <= a[0]

def max_intervalos_brute(intervalos: list[tuple[int, int]]) -> int:
    """Fuerza bruta: revisar subconjuntos (O(2^n) llamadas)."""
    n = len(intervalos)
    mejor = 0

    def rec(i: int, elegidos: list[tuple[int, int]]) -> None:
        nonlocal mejor
        if i == n:
            # Verificar que no hay solapamientos entre elegidos
            for i in range(len(elegidos)):
                for j in range(i + 1, len(elegidos)):
                    if not no_se_solapan(elegidos[i], elegidos[j]):
                        return
            mejor = max(mejor, len(elegidos))
            return
        rec(i + 1, elegidos)
        rec(i + 1, elegidos + [intervalos[i]])

    rec(0, [])
    return mejor
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(2^n) (y comprobación de solapamientos añade factor adicional) |
| Espacio     | O(n) por la recursión y la lista de elegidos |

**Conclusión:** Este enfoque es correcto en idea pero **impracticable** para n grande. No explota la estructura del problema.

---

### 2.3 Solución greedy: ordenar por tiempo de fin

**Idea:** Ordenar los intervalos por **tiempo de fin** (segundo valor del par) de forma creciente. Recorrer en ese orden y, para cada intervalo, **elegirlo** si su inicio no es anterior al fin del último intervalo elegido. Así nos “liberamos” lo antes posible y dejamos más espacio para el resto.

**Justificación breve:** Cualquier solución óptima puede “sustituir” el primer intervalo que termina por el que elegiríamos nosotros (el que termina antes entre los que no se solapan con lo ya elegido). Por tanto, no perdemos optimalidad eligiendo el que termina antes.

**Implementación:**

```python
def max_intervalos_greedy(intervalos: list[tuple[int, int]]) -> int:
    if not intervalos:
        return 0
    # Ordenar por tiempo de FIN (segundo elemento)
    ordenados = sorted(intervalos, key=lambda x: x[1])
    count = 1
    ultimo_fin = ordenados[0][1]
    for i in range(1, len(ordenados)):
        inicio, fin = ordenados[i]
        if inicio >= ultimo_fin:
            count += 1
            ultimo_fin = fin
    return count
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n log n) por el ordenamiento + O(n) en el recorrido → **O(n log n)** |
| Espacio     | O(n) si sorted devuelve copia; O(1) extra |

**Conclusión:** Misma respuesta que la fuerza bruta, pero en tiempo **O(n log n)** y con código simple. La clave es el **criterio**: ordenar por fin e ir eligiendo mientras no se solapen.

---

### 2.4 Ejemplo numérico (Ejercicio 1)

Intervalos: `[(1, 4), (2, 5), (3, 6), (5, 7), (6, 8)]`.

- Ordenados por fin: `(1,4), (2,5), (3,6), (5,7), (6,8)`.
- Elegimos `(1, 4)` → último_fin = 4.
- `(2,5)`: inicio 2 < 4 → no.
- `(3,6)`: inicio 3 < 4 → no.
- `(5,7)`: inicio 5 ≥ 4 → sí → count=2, último_fin=7.
- `(6,8)`: inicio 6 < 7 → no.

Resultado: **2 intervalos** (por ejemplo `(1,4)` y `(5,7)`). Con fuerza bruta llegaríamos al mismo 2, pero con mucho más tiempo.

---

## 3. Ejercicio 2: Asignar “galletas” a “niños” (máximo satisfechos)

### 3.1 Enunciado

Hay **n** niños; el niño `i` tiene un valor `greed[i]` (grado de “avaricia” o tamaño mínimo de galleta que acepta). Hay **m** galletas de tamaños en el arreglo `size[]`. Cada niño como máximo recibe **una** galleta. Una galleta de tamaño `s` puede asignarse a un niño solo si `s >= greed[i]`. Objetivo: **maximizar el número de niños satisfechos** (cada uno con al menos una galleta que cumpla su condición).

Equivalente al problema LeetCode **Assign Cookies** (455).

---

### 3.2 Solución “mala”: asignar la galleta más grande al niño más exigente (estrategia incorrecta)

Una idea tentadora: “el niño más exigente es el que tiene menos opciones, así que le doy la galleta más grande que le alcance”. Eso es greedy en un sentido, pero el **criterio** (priorizar por avaricia del niño) no es el que maximiza el número de satisfechos.

**Contraejemplo:**  
Niños (greed): `[1, 2, 3]`. Galletas (size): `[1, 2]`.  
- Niño más exigente es 3; solo hay una galleta ≥ 3. Si no hay ninguna de tamaño ≥ 3, no le damos nada. Asignamos (2 → niño 3) y (1 → niño 1). Queda niño 2 sin galleta → **2 satisfechos**.  
- Si en cambio asignamos por “niño menos exigente primero”: galleta 1 → niño 1, galleta 2 → niño 2; niño 3 no recibe → también **2 satisfechos** en este ejemplo.  
En otros ejemplos, priorizar siempre al más exigente puede **empeorar** el total (porque gastas galletas grandes en uno solo y te quedas sin poder satisfacer a varios menos exigentes). La estrategia correcta es la contraria: **satisfacer primero a los menos exigentes con la galleta más pequeña que les sirva**, para no “malgastar” galletas grandes.

Otra “mala” opción es **fuerza bruta**: probar todas las asignaciones niño–galleta. Eso es factorial en el peor caso y poco práctico.

Aquí mostramos una implementación que **ordena por greed descendente** (niño más exigente primero) y asigna la galleta más pequeña que le alcance. En algunos casos puede dar resultado correcto, pero la justificación óptima está en el otro orden (niños de menor a mayor greed, galletas de menor a mayor).

**Versión “mala” (priorizar niños más exigentes):**

```python
def find_content_children_malo(greed: list[int], size: list[int]) -> int:
    """Estrategia incorrecta: ordenar niños por greed DESC y asignar galleta más pequeña que les sirva."""
    greed_ord = sorted(greed, reverse=True)
    size_ord = sorted(size)
    usado = [False] * len(size_ord)
    count = 0
    for g in greed_ord:
        for j in range(len(size_ord)):
            if not usado[j] and size_ord[j] >= g:
                usado[j] = True
                count += 1
                break
    return count
```

En el ejemplo `greed = [1, 2, 3]`, `size = [1, 2]`: niño 3 no tiene galleta ≥ 3; niño 2 recibe 2; niño 1 recibe 1 → 2. Pero si `greed = [2, 3]` y `size = [1, 2, 3]`, dar primero al 3 la galleta 3 y al 2 la 2 deja 2 satisfechos; dar primero al 2 la 1 y al 3 la 3 también 2. El verdadero problema de “priorizar al más exigente” aparece con más galletas pequeñas: conviene dar galletas pequeñas a niños poco exigentes y reservar las grandes para los más exigentes. La implementación “correcta” greedy es la siguiente.

| Complejidad (versión mala) | Valor |
|----------------------------|--------|
| Tiempo                     | O(n log n + m log m + n·m) en el peor caso (por el doble bucle interno) |
| Espacio                    | O(n + m) |

---

### 3.3 Solución greedy correcta: niños y galletas de menor a mayor

**Idea:** Ordenar **greed** de menor a mayor y **size** de menor a mayor. Con un índice en cada lista: para cada niño (empezando por el menos exigente), asignarle la **galleta más pequeña** que aún no esté usada y que sea ≥ su greed. Así no “gastamos” una galleta grande en un niño que podría haberse conformado con una pequeña.

**Justificación:** Cualquier solución óptima que satisfaga a k niños puede reordenar las asignaciones de forma que los k niños satisfechos sean los k menos exigentes y cada uno reciba la galleta más pequeña que le sirva. Nuestro greedy hace exactamente eso.

**Implementación:**

```python
def find_content_children_greedy(greed: list[int], size: list[int]) -> int:
    greed_ord = sorted(greed)
    size_ord = sorted(size)
    i = 0  # índice en niños (greed)
    j = 0  # índice en galletas (size)
    count = 0
    while i < len(greed_ord) and j < len(size_ord):
        if size_ord[j] >= greed_ord[i]:
            count += 1
            i += 1
            j += 1
        else:
            j += 1  # esta galleta no le sirve a nadie de los que quedan (todos piden más)
    return count
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n log n + m log m) por ordenar + O(n + m) en el while → **O(n log n + m log m)** |
| Espacio     | O(n + m) si se hace copia al ordenar; O(1) extra |

**Conclusión:** Un solo recorrido con dos punteros; el criterio correcto es “niños y galletas de menor a mayor” y asignar la galleta más pequeña que cumpla. La solución “mala” (priorizar al más exigente) no tiene la misma garantía de optimalidad y puede desperdiciar galletas.

---

### 3.4 Ejemplo numérico (Ejercicio 2)

- `greed = [1, 2, 3]`, `size = [1, 2]`.  
  Ordenados: greed `[1,2,3]`, size `[1,2]`.  
  Niño 1 → galleta 1 (1≥1), niño 2 → galleta 2 (2≥2), niño 3 sin galleta. **Resultado: 2.**

- `greed = [1, 2]`, `size = [1, 2, 3]`.  
  Niño 1 → 1, niño 2 → 2. **Resultado: 2.**

---

## 4. Resumen de la clase

| Tema | Contenido |
|------|------------|
| **Definición** | Algoritmo voraz: en cada paso se toma la decisión localmente óptima sin volver atrás. |
| **Uso** | Problemas de optimización (maximizar/minimizar algo bajo restricciones). |
| **Correctitud** | Requiere subestructura óptima y propiedad de la elección voraz; se justifica con “cambio a solución óptima”. |
| **Complejidad** | Típicamente O(n log n) por ordenar + una pasada. |
| **Ejercicio 1** | Intervalos no solapados: fuerza bruta O(2^n) vs greedy por “fin” O(n log n). |
| **Ejercicio 2** | Asignar galletas a niños: estrategia “mala” (priorizar exigentes) vs greedy correcto (menor greed, menor size, dos punteros). |

La **tarea** asociada a este tema (ejercicio greedy en LeetCode) está en **[README_TAREA.md](README_TAREA.md)**.
