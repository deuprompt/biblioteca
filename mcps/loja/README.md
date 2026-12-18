# Uma memória local para a loja

Imagine o primeiro dia de alguém no balcão. Uma cliente pede uma troca de R$ 280 e a gerente está em reunião. Quem pode autorizar? O mapa conecta a política de trocas à regra de aprovação e aos dois comprovantes. A pessoa pode conferir a origem da resposta antes de orientar a cliente.

```text
Troca por preferência · TRO-01
├── exige comprovante de compra
├── exige foto da etiqueta
└── consulta limites de aprovação · ALC-02
    ├── até R$ 250,00 inclusive → atendimento
    └── acima de R$ 250,00 → gerência
```

O [arquivo de regras](fontes.json) guarda textos e relações escritos à mão. O [programa da loja](loja.py) usa a biblioteca Graphify para criar o mapa em `graphify-out/graph.json`. Esta demonstração dispensa extração por IA, conta e chave de API. A instalação baixa os pacotes. Os dois servidores usam entrada e saída padrão (stdio) e o teste pode rodar offline após a instalação.

| Servidor | O que consultar | Exemplo |
| --- | --- | --- |
| graphify-loja | Mapa pelo MCP nativo do Graphify | `query_graph` com `{"question":"troca","seeds":["TRO-01"]}` |
| fontes-loja | Texto de cada regra pelo MCP deste exemplo | `consultar_fonte` com `{"codigo":"ALC-02"}` |

## 1. Gere o mapa e teste

Use Python 3.13 e uma pasta isolada. Na página principal da biblioteca, baixe o ZIP em **Code → Download ZIP**, descompacte e abra o terminal dentro de `mcps/loja`. Confira os [pacotes e versões](requirements.txt) antes de instalar.

### Linux ou macOS

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python testar.py
.venv/bin/python loja.py config
```

### Windows com PowerShell

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe testar.py
.\.venv\Scripts\python.exe loja.py config
```

O [teste](testar.py) cria seis nós e cinco relações, inicia os dois processos, faz consultas MCP reais e verifica a recusa de um código inexistente. Procure a linha final com **OK**. O teste encerra os processos ao terminar. Se o Windows bloquear a inicialização do Python assíncrono, use um ambiente Linux com Python 3.13.

## 2. Conecte o assistente

O último comando imprime um JSON com os caminhos absolutos do seu ambiente. Em clientes que aceitam `mcpServers`, adicione as duas entradas às configurações de projeto preservando os servidores já cadastrados. Em um cliente com formulário de configuração, use o nome de cada entrada, o executável de `command` e os argumentos individuais de `args`, na ordem impressa. Escolha stdio. Após revisar os comandos, reinicie a conexão. O cliente inicia os servidores. Não publique a configuração local.

Para Codex, em vez de colar JSON no TOML, use uma tabela por servidor em `.codex/config.toml` de um projeto confiável. Exemplo para Linux com a pasta fictícia `/exemplo/loja`. Substitua os caminhos pelos que o seu comando imprimiu.

```toml
[mcp_servers.graphify-loja]
command = "/exemplo/loja/.venv/bin/python"
args = ["-m", "graphify.serve", "/exemplo/loja/graphify-out/graph.json"]

[mcp_servers.fontes-loja]
command = "/exemplo/loja/.venv/bin/python"
args = ["/exemplo/loja/loja.py", "fontes"]
```

## 3. Faça uma pergunta e confira a evidência

Cole o [prompt completo](../../guias/memoria-no-graphify.md) ou copie as pastas [memoria-no-graphify](../../skills/memoria-no-graphify/SKILL.md) e [conferir-memoria](../../skills/conferir-memoria/SKILL.md) com seus arquivos para `.agents/skills/` no projeto de teste do Codex.

- Peça `$memoria-no-graphify Quem aprova uma troca por preferência de R$ 280 na loja física e o que peço?`
- A resposta esperada é gerência (ALC-02), comprovante de compra e foto da etiqueta (TRO-01).
- Peça `$conferir-memoria Confira o limite de aprovação e pergunte se existe um prazo.` O valor exato de R$ 250 ainda cabe ao atendimento. Um centavo a mais exige gerência. Nenhuma das fontes define prazo.

## 4. Mantenha a memória atualizada

Edite a cópia de `fontes.json` com dados fictícios. Mude o limite no texto e nas relações de ALC-02 para R$ 300. Rode `python loja.py montar` com o Python do ambiente virtual e reinicie os servidores. Agora uma troca de R$ 280 cabe ao atendimento. Refaça a conferência e reverta o exemplo antes de repetir o tutorial.

Este protótipo local não tem contas de equipe, controle de acesso por funcionário ou registro de operações. Use apenas dados que o usuário e o assistente possam consultar. Mesmo com o servidor local, um assistente em nuvem pode enviar o texto ao seu provedor. Não abra portas nem use dados de clientes para experimentar. Antes de uso real, defina permissões, revisão das regras, cópias de segurança e responsáveis pela atualização.

[Pacote Graphify](https://pypi.org/project/graphifyy/) · [MCP](https://modelcontextprotocol.io/docs/getting-started/intro) · [MCP no Codex](https://developers.openai.com/codex/mcp/) · [Biblioteca](../../README.md)
