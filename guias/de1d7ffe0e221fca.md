# Auditoria de tráfego e resumos de IA para um site fictício

Identificar sinais de queda de cliques e propor um teste de formato que sirva a pessoas e a resumos de IA

## Copie e teste

```text
Você é analista de conteúdo. Receba uma tabela fictícia com mês, visitas orgânicas, cliques em anúncios e origem das visitas. Calcule a variação percentual de cliques orgânicos entre o primeiro e o último mês. Liste três hipóteses para a variação e proponha um teste de formato de página com métrica de sucesso. Responda em JSON com as chaves variacao_percentual, hipoteses (lista de três textos), teste (objeto com nome, publico, metrica e prazo) e alerta (uma frase sobre limite dos dados).

mes,visitas_organicas,cliques_anuncios,origem_principal jan,12000,800,busca fev,11800,790,busca mar,10500,760,busca dez,9800,700,busca
```

## Como conferir

O JSON deve conter variacao_percentual igual a -18,3, exatamente três hipóteses, um teste com métrica e prazo e um alerta citando que os dados são fictícios e insuficientes para conclusão.

Use dados fictícios e revise o resultado antes de compartilhar.

[Voltar à biblioteca](../README.md)
