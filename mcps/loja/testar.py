"""Teste real pelo protocolo MCP, sem um modelo de IA ou cliente gráfico."""
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from loja import configuracao, construir, fontes


async def executar(nome, chamadas):
    params = StdioServerParameters(**configuracao()["mcpServers"][nome])
    async with stdio_client(params) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            for ferramenta, args, termos in chamadas:
                resultado = await sessao.call_tool(ferramenta, args)
                texto = "\n".join(c.text for c in resultado.content if c.type == "text")
                if resultado.isError or not all(t in texto for t in termos):
                    raise ValueError(f"{ferramenta} falhou: {texto}")
                print(f"{nome} · {ferramenta}\n{texto[:850]}")


async def main():
    construir()
    await executar("graphify-loja", [
        ("query_graph", {"question": "troca", "seeds": ["TRO-01"]},
         ["TRO-01", "ALC-02", "Comprovante", "etiqueta", "Gerência"]),
    ])
    await executar("fontes-loja", [
        ("consultar_fonte", {"codigo": k}, [k, v["regra"]]) for k, v in fontes().items()
    ] + [("consultar_fonte", {"codigo": "../fora"}, ["Fonte não encontrada."])])
    print("OK · mapa, fontes e código desconhecido conferidos.")


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(main(), 60))
