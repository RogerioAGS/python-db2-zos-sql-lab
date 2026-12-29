from contextlib import contextmanager
from typing import Any, Callable

try:
    import ibm_db  # type: ignore
except ImportError:
    ibm_db = None


@contextmanager
def abrir_conexao_zos(dsn_ou_string: str, usuario: str = "", senha: str = ""):
    if ibm_db is None:
        raise RuntimeError("Driver ibm_db não instalado; utilize o modo mock/local.")
    conn = ibm_db.connect(dsn_ou_string, usuario, senha)
    try:
        yield conn
    finally:
        ibm_db.close(conn)


def executar_consulta_zos(conn: Any, sql: str) -> list[dict[str, Any]]:
    stmt = ibm_db.exec_immediate(conn, sql)
    linhas: list[dict[str, Any]] = []
    registro = ibm_db.fetch_assoc(stmt)
    while registro:
        linhas.append(registro)
        registro = ibm_db.fetch_assoc(stmt)
    return linhas


def criar_executor_mock(dados: list[dict[str, Any]]) -> Callable[[str], list[dict[str, Any]]]:
    def _executar(_sql: str) -> list[dict[str, Any]]:
        return list(dados)
    return _executar
