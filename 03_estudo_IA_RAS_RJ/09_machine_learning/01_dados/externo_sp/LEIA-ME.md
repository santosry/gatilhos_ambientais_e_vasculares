# Coorte externa — São Paulo, 2022–2024

**Fonte:** SIH-RD/SUS via `microdatasus` 3.0.0, competências 2022-01 a 2024-12.

**Filtros do arquivo bruto:** `DIAG_PRINC` em I60–I69 ou G45/G46, residentes em SP (`MUNIC_RES` 35), `DT_INTER` 2022–2024.

**Arquivo bruto:** 178.700 internações e 26.983 óbitos hospitalares (prevalência 15,10%).

**Coorte analítica da validação do modelo de óbito:** restrita a I60–I64, com 153.393 internações e 25.113 óbitos (prevalência 16,37%). Filtro aplicado em `02_scripts/08b_validacao_externa_multiestado.py`.

**Variáveis:** recodificadas como no RJ. Arquivo comprimido: `ml_externo_sp.csv.gz`.

**Gerado por:** `02_scripts/07_baixar_externo_estados.R SP`.
