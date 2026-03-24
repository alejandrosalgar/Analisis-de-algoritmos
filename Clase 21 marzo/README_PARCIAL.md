# Enunciado del parcial – Análisis de Algoritmos

**Asignatura:** Análisis de Algoritmos  
**Evaluación:** Parcial / entrega tipo examen (Clase 21 de marzo)

---

## Contenidos evaluados

- Programación dinámica: subproblemas, recurrencia, casos base, orden de cálculo (memoización o tabulación).
- Análisis de complejidad en tiempo y espacio (notación Big O) para soluciones DP.
- Problemas en una y dos dimensiones, y patrones típicos (secuencias, partición, restricciones sobre índices o sobre sumas).
- Relación entre la definición del estado (`dp[i]`, `dp[i][j]`, etc.) y la implementación eficiente.

---

## Ejercicios del parcial

Debes resolver los siguientes **5 problemas** en **LeetCode** hasta obtener **Accepted**. Cada uno está etiquetado como **Medium** e incluye **Dynamic Programming** como enfoque esperado. Luego sube al **repositorio del grupo** el **pantallazo** del resultado (donde se vea el Accepted) y el **código** de cada solución.

**Fecha límite de entrega (revisión): viernes 4 de abril de 2026.**

---

### Ejercicio 1 – LeetCode: Longest Increasing Subsequence (300)

**Enunciado:**  
Dado un arreglo de enteros `nums`, devolver la **longitud** de la **subsecuencia estrictamente creciente** más larga.

**Ejemplo:**
- Entrada: `nums = [10, 9, 2, 5, 3, 7, 101, 18]` → Salida: `4` (por ejemplo la subsecuencia `2, 3, 7, 101`).
- Entrada: `nums = [0, 1, 0, 3, 2, 3]` → Salida: `4`.

**URL:** https://leetcode.com/problems/longest-increasing-subsequence/

---

### Ejercicio 2 – LeetCode: Word Break (139)

**Enunciado:**  
Dados una cadena `s` y un arreglo de cadenas `wordDict` (las palabras del diccionario), devolver `true` si se puede segmentar `s` en una o más palabras separadas por espacios, de forma que **cada segmento** sea exactamente una palabra que aparece en `wordDict` (se pueden reutilizar las mismas palabras del diccionario tantas veces como haga falta).

**Ejemplo:**
- Entrada: `s = "leetcode"`, `wordDict = ["leet", "code"]` → Salida: `true` (`"leet code"`).
- Entrada: `s = "catsandog"`, `wordDict = ["cats", "dog", "sand", "and", "cat"]` → Salida: `false`.

**URL:** https://leetcode.com/problems/word-break/

---

### Ejercicio 3 – LeetCode: Decode Ways (91)

**Enunciado:**  
Se tiene una cadena `s` que solo contiene dígitos (`'0'`–`'9'`). Cada letra A–Z se codifica como `"1"` a `"26"`. Devolver el **número de formas** de decodificar `s` completo en letras válidas. Si la cadena no se puede decodificar de ninguna forma, devolver `0`.

**Ejemplo:**
- Entrada: `s = "12"` → Salida: `2` (`"AB"` como `1`+`2`, o `"L"` como `12`).
- Entrada: `s = "226"` → Salida: `3`.

**URL:** https://leetcode.com/problems/decode-ways/

---

### Ejercicio 4 – LeetCode: Longest Common Subsequence (1143)

**Enunciado:**  
Dadas dos cadenas `text1` y `text2`, devolver la longitud de su **subsecuencia común más larga**. Si no hay caracteres comunes en orden, la respuesta es `0`.

**Ejemplo:**
- Entrada: `text1 = "abcde"`, `text2 = "ace"` → Salida: `3` (`"ace"`).
- Entrada: `text1 = "abc"`, `text2 = "abc"` → Salida: `3`.
- Entrada: `text1 = "abc"`, `text2 = "def"` → Salida: `0`.

**URL:** https://leetcode.com/problems/longest-common-subsequence/

---

### Ejercicio 5 – LeetCode: Partition Equal Subset Sum (416)

**Enunciado:**  
Dado un arreglo de enteros **positivos** `nums`, devolver `true` si los elementos pueden particionarse en **dos subconjuntos disjuntos** con la **misma suma** (cada elemento debe usarse exactamente en uno de los dos subconjuntos). Si no es posible, devolver `false`.

**Ejemplo:**
- Entrada: `nums = [1, 5, 11, 5]` → Salida: `true` (por ejemplo `{1, 5, 5}` y `{11}`).
- Entrada: `nums = [1, 2, 3, 5]` → Salida: `false`.

**URL:** https://leetcode.com/problems/partition-equal-subset-sum/

---

## Resumen – Enlaces

| # | Plataforma | Problema | Dificultad | URL |
|---|------------|----------|------------|-----|
| 1 | LeetCode | Longest Increasing Subsequence (300) | Medium | https://leetcode.com/problems/longest-increasing-subsequence/ |
| 2 | LeetCode | Word Break (139) | Medium | https://leetcode.com/problems/word-break/ |
| 3 | LeetCode | Decode Ways (91) | Medium | https://leetcode.com/problems/decode-ways/ |
| 4 | LeetCode | Longest Common Subsequence (1143) | Medium | https://leetcode.com/problems/longest-common-subsequence/ |
| 5 | LeetCode | Partition Equal Subset Sum (416) | Medium | https://leetcode.com/problems/partition-equal-subset-sum/ |

---

## Entrega

Para cada uno de los **5** ejercicios:

1. Resolver en **LeetCode** hasta **Accepted** (solución con enfoque de **programación dinámica**).
2. Subir al **repositorio del grupo**: **pantallazo** (Accepted visible) y **código** de la solución.
3. **Fecha límite:** **viernes 4 de abril de 2026** (revisión de entregas).

*(Opcional según criterio del docente: acompañar cada envío con una línea indicando el **estado DP** usado —por ejemplo `dp[i]` o `dp[i][j]`— y la complejidad en tiempo y espacio.)*
