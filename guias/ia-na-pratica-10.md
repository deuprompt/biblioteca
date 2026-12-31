# Como pedir à IA um teste sem enviar um e-mail de verdade

Simule um serviço de e-mail em um teste unitário com Python.

## Prompt

```text
Em Python, crie um teste com unittest.mock.Mock para esta função: def avisar(enviar): enviar("ana@example.org"). Passe um mock no lugar de enviar. Confira se houve exatamente uma chamada com esse endereço. Não use rede. Mostre como o teste detecta envio duplicado.
```

## Como conferir

Uma chamada deve passar e duas devem falhar. O teste não confirma a entrega.

[Voltar à biblioteca](../README.md)
