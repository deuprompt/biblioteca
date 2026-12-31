# Como pedir uma revisão de código com IA que mostra o bug

Encontre um erro no limite de idade com um caso de teste.

## Prompt

```text
Revise a mudança. Para cada bug, indique linha, entrada que reproduz o defeito, resultado atual, esperado e impacto. Identifique hipóteses. Regra: liberar a partir dos 18 anos. Python: def liberar(idade): return idade > 18
```

## Como conferir

Teste 17, 18 e 19 anos. A regra deve liberar apenas os dois últimos casos.

[Voltar à biblioteca](../README.md)
