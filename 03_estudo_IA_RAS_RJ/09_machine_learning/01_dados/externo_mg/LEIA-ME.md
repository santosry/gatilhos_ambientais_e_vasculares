# Coorte externa — Minas Gerais, 2022–2024

**Fonte:** SIH-RD/SUS via `microdatasus` 3.0.0, competências 2022-01 a 2024-12.

**Filtros do arquivo bruto:** `DIAG_PRINC` em I60–I69 ou G45/G46, residentes em MG (`MUNIC_RES` 31), `DT_INTER` 2022–2024.

**Arquivo bruto:** 104.259 internações e 12.318 óbitos hospitalares (prevalência 11,81%).

**Coorte analítica da validação do modelo de óbito:** restrita a I60–I64, com 86.193 internações e 11.508 óbitos (prevalência 13,35%). Filtro aplicado em `02_scripts/08b_validacao_externa_multiestado.py`.

**Variáveis:** recodificadas como no RJ. Arquivo comprimido: `ml_externo_mg.csv.gz`.

**Gerado por:** `02_scripts/07_baixar_externo_estados.R MG`.
