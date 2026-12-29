from pathlib import Path

from src.db2_client import criar_executor_mock
from src.relatorio_sql import gerar_relatorio_catalogo


def main() -> None:
    sql_path = Path(__file__).resolve().parent.parent / "sql" / "catalogo_tabelas.sql"
    executor_mock = criar_executor_mock([
        {"CREATOR": "DB2LAB", "NAME": "TB_CONTAS", "CARD": 15200},
        {"CREATOR": "DB2LAB", "NAME": "TB_MOVTOS", "CARD": 84300},
    ])
    print(gerar_relatorio_catalogo(sql_path, executor_mock))


if __name__ == "__main__":
    main()
