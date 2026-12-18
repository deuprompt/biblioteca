"""Memória fictícia do Deu Prompt. Todos os caminhos partem desta pasta."""
import argparse
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
ORIGEM = BASE / "fontes.json"
MAPA = BASE / "graphify-out" / "graph.json"
NOMES = {"comprovante": "Comprovante de compra", "etiqueta": "Foto da etiqueta",
         "atendimento": "Atendimento", "gerencia": "Gerência"}


def fontes():
    return json.loads(ORIGEM.read_text(encoding="utf-8"))


def construir():
    import networkx as nx
    from graphify.build import build_from_json
    dados = fontes()
    rotulos = {k: f"{k} | {v['assunto']}" for k, v in dados.items()} | NOMES
    origem = {"source_file": ORIGEM.name, "file_type": "document"}
    nodes = [dict(id=k, label=v, **origem) for k, v in rotulos.items()]
    edges = []
    for codigo, doc in dados.items():
        for destino, vinculo in doc["relacoes"].items():
            if destino not in rotulos:
                raise ValueError(f"Destino desconhecido em {codigo}: {destino}")
            edges.append(dict(source=codigo, target=destino, relation=vinculo,
                              confidence="EXTRACTED", source_file=ORIGEM.name))
    grafo = build_from_json(dict(nodes=nodes, edges=edges), root=BASE)
    if set(grafo) != set(rotulos) or grafo.number_of_edges() != len(edges):
        raise ValueError("Verifique os identificadores e relações da loja.")
    MAPA.parent.mkdir(exist_ok=True)
    temp = MAPA.with_suffix(".tmp")
    temp.write_text(json.dumps(nx.node_link_data(grafo, edges="links"),
                               ensure_ascii=False, indent=2), encoding="utf-8")
    temp.replace(MAPA)
    print(f"{len(grafo)} nós e {len(edges)} relações em {MAPA}")


def servir_fontes():
    from mcp.server.fastmcp import FastMCP
    app = FastMCP("fontes-loja")

    @app.tool()
    def consultar_fonte(codigo: str) -> str:
        """Consulte uma regra da loja pelo código TRO-01 ou ALC-02."""
        chave = codigo.strip().upper()
        doc = fontes().get(chave)
        if not doc:
            return "Fonte não encontrada."
        return f"{chave} | {doc['assunto']}\n{doc['regra']}"

    app.run(transport="stdio")


def configuracao():
    def entrada(*args):
        return {"command": sys.executable, "args": list(args)}
    return {"mcpServers": {
        "graphify-loja": entrada("-m", "graphify.serve", str(MAPA)),
        "fontes-loja": entrada(str(BASE / "loja.py"), "fontes")
    }}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("acao", choices=["montar", "config", "fontes"])
    acao = parser.parse_args().acao
    if acao == "montar":
        construir()
    elif acao == "config":
        print(json.dumps(configuracao(), indent=2))
    else:
        servir_fontes()
