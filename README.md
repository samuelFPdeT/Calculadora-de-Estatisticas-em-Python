# Calculadora Estatística em Python

Este projeto é uma calculadora de medidas estatísticas feita em Python. A pessoa escolhe uma operação, digita os números separados por vírgula e o programa calcula o resultado.

## Medidas disponíveis

1. **Média** — soma os valores e divide pela quantidade de números.
2. **Moda** — encontra o valor ou os valores que aparecem mais vezes. Se houver empate, mostra todas as modas.
3. **Mediana** — ordena os valores e encontra o valor central. Se houver uma quantidade par de números, calcula a média dos dois valores centrais.
4. **Medidas de amplitude** — oferece:
   - **Amplitude total:** maior valor menos menor valor.
   - **Amplitude interquartílica:** terceiro quartil menos primeiro quartil. O programa encontra os quartis calculando a mediana das metades inferior e superior.
   - **Amplitude interdecílica:** percentil 90 menos percentil 10, usando interpolação entre valores ordenados.
   - **Largura de classe:** amplitude total dividida pela quantidade de classes informada.
5. **Variância** — oferece o cálculo populacional ou amostral.

## Como usar

Execute o programa em Python. No menu principal, escolha uma opção digitando o número correspondente. Quando solicitado, informe os valores separados por vírgulas.

Exemplo de entrada:

```text
2, 4, 4, 6
```

## Exemplos

### Média

Entrada:

```text
2, 4, 6
```

Cálculo: `(2 + 4 + 6) / 3`

Resultado:

```text
Média: 4.0
```

### Moda

Entrada:

```text
2, 2, 4, 4, 6
```

Os valores 2 e 4 aparecem duas vezes cada, mais do que os outros.

Resultado:

```text
Moda: [2.0, 4.0]
```

### Mediana

Entrada:

```text
2, 4, 6, 8
```

Os dois valores centrais são 4 e 6. A mediana é `(4 + 6) / 2`.

Resultado:

```text
Mediana: 5.0
```

### Amplitude total

Entrada:

```text
2, 4, 6, 8
```

Cálculo: `8 - 2`

Resultado:

```text
Amplitude: 6.0
```

### Amplitude interquartílica

Entrada:

```text
1, 2, 3, 4, 5, 6, 7, 8
```

O programa calcula a mediana da metade inferior para obter Q1 e a mediana da metade superior para obter Q3. Depois calcula `Q3 - Q1`.

### Amplitude interdecílica

Entrada:

```text
1, 2, 3, 4, 5, 6, 7, 8, 9, 10
```

O programa estima P10 e P90 por interpolação e calcula `P90 - P10`.

### Largura de classe

Se os valores vão de 2 a 10 e a pessoa informa 4 classes, a amplitude total é `10 - 2 = 8`. A largura calculada é `8 / 4 = 2`.

### Variância populacional

Entrada:

```text
2, 4, 6
```

A média é 4. O programa calcula a soma dos quadrados das diferenças em relação à média e divide pela quantidade de valores:

```text
Variância Populacional: 2.6666666666666665
```

### Variância amostral

Com os mesmos valores, o programa divide a soma dos quadrados das diferenças por `n - 1`, em vez de `n`:

```text
Variância Amostral: 4.0
```

## Observações

- Digite os números separados por vírgulas.
- A amplitude interquartílica usa o método da mediana das metades; outros métodos estatísticos podem produzir quartis diferentes.
- A amplitude interdecílica usa interpolação para estimar os percentis.
- A variância amostral requer pelo menos dois valores.
