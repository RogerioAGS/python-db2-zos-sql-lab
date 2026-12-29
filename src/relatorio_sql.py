from pathlib import Path
from typing import Any, Callable


def carregar_sql(caminho_sql: str | Path) -> str:
    return Path(caminho_sql).read_text(encoding="utf-8").strip()


def gerar_relatorio_catalogo(
    caminho_sql: str | Path,
    executor: Callable[[str], list[dict[str, Any]]],
) -> str:
    sql = carregar_sql(caminho_sql)
    linhas = executor(sql)
    if not linhas:
        return "TABELA | REGISTROS\n(sem resultados)"

    cabecalho = "TABELA | REGISTROS"
    corpo = [
        f"{linha.get('NAME', '')} | {linha.get('CARD', 0)}"
        for linha in linhas
    ]
    return "\n".join([cabecalho, *corpo])
