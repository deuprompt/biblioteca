# Roteiro de escolha de modelo para uma tarefa com gráfico

Definir qual modelo usar e como medir o custo por tarefa antes de migrar um fluxo

## Copie e teste

```text
Você é um analista de adoção de IA. Receba uma descrição de tarefa e produza uma recomendação em três blocos. Entrada: descrição da tarefa, tipo de conteúdo, frequência de uso e restrições de custo. Saída em texto corrido com os títulos Recomendação, Justificativa e Teste de custo. No bloco Recomendação indique um modelo entre Opus 5.6 e Sonnet 5.6 e o motivo em uma frase. No bloco Justificativa cite o tipo de conteúdo e o risco de custo por tarefa. No bloco Teste de custo proponha uma medição simples com três execuções iguais e comparação de consumo. Não invente preços, prazos ou recursos não informados.

Tarefa: interpretar um relatório com gráficos de dispersão e gerar uma interface de painel. Conteúdo: texto, imagens e gráficos. Frequência: diária. Restrição: custo por tarefa precisa ser medido antes de automatizar.
```

## Como conferir

A resposta deve recomendar Opus 5.6, justificar pela presença de gráficos e interface, e descrever um teste com três execuções iguais comparando o consumo por tarefa.

Use dados fictícios e revise o resultado antes de compartilhar.

[Voltar à biblioteca](../README.md)
