# Caça-clientes

Encontra negócios pequenos e reais, com telemóvel e sem site registado (Overture Maps, dados abertos).

```
pip install pyarrow
python3 extrair.py dados/lx.parquet                       # Grande Lisboa, Margem Sul e Setúbal
python3 selecionar.py dados/lx.parquet dados/leads.json dados/leads.csv 1200 dados/manter.json
```

- `fila.py dados/leads.json dados/fila.json` cria a fila da tarefa diária das 9h, que escreve em `preparados/<id>` na base da página.
- `dados/manter.json` é a lista de ids já marcados na página (coleção `estado`), para não desaparecerem ao trocar a lista. É opcional.
- O tamanho é deduzido (tipo, nome, telemóvel, email): os critérios estão em `PEQUENOS`, `GRANDE` e `MALL`.
- Outra zona: `python3 extrair.py dados/porto.parquet -8.75 41.05 -8.50 41.25` (oeste sul este norte). As zonas e localidades de `selecionar.py` são as de Lisboa.
- `painel.html` é a página de trabalho. Publica-se com `dados/leads.json` ao lado e precisa da capacidade `db`.
- `dados/` tem contactos e fica fora do git, porque o repositório é público. O CSV abre no Excel.
- "Sem site registado" não garante que não haja site: confirmar no Google antes de contactar.
