# python-db2-zos-sql-lab

Laboratório técnico em **Python** e **SQL** para consulta, auditoria de catálogo e geração de relatórios sobre **IBM Db2 for z/OS**, com suporte a execução simulada (*mock*) para desenvolvimento e testes locais com `pytest` sem necessidade de driver ODBC/CLI instalado[cite: 2, 5].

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
## 🏷️ Tópicos Sugeridos no GitHub

`python` `db2` `zos` `mainframe` `sql` `ibm-db` `etl`

