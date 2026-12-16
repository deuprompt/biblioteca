# De notas soltas a três slides de reunião

O Claude para PowerPoint passou a criar vários slides em paralelo. Você pode usar este pedido no complemento ou obter o roteiro em um chat de texto. Na versão anunciada em 16/12/2026, o complemento requer plano e versão do PowerPoint compatíveis. [Confira o anúncio da Anthropic](https://claude.com/changelog/claude-for-powerpoint-parallel-slides).

## Copie e troque as notas no fim

```text
Transforme minhas notas em três slides. Use só os fatos das notas.
Se faltar algo, escreva “a confirmar”.

1. Problema — o que precisa de atenção?
2. Evidência — qual dado comprova o problema?
3. Próxima ação — quem vai fazer o quê e quando?

Escreva um título curto e uma linha por slide. Se calcular um percentual,
mostre a conta nas notas do apresentador. Não invente a causa do problema.

Minhas notas
40 pedidos. 8 atrasados. Testar uma rota nova na sexta.
```

## Compare a resposta com o exemplo do vídeo

| Slide | Título | Linha de apoio |
| --- | --- | --- |
| 1 | Pedidos em atraso | Oito entregas passaram do prazo. |
| 2 | 20% dos pedidos atrasaram | 8 ÷ 40 × 100 = 20%. |
| 3 | Testar uma rota nova | Sexta-feira. Responsável a confirmar. |

O teste de rota é uma ideia de ação. As notas não comprovam que a rota causou o atraso. Se o modelo afirmar isso, peça que retire a conclusão.

**Teste rápido.** Apague “40 pedidos” e rode de novo. A porcentagem deve desaparecer, pois faltou o total.

Para repetir este formato em um agente compatível, use a [skill Notas em slides](../skills/notas-em-slides/SKILL.md).

[Voltar à biblioteca](../README.md)
