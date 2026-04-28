# Explicação linha a linha do código refatoracao.py

## Código

```python
def c(l):
    t=0
    for i in range(len(l)):
        t=t+l[i]
    m=t/len(l)
    mx=l[0]
    mn=l[0]
    for i in range(len(l)):
        if l[i]>mx:
            mx=l[i]
        if l[i]<mn:
            mn=l[i]
    return t,m,mx,mn

x=[23,7,45,2,67,12,89,34,56,11]
a,b,c2,d=c(x)
print("total:",a)
print("media:",b)
print("maior:",c2)
print("menor:",d)
```

## Explicação linha a linha

1. `def c(l):` — Define uma função chamada `c` que recebe uma lista `l` como parâmetro.
2. `t=0` — Inicializa a variável `t` para armazenar o total (soma) dos elementos da lista.
3. `for i in range(len(l)):` — Percorre todos os índices da lista.
4. `t=t+l[i]` — Soma cada elemento da lista à variável `t`.
5. `m=t/len(l)` — Calcula a média dos elementos, dividindo o total pelo número de elementos.
6. `mx=l[0]` — Inicializa a variável `mx` (maior valor) com o primeiro elemento da lista.
7. `mn=l[0]` — Inicializa a variável `mn` (menor valor) com o primeiro elemento da lista.
8. `for i in range(len(l)):` — Percorre novamente todos os índices da lista.
9. `if l[i]>mx:` — Se o elemento atual for maior que `mx`, atualiza `mx`.
10. `if l[i]<mn:` — Se o elemento atual for menor que `mn`, atualiza `mn`.
11. `return t,m,mx,mn` — Retorna uma tupla com o total, a média, o maior e o menor valor.
12. `x=[23,7,45,2,67,12,89,34,56,11]` — Cria uma lista de números inteiros.
13. `a,b,c2,d=c(x)` — Chama a função `c` passando a lista `x` e armazena os resultados nas variáveis `a`, `b`, `c2` e `d`.
14. `print("total:",a)` — Exibe o total dos valores da lista.
15. `print("media:",b)` — Exibe a média dos valores da lista.
16. `print("maior:",c2)` — Exibe o maior valor da lista.
17. `print("menor:",d)` — Exibe o menor valor da lista.
