# Um agente para encontrar tempo de foco

[Anúncio do agente do Gemini](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)

Experimente primeiro com a agenda fictícia a seguir. O exercício também funciona em um chat comum.

```text
Atue como assistente de planejamento. Encontre duas opções de 45 minutos
para revisar uma apresentação, entre 9h e 12h, no horário local.
Deixe dez minutos livres antes e depois de cada reunião.
Considere ocupado apenas o que estiver listado. Não abra minha agenda,
não crie eventos, não envie convites e não cancele compromissos.

Reuniões de hoje
09h00–09h20 • equipe
10h30–11h00 • cliente

Mostre os intervalos livres, o cálculo dos minutos e uma opção para cada
intervalo que comporte a tarefa. Se faltar tempo, explique a restrição.
Termine perguntando qual horário eu prefiro.
```

**Compare com o gabarito**

| Livre após as margens | Duração | Bloco possível |
| --- | --- | --- |
| 09h30–10h20 | 50 min | 09h30–10h15 |
| 11h10–12h00 | 50 min | 11h10–11h55 |

Troque 45 por 60 minutos. O agente deve informar que nenhum intervalo comporta a tarefa. Se ele mover uma reunião, descarte a sugestão.

[Voltar à biblioteca](../README.md)
