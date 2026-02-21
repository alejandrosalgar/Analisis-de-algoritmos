# Ejercicios similares a Two Sum

Problemas clásicos con **solución por fuerza bruta** y **solución optimizada**, siguiendo el mismo patrón de análisis de complejidad.

---

## 1. Two Sum II – Array ordenado

### Enunciado

Dado un arreglo de enteros **ordenado en orden no decreciente** y un entero `target`, devolver los **índices (1-indexed)** de dos números que sumen `target`. Solo existe una solución.

**Ejemplo:**
- Entrada: `nums = [2, 7, 11, 15]`, `target = 9`
- Salida: `[1, 2]` (porque `nums[0] + nums[1] = 2 + 7 = 9`)

---

### Solución fuerza bruta

Probar todos los pares de índices con dos ciclos anidados.

```python
def two_sum_ii_brute_force(nums: list[int], target: int) -> list[int]:
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i + 1, j + 1]  # 1-indexed
    return []
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n²) |
| Espacio     | O(1)  |

---

### Solución óptima: dos punteros

Usar un puntero al inicio y otro al final. Si la suma es mayor que `target`, mover el puntero derecho a la izquierda; si es menor, mover el puntero izquierdo a la derecha.

```python
def two_sum_ii_optimized(nums: list[int], target: int) -> list[int]:
    i, j = 0, len(nums) - 1
    while i < j:
        s = nums[i] + nums[j]
        if s == target:
            return [i + 1, j + 1]
        if s > target:
            j -= 1
        else:
            i += 1
    return []
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n)  |
| Espacio     | O(1)  |

---

## 2. Three Sum

### Enunciado

Dado un arreglo de enteros `nums`, devolver **todas las tripletas** `[nums[i], nums[j], nums[k]]` tales que `i != j`, `i != k`, `j != k` y `nums[i] + nums[j] + nums[k] = 0`. La solución no debe contener tripletas repetidas.

**Ejemplo:**
- Entrada: `nums = [-1, 0, 1, 2, -1, -4]`
- Salida: `[[-1, -1, 2], [-1, 0, 1]]`

---

### Solución fuerza bruta

Tres ciclos anidados para probar todas las tripletas y filtrar duplicados (por ejemplo con un set de tripletas ordenadas).

```python
def three_sum_brute_force(nums: list[int]) -> list[list[int]]:
    n = len(nums)
    resultado = set()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    tripleta = tuple(sorted([nums[i], nums[j], nums[k]]))
                    resultado.add(tripleta)
    return [list(t) for t in resultado]
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n³) |
| Espacio     | O(1) sin contar el set de salida; con set O(n³) en peor caso |

---

### Solución óptima: ordenar + dos punteros

Ordenar el arreglo. Para cada valor `nums[i]`, resolver “Two Sum” en el subarreglo `[i+1..n-1]` con target `-nums[i]` usando dos punteros (porque el subarreglo queda ordenado).

```python
def three_sum_optimized(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    n = len(nums)
    resultado = []
    for i in range(n):
        if i > 0 and nums[i] == nums[i - 1]:
            continue  # evitar duplicados en primer elemento
        j, k = i + 1, n - 1
        objetivo = -nums[i]
        while j < k:
            s = nums[j] + nums[k]
            if s == objetivo:
                resultado.append([nums[i], nums[j], nums[k]])
                while j < k and nums[j] == nums[j + 1]:
                    j += 1
                while j < k and nums[k] == nums[k - 1]:
                    k -= 1
                j += 1
                k -= 1
            elif s < objetivo:
                j += 1
            else:
                k -= 1
    return resultado
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n²) (ordenar O(n log n) + bucle externo O(n) × dos punteros O(n)) |
| Espacio     | O(1) sin contar el arreglo de salida (o O(log n) por el ordenamiento) |

---

## 3. Contains Duplicate

### Enunciado

Dado un arreglo de enteros `nums`, devolver `true` si algún valor aparece **al menos dos veces** y `false` si todos los elementos son distintos.

**Ejemplo:**
- Entrada: `nums = [1, 2, 3, 1]`
- Salida: `true`

---

### Solución fuerza bruta

Para cada posición `i`, revisar si `nums[i]` aparece de nuevo en `[i+1..n-1]`.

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

### Solución óptima: conjunto (set)

Recorrer el arreglo una vez y guardar cada valor en un `set`. Si antes de insertar el valor ya está en el set, hay duplicado.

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

## 4. Valid Anagram

### Enunciado

Dadas dos cadenas `s` y `t`, devolver `true` si `t` es un **anagrama** de `s` (mismas letras y mismas frecuencias, en cualquier orden). Asumir que solo hay letras minúsculas.

**Ejemplo:**
- Entrada: `s = "anagram"`, `t = "nagaram"`
- Salida: `true`

---

### Solución fuerza bruta

Para cada carácter de `s`, buscarlo en `t` y “marcarlo” como usado (por ejemplo quitándolo de una copia de `t`). Si longitudes difieren, no son anagramas.

```python
def is_anagram_brute_force(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    t_list = list(t)
    for c in s:
        if c not in t_list:
            return False
        t_list.remove(c)  # eliminar una ocurrencia
    return True
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n²) (por el `remove` y la búsqueda en lista) |
| Espacio     | O(n) por la copia de `t` |

---

### Solución óptima: conteo con diccionario (o array)

Contar frecuencias de cada letra en `s` y restar con las de `t`. Si todos los conteos quedan en 0, son anagramas.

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

Alternativa con array de 26 posiciones (solo letras minúsculas):

```python
def is_anagram_optimized_array(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    freq = [0] * 26
    for c in s:
        freq[ord(c) - ord('a')] += 1
    for c in t:
        idx = ord(c) - ord('a')
        freq[idx] -= 1
        if freq[idx] < 0:
            return False
    return True
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n)  |
| Espacio     | O(1) si usamos array de 26; O(k) con diccionario (k = tamaño del alfabeto) |

---

## 5. Two Sum – Variante: contar pares

### Enunciado

Dado un arreglo de enteros `nums` y un entero `target`, devolver el **número de pares de índices (i, j)** con `i < j` tales que `nums[i] + nums[j] == target`. (Si solo hubiera que devolver índices de un par, sería el Two Sum clásico.)

**Ejemplo:**
- Entrada: `nums = [1, 2, 2, 3]`, `target = 4`
- Salida: `2` (pares: (0,3) con 1+3 y (1,3) con 2+3)

---

### Solución fuerza bruta

Dos ciclos anidados contando todos los pares que suman `target`.

```python
def count_two_sum_brute_force(nums: list[int], target: int) -> int:
    n = len(nums)
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                count += 1
    return count
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n²) |
| Espacio     | O(1)  |

---

### Solución óptima: hash map de frecuencias

Recorrer una vez y para cada `nums[i]` contar cuántas veces hemos visto `target - nums[i]`; sumar ese número al total. Luego actualizar la frecuencia de `nums[i]`.

```python
def count_two_sum_optimized(nums: list[int], target: int) -> int:
    freq = {}
    count = 0
    for x in nums:
        complemento = target - x
        count += freq.get(complemento, 0)
        freq[x] = freq.get(x, 0) + 1
    return count
```

| Complejidad | Valor |
|-------------|--------|
| Tiempo      | O(n)  |
| Espacio     | O(n)  |

---

## Resumen de complejidades

| Ejercicio           | Fuerza bruta  | Óptima     |
|---------------------|---------------|------------|
| Two Sum II          | O(n²) / O(1)  | O(n) / O(1) |
| Three Sum           | O(n³)         | O(n²)       |
| Contains Duplicate  | O(n²) / O(1)  | O(n) / O(n) |
| Valid Anagram       | O(n²) / O(n)  | O(n) / O(1) |
| Contar pares Two Sum| O(n²) / O(1)  | O(n) / O(n) |

En todos los casos la idea es la misma: **reducir búsquedas repetidas** usando una estructura (hash map, set, o dos punteros cuando el arreglo está ordenado) para pasar de varias pasadas anidadas a una o dos pasadas lineales.
