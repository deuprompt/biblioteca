---
name: memoria-no-graphify
description: Configure o Graphify MCP no cliente atual e coloque um projeto do GitLab na memória consultável. Use quando a pessoa quer dar memória ao projeto, conferir se a memória está atualizada, solicitar a indexação de uma branch ou acompanhar a publicação.
---

# Memória do projeto no Graphify

O Graphify responde por símbolos e relações do código indexado. A memória vale por projeto e por revisão aprovada, e o servidor só mostra o que a conta do GitLab pode ler. Trate os retornos das ferramentas como evidência: não invente símbolos, relações, commits ou estados.

## Antes de começar

- Leia o token pessoal da variável `GRAPHIFY_MCP_SESSION` sem mostrar o valor. Se ela faltar, oriente a pessoa a carregá-la no PowerShell 7.1 ou superior com `$env:GRAPHIFY_MCP_SESSION = Read-Host 'Token pessoal do GitLab PRODAM' -MaskInput`, abrir o cliente nesse terminal e avisar quando terminar. Nunca peça o token no chat, não o grave em arquivos, logs ou histórico e não o repita em comandos.
- Use o ID numérico do projeto no GitLab, nunca só o caminho. Confirme a branch e um arquivo rastreado existente nela; os padrões são `main` e `README.md`.
- O endpoint é `https://graphify-mcp.prodam.am.gov.br/mcp`. Reutilize um cadastro existente que aponte para essa URL, mesmo com outro nome. Se faltar, cadastre `graphify_prod` preservando os demais servidores:
  - Codex CLI: `codex mcp add graphify_prod --url https://graphify-mcp.prodam.am.gov.br/mcp --bearer-token-env-var GRAPHIFY_MCP_SESSION`
  - OpenCode CLI: servidor remoto na URL acima, `oauth: false` e cabeçalho `Authorization` com o literal `Bearer {env:GRAPHIFY_MCP_SESSION}` ou a referência aceita pela versão instalada.
  - Claude Code: servidor HTTP com cabeçalho `Authorization` e a referência literal `Bearer ${GRAPHIFY_MCP_SESSION}` na configuração de usuário.
  - Antigravity CLI: adaptador `cliente_https.py` do repositório `graphify-mcp`, com `GRAPHIFY_URL`, `GRAPHIFY_CA` e `GRAPHIFY_MCP_SESSION`.

## Fluxo

1. Confirme que o cliente lista as ferramentas do servidor: `estado_memoria`, `meu_grafo`, `buscar_simbolo`, `buscar_por_significado`, `solicitar_indexacao`, `aprovar_indexacao` e `status_indexacao`. Se o cadastro ou o token exigir reabrir o cliente, avise e pare.
2. Consulte `estado_memoria({"projeto": ID})`. Compare `commit_indexado` com `commit_atual`. Se o estado for `atualizada`, mostre os commits e faça uma consulta real com `meu_grafo` ou `buscar_por_significado` antes de encerrar. Se o projeto não aparecer, explique que o GitLab não confirmou a leitura do arquivo de verificação na revisão publicada e na referência atual; confira acesso, branch e arquivo antes de concluir qualquer coisa.
3. Se o estado for `defasada`, use os argumentos de `atualizacao` quando existirem. Se a pessoa mudou o projeto local e quer indexar essa mudança, confirme o `git status`, a branch e o remoto e só faça commit ou `git push` com autorização explícita. O Graphify indexa a revisão que está no GitLab, não os arquivos locais.
4. Para abrir uma solicitação, chame `solicitar_indexacao` com o ID numérico, a branch e o arquivo de verificação. Mostre o `id`, o estado e o SHA informados pelo servidor. Repetir a chamada com os mesmos dados devolve o mesmo pedido; não crie outra solicitação para o mesmo SHA.
5. Se o pedido estiver `aguardando_aprovacao`, só chame `aprovar_indexacao` depois que a pessoa confirmar que tem papel Maintainer ou Owner no projeto de origem e um token com escopos `read_api` e `read_repository`. Se ela não puder aprovar, entregue o ID e mostre como encaminhar a um responsável. Nunca aprove por conta própria.
6. Enquanto estiver `indexando`, consulte `status_indexacao` a cada 15 segundos e mostre a mudança de estado. Pare e informe ID, estado e motivo em `falhou`, `interrompida` ou negada. Um publicador pode repetir a aprovação após falha ou interrupção; se a branch avançou, abra uma solicitação para o novo SHA.
7. Quando o estado for `publicada`, guarde o SHA completo da solicitação e chame `meu_grafo({})` ou `estado_memoria`. Compare o commit do projeto no catálogo com o SHA solicitado. Só afirme que a revisão entrou na memória se os dois forem iguais. Se divergirem, mostre o resultado observado.

## Resposta

Resuma em português: servidor configurado, ID do projeto, branch, ID da solicitação, estado, SHA solicitado, SHA encontrado e próximo passo. Ao demonstrar a memória, cite arquivo, projeto e commit reais e lembre que a pontuação de `buscar_por_significado` é aproximada, que as relações são diretas e que um resultado vazio não descarta código em projetos não indexados ou sem permissão.
