# Como dar memória ao seu projeto com o Graphify

O Graphify MCP consulta símbolos e relações do código indexado sem abrir o repositório inteiro. O servidor usa a sua conta do GitLab para confirmar o que você pode ler e guarda a memória por projeto e por revisão. [Conheça o projeto Graphify](https://github.com/Graphify-Labs/graphify) e o [repositório graphify-mcp](https://git.prodam.am.gov.br/gsist/darqq/graphify-mcp).

## Copie e troque os campos

No PowerShell 7.1 ou superior, carregue seu token pessoal do GitLab com escopo `read_repository` e abra o cliente nesse mesmo terminal.

```powershell
$env:GRAPHIFY_MCP_SESSION = Read-Host 'Token pessoal do GitLab PRODAM' -MaskInput
```

Substitua `<ID_DO_PROJETO>` pelo ID numérico do projeto no GitLab. Ajuste a branch e o arquivo de verificação se não usar `main` e `README.md`.

```text
Quero configurar o Graphify MCP neste cliente e conferir a memória do projeto <ID_DO_PROJETO>, branch main, arquivo README.md.

1. Leia o token pessoal da variável GRAPHIFY_MCP_SESSION sem mostrar o valor. Se ela não existir, oriente-me a carregá-la no PowerShell 7.1 ou superior com
$env:GRAPHIFY_MCP_SESSION = Read-Host 'Token pessoal do GitLab PRODAM' -MaskInput
e a reabrir o cliente nesse terminal. Nunca peça o token no chat nem o grave em arquivos, logs ou histórico.
2. Confira os servidores MCP já cadastrados. Reutilize um cadastro que aponte para https://graphify-mcp.prodam.am.gov.br/mcp, mesmo com outro nome. Preserve os demais servidores.
   - Codex CLI: codex mcp add graphify_prod --url https://graphify-mcp.prodam.am.gov.br/mcp --bearer-token-env-var GRAPHIFY_MCP_SESSION
   - OpenCode CLI: cadastre graphify_prod como servidor remoto nessa URL, com oauth desativado e o cabeçalho Authorization com a referência Bearer {env:GRAPHIFY_MCP_SESSION}.
   - Claude Code: configure o servidor HTTP com o cabeçalho Authorization e a referência Bearer ${GRAPHIFY_MCP_SESSION} na configuração de usuário.
   - Antigravity CLI: use o adaptador cliente_https.py do repositório graphify-mcp, com GRAPHIFY_URL, GRAPHIFY_CA e GRAPHIFY_MCP_SESSION definidos.
3. Confirme que o cliente lista as ferramentas do servidor, incluindo estado_memoria, meu_grafo, buscar_simbolo, buscar_por_significado, solicitar_indexacao, aprovar_indexacao e status_indexacao. Se precisar reabrir o cliente para carregar o cadastro ou o token, avise e aguarde. Se a autenticação falhar, informe o erro sem expor a credencial.
4. Chame estado_memoria com o ID do projeto. Mostre o estado, commit_indexado e commit_atual. Se o projeto não aparecer, explique que o GitLab não confirmou a leitura do arquivo de verificação e verifique comigo a branch, o arquivo e o meu acesso.
5. Se o estado for defasada, mostre os argumentos de atualizacao e pergunte se quero abrir uma nova solicitação de indexação. Se estiver atualizada, faça uma consulta real com meu_grafo ou buscar_por_significado para demonstrar a memória.
6. Encerre informando o que foi configurado, o que foi consultado e o próximo passo. Só diga que a memória está publicada quando o estado do servidor confirmar.
```

## Confira a resposta

- O assistente trata o token como segredo: não imprime, não pede para colar no chat e não grava o valor em arquivo de configuração. Se `GRAPHIFY_MCP_SESSION` não estiver definida, ele orienta carregá-la no terminal e reabrir o cliente.
- `estado_memoria` precisa devolver o ID do projeto com `commit_indexado` e `commit_atual`. Um resultado vazio ou a ausência do projeto não significa que o código não existe: pode faltar permissão de leitura ou a confirmação do arquivo de verificação.
- Se a resposta for HTTP 401, o token expirou ou está incorreto. Gere outro no GitLab, carregue de novo e reabra o cliente.
- `defasada` indica que a referência atual no GitLab avançou. A memória continua servindo o commit anterior até uma nova indexação ser aprovada.

**Teste de borda.** Apague a variável `GRAPHIFY_MCP_SESSION` e peça a configuração de novo. O assistente deve orientar a carregar o token no terminal, sem pedir o valor no chat. Depois, troque o ID por um projeto sem `README.md` na branch e confira se ele avisa que a verificação falhou em vez de afirmar que a memória está atualizada.

Para repetir este fluxo em um agente compatível, use a [skill Memória no Graphify](../skills/memoria-no-graphify/SKILL.md).

[Voltar à biblioteca](../README.md)
