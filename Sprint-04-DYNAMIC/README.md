# Otimização de Consumo de Insumos em Unidades de Diagnóstico  
**Modelagem por Programação Dinâmica — Top-down e Bottom-up**

## Descrição do Problema

Nas unidades de diagnóstico, o consumo diário de insumos (reagentes e descartáveis) nem sempre é registrado com precisão, dificultando o **controle de estoque** e a **previsão de reposição**.  

O objetivo deste projeto é **modelar e resolver o problema de controle de estoques** utilizando **Programação Dinâmica (PD)** para **minimizar os custos totais** de operação, considerando:

- Custo fixo de pedido (`F`)
- Custo unitário de compra (`C`)
- Custo de armazenagem (`H`)
- Custo de falta (`P`)
- Capacidade máxima de estoque (`I_MAX`)

A solução gera uma **política ótima de reposição** para um horizonte de tempo finito com demandas conhecidas.

---

## Formulação do Problema

### Estados
- `inv_t`: nível de estoque no início do período `t`.

### Decisão
- `q_t`: quantidade a ser pedida no início do período `t`.

### Função de transição

\[
inv_{t+1} = \max(0, inv_t + q_t - d_t)
\]

\[
shortage_t = \max(0, d_t - (inv_t + q_t))
\]

### Função objetivo

Minimizar o custo total ao longo de `T` períodos:

\[
\text{Custo Total} = \sum_{t=1}^{T} \Big[ F \cdot [q_t > 0] + Cq_t + H \cdot inv_{t+1} + P \cdot shortage_t \Big]
\]

### Restrições

\[
0 \leq q_t \leq I_{MAX} - inv_t
\]

---

##  Estrutura do Código

`dp_inventory.py` - Implementa os algoritmos de PD (`top_down` e `bottom_up`) e a função de custo de cada período.
`demo.py` - Script principal de demonstração que executa ambas as versões, imprime resultados e valida igualdade entre elas.

---

## Algoritmos Implementados

### **Versão Top-down (Recursiva com Memoização)**
- Utiliza uma função recursiva `dp(t, inv)` com cache de resultados (`memo`).
- Explora todas as decisões possíveis (`q`) para cada estado.
- Retorna o custo mínimo acumulado até o final do horizonte.

### **Versão Bottom-up (Iterativa)**
- Constrói a tabela de valores `V[t][inv]` do final para o início.
- Garante a mesma política ótima da versão recursiva.
- Mais eficiente em memória e tempo para horizontes grandes.

Ambas as versões produzem resultados idênticos, verificados no `demo()`.

---

## Execução do Demo

```bash
python demo.py


=== DEMANDA ===
[12, 9, 15, 7, 10, 6, 13, 8, 11, 9]

--- Top-down ---
Custo total: 124.8
Política: [10, 0, 12, 8, 0, 6, 9, 0, 11, 0]

--- Bottom-up ---
Custo total: 124.8
Política: [10, 0, 12, 8, 0, 6, 9, 0, 11, 0]

Ambas as versões produzem os mesmos resultados.

```
 **Integrantes**
- Guilherme Barbiero RM555185
- Marco Antonio RM556818
- Vinicius Castro RM556137
- Camila Mie Takara RM555418
- Matheus Cantiere RM558479

