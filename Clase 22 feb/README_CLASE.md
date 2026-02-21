# Clase 22 de febrero – Ejemplos y ejercicios resueltos

Material de la clase: ejemplos de análisis de complejidad y ejercicios similares al parcial resueltos (versión sin optimizar y versión optimizada). Los **enunciados y URLs del parcial** están en [README_PARCIAL.md](README_PARCIAL.md).

---

## 1. Ejemplos para la clase

### Ejemplo 1: Búsqueda lineal vs búsqueda binaria

| Enfoque              | Idea                               | Tiempo  | Cuándo usar      |
|----------------------|------------------------------------|---------|------------------|
| Búsqueda lineal      | Recorrer el arreglo hasta encontrar| O(n)    | Arreglo no ordenado |
| Búsqueda binaria     | Dividir por la mitad en cada paso   | O(log n)| Arreglo ordenado |

**Conclusión:** Si podemos mantener el arreglo ordenado, la búsqueda pasa de O(n) a O(log n).

---

### Ejemplo 2: Contar duplicados

- **Fuerza bruta:** Para cada elemento, recorrer el resto y contar coincidencias → O(n²).
- **Óptimo:** Un solo recorrido guardando frecuencias en un diccionario/set → O(n).

---

### Ejemplo 3: Dos punteros en arreglo ordenado

Para "encontrar dos números que sumen X" en un arreglo **ordenado**:

- Puntero `i` al inicio y `j` al final.
- Si `nums[i] + nums[j] > target` → disminuir `j`.
- Si `nums[i] + nums[j] < target` → aumentar `i`.
- Una sola pasada → O(n) en tiempo y O(1) en espacio.

---

## 2. Ejercicios similares resueltos (sin optimizar y optimizado)

A continuación se muestran ejercicios parecidos a los del parcial, con **solución sin optimizar** (fuerza bruta) y **solución optimizada**, para practicar el análisis de complejidad.

---

### Ejercicio A: Valid Anagram

**Enunciado:** Dadas dos cadenas `s` y `t`, determinar si `t` es un anagrama de `s` (mismas letras y mismas frecuencias).

---

#### Solución sin optimizar (fuerza bruta)

Para cada carácter de `s`, buscarlo en una copia de `t` y eliminarlo. Si en algún momento no está o las longitudes difieren, no son anagramas.

```python
def is_anagram_brute_force(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    t_list = list(t)
    for c in s:
        if c not in t_list:
            return False
        t_list.remove(c)
    return True
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n²) (por el `remove` y la búsqueda en lista) |
| Espacio     | O(n)  |

---

#### Solución optimizada (conteo)

Un solo recorrido contando frecuencias de `s` y restando con las de `t`. Si algún conteo queda negativo, no es anagrama.

```python
def is_anagram_optimized(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    cuenta = {}
    for c in s:
        cuenta[c] = cuenta.get(c, 0) + 1
    for c in t:
        cuenta[c] = cuenta.get(c, 0) - 1
        if cuenta[c] < 0:
            return False
    return True
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n)  |
| Espacio     | O(1) si alfabeto fijo (o O(k) con k tamaño del alfabeto) |

---

### Ejercicio B: Contains Duplicate

**Enunciado:** Dado un arreglo de enteros, devolver `true` si algún valor aparece al menos dos veces.

---

#### Solución sin optimizar (fuerza bruta)

Dos ciclos anidados: para cada posición `i`, revisar si `nums[i]` aparece de nuevo en el resto del arreglo.

```python
def contains_duplicate_brute_force(nums: list[int]) -> bool:
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] == nums[j]:
                return True
    return False
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n²) |
| Espacio     | O(1)  |

---

#### Solución optimizada (set)

Un solo recorrido guardando cada valor en un conjunto. Si antes de insertar el valor ya está en el set, hay duplicado.

```python
def contains_duplicate_optimized(nums: list[int]) -> bool:
    vistos = set()
    for x in nums:
        if x in vistos:
            return True
        vistos.add(x)
    return False
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n)  |
| Espacio     | O(n)  |

---

### Ejercicio C: Best Time to Buy and Sell Stock

**Enunciado:** Dado un arreglo `prices` (precio por día), devolver la máxima ganancia posible comprando un día y vendiendo en otro posterior.

---

#### Solución sin optimizar (fuerza bruta)

Probar todos los pares (día compra, día venta) con día compra < día venta y quedarse con la mayor ganancia.

```python
def max_profit_brute_force(prices: list[int]) -> int:
    n = len(prices)
    mejor = 0
    for i in range(n):
        for j in range(i + 1, n):
            ganancia = prices[j] - prices[i]
            if ganancia > mejor:
                mejor = ganancia
    return mejor
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n²) |
| Espacio     | O(1)  |

---

#### Solución optimizada (un recorrido)

En un solo recorrido mantener el **mínimo precio visto hasta el momento** y la **mejor ganancia** hasta el momento (venta hoy menos ese mínimo).

```python
def max_profit_optimized(prices: list[int]) -> int:
    if not prices:
        return 0
    min_precio = prices[0]
    mejor_ganancia = 0
    for p in prices[1:]:
        ganancia = p - min_precio
        if ganancia > mejor_ganancia:
            mejor_ganancia = ganancia
        if p < min_precio:
            min_precio = p
    return mejor_ganancia
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n)  |
| Espacio     | O(1)  |

---

## 3. Relación con el parcial

Los ejercicios del parcial (enunciados completos y URLs) están en **[README_PARCIAL.md](README_PARCIAL.md)**. Son los mismos tipos de problemas: anagramas, duplicados, máximo beneficio y un problema de recorrido en Codeforces. Resuélvelos en las plataformas, obtén **Accepted**, y sube **pantallazo + código** al repositorio del grupo. **La entrega será revisada el sábado 28 de febrero.**
