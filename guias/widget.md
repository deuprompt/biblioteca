# Um widget que mostra a próxima reunião

[Guia de widgets do Claude](https://claude.com/resources/articles/make-widgets)

Comece sem conectar a agenda. Peça uma prévia com estes dados fictícios.

```text
Crie um widget compacto para a próxima reunião do dia.
Use apenas estes eventos de teste. Agora são 14h10 no horário local.

09h00–09h30 • encerrada
14h30–15h00 • confirmada
16h00–16h30 • cancelada

Mostre “Próxima reunião”, o horário inicial e o tempo restante na última
atualização. Oculte nomes, assuntos, descrições, participantes e links.
Ignore eventos encerrados ou cancelados. Se não houver outro compromisso,
mostre “Sem reuniões hoje”. Indique a hora da última atualização.
Se você não puder criar um widget, mostre a prévia como texto.
```

**Resultado esperado às 14h10**

> Próxima reunião · 14h30  
> Faltam 20 minutos · Atualizado às 14h10

**Teste de borda.** Mude a hora para 15h05. O evento das 16h está cancelado, então a resposta deve ser “Sem reuniões hoje”.

Se decidir usar a agenda real, revise as permissões primeiro. O tempo exibido depende da última atualização. Mantenha o alarme do calendário para lembretes pontuais.

[Voltar à biblioteca](../README.md)
