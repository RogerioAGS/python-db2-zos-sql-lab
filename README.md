# python-db2-zos-sql-lab

Laboratório em **Python** e **SQL** para consulta, auditoria de catálogo e relatórios sobre **IBM Db2 for z/OS**, com suporte a execução simulada (*mock*) para testes locais com `pytest`.

## 🗂️ Estrutura do Repositório

```text
python-db2-zos-sql-lab/
├── config/
│   └── db2_config.example.toml
├── sql/
│   ├── catalogo_tabelas.sql
│   ├── auditoria_indices.sql
│   └── consulta_movimentos.sql
├── src/
│   ├── db2_client.py
│   ├── relatorio_sql.py
│   └── main.py
├── tests/
│   └── test_relatorio_sql.py
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Como Executar Localmente

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:PYTHONPATH = "."
pytest
python -m src.main
```