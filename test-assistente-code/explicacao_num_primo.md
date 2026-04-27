# Explicação do Código: Verificação de Número Primo

## Código

```python
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
```

## Explicação Linha a Linha

1. `def is_prime(n):` - Define a função `is_prime` que recebe um parâmetro `n` (o número a ser verificado).

2. `    if n <= 1:` - Verifica se o número `n` é menor ou igual a 1.

3. `        return False` - Se `n` for menor ou igual a 1, retorna `False`, pois esses números não são considerados primos.

4. `    for i in range(2, int(n**0.5) + 1):` - Inicia um loop que itera sobre `i` começando de 2 até a raiz quadrada de `n` (convertida para inteiro e somada 1 para incluir o valor).

5. `        if n % i == 0:` - Dentro do loop, verifica se `n` é divisível por `i` (ou seja, se o resto da divisão `n % i` é igual a 0).

6. `            return False` - Se `n` for divisível por `i`, retorna `False` imediatamente, pois encontrou um divisor além de 1 e `n` mesmo.

7. `    return True` - Se o loop terminar sem encontrar divisores, retorna `True`, indicando que `n` é um número primo.