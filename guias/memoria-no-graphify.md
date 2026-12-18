# Graphify e MCP para pequenas empresas

Quem aprova uma troca de R$ 280? Use um mapa de regras e confira a resposta nos documentos de uma loja fictícia.

O **Graphify** transforma informações em um grafo de conhecimento. Cada ponto representa um assunto, uma regra ou um responsável. As linhas mostram como eles se relacionam. Por exemplo, uma regra de troca pode apontar para dois comprovantes e outra regra que define quem aprova.

O **MCP** é um protocolo que permite ao assistente consultar ferramentas. Neste exemplo, o primeiro servidor pesquisa o mapa e o segundo lê o texto da regra. A memória fica nos arquivos da loja e pode ser consultada em outra conversa. Ela não grava automaticamente o que os clientes dizem.

[Montar e testar os servidores MCP](../mcps/loja/README.md) · [Skill de consulta](../skills/memoria-no-graphify/SKILL.md) · [Skill de conferência](../skills/conferir-memoria/SKILL.md)

## Copie e teste

```text
Uma pessoa quer trocar por preferência uma compra presencial de R$ 280.
Quem pode aprovar e quais comprovantes devo pedir?

Se os dois servidores MCP estiverem conectados, use query_graph no graphify-loja com a pergunta "troca" e a semente TRO-01. Confira cada regra com consultar_fonte no fontes-loja. Se estiver sem ferramentas, use somente as regras fictícias abaixo e avise que foi uma simulação.

TRO-01 — A troca por preferência na loja física exige comprovante de compra e foto da etiqueta. A aprovação segue ALC-02.
ALC-02 — Para valores positivos de até R$ 250 inclusive, o atendimento aprova. Acima disso, a gerência aprova.

Responda em três linhas com responsável, comprovantes e fontes. Mostre a comparação com o limite. Se faltar uma regra ou houver conflito, diga o que precisa ser confirmado. Não invente prazos nem execute a troca.
```

## Como conferir

**Responsável** — Gerência, pois R$ 280 supera R$ 250.

**Comprovantes** — Comprovante de compra e foto da etiqueta.

**Fontes** — TRO-01 para documentos e ALC-02 para aprovação.

Troque o valor por R$ 250. A resposta muda para atendimento. Com R$ 250,01, volta para gerência. Pergunte pelo prazo e confira se o assistente avisa que ele não consta nas regras.

[Voltar à biblioteca](../README.md)

## Como adaptar

Use uma pasta separada com regras aprovadas e sem informações pessoais. Sempre que uma regra mudar, atualize o texto e os vínculos, gere novamente o grafo e refaça os testes. O caso é didático e não define direitos reais de consumidores.

[Graphify](https://docs.graphify.com/) · [Protocolo MCP](https://modelcontextprotocol.io/docs/getting-started/intro)
