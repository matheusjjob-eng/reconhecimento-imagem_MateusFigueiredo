# Erros encontrados no arquivo debug.py

## Lista de erros identificados

1. **Linha 6:**
   - Erro de sintaxe: falta aspas na string do input.
   - Código: `item1 = float(input(Preço do item 1? ))`
   - Correto: `item1 = float(input("Preço do item 1? "))`

2. **Linha 20:**
   - `desconto_cupom` é recebido como string, mas usado como número.
   - Código: `desconto_cupom = (input(...))`
   - Correto: `desconto_cupom = float(input(...))`

3. **Linha 21:**
   - `desconto_cupom` precisa ser convertido para número antes do cálculo.
   - Código: `desconto = subtotal * (desconto_cupom / 100)`
   - Correto: `desconto = subtotal * (desconto_cupom / 100)` (após conversão para float)

4. **Linha 32:**
   - Print sem f-string.
   - Código: `print(" Item 2:        R$ {total_item2:.2f}")`
   - Correto: `print(f" Item 2:        R$ {total_item2:.2f}")`

5. **Linha 38:**
   - Indentação incorreta no bloco if.
   - Código: `if desconto_cupom > 0: print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")`
   - Correto:
     ```python
     if desconto_cupom > 0:
         print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
     ```

6. **Linha 38:**
   - Comparação de string com inteiro pode causar erro.
   - Código: `if desconto_cupom > 0:`
   - Correto: `if desconto_cupom > 0:` (após conversão para float)

## Observação
Corrigindo esses pontos, o código funcionará corretamente.
